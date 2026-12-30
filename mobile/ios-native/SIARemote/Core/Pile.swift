import Foundation

// The pile of shame: `GET /api/v1/pile` (PC v3.4.4+), which games still wait and how long that takes. The PC works it out, the phone keeps nothing.

/// What the page wants to see. `show`: next = what to finish next, one of the states, or all.
struct PileAsk: Hashable {
    static let next = "next", all = "all", stalled = "stalled", done = "done"
    static let states = ["new", "going", stalled, done, "full", "dropped", "endless"], shows = [next] + states + [all]
    /// What a person can say about a game; "" = the PC decides again.
    static let marks = [done, "full", "dropped", "endless", stalled, "new"]
    /// Still to be played.
    static let open: Set<String> = ["new", "going", stalled]
    var show = PileAsk.next, words = ""

    func query(offset: Int, limit: Int) -> String { WishAsk(show: show, words: words).query(offset: offset, limit: limit) }
}

/// One game. `own`, `need` and `left` in minutes: `need` 0 and `left` -1 = nobody knows. `guess`: the options at the PC assume the time. `hand`: the person set the state. `share` in percent, -1 = unknown.
struct PileRow: Equatable, Identifiable {
    var appid = 0, name = "", state = PileAsk.stalled, hand = false, own = 0, need = 0, guess = false, left = -1, share = -1, last = 0, lately = false, idled = false
    var id: Int { appid }
    init(_ j: JSON) {
        appid = J.i(j["appid"]); name = J.s(j["name"]); hand = J.b(j["hand"]); own = J.i(j["own"]); need = J.i(j["need"]); guess = J.b(j["guess"])
        last = J.i(j["last"]); lately = J.b(j["lately"]); idled = J.b(j["hidden"])
        if PileAsk.states.contains(J.s(j["state"])) { state = J.s(j["state"]) }
        if j["left"] != nil { left = J.i(j["left"]) }
        if j["share"] != nil { share = J.i(j["share"]) }
    }
    var open: Bool { PileAsk.open.contains(state) }
}

/// One answer: the pile in numbers and one part of the list. `until`: seconds until it is gone at `pace` minutes a week, -1 = never. `since`: "" = nothing to compare with yet, `more`: games more than then.
struct PilePage: Equatable {
    static let orders = ["near", "short", "old", "long"]
    var loaded = false, running = false, failed = false, counts: [String: Int] = [:], share = 0, order = "near", games = 0, left = 0, unknown = 0, pace = 0, until = -1
    var since = "", more = 0, total = 0, offset = 0, items: [PileRow] = []
    init(_ j: JSON) {
        loaded = J.b(j["loaded"]); running = J.b(j["running"]); failed = J.b(j["failed"]); share = J.i(j["share"])
        let n = j["counts"] as? JSON ?? [:]
        for show in PileAsk.shows { counts[show] = J.i(n[show]) }
        if PilePage.orders.contains(J.s(j["order"])) { order = J.s(j["order"]) }
        let pile = j["pile"] as? JSON ?? [:]
        games = J.i(pile["games"]); left = J.i(pile["left"]); unknown = J.i(pile["unknown"]); pace = J.i(pile["pace"])
        if pile["until"] != nil { until = J.i(pile["until"]) }
        if let trend = j["trend"] as? JSON { since = J.s(trend["since"]); more = J.i(trend["games"]) }
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(PileRow.init)
    }
    /// The PC still counts: ask again soon.
    var busy: Bool { running || (!loaded && !failed) }
}
