import ActivityKit
import Foundation
import ImageIO
import UniformTypeIdentifiers
import WidgetKit

/// Keeps everything outside the app up to date: Live Activity, widgets and the switches in Control Center.
/// It is called whenever the app has fresh news from the PC, in the foreground and when iOS wakes it up.
@MainActor
enum LiveKeeper {
    private static var shown: Glance?
    private static var shownAt = Date.distantPast
    private static var saved: Glance?
    private static var savedAt = Date.distantPast
    private static let startedKey = "live_started"

    /// Widgets and controls that run a command call this through `Remote.news`.
    static func hook() {
        Remote.news = { pc, status in await news(pc, status, prefs: Store.shared.loadPrefs()) }
    }

    static func news(_ pc: PC, _ status: Status, prefs: AppPrefs) async {
        let glance = Glance(status, pc: pc.name)
        await box(glance, prefs)
        await activity(glance, pc, prefs)
    }

    // MARK: - widgets and Control Center

    private static func box(_ g: Glance, _ prefs: AppPrefs) async {
        guard SharedBox.available else { return }
        let switched = saved.map { $0.playtime != g.playtime || $0.achievements != g.achievements || $0.free != g.free } ?? true
        let changed = saved.map { g.differs(from: $0) } ?? true
        guard switched || (changed && Date().timeIntervalSince(savedAt) > 60) || Date().timeIntervalSince(savedAt) > 900 else { return }
        saved = g; savedAt = Date()
        if prefs.showCovers { await covers(g.games.map(\.appid)) }
        SharedBox.save(g)
        WidgetCenter.shared.reloadAllTimelines()
        if #available(iOS 18.0, *), switched { ControlCenter.shared.reloadAllControls() }
    }

    /// Small copies of the covers, because a widget may neither load from the internet at will nor hold big pictures.
    private static func covers(_ ids: [Int]) async {
        for id in ids {
            guard let file = SharedBox.picture(id), !FileManager.default.fileExists(atPath: file.path) else { continue }
            for url in SteamArt.portrait(id) {
                guard let (data, answer) = try? await URLSession.shared.data(from: url), (answer as? HTTPURLResponse)?.statusCode == 200,
                      let small = shrink(data) else { continue }
                try? small.write(to: file, options: .atomic)
                break
            }
        }
    }

    nonisolated static func shrink(_ data: Data, to side: Int = 300) -> Data? {
        let options: [CFString: Any] = [kCGImageSourceCreateThumbnailFromImageAlways: true, kCGImageSourceThumbnailMaxPixelSize: side,
                                        kCGImageSourceCreateThumbnailWithTransform: true]
        guard let source = CGImageSourceCreateWithData(data as CFData, nil),
              let image = CGImageSourceCreateThumbnailAtIndex(source, 0, options as CFDictionary) else { return nil }
        let out = NSMutableData()
        guard let target = CGImageDestinationCreateWithData(out, UTType.jpeg.identifier as CFString, 1, nil) else { return nil }
        CGImageDestinationAddImage(target, image, [kCGImageDestinationLossyCompressionQuality: 0.8] as CFDictionary)
        return CGImageDestinationFinalize(target) ? out as Data : nil
    }

    // MARK: - Live Activity

    static func wanted(_ g: Glance, _ p: AppPrefs) -> Bool {
        p.liveActivity && ((g.playtime && p.livePlaytime) || (g.achievements && p.liveAchievements) || (g.free && p.liveFree))
    }

    private static func activity(_ g: Glance, _ pc: PC, _ prefs: AppPrefs) async {
        let running = Activity<IdleActivity>.activities.filter { $0.activityState == .active || $0.activityState == .stale }
        guard wanted(g, prefs) else {
            UserDefaults.standard.removeObject(forKey: startedKey)
            shown = nil
            let last = ActivityContent(state: IdleActivity.ContentState(glance: g, button: false, clock: false), staleDate: nil)
            for a in running { await a.end(last, dismissalPolicy: prefs.liveActivity ? .after(Date().addingTimeInterval(600)) : .immediate) }
            return
        }
        let content = ActivityContent(state: IdleActivity.ContentState(glance: g, button: prefs.liveButton, clock: prefs.liveClock),
                                      staleDate: Date().addingTimeInterval(3 * 3600), relevanceScore: 50)
        if let mine = running.first(where: { $0.attributes.pcId == pc.id }) {
            guard shown.map({ g.differs(from: $0) }) ?? true || Date().timeIntervalSince(shownAt) > 60 else { return }
            shown = g; shownAt = Date()
            await mine.update(content)
            return
        }
        for other in running { await other.end(nil, dismissalPolicy: .immediate) } // another PC was opened
        // Swiped away by hand: respect that until everything stopped once, or iOS' eight hours are over.
        let started = UserDefaults.standard.double(forKey: startedKey)
        if running.isEmpty, started > 0, Date().timeIntervalSince1970 - started < 8 * 3600 { return }
        guard ActivityAuthorizationInfo().areActivitiesEnabled else { return }
        // Refused while the app is in the background, which is fine: the next look into the app starts it.
        if (try? Activity.request(attributes: IdleActivity(pcId: pc.id, accent: prefs.accent), content: content, pushType: nil)) != nil {
            UserDefaults.standard.set(Date().timeIntervalSince1970, forKey: startedKey)
            shown = g; shownAt = Date()
        }
    }

    /// The switch in the settings was turned: forget the swipe and look again.
    static func reset() { UserDefaults.standard.removeObject(forKey: startedKey); shown = nil; saved = nil }
}
