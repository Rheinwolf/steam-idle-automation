import Foundation

// The comparison with friends: `GET /api/v1/friends` (PC v3.2.1+). The PC reads and counts, the phone only shows it and keeps nothing.

/// What the page wants to see. Empty = as set on the PC. `show` (one friend only): all, ahead = I have more hours, behind = the friend has.
struct FriendAsk: Hashable {
    static let friends = "friends", games = "games", together = "together"
    var view = "", by = ""
    var played: Bool?
    var with = "", show = "all", words = ""

    func query(offset: Int, limit: Int, opened: Bool) -> String {
        var all: [(String, String)] = []
        if !view.isEmpty { all.append(("view", view)) }
        if !by.isEmpty { all.append(("by", by)) }
        if let played { all.append(("played", played ? "1" : "0")) }
        if !with.isEmpty { all += [("with", with), ("show", show)] }
        let q = words.trimmingCharacters(in: .whitespaces)
        if !q.isEmpty { all.append(("q", q)) }
        all += [("offset", "\(offset)"), ("limit", "\(limit)")]
        if opened { all.append(("open", "1")) } // the PC may read again what is too old
        return all.map { "\($0.0)=\($0.1.addingPercentEncoding(withAllowedCharacters: .alphanumerics) ?? "")" }.joined(separator: "&")
    }
}

/// How far the PC is. `at`: when it read the own hours, 0 = never. `open` friends show their hours, `closed` do not.
struct FriendReading: Equatable {
    var running = false, done = 0, total = 0, error = "", at = 0, open = 0, closed = 0
    init(_ j: JSON) {
        running = J.b(j["running"]); done = J.i(j["done"]); total = J.i(j["total"]); at = J.i(j["at"]); open = J.i(j["open"]); closed = J.i(j["closed"])
        let said = J.s(j["error"])
        error = ["", "key", "closed", "limit", "offline"].contains(said) ? said : "unknown"
    }
}

/// One person in the ranking; `me` has no name. `ahead`: minutes more than I have. `place` 0 = does not count, the hours are unknown.
struct FriendRow: Identifiable, Hashable {
    var id = "", name = "", me = false, state = "error", place = 0, minutes = 0, recent = 0, games = 0, shared = 0, ahead = 0
    init(_ j: JSON) {
        id = J.s(j["id"]); name = J.s(j["name"]); me = J.b(j["me"]); state = Self.state(j)
        place = J.i(j["place"]); minutes = J.i(j["minutes"]); recent = J.i(j["recent"]); games = J.i(j["games"]); shared = J.i(j["shared"]); ahead = J.i(j["ahead"])
    }
    static func state(_ j: JSON) -> String {
        let said = J.s(j["state"])
        return ["new", "ok", "private", "no_hours", "error"].contains(said) ? said : "error"
    }
    /// Steam's page of this person, and never any other.
    var profile: URL? {
        id.range(of: #"\A7656119[0-9]{10}\z"#, options: .regularExpression) == nil ? nil : URL(string: "https://steamcommunity.com/profiles/\(id)")
    }
}

/// A game in the view "Game by game" (`owners`, `best`) or beside one friend (`theirs`). Everything in minutes.
struct FriendGame: Identifiable, Equatable {
    var appid = 0, name = "", mine = 0, theirs = 0, place = 0, owners = 0, best = "", bestMinutes = 0
    var id: Int { appid }
    init(_ j: JSON) {
        appid = J.i(j["appid"]); name = J.s(j["name"]); mine = J.i(j["mine"]); theirs = J.i(j["theirs"])
        place = J.i(j["place"]); owners = J.i(j["owners"]); best = J.s(j["best"]); bestMinutes = J.i(j["best_minutes"])
    }
}

/// One answer: the whole state and one part of the list.
struct FriendPage {
    var view = "", by = "total", played = false
    var reading: FriendReading
    var total = 0, counted = 0
    var me: FriendRow?, above: FriendRow?, below: FriendRow?
    /// One friend: the state of what the PC has and since when, or nil when the PC does not know this friend (any more).
    var friend: (state: String, at: Int)?
    var common = 0, more = 0, less = 0
    var people: [FriendRow] = [], games: [FriendGame] = []

    init(_ j: JSON) {
        view = J.s(j["view"]); by = J.s(j["by"], "total"); played = J.b(j["played"])
        reading = FriendReading(J.m(j["reading"]))
        total = J.i(j["total"]); counted = J.i(j["counted"])
        me = (j["me"] as? JSON).map(FriendRow.init); above = (j["above"] as? JSON).map(FriendRow.init); below = (j["below"] as? JSON).map(FriendRow.init)
        friend = (j["friend"] as? JSON).map { (state: FriendRow.state($0), at: J.i($0["at"])) }
        common = J.i(j["common"]); more = J.i(j["more"]); less = J.i(j["less"])
        if view == FriendAsk.friends { people = J.ml(j["items"]).map(FriendRow.init) } else { games = J.ml(j["items"]).map(FriendGame.init) }
    }
}

/// The list with the part from `offset` on. A new beginning keeps what was loaded behind it; nobody is in it twice, also when the order changed in between.
func joined<T: Identifiable>(_ old: [T], _ got: [T], offset: Int, total: Int) -> [T] {
    var seen = Set<T.ID>()
    let all: [T] = offset == 0 ? got + Array(old.dropFirst(got.count)) : Array(old.prefix(offset)) + got
    return Array(all.filter { seen.insert($0.id).inserted }.prefix(max(0, total)))
}
