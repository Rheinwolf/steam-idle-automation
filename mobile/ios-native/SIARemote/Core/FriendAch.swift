import Foundation

// The achievements of the friends: `GET /api/v1/friend_ach` (PC v3.2.6+). Like the comparison of hours: the PC reads and counts, the phone keeps nothing.

/// What the page wants to see. Empty = as set on the PC. `has` (one game only): all, theirs, mine, both, nobody.
struct AchAsk: Hashable {
    static let game = "game"
    var view = "", by = ""
    var played: Bool?
    var with = "", show = "all", words = "", appid = 0, has = "all"

    func query(offset: Int, limit: Int, opened: Bool, again: Bool = false) -> String {
        var all: [(String, String)] = []
        if !view.isEmpty { all.append(("view", view)) }
        if !by.isEmpty { all.append(("by", by)) }
        if let played { all.append(("played", played ? "1" : "0")) }
        if !with.isEmpty { all.append(("with", with)) }
        if view == FriendAsk.together { all.append(("show", show)) }
        if view == AchAsk.game { all += [("appid", "\(appid)"), ("has", has), ("lang", L10n.language)] }
        let q = words.trimmingCharacters(in: .whitespaces)
        if !q.isEmpty { all.append(("q", q)) }
        all += [("offset", "\(offset)"), ("limit", "\(limit)")]
        if opened { all.append(("open", "1")) }
        if again { all.append(("again", "1")) }
        return all.map { "\($0.0)=\($0.1.addingPercentEncoding(withAllowedCharacters: .alphanumerics) ?? "")" }.joined(separator: "&")
    }
}

/// One person in the ranking; `me` has no name. `ahead`: more than I have, in what is counted. `place` 0 = does not count.
struct AchPerson: Identifiable, Hashable {
    var id = "", name = "", me = false, state = "error", place = 0, unlocked = 0, perfect = 0, average = 0.0, started = 0, shared = 0, ahead = 0.0
    init(_ j: JSON) {
        id = J.s(j["id"]); name = J.s(j["name"]); me = J.b(j["me"]); state = FriendRow.state(j); place = J.i(j["place"])
        unlocked = J.i(j["unlocked"]); perfect = J.i(j["perfect"]); average = J.d(j["average"]); started = J.i(j["started"]); shared = J.i(j["shared"]); ahead = J.d(j["ahead"])
    }
    var profile: URL? { FriendRow(["id": id]).profile }
    func value(_ by: String) -> Double { by == "perfect" ? Double(perfect) : by == "average" ? average : Double(unlocked) }
}

/// A game in the view "Game by game" (`owners`, `best`) or beside one friend (`theirs`). `all`: how many achievements it has.
struct AchGame: Identifiable, Equatable {
    var appid = 0, name = "", all = 0, mine = 0, theirs = 0, place = 0, owners = 0, best = "", bestCount = 0, bestId = ""
    var id: Int { appid }
    init(_ j: JSON) {
        appid = J.i(j["appid"]); name = J.s(j["name"]); all = J.i(j["total_ach"]); mine = J.i(j["mine"]); theirs = J.i(j["theirs"])
        place = J.i(j["place"]); owners = J.i(j["owners"]); best = J.s(j["best"]); bestCount = J.i(j["best_count"]); bestId = J.s(j["best_id"])
    }
}

/// One achievement. `mine` and `theirs`: nil = not unlocked, 0 = unlocked but Steam does not say when. `secret`: the PC kept the text back.
struct AchLine: Equatable {
    var name = "", text = "", secret = false, percent: Double?, mine: Int?, theirs: Int?
    init(_ j: JSON) {
        name = J.s(j["name"]); text = J.s(j["text"]); secret = J.b(j["secret"])
        percent = J.dn(j["percent"]).flatMap { $0 >= 0 ? $0 : nil }
        mine = Self.time(j["mine"]); theirs = Self.time(j["theirs"])
    }
    private static func time(_ v: Any?) -> Int? { let n = J.i(v, -1); return n < 0 ? nil : n }
}

/// A friend who owns the game, for the choice above the list.
struct AchOwner: Identifiable, Equatable { var id: String, name: String, unlocked: Int }

/// One answer: the whole state and one part of the list.
struct AchPage {
    var view = "", by = "unlocked", played = false
    var reading: FriendReading
    var total = 0, counted = 0
    var me: AchPerson?, above: AchPerson?, below: AchPerson?
    var friend: (id: String, name: String, state: String, at: Int)?
    var common = 0, more = 0, less = 0
    var people: [AchPerson] = [], games: [AchGame] = []
    // one game
    var lines: [AchLine] = [], owners: [AchOwner] = []
    var loading = false, error = "", all = 0, mine = 0, theirs = 0, both = 0, mineClosed = false, theirsClosed = false

    init(_ j: JSON) {
        view = J.s(j["view"]); played = J.b(j["played"])
        let said = J.s(j["by"]), why = J.s(j["error"])
        by = ["perfect", "average"].contains(said) ? said : "unlocked"
        error = ["", "key", "limit", "offline"].contains(why) ? why : "unknown"
        reading = FriendReading(J.m(j["reading"]))
        total = J.i(j["total"]); counted = J.i(j["counted"])
        me = (j["me"] as? JSON).map(AchPerson.init); above = (j["above"] as? JSON).map(AchPerson.init); below = (j["below"] as? JSON).map(AchPerson.init)
        friend = (j["friend"] as? JSON).map { (id: J.s($0["id"]), name: J.s($0["name"]), state: FriendRow.state($0), at: J.i($0["at"])) }
        common = J.i(j["common"]); more = J.i(j["more"]); less = J.i(j["less"])
        owners = J.ml(j["friends"]).map { AchOwner(id: J.s($0["id"]), name: J.s($0["name"]), unlocked: J.i($0["unlocked"])) }
        loading = J.b(j["loading"]); all = J.i(j["all"]); mine = J.i(j["mine"]); theirs = J.i(j["theirs"]); both = J.i(j["both"])
        mineClosed = J.b(j["mine_closed"]); theirsClosed = J.b(j["theirs_closed"])
        let items = J.ml(j["items"])
        switch view {
        case FriendAsk.friends: people = items.map(AchPerson.init)
        case FriendAsk.games, FriendAsk.together: games = items.map(AchGame.init)
        case AchAsk.game: lines = items.map(AchLine.init)
        default: break
        }
    }
}
