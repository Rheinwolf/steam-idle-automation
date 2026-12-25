import Foundation

/// The history the PC keeps (`GET /api/v1/pings`, PC v4.7.2+). Same rules as `Pings.kt` of the Android app.
struct PingHistory: Equatable {
    /// Best, average and slowest of one direction.
    struct Stats: Equatable {
        var count = 0
        var best: Double?, mean: Double?, slowest: Double?
        init() {}
        init(_ j: JSON) { count = J.i(j["count"]); best = J.dn(j["best"]); mean = J.dn(j["mean"]); slowest = J.dn(j["slowest"]) }
    }

    /// One measurement as the PC wrote it down.
    struct Entry: Equatable, Identifiable {
        var id: Int
        var at: Date
        var ms: Double
        /// Timed by the PC (PC → phone → PC), otherwise by the phone.
        var down: Bool
        var reach: Reach?
        var name: String
    }

    /// Off: the PC writes nothing new down.
    var keep = true
    /// All measurements of the period, also those not in `entries`.
    var total = 0
    var up = Stats(), down = Stats()
    /// The newest ones, oldest first.
    var entries: [Entry] = []

    init(_ j: JSON) {
        keep = J.b(j["keep"], true); total = J.i(j["total"]); up = Stats(J.m(j["up"])); down = Stats(J.m(j["down"]))
        for (n, e) in J.ml(j["pings"]).enumerated() {
            guard let at = J.dn(e["t"]), let ms = J.dn(e["ms"]) else { continue }
            entries.append(Entry(id: n, at: Date(timeIntervalSince1970: at / 1000), ms: ms, down: J.s(e["dir"]) == "down",
                                 reach: Reach(rawValue: J.s(e["way"])), name: J.s(e["name"])))
        }
    }

    func of(down: Bool) -> [Entry] { entries.filter { $0.down == down } }

    /// Start of a period (`day`, `week`, `all`) in milliseconds, 0 = everything.
    static func since(_ period: String, now: Date = Date()) -> Int {
        guard let days = ["day": 1, "week": 7][period] else { return 0 }
        return Int(now.timeIntervalSince1970 * 1000) - days * 86_400_000
    }
}
