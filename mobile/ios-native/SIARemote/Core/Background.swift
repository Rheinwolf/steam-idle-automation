import BackgroundTasks
import Foundation
import UIKit
import UserNotifications

/// Runs when iOS lets the app wake up ("Background App Refresh", usually a few times per hour):
/// asks every PC for new events and turns them into notifications, plus the offline alarm.
/// Like a night porter who walks past now and then and only knocks when something happened.
enum Background {
    static let taskId = "sia_events"

    static func register() {
        BGTaskScheduler.shared.register(forTaskWithIdentifier: taskId, using: nil) { task in
            guard let task = task as? BGAppRefreshTask else { return }
            schedule()
            let work = Task { await checkAll(); task.setTaskCompleted(success: true) }
            task.expirationHandler = { work.cancel() }
        }
    }

    static func schedule() {
        let req = BGAppRefreshTaskRequest(identifier: taskId)
        req.earliestBeginDate = Date(timeIntervalSinceNow: 15 * 60)
        try? BGTaskScheduler.shared.submit(req)
    }

    static func requestPermission() async {
        _ = try? await UNUserNotificationCenter.current().requestAuthorization(options: [.alert, .sound, .badge])
    }

    /// One check after the other: a push and the visit of iOS at the same time would report everything twice.
    private actor Turn {
        private var last: Task<Void, Never>?
        func run(_ work: @escaping @Sendable () async -> Void) async {
            let before = last
            let mine = Task { await before?.value; await work() }
            last = mine
            await withTaskCancellationHandler { await mine.value } onCancel: { mine.cancel() }
        }
    }
    private static let turn = Turn()

    /// [pushed]: the PC Apple's push was about; its first news takes the place of that message.
    static func checkAll(pushed: String? = nil) async { await turn.run { await check(pushed: pushed) } }

    private static func check(pushed: String?) async {
        let store = Store.shared
        let prefs = store.loadPrefs()
        if await MainActor.run(body: { UIApplication.shared.applicationState != .active }) { store.endForgottenDemo() }
        let watched = store.inView().filter(\.watched)
        _ = try? await Remote.status() // also refreshes the Live Activity and the widgets
        for pc in watched {
            let api = API(pc: pc) { store.update(pc.id, $0) }
            do {
                let ev = try await api.events(since: pc.lastSeq)
                var place = pushed == pc.id ? "news-\(pc.id)" : nil
                var versions: [RemoteEvent] = []
                let rang = pc.lastSeq < 0 || ev.seq < pc.lastSeq || ev.events.contains { $0.kind == "chat" && $0.seq > pc.lastSeq }
                // first contact, or the PC program was restarted (lower seq): remember, don't report old news
                if pc.lastSeq < 0 || ev.seq < pc.lastSeq {
                    store.update(pc.id) { $0.lastSeq = ev.seq }
                    // the program often restarts for the very version this is about: its new list names that version once more
                    if pc.lastSeq >= 0, prefs.notifyVersion { versions = (try? await api.events(since: 0))?.events ?? [] }
                } else {
                    let new = ev.events.filter { $0.seq > pc.lastSeq }
                    for e in ev.single ? new : together(new) {
                        guard let body = text(e, prefs: prefs) else { continue }
                        await notify(title: pc.name, body: body, id: place ?? "\(pc.id)-\(e.seq)", route: route(e))
                        place = nil
                    }
                    store.update(pc.id) { $0.lastSeq = max($0.lastSeq, ev.seq) }
                    versions = new
                }
                if prefs.notifyVersion {
                    for note in await VersionNote.fresh(versions) {
                        await notify(title: note.title, body: note.text, id: place ?? "version-\(note.versions[0])", route: Route.changelog.url.absoluteString)
                        place = nil
                    }
                }
                await offline(pc.id, reachable: true)
                await letters(pc, api, prefs, rang: rang, place: place)
                await settle(pc, api)
            } catch ApiError.signedOut {
                await notify(title: pc.name, body: t("fleet_out_text", pc.name), id: "\(pc.id)-out")
            } catch ApiError.road(let code) {
                // the others say something about the letter box, not about the PC
                if ["offline", "silent", "net"].contains(code) { await offline(pc.id, reachable: false) }
            } catch ApiError.offline {
                await offline(pc.id, reachable: false)
            } catch {
                // wrong code, locked, … – the PC answered, so it is not offline; the app shows the reason
            }
        }
    }

    /// Fetches the letters of the messenger, and brings what still waits here. Not fetched now, it is tried again next time.
    @MainActor
    private static func letters(_ pc: PC, _ api: API, _ prefs: AppPrefs, rang: Bool, place: String?) async {
        guard pc.own, let chat = try? ChatVault.shared.chat(pc.id) else { return }
        chat.tidy()
        if rang { quiet.remove(pc.id) }
        guard rang || !chat.state.out.isEmpty || !quiet.contains(pc.id) else { return }
        do {
            let asked = chat.state.asking
            let news = try await chat.sync(ChatLine(api: api))
            quiet.insert(pc.id)
            ChatVault.shared.follow(pc.id)
            let note = ChatVault.shared.fresh?.chatNote ?? prefs.chatNote // another device may have changed it just now
            let looking = UIApplication.shared.applicationState == .active ? AppModel.looking : ""
            var notes = ChatNote.of(chat.state, news.filter { looking != "\(pc.id)|\($0.chat)" }, note)
            if note != "off", let who = chat.state.asking.first(where: { !asked.contains($0) }) { notes.append(.ask(chat.state, who, note)) }
            var place = place
            for n in notes {
                await notify(title: n.title, body: n.text, id: place ?? "\(pc.id)-chat-\(n.chat)", route: (n.chat.isEmpty ? Route.chats : .talk(id: n.chat)).url.absoluteString + "?pc=\(pc.id)")
                place = nil
            }
            if rang, notes.isEmpty, !looking.isEmpty, let place { UNUserNotificationCenter.current().removeDeliveredNotifications(withIdentifiers: [place]) } // already read
        } catch ApiError.server { quiet.insert(pc.id) } catch {} // an older PC program, or the messenger is switched off there
    }
    /// PCs whose letters were fetched since the last ring.
    @MainActor private static var quiet: Set<String> = []

    /// The user reads this chat now.
    static func readChat(_ pc: String, _ chat: String) {
        UNUserNotificationCenter.current().removeDeliveredNotifications(withIdentifiers: ["\(pc)-chat-\(chat)", "\(pc)-chat-"])
    }

    /// Also a phone whose app is never opened gets its own key and keeps the way on the road up to date.
    private static func settle(_ pc: PC, _ api: API) async {
        let key = "settled_\(pc.id)", now = Date().timeIntervalSince1970
        guard now - UserDefaults.standard.double(forKey: key) > 6 * 3600 else { return }
        UserDefaults.standard.set(now, forKey: key)
        guard let p = try? await api.ping(), let s = try? await api.status() else { return }
        try? await api.settle(p, s)
        if p.canChat { await MainActor.run { _ = quiet.remove(pc.id) } } // new letter keys, and the others learn that this phone can be written to
        if Store.shared.loadPCs().first(where: { $0.id == pc.id })?.relay != pc.relay { await ApplePush.sync() }
    }

    private static func offline(_ id: String, reachable: Bool) async {
        guard let pc = Store.shared.loadPCs().first(where: { $0.id == id }) else { return }
        let (next, note) = offlineStep(pc, reachable: reachable, nowMs: Int(Date().timeIntervalSince1970 * 1000))
        if next != pc { Store.shared.update(id) { $0 = next } }
        if let note { await notify(title: pc.name, body: note, id: "\(id)-offline") }
    }

    /// The offline alarm as a pure rule (tested without a phone) – the same as in the Android app:
    /// it beeps once when the PC goes quiet, and once more when it is back.
    static func offlineStep(_ pc: PC, reachable: Bool, nowMs: Int) -> (PC, String?) {
        var next = pc
        if reachable {
            next.lastOkMs = nowMs; next.offlineAlerted = false
            return (next, pc.offlineAlerted && pc.offlineAlarm ? t("n_back") : nil)
        }
        if !pc.offlineAlarm || pc.lastOkMs <= 0 || pc.offlineAlerted { return (pc, nil) }
        let minutes = (nowMs - pc.lastOkMs) / 60000
        if minutes < pc.offlineMinutes { return (pc, nil) }
        next.offlineAlerted = true
        return (next, t("n_offline", minutes))
    }

    /// What was fetched at once is told at once: one event for all free packages and one for all finished games,
    /// in the place of the last – the same as in the Android app.
    static func together(_ all: [RemoteEvent]) -> [RemoteEvent] {
        all.compactMap { e in
            guard ["free_claimed", "game_finished"].contains(e.kind) else { return e }
            let same = all.filter { $0.kind == e.kind }
            if same.count == 1 { return e }
            if e.seq != same.last?.seq { return nil }
            var one = e, names: [String] = []
            for name in same.flatMap({ $0.names.isEmpty ? [$0.name] : $0.names }) where !name.isEmpty && !names.contains(name) { names.append(name) }
            one.count = same.reduce(0) { $0 + max(1, $1.count) }
            one.names = Array(names.prefix(10))
            return one
        }
    }

    private static func named(_ text: String, _ e: RemoteEvent) -> String {
        e.names.isEmpty ? text : "\(text)\n\(e.names.joined(separator: ", "))\(e.count > e.names.count ? " …" : "")"
    }

    /// The text for one event, or nil when it is not worth a notification (by the user's choice).
    static func text(_ e: RemoteEvent, prefs: AppPrefs = AppPrefs()) -> String? {
        func module(_ m: String) -> String {
            switch m { case "achievements": return t("sec_achievements"); case "free": return t("sec_free"); default: return t("sec_playtime") }
        }
        let k = e.kind
        let m = String(k.split(separator: "_").first ?? "")
        if k == "notice" { return e.text.isEmpty || !(prefs.notifyNews || e.test) ? nil : e.text }  // worded by the PC program
        if k == "game_finished", e.count > 1 { return prefs.notifyGameFinished ? named(t("n_games_many", e.count), e) : nil }
        if k == "game_finished" { return prefs.notifyGameFinished ? t("n_game_finished", e.name.isEmpty ? "\(e.appid)" : e.name) : nil }
        if k == "free_claimed" { return prefs.notifyFreeClaimed ? named(t(e.count > 1 ? "n_free_many" : "n_free_claimed", e.count), e) : nil }
        if k.hasSuffix("_finished") { return prefs.notifyModuleFinished ? t("n_finished", module(m)) : nil }
        if k.hasSuffix("_stopped") { return prefs.notifyStopped ? t("n_stopped", module(m)) : nil }
        if k.hasSuffix("_standby") { return prefs.notifyStandby ? t("n_standby", module(m)) : nil }
        if k.hasSuffix("_started") { return prefs.notifyStarted ? t("n_started", module(m)) : nil }
        return nil
    }

    /// The page a notification opens.
    static func route(_ e: RemoteEvent) -> String {
        if e.kind == "game_finished", e.count > 1 { return "steamidle://playtime" }
        if e.kind == "game_finished", e.appid > 0 { return "steamidle://game/\(e.appid)" }
        switch e.kind.split(separator: "_").first {
        case "achievements": return "steamidle://achievements"
        case "free": return "steamidle://free"
        case "playtime": return "steamidle://playtime"
        default: return ""
        }
    }

    static func notify(title: String, body: String, id: String, route: String = "") async {
        let c = UNMutableNotificationContent()
        c.title = title; c.body = body; c.sound = .default
        if !route.isEmpty { c.userInfo = ["route": route] }
        try? await UNUserNotificationCenter.current().add(UNNotificationRequest(identifier: id, content: c, trigger: nil))
    }
}

/// The notification about new versions of the program (v4.0.2), `versions` newest first – the same as in the Android app.
struct VersionNote: Equatable {
    var versions: [String], title: String, text: String

    private static let key = "toldVersion", lines = 5

    /// `logs`: the change logs by kind. Without them it only says which version it is.
    init(_ versions: [String], logs: [String: String]) {
        let all = ["shared", "mobile", "python"].map { ChangeLog.parse(logs[$0] ?? "") }
        func gist(_ v: String) -> String { all.lazy.compactMap { $0[v].map { ChangeLog.gist($0.text) } }.first { !$0.isEmpty } ?? "" }
        self.versions = versions
        let newest = versions.first ?? ""
        if versions.count == 1 {
            title = t("upd_new", newest)
            let one = gist(newest)
            text = one.isEmpty ? t("vn_tap") : one
            return
        }
        title = t("vn_many", versions.count, newest)
        let told = versions.prefix(Self.lines).compactMap { v -> String? in let g = gist(v); return g.isEmpty ? nil : "v\(v): \(g)" }
        text = told.isEmpty ? t("vn_tap") : told.joined(separator: "\n") + (versions.count > Self.lines ? "\n…" : "")
    }

    /// Those this phone has not told about yet, newest first; from now on it has. Several PCs find the same ones.
    static func untold(_ versions: [String], in box: UserDefaults = .standard) -> [String] {
        let told = box.string(forKey: key) ?? ""
        let new = Set(versions.filter { $0.wholeMatch(of: #/\d{1,9}\.\d{1,9}\.\d{1,9}/#) != nil && ChangeLog.isNewer($0, told) }).sorted(by: ChangeLog.isNewer)
        if let first = new.first { box.set(first, forKey: key) }
        return new
    }

    /// One message for all new versions, unless the user wants every one on its own.
    static func fresh(_ events: [RemoteEvent]) async -> [VersionNote] {
        let news = events.filter { $0.kind == "version" }
        let groups = news.filter(\.single).map(\.names) + [news.filter { !$0.single }.flatMap(\.names)]
        let all = groups.map { untold($0) }.filter { !$0.isEmpty }
        if all.isEmpty { return [] }
        let logs = await texts()
        return all.map { VersionNote($0, logs: logs) }
    }

    /// iOS gives the app only half a minute: after 15 seconds it goes without the line about what is new.
    private static func texts() async -> [String: String] {
        let language = L10n.known
        return await withTaskGroup(of: [String: String].self) { group in
            group.addTask { await LogLoader().load(language, others: true).cache.texts(language).texts }
            group.addTask { try? await Task.sleep(for: .seconds(15)); return [:] }
            let first = await group.next() ?? [:]
            group.cancelAll()
            return first
        }
    }
}

/// Apple's push (v2.3.7): the letter box asks Apple to ring, the app then fetches the news sealed as always.
/// Only a box whose owner has the key of the app's publisher can do that; everybody else's says "push": false,
/// and nothing is sent there. An app from Sideloadly gets no token from Apple, so this ends before it begins.
@MainActor
enum ApplePush {
    private static var token = ""

    static func register() { UIApplication.shared.registerForRemoteNotifications() }

    static func got(_ data: Data) async {
        token = data.map { String(format: "%02x", $0) }.joined()
        await sync()
    }

    /// Tells every box what this iPhone wants to hear about. Also after a change in the settings.
    static func sync() async {
        guard !token.isEmpty else { return }
        let texts = words(Store.shared.loadPrefs())
        for pc in Store.shared.loadPCs() { await tell(pc, pc.notify ? texts : [:]) }
    }

    static func tell(_ pc: PC, _ texts: [String: String]) async {
        guard !token.isEmpty, let way = pc.relay, await way.canPush() else { return }
        await way.registerDevice(["id": pc.id, "token": token, "texts": texts])
    }

    /// Every kind of news the user wants, with words that give nothing away: the box and Apple can read them.
    nonisolated static func words(_ prefs: AppPrefs) -> [String: String] {
        let kinds = ["notice", "game_finished", "free_claimed"]
            + ["playtime", "achievements", "free"].flatMap { m in ["finished", "stopped", "standby", "started"].map { "\(m)_\($0)" } }
        var out: [String: String] = [:]
        for kind in kinds {
            guard let text = Background.text(RemoteEvent(["kind": kind, "text": "-", "name": "-", "count": 1]), prefs: prefs) else { continue }
            out[kind] = ["notice", "game_finished", "free_claimed"].contains(kind) ? t("n_channel") : text
        }
        if prefs.notifyVersion { out["version"] = t("n_channel") }
        if prefs.chatNote != "off" { out["chat"] = t("ch_note_one") }
        return out
    }
}
