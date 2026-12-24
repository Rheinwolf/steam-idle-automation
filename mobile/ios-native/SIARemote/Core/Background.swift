import BackgroundTasks
import Foundation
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

    static func checkAll() async {
        let store = Store.shared
        let prefs = store.loadPrefs()
        _ = try? await Remote.status() // also refreshes the Live Activity and the widgets
        for pc in store.loadPCs() where pc.notify {
            let api = API(pc: pc) { fp in store.update(pc.id) { $0.fp = fp } }
            do {
                let ev = try await api.events(since: pc.lastSeq)
                // first contact, or the PC program was restarted (lower seq): remember, don't report old news
                if pc.lastSeq < 0 || ev.seq < pc.lastSeq {
                    store.update(pc.id) { $0.lastSeq = ev.seq }
                } else {
                    for e in ev.events where e.seq > pc.lastSeq {
                        if let body = text(e, prefs: prefs) { await notify(title: pc.name, body: body, id: "\(pc.id)-\(e.seq)", route: route(e)) }
                    }
                    store.update(pc.id) { $0.lastSeq = max($0.lastSeq, ev.seq) }
                }
                await offline(pc.id, reachable: true)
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

    private static func offline(_ id: String, reachable: Bool) async {
        guard let pc = Store.shared.loadPCs().first(where: { $0.id == id }) else { return }
        let (next, note) = offlineStep(pc, reachable: reachable, nowMs: Int(Date().timeIntervalSince1970 * 1000))
        if next != pc { Store.shared.update(id) { $0 = next } }
        if let note { await notify(title: pc.name, body: note, id: "\(id)-offline") }
    }

    /// The offline alarm as a pure rule (tested without a phone) – the same as the Flutter app:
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

    /// The text for one event, or nil when it is not worth a notification (by the user's choice).
    static func text(_ e: RemoteEvent, prefs: AppPrefs = AppPrefs()) -> String? {
        func module(_ m: String) -> String {
            switch m { case "achievements": return t("sec_achievements"); case "free": return t("sec_free"); default: return t("sec_playtime") }
        }
        let k = e.kind
        let m = String(k.split(separator: "_").first ?? "")
        if k == "notice" { return e.text.isEmpty ? nil : e.text }  // worded by the PC program
        if k == "game_finished" { return prefs.notifyGameFinished ? t("n_game_finished", e.name.isEmpty ? "\(e.appid)" : e.name) : nil }
        if k == "free_claimed" { return prefs.notifyFreeClaimed ? t("n_free_claimed", e.count) : nil }
        if k.hasSuffix("_finished") { return prefs.notifyModuleFinished ? t("n_finished", module(m)) : nil }
        if k.hasSuffix("_stopped") { return prefs.notifyStopped ? t("n_stopped", module(m)) : nil }
        if k.hasSuffix("_standby") { return prefs.notifyStandby ? t("n_standby", module(m)) : nil }
        if k.hasSuffix("_started") { return prefs.notifyStarted ? t("n_started", module(m)) : nil }
        return nil
    }

    /// The page a notification opens.
    static func route(_ e: RemoteEvent) -> String {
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
