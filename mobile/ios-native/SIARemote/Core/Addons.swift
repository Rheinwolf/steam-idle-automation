import Foundation

// The DLCs of the own games: `GET /api/v1/addons` (PC v3.4.9+). The PC asks Steam's shop; the phone keeps nothing and buys nothing.

/// What the page wants to see: missing DLCs, only those on sale or free, new ones, or the games. `game`: only the DLCs of this one, 0 = of all.
struct AddonAsk: Hashable {
    static let all = "all", sale = "sale", free = "free", news = "news", games = "games", shows = [all, sale, free, news, games]
    var show = AddonAsk.all, words = "", game = 0

    func query(offset: Int, limit: Int, opened: Bool = false) -> String {
        WishAsk(show: show, words: words).query(offset: offset, limit: limit) + (game > 0 && show != Self.games ? "&game=\(game)" : "") + (opened ? "&open=1" : "")
    }
}

/// One line: a DLC, or a game in the list of the games. `price` and `full` are finished texts, empty = free, unknown or without a discount.
struct AddonRow: Equatable, Identifiable {
    static let states = ["paid", "free", "soon", "off"]
    var appid = 0, name = "", game = "", state = "", price = "", full = "", cut = 0, ends = 0, at = 0
    var have = 0, all = 0, left = 0, percent = 0, isGame = false
    /// A DLC can belong to two games.
    var id: String { "\(appid)/\(game)/\(isGame)" }
    init(_ j: JSON) {
        let title = J.s(j["title"]), s = J.s(j["state"])
        appid = J.i(j["appid"]); name = title.isEmpty ? J.s(j["name"]) : title; game = J.s(j["game"]); state = Self.states.contains(s) ? s : "off"
        price = J.s(j["price"]); full = J.s(j["full"]); cut = J.i(j["cut"]); ends = J.i(j["ends"]); at = J.i(j["at"])
        have = J.i(j["have"]); all = J.i(j["all"]); left = J.i(j["left"]); percent = J.i(j["percent"]); isGame = j["have"] != nil
    }
}

/// One answer: the numbers and one part of the list. `at` 0 = Steam has never been asked, `known`: the PC knows which DLCs are on the account, `left`: games with a missing one.
struct AddonPage: Equatable {
    private static let errors = ["", "nogames", "net", "limit", "changed"]
    var at = 0, running = false, done = 0, todo = 0, error = "", asked = 0, known = true, left = 0, cost = "", full = "", counts: [String: Int] = [:], total = 0, offset = 0, items: [AddonRow] = []
    init(_ j: JSON) {
        let e = J.s(j["error"])
        at = J.i(j["at"]); running = J.b(j["running"]); done = J.i(j["done"]); todo = J.i(j["todo"]); error = Self.errors.contains(e) ? e : "net"
        asked = J.i(j["asked"]); known = J.b(j["known"], true); left = J.i(j["left"]); cost = J.s(j["cost"]); full = J.s(j["full"])
        let n = j["counts"] as? JSON ?? [:]
        for show in AddonAsk.shows { counts[show] = J.i(n[show]) }
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(AddonRow.init)
    }
}
