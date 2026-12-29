import Foundation

/// The last thing a PC said, as a widget shows it (v3.1.3). Kept on the phone, so that the widget also has something to say
/// without the PC. The Live Activity has its own, smaller `Glance`: iOS allows it only 4 KB.
struct WidgetNews: Codable, Equatable {
    struct Module: Codable, Equatable {
        var running = false
        /// "" or why it waits: a text key that `waitText` knows.
        var wait = ""
        var active = 0, done = 0, total = 0
        var share = 0.0
        var eta = ""
    }

    struct Row: Codable, Equatable, Identifiable {
        var appid: Int, name: String, mode: String, progress: Double
        var hours: Double?, goal: Double?
        var unlocked = 0, total = -1
        var id: String { "\(appid) \(mode)" }
    }

    static let off = "off"
    static let most = 32

    /// When the PC said so (nil = never) and when it was last asked.
    var time: Date?
    var tried = Date.distantPast
    /// Why the last question got no answer: "" = it did, `off` or a sentence for the user.
    var trouble = ""
    /// This phone may start and stop things there.
    var may = false
    var playtime = Module(), achievements = Module(), free = Module()
    var freeAvailable = false
    var rows: [Row] = []

    init() {}

    init(_ s: Status, now: Date) {
        func share(_ v: Double) -> Double { v.isFinite ? min(1, max(0, v)) : 0 }
        time = now; tried = now
        may = s.me?.may("playtime_start") ?? true
        let p = s.playtime, a = s.achievements, f = s.free
        playtime = Module(running: p.running, wait: p.paused.isEmpty && p.standby ? "standby" : p.paused, active: p.active, done: p.done, total: p.total,
                          share: share(p.progress), eta: p.eta)
        achievements = Module(running: a.running, wait: a.paused.isEmpty && a.standby ? "standby" : a.paused, active: a.active, done: a.unlocked, total: a.total,
                              share: share(a.progress), eta: a.eta)
        free = Module(running: f.running, done: f.claimed, total: f.claimed + f.waiting, share: f.claimed + f.waiting > 0 ? share(Double(f.claimed) / Double(f.claimed + f.waiting)) : 0)
        freeAvailable = f.available
        rows = s.active.prefix(Self.most).map {
            Row(appid: $0.appid, name: $0.name, mode: $0.mode.isEmpty ? "playtime" : $0.mode, progress: share($0.progress), hours: $0.hours, goal: $0.targetHours,
                unlocked: $0.achUnlocked, total: $0.achTotal)
        }
    }

    /// No answer: the numbers from before stay, with their time.
    static func without(_ old: WidgetNews?, _ why: String, now: Date) -> WidgetNews {
        var news = old ?? WidgetNews()
        news.tried = now; news.trouble = why
        return news
    }

    static func trouble(_ error: Error) -> String {
        guard let error = error as? ApiError else { return off }
        switch error {
        case .offline: return off
        case .road(let code) where !["key", "limit", "gone"].contains(code): return off
        default: return error.reason
        }
    }

    /// Something began or ended: worth showing at once.
    func turned(_ old: WidgetNews) -> Bool {
        trouble.isEmpty != old.trouble.isEmpty || may != old.may || playtime.running != old.playtime.running || achievements.running != old.achievements.running
            || free.running != old.free.running || Set(rows.map(\.id)) != Set(old.rows.map(\.id))
    }

    /// Nobody who looks at the widget would notice a difference.
    func sameFace(_ old: WidgetNews) -> Bool {
        func key(_ n: WidgetNews) -> [String] {
            [n.trouble, "\(n.may) \(n.freeAvailable)"] + [n.playtime, n.achievements, n.free].map { "\($0.running) \($0.wait) \($0.active) \($0.done)/\($0.total) \(Int($0.share * 1000)) \($0.eta)" }
                + n.rows.map { "\($0.id) \(Int($0.progress * 100))" }
        }
        return key(self) == key(old)
    }

    /// Time to ask again? `every`: minutes, 0 = never by itself. The first time it always is.
    static func due(_ old: WidgetNews?, every: Int, asleep: Bool, now: Date) -> Bool {
        guard let old else { return true }
        guard every > 0, !asleep else { return false }
        let age = now.timeIntervalSince(old.tried)
        return age < 0 || age >= Double(every) * 45 // a little early is fine: iOS calls when it suits the phone
    }
}

func waitText(_ reason: String) -> String? {
    switch reason {
    case "": return nil
    case "own_play": return t("d_wait_own"); case "other_device": return t("d_wait_device")
    case "schedule": return t("d_wait_schedule"); case "steam": return t("d_wait_steam")
    case "cards": return t("cards_paused"); case "downloads": return t("dn_wait")
    default: return t("state_standby")
    }
}
