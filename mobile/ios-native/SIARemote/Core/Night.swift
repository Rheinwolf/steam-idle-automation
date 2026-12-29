import Foundation

// The game night with friends: `GET /api/v1/night` (PC v3.6.7+). The PC reads and counts; the phone shows it and keeps nothing.

/// What the page wants to see. `with`: the friends who play, nil = the group of the PC. An empty choice = as set on the PC.
struct NightAsk: Hashable {
    static let any = "any"
    static let states = ["all", "share", "buy"], shows = [any] + states, kinds = [any, "online", "coop", "versus", "couch", "lan"]
    static let plays = [any, "new", "known"], sorts = ["played", "fresh", "liked", "name", "price"]
    var with: [String]?, kind = "", show = "", played = "", sort = "", words = ""

    /// `opened`: the PC may read what this group lacks. `roll`: draw a game as well. `text`: the list as text for a chat.
    func query(offset: Int, limit: Int, opened: Bool = false, roll: Bool = false, text: Bool = false) -> String {
        var all: [(String, String)] = []
        if let with { all.append(("with", with.isEmpty ? "none" : with.joined(separator: ","))) } // an empty word would get lost on the way
        for (key, value) in [("kind", kind), ("show", show), ("played", played), ("sort", sort)] where !value.isEmpty { all.append((key, value)) }
        let q = words.trimmingCharacters(in: .whitespaces)
        if !q.isEmpty { all.append(("q", q)) }
        all += [("offset", "\(offset)"), ("limit", "\(limit)")]
        for (key, on) in [("open", opened), ("roll", roll), ("text", text)] where on { all.append((key, "1")) }
        return all.map { "\($0.0)=\($0.1.addingPercentEncoding(withAllowedCharacters: .alphanumerics) ?? "")" }.joined(separator: "&")
    }
}

/// A friend who may be ticked. `unknown`: Steam does not show the games, so this person does not count.
struct NightFriend: Equatable, Identifiable {
    var id = "", name = "", state = "", chosen = false
    var unknown: Bool { state == "private" }

    init(_ j: JSON) { id = J.s(j["id"]); name = J.s(j["name"]); state = J.s(j["state"]); chosen = J.b(j["chosen"]) }
}

struct NightGroup: Equatable, Identifiable {
    var name = "", ids: [String] = []
    var id: String { name }

    init(_ j: JSON) { name = J.s(j["name"]); ids = (j["ids"] as? [Any] ?? []).map { J.s($0) } }
}

/// One game. `state`: all have it, share = one copy is enough, buy = somebody lacks it. `missing`: who, "" = me. `reviews` percent, -1 = unknown.
struct NightGame: Equatable, Identifiable {
    var appid = 0, name = "", state = "", missing: [String] = [], free = false, minutes = 0, reviews = -1, price = "", cut = 0
    var id: Int { appid }

    init(_ j: JSON) {
        let s = J.s(j["state"])
        appid = J.i(j["appid"]); name = J.s(j["name"]); state = NightAsk.states.contains(s) ? s : "all"; missing = (j["missing"] as? [Any] ?? []).map { J.s($0) }
        free = J.b(j["free"]); minutes = J.i(j["minutes"]); reviews = J.i(j["reviews"], -1); price = J.s(j["price"]); cut = J.i(j["cut"])
    }
}

/// One answer: the friends, the numbers and one part of the list. `most`: so many friends at once.
struct NightPage: Equatable {
    private static let errors = ["", "key", "closed", "limit", "offline"]
    var kind = "", show = "", played = "", sort = "", people: [NightFriend] = [], groups: [NightGroup] = [], most = 20, counts: [String: Int] = [:], left = 0
    var running = false, step = "", done = 0, todo = 0, error = "", drawn: NightGame?, text = "", total = 0, offset = 0, items: [NightGame] = []

    init(_ j: JSON) {
        func one(_ key: String, _ all: [String]) -> String { all.contains(J.s(j[key])) ? J.s(j[key]) : all[0] }
        kind = one("kind", NightAsk.kinds); show = one("show", NightAsk.shows); played = one("played", NightAsk.plays); sort = one("sort", NightAsk.sorts)
        people = (j["people"] as? [JSON] ?? []).map(NightFriend.init); groups = (j["groups"] as? [JSON] ?? []).map(NightGroup.init); most = J.i(j["most"], 20); left = J.i(j["left"])
        let n = j["counts"] as? JSON ?? [:], r = j["reading"] as? JSON ?? [:], e = J.s(r["error"])
        for state in NightAsk.states { counts[state] = J.i(n[state]) }
        running = J.b(r["running"]); step = J.s(r["step"]); done = J.i(r["done"]); todo = J.i(r["total"]); error = Self.errors.contains(e) ? e : "unknown"
        drawn = (j["drawn"] as? JSON).map(NightGame.init); text = J.s(j["text"]); total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(NightGame.init)
    }

    var chosen: [NightFriend] { people.filter(\.chosen) }
    /// Name of the saved group that is ticked right now, "" = none.
    var group: String {
        let ids = Set(chosen.map(\.id))
        return ids.isEmpty ? "" : groups.first { Set($0.ids) == ids }?.name ?? ""
    }
}
