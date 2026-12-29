import Foundation

// The own notes about the games: `GET /api/v1/jotter` (PC v3.5.5+), where the person stopped and what a game is worth. They are kept on the PC, the phone keeps nothing.

/// What the page wants to see.
struct JotterAsk: Hashable {
    static let noted = "noted", pinned = "pinned", rated = "rated", open = "open", all = "all", shows = [noted, pinned, rated, open, all]
    var show = JotterAsk.noted, words = ""

    func query(offset: Int, limit: Int) -> String { WishAsk(show: show, words: words).query(offset: offset, limit: limit) }
}

/// How a rating looks; it always travels as 1 to 100, 0 = none.
enum Rating {
    static let scales = ["stars", "ten", "hundred"]
    private static func size(_ scale: String) -> Int { scale == "hundred" ? 1 : 10 }
    static func most(_ scale: String) -> Int { 100 / size(scale) }
    /// The step a rating belongs to. It never becomes "none" by rounding.
    static func step(_ rating: Int, _ scale: String) -> Int { rating <= 0 ? 0 : max(1, (rating + size(scale) / 2) / size(scale)) }
    static func points(_ step: Int, _ scale: String) -> Int { step * size(scale) }
    static func text(_ rating: Int, _ scale: String) -> String {
        let n = step(rating, scale)
        if n == 0 { return "" }
        return scale == "stars" ? String(repeating: "★", count: n / 2) + (n % 2 > 0 ? "½" : "") : "\(n)/\(most(scale))"
    }
}

/// One game and what the person says about it. `at`: when that was changed last. `here`: it is in the library. `state`: from the pile of shame, "" = it does not know the game; `hand`: the person set it.
struct JotterRow: Equatable, Identifiable {
    var appid = 0, name = "", text = "", rating = 0, pin = false, at = 0, minutes = 0, here = true, state = "", hand = false
    var id: Int { appid }

    init(appid: Int, name: String) { self.appid = appid; self.name = name }

    init(_ j: JSON) {
        appid = J.i(j["appid"]); name = J.s(j["name"]); text = J.s(j["text"]); rating = min(100, max(0, J.i(j["rating"]))); pin = J.b(j["pin"]); at = J.i(j["at"]); minutes = J.i(j["minutes"])
        here = J.b(j["here"], true); hand = J.b(j["hand"])
        if PileAsk.states.contains(J.s(j["state"])) { state = J.s(j["state"]) }
    }

    var isEmpty: Bool { text.isEmpty && rating == 0 && !pin }
    /// The first line with something in it.
    var line: String { text.split(whereSeparator: \.isNewline).map { $0.trimmingCharacters(in: .whitespaces) }.first { !$0.isEmpty } ?? "" }
    var json: JSON { ["appid": appid, "name": name, "text": text, "rating": rating, "pin": pin, "at": at, "minutes": minutes, "here": here, "state": state, "hand": hand] }

    /// Only what is different now, for `jot_set`; empty = nothing. `state`: nil = as it is, "" = the PC decides.
    func changes(text new: String, rating points: Int, pin top: Bool, state mark: String?) -> JSON {
        var out: JSON = [:]
        let tidy = new.trimmingCharacters(in: .whitespacesAndNewlines)
        if tidy != text { out["text"] = tidy }
        if points != rating { out["rating"] = points }
        if top != pin { out["pin"] = top }
        if let mark, mark != (hand ? state : "") { out["state"] = mark }
        if !out.isEmpty { out["appid"] = appid; out["seen"] = at }
        return out
    }
}

/// One answer. `loaded`: the PC has read the notes. `average`: of all ratings, 0 = none. `max`: letters a note may have.
struct JotterPage: Equatable {
    var loaded = false, scale = "stars", average = 0, max = 2000, counts: [String: Int] = [:], total = 0, offset = 0, items: [JotterRow] = []
    init(_ j: JSON) {
        loaded = J.b(j["loaded"]); average = Swift.min(100, Swift.max(0, J.i(j["average"]))); total = J.i(j["total"]); offset = J.i(j["offset"])
        if Rating.scales.contains(J.s(j["scale"])) { scale = J.s(j["scale"]) }
        if j["max"] != nil { max = J.i(j["max"]) }
        let n = j["counts"] as? JSON ?? [:]
        for show in JotterAsk.shows { counts[show] = J.i(n[show]) }
        items = (j["items"] as? [JSON] ?? []).map(JotterRow.init)
    }
}
