import Foundation

// The trophy cabinet: `GET /api/v1/trophies` (PC v3.4.3+), the rarest achievements of the whole library. The PC asks Steam; the phone keeps nothing.

/// What the page wants to see. `own`: only games without the help of the program, nil = as the PC has it. `game`: only this one, 0 = all.
struct TrophyAsk: Hashable {
    static let rarest = "rarest", games = "games", news = "news", shows = [rarest, games, news]
    var show = TrophyAsk.rarest, own: Bool?, game = 0, words = ""

    func query(offset: Int, limit: Int, opened: Bool = false) -> String {
        var out = WishAsk(show: show, words: words).query(offset: offset, limit: limit)
        if let own { out += own ? "&own=1" : "&own=0" }
        if game > 0 { out += "&game=\(game)" }
        return opened ? out + "&open=1" : out
    }
}

/// One achievement, or in the list of games one game; what a list does not have stays 0. `rarest` -1 = Steam has no numbers for any of them.
struct TrophyRow: Equatable, Identifiable {
    var id = "", appid = 0, title = "", game = "", text = "", percent = 0.0, at = 0, unlocked = 0, of = 0, points = 0, rare = 0, rarest = -1.0
    init(_ j: JSON) {
        appid = J.i(j["appid"]); id = J.s(j["id"]); title = J.s(j["title"]); game = J.s(j["game"]); text = J.s(j["text"]); percent = J.d(j["percent"]); at = J.i(j["at"])
        unlocked = J.i(j["unlocked"]); of = J.i(j["of"]); points = J.i(j["points"]); rare = J.i(j["rare"])
        if id.isEmpty { id = "\(appid)" }
        if game.isEmpty { game = J.s(j["name"]) }
        if j["rarest"] != nil { rarest = J.d(j["rarest"]) }
    }
}

/// One step of rarity: up to so many percent of the players, and how many achievements there are.
struct TrophyStep: Equatable { var to = 0, n = 0 }

/// One answer: the sums and one part of the list. `at` 0 = Steam has never been asked.
struct TrophyPage: Equatable {
    private static let errors = ["", "nokey", "noid", "nogames", "key", "net", "limit", "changed", "private"]
    var at = 0, running = false, done = 0, todo = 0, error = "", own = false
    var unlocked = 0, points = 0, perfect = 0, leftOut = 0, steps: [TrophyStep] = [], counts: [String: Int] = [:], total = 0, offset = 0, items: [TrophyRow] = []
    init(_ j: JSON) {
        let e = J.s(j["error"])
        at = J.i(j["at"]); running = J.b(j["running"]); done = J.i(j["done"]); todo = J.i(j["todo"]); error = Self.errors.contains(e) ? e : "net"; own = J.b(j["own"])
        unlocked = J.i(j["unlocked"]); points = J.i(j["points"]); perfect = J.i(j["perfect"]); leftOut = J.i(j["left_out"])
        steps = (j["steps"] as? [JSON] ?? []).map { TrophyStep(to: J.i($0["to"]), n: J.i($0["n"])) }
        let n = j["counts"] as? JSON ?? [:]
        for show in TrophyAsk.shows { counts[show] = J.i(n[show]) }
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(TrophyRow.init)
    }
}
