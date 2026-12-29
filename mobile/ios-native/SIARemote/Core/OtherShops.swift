import Foundation

// Games from other shops: `GET /api/v1/shops` (PC v3.5.6+). The PC reads the files of its launchers; the phone keeps nothing.

/// What the page wants to see: all of them, those that are on Steam or its wishlist as well, or one of the other lists.
struct OtherAsk: Hashable {
    static let all = "all", steam = "steam", wish = "wish", only = "only", twice = "twice", here = "here", shows = [all, steam, wish, only, twice, here]
    var show = OtherAsk.all, words = ""

    func query(offset: Int, limit: Int, opened: Bool = false) -> String { WishAsk(show: show, words: words).query(offset: offset, limit: limit) + (opened ? "&open=1" : "") }
}

/// One game. `appid`: the same game in the Steam library, `wish`: on the wishlist, 0 = neither. Not `sure`: only the names without the edition are the same.
struct OtherRow: Equatable, Identifiable {
    var name = "", shops: [String] = [], here = false, minutes = 0, appid = 0, wish = 0, sure = true
    var id: String { name }
    init(_ j: JSON) {
        name = J.s(j["name"]); shops = (j["shops"] as? [Any] ?? []).map { J.s($0) }.filter { !$0.isEmpty }; here = J.b(j["here"]); minutes = max(0, J.i(j["minutes"]))
        appid = J.i(j["appid"]); wish = J.i(j["wish"]); sure = J.b(j["sure"], true)
    }
    init(_ name: String, _ shops: [String], here: Bool = false, minutes: Int = 0, appid: Int = 0, wish: Int = 0, sure: Bool = true) {
        self.name = name; self.shops = shops; self.here = here; self.minutes = minutes; self.appid = appid; self.wish = wish; self.sure = sure
    }
}

/// What one launcher of the PC said. An unknown `state` of a newer PC counts as unreadable.
struct Launcher: Equatable {
    var name = "", state = "", games = 0
    init(_ j: JSON) { let s = J.s(j["state"]); name = J.s(j["name"]); state = ["ok", "missing", "broken"].contains(s) ? s : "broken"; games = J.i(j["games"]) }
}

/// One answer: the numbers and one part of the list. `at` 0 = nothing has been read yet.
struct OtherPage: Equatable {
    var at = 0, running = false, failed = false, launchers: [Launcher] = [], counts: [String: Int] = [:], total = 0, offset = 0, items: [OtherRow] = []
    init(_ j: JSON) {
        at = J.i(j["at"]); running = J.b(j["running"]); failed = !J.s(j["error"]).isEmpty; launchers = (j["launchers"] as? [JSON] ?? []).map(Launcher.init)
        let n = j["counts"] as? JSON ?? [:]
        for show in OtherAsk.shows { counts[show] = J.i(n[show]) }
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map { OtherRow($0) }
    }
}
