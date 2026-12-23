import Foundation

/// The PC's state boiled down to what fits on a lock screen: for the widgets, the controls and the Live Activity.
struct Glance: Codable, Hashable {
    struct Item: Codable, Hashable, Identifiable {
        var appid: Int
        var name: String
        var progress: Double
        /// When the game began and when it reaches its goal, if it keeps running. The phone counts between
        /// the two by itself, so the display moves on without asking the PC.
        var from: Date?
        var until: Date?
        var id: Int { appid }
    }

    var pc = ""
    var time = Date.distantPast
    var playtime = false, achievements = false, free = false
    var waiting = false
    var progress = 0.0
    var eta = ""
    var done = 0, total = 0
    var unlocked = 0, achTotal = 0
    var claimed = 0, freeWaiting = 0
    var games: [Item] = []

    var running: Bool { playtime || achievements || free }
    /// The running game that reaches its goal first.
    var next: Item? { games.filter { $0.until != nil }.min { $0.until! < $1.until! } ?? games.first }

    init() {}

    init(_ s: Status, pc: String, now: Date = Date()) {
        self.pc = pc.isEmpty ? s.host : pc
        time = now
        playtime = s.playtime.running; achievements = s.achievements.running; free = s.free.running
        waiting = s.playtime.standby || !s.playtime.paused.isEmpty
        progress = min(1, max(0, s.playtime.progress.isFinite ? s.playtime.progress : 0))
        eta = s.playtime.eta
        done = s.playtime.done; total = s.playtime.total
        unlocked = s.achievements.unlocked; achTotal = s.achievements.total
        claimed = s.free.claimed; freeWaiting = s.free.waiting
        games = s.active.map { g in
            var item = Item(appid: g.appid, name: g.name, progress: min(1, max(0, g.progress.isFinite ? g.progress : 0)))
            if g.mode == "playtime", !waiting, let goal = g.targetHours, let hours = g.hours, goal > hours, goal < 100_000 {
                let pace = Demo.isDemo(g.appid) ? 60.0 : 3600 // v4.4.9: the demo's hours pass in a minute
                item.until = now.addingTimeInterval((goal - hours) * pace)
                item.from = now.addingTimeInterval(-hours * pace)
            }
            return item
        }
        .sorted { ($0.until ?? .distantFuture) < ($1.until ?? .distantFuture) }
        if games.count > 4 { games.removeLast(games.count - 4) }
    }

    /// True when the change is worth waking the display (the clock alone is not).
    func differs(from old: Glance) -> Bool {
        func key(_ g: Glance) -> [String] {
            ["\(g.playtime)\(g.achievements)\(g.free)\(g.waiting)", g.pc, "\(Int(g.progress * 1000))", g.eta, "\(g.done)/\(g.total)",
             "\(g.unlocked)/\(g.achTotal)", "\(g.claimed)/\(g.freeWaiting)"] + g.games.map { "\($0.appid)" }
        }
        return key(self) != key(old)
    }
}

/// The drawer that the app and its widgets share. It exists only when the app was signed with an App Group:
/// always from TestFlight, with Sideloadly depending on the Apple ID. Without it the widgets say so
/// and everything else works on.
enum SharedBox {
    static let standardGroup = "group.io.github.rheinwolf.steamidle.remote"

    /// Tools that sign with a private Apple ID may rename the group, so the real name comes from the profile inside the app.
    static let folder: URL? = {
        let group = profileGroups().first { $0.contains("steamidle") } ?? standardGroup
        return FileManager.default.containerURL(forSecurityApplicationGroupIdentifier: group)
    }()

    static var available: Bool { folder != nil }

    static func groups(inProfile data: Data) -> [String] {
        guard let a = data.range(of: Data("<?xml".utf8)), let b = data.range(of: Data("</plist>".utf8), in: a.lowerBound..<data.endIndex),
              let plist = try? PropertyListSerialization.propertyList(from: data[a.lowerBound..<b.upperBound], format: nil) as? [String: Any],
              let rights = plist["Entitlements"] as? [String: Any] else { return [] }
        return rights["com.apple.security.application-groups"] as? [String] ?? []
    }

    private static func profileGroups() -> [String] {
        guard let url = Bundle.main.url(forResource: "embedded", withExtension: "mobileprovision"), let data = try? Data(contentsOf: url) else { return [] }
        return groups(inProfile: data)
    }

    static func save(_ g: Glance) {
        guard let folder, let data = try? JSONEncoder().encode(g) else { return }
        try? data.write(to: folder.appending(path: "glance.json"), options: [.atomic, .completeFileProtectionUntilFirstUserAuthentication])
    }

    static func load() -> Glance? {
        guard let folder, let data = try? Data(contentsOf: folder.appending(path: "glance.json")) else { return nil }
        return try? JSONDecoder().decode(Glance.self, from: data)
    }

    static func picture(_ appid: Int) -> URL? { folder?.appending(path: "cover-\(appid).jpg") }
}
