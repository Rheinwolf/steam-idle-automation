import Foundation

// Games that can no longer be bought: `GET /api/v1/gone` (PC v3.4.7+). The PC asks Steam's shop; the phone keeps nothing.

/// What the page wants to see: all of them, one state, or what was noticed lately.
struct GoneAsk: Hashable {
    static let all = "all", news = "news", back = "back", states = ["unsold", "page", "region"], shows = [all] + states + [news]
    var show = GoneAsk.all, words = ""

    func query(offset: Int, limit: Int, opened: Bool = false) -> String { WishAsk(show: show, words: words).query(offset: offset, limit: limit) + (opened ? "&open=1" : "") }
}

/// One game. `since` 0 = it was gone before the PC looked for the first time, at `seen`. `state` back = for sale again (only in the list of what is new).
struct GoneRow: Equatable, Identifiable {
    var appid = 0, name = "", state = "", since = 0, seen = 0, minutes = 0, wish = false
    var id: String { "\(appid)/\(since)/\(state)" }
    init(_ j: JSON) {
        let s = J.s(j["state"])
        appid = J.i(j["appid"]); name = J.s(j["name"]); state = GoneAsk.states.contains(s) || s == GoneAsk.back ? s : GoneAsk.states[0]
        since = J.i(j["since"]); seen = J.i(j["seen"]); minutes = J.i(j["minutes"]); wish = J.b(j["wish"])
    }
}

/// One answer: the numbers and one part of the list. `at` 0 = Steam has never been asked, `waiting`: missing right now, a second look decides.
struct GonePage: Equatable {
    private static let errors = ["", "nogames", "net", "limit", "changed"]
    var at = 0, running = false, done = 0, todo = 0, error = "", asked = 0, waiting = 0, counts: [String: Int] = [:], total = 0, offset = 0, items: [GoneRow] = []
    init(_ j: JSON) {
        let e = J.s(j["error"])
        at = J.i(j["at"]); running = J.b(j["running"]); done = J.i(j["done"]); todo = J.i(j["todo"]); error = Self.errors.contains(e) ? e : "net"; asked = J.i(j["asked"]); waiting = J.i(j["waiting"])
        let n = j["counts"] as? JSON ?? [:]
        for show in GoneAsk.shows { counts[show] = J.i(n[show]) }
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(GoneRow.init)
    }
}
