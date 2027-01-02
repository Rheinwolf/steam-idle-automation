import ActivityKit
import Foundation
import WidgetKit

/// Keeps everything outside the app up to date: Live Activity, widgets and the switches in Control Center.
/// It is called whenever the app has fresh news from the PC, in the foreground and when iOS wakes it up.
@MainActor
enum LiveKeeper {
    private static var shown: Glance?
    private static var shownAt = Date.distantPast
    private static var saved: Glance?
    private static let startedKey = "live_started"

    /// Widgets and controls that run a command call this through `Remote.news`.
    static func hook() {
        Remote.news = { pc, status in await news(pc, status, prefs: Store.shared.loadPrefs()) }
        WidgetDesk.share(Store.shared)
    }

    static func news(_ pc: PC, _ status: Status, prefs: AppPrefs) async {
        let glance = Glance(status, pc: pc.name)
        await box(glance, pc, status, prefs)
        await activity(glance, pc, prefs)
    }

    // MARK: - widgets and Control Center

    private static func box(_ g: Glance, _ pc: PC, _ status: Status, _ prefs: AppPrefs) async {
        guard WidgetDesk.tell(pc, status) else { return }
        SharedBox.save(g)
        let switched = saved.map { $0.playtime != g.playtime || $0.achievements != g.achievements || $0.free != g.free } ?? true
        saved = g
        if #available(iOS 18.0, *), switched { ControlCenter.shared.reloadAllControls() }
        // the widgets look for the covers of their games themselves; these are for the Live Activity
        if prefs.showCovers, SharedBox.folder != nil { await Covers.fetch(g.games.map(\.appid)) }
    }

    // MARK: - Live Activity

    static func wanted(_ g: Glance, _ p: AppPrefs) -> Bool {
        p.liveActivity && ((g.playtime && p.livePlaytime) || (g.achievements && p.liveAchievements) || (g.free && p.liveFree))
    }

    /// One Live Activity that is still on the lock screen, as far as the clean-up has to know it.
    struct Card: Equatable {
        var id: String
        var pc: String
        /// false = over, and only standing there: iOS ends one after eight hours and leaves it on the lock screen for up to four more.
        var live: Bool
        /// Its last news from the PC.
        var seen: Date
        /// It still says that something is running.
        var busy: Bool
    }

    /// One PC, one card (v3.9.9). `keep` gets the news, `drop` goes at once, `old` stands in for the card until there is a new one.
    static func tidy(_ cards: [Card], pc: String) -> (keep: String?, drop: [String], old: [String]) {
        let keep = cards.filter { $0.live && $0.pc == pc }.max { $0.seen < $1.seen }?.id
        let old = keep == nil ? cards.filter { !$0.live && $0.pc == pc }.map(\.id) : []
        return (keep, cards.map(\.id).filter { $0 != keep && !old.contains($0) }, old)
    }

    private static func cards() -> [Card] {
        Activity<IdleActivity>.activities.filter { $0.activityState != .dismissed }.map {
            let g = $0.content.state.glance
            return Card(id: $0.id, pc: $0.attributes.pcId, live: $0.activityState != .ended, seen: g.time, busy: g.running)
        }
    }

    private static func remove(_ ids: [String]) async {
        guard !ids.isEmpty else { return }
        for a in Activity<IdleActivity>.activities where ids.contains(a.id) { await a.end(nil, dismissalPolicy: .immediate) }
    }

    private static func activity(_ g: Glance, _ pc: PC, _ prefs: AppPrefs) async {
        let all = cards()
        guard wanted(g, prefs) else {
            UserDefaults.standard.removeObject(forKey: startedKey)
            shown = nil
            let last = ActivityContent(state: IdleActivity.ContentState(glance: g, button: false, clock: false), staleDate: nil)
            let live = all.filter(\.live).map(\.id)
            for a in Activity<IdleActivity>.activities where live.contains(a.id) {
                await a.end(last, dismissalPolicy: prefs.liveActivity ? .after(Date().addingTimeInterval(600)) : .immediate)
            }
            // over already, but still claiming that the PC is busy
            await remove(all.filter { !$0.live && ($0.busy || !prefs.liveActivity) }.map(\.id))
            return
        }
        let (keep, drop, old) = tidy(all, pc: pc.id)
        let content = ActivityContent(state: IdleActivity.ContentState(glance: g, button: prefs.liveButton, clock: prefs.liveClock),
                                      staleDate: Date().addingTimeInterval(3 * 3600), relevanceScore: 50)
        if let mine = Activity<IdleActivity>.activities.first(where: { $0.id == keep }) {
            let fresh = shown.map { g.differs(from: $0) } ?? true || Date().timeIntervalSince(shownAt) > 60
            if fresh { shown = g; shownAt = Date() }
            await remove(drop)
            if fresh { await mine.update(content) }
            return
        }
        // Nothing may wait between the look at the cards and the new one, or two rounds at once would each start their own.
        // Swiped away by hand: respect that until everything stopped once, or iOS' eight hours are over.
        let started = UserDefaults.standard.double(forKey: startedKey)
        let swiped = !all.contains(where: \.live) && started > 0 && Date().timeIntervalSince1970 - started < 8 * 3600
        var new = false
        // Refused while the app is in the background, which is fine: the next look into the app starts it.
        if !swiped, ActivityAuthorizationInfo().areActivitiesEnabled,
           (try? Activity.request(attributes: IdleActivity(pcId: pc.id, accent: prefs.accent), content: content, pushType: nil)) != nil {
            UserDefaults.standard.set(Date().timeIntervalSince1970, forKey: startedKey)
            shown = g; shownAt = Date()
            new = true
        }
        await remove(new ? drop + old : drop)
    }

    /// The switch in the settings was turned: forget the swipe and look again.
    static func reset() { UserDefaults.standard.removeObject(forKey: startedKey); shown = nil; saved = nil }
}
