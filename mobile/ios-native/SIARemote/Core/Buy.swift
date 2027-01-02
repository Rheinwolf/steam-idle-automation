import Foundation

// Missing trading cards: `/api/v1/buy` (PC v3.2.7+). The PC reads badges and prices and makes the addresses of Steam's pages.
// Nobody but the person buys: the phone only opens the page, the button on it stands at Steam.

/// How many sets and cards, and about how much; nil = not every price is known.
struct BuySum: Equatable {
    var sets = 0, pieces: Int?, cents: Int?
    init(_ j: JSON) { sets = J.i(j["sets"]); pieces = J.dn(j["pieces"]).map { Int($0) }; cents = J.dn(j["cost"]).map { Int($0) } }
}

/// How far the PC is with the prices of the whole list, which it reads bit by bit in the background (PC v3.9.8+). `state`: off, never, run, wait, held,
/// rest or done; `why` it waits: busy, offline, limit, login or failed. `left` in minutes, `until` when it goes on, 0 = unknown.
struct BuyRound: Equatable {
    var state = "", why = "", done = 0, total = 0, failed = 0, left = 0, until = 0
    init(_ j: JSON) {
        state = J.s(j["state"]); why = J.s(j["why"]); done = J.i(j["done"]); total = J.i(j["total"]); failed = J.i(j["failed"]); left = J.i(j["left"]); until = J.i(j["until"])
    }
    /// It goes on by itself.
    var alive: Bool { state == "run" || state == "wait" }
    /// Sets that were not asked for yet.
    var open: Int { max(0, total - done - failed) }
}

/// One set. `at`: when its price was read, 0 = unknown. `failed`: Steam gave no usable answer. `need` cards are missing up to level `target`, nil = unknown. `nowhere`: that many of them nobody sells. `take`: part of the PC's suggestion. `xp`: what its badges bring (PC v4.0.1+).
struct BuySet: Identifiable, Hashable {
    var key = "", appid = 0, name = "", foil = false, level = 0, target = 0, have = 0, total = 0, hours: Double?
    var need: Int?, cents: Int?, nowhere = 0, current = false, opened = 0, take = false, at = 0, failed = false, xp = 0
    var id: String { key }
    init(_ j: JSON) {
        key = J.s(j["key"]); appid = J.i(j["appid"]); name = J.s(j["name"]); foil = J.b(j["foil"]); level = J.i(j["level"]); target = J.i(j["target"])
        have = J.i(j["have"]); total = J.i(j["total"]); hours = J.dn(j["hours"]); need = J.dn(j["need"]).map { Int($0) }; cents = J.dn(j["cost"]).map { Int($0) }
        nowhere = J.i(j["nowhere"]); current = J.b(j["current"]); opened = J.i(j["opened"]); take = J.b(j["take"]); at = J.i(j["at"]); failed = J.b(j["failed"]); xp = J.i(j["xp"])
    }
}

/// What the whole list brings (PC v4.0.1+). `cents` counts only what is known: `open` sets have no price yet. `short`: sets with a card nobody sells.
/// `made`: complete already. `cards` of `games` games still drop for nothing, and with luck they complete `full` sets.
struct BuyGain: Equatable {
    var sets = 0, xp = 0, cents = 0, open = 0, short = 0, made = 0, madeXp = 0, cards = 0, games = 0, full = 0, fullXp = 0
    init(_ j: JSON) {
        sets = J.i(j["sets"]); xp = J.i(j["xp"]); cents = J.i(j["cost"]); open = J.i(j["open"]); short = J.i(j["short"]); made = J.i(j["made"]); madeXp = J.i(j["made_xp"])
        cards = J.i(j["cards"]); games = J.i(j["games"]); full = J.i(j["full"]); fullXp = J.i(j["full_xp"])
    }
}

/// The way to the `next` Steam level (PC v4.0.1+): `left` XP or `badges` badges, their cards for `cents`, nil = not every price is known. `reaches`: the level after the whole list.
struct BuySteam: Equatable {
    var level = 0, xp = 0, next = 0, left = 0, badges = 0, cents: Int?, reaches = 0
    init(_ j: JSON) {
        level = J.i(j["level"]); xp = J.i(j["xp"]); next = J.i(j["next"]); left = J.i(j["left"]); badges = J.i(j["badges"]); cents = J.dn(j["cost"]).map { Int($0) }; reaches = J.i(j["reaches"])
    }
}

struct BuyCard: Equatable {
    var name = "", owned = 0, need = 0, cents: Int?, gone = false
    init(_ j: JSON) { name = J.s(j["name"]); owned = J.i(j["owned"]); need = J.i(j["need"]); cents = J.dn(j["cost"]).map { Int($0) }; gone = J.b(j["gone"]) }
}

/// One answer: how far the PC is, its suggestion, and a part of the list or the cards of one set. `job`: "", load or prices. `at` 0 = never read.
struct BuyList {
    /// set: what the next badge of a set lacks; level: everything up to the badge level of the options.
    static let goals = ["set", "level"], orders = ["fewest", "cheap", "played", "name"]
    var job = "", done = 0, total = 0, wait = 0, error = "", at = 0, currency = "EUR", sets = 0, library = true
    var suggest: BuySum, round: BuyRound
    var rows = 0, items: [BuySet] = [], set: BuySet?, cards: [BuyCard] = []
    /// What the numbers are for and how the list is sorted, "" = an older PC, which knows only one way.
    var goal = "", order = "", gain: BuyGain?, steam: BuySteam?
    var busy: Bool { !job.isEmpty }
    /// The keys of every set there is, nil while `seen` is only a part of them. A set that is complete leaves the list, and nobody could take its tick away any more.
    func whole(words: String, seen: [BuySet]) -> [String]? {
        busy || !error.isEmpty || at == 0 || !words.trimmingCharacters(in: .whitespaces).isEmpty || seen.count < rows ? nil : seen.map(\.key)
    }
    init(_ j: JSON) {
        job = J.s(j["job"]); done = J.i(j["done"]); total = J.i(j["total"]); wait = J.i(j["wait"]); at = J.i(j["at"]); currency = J.s(j["currency"], "EUR")
        let why = J.s(j["error"])
        error = ["", "login", "limit", "offline", "refused", "unknown", "changed"].contains(why) ? why : "unknown"
        sets = J.i(j["sets"]); library = J.b(j["library"], true); suggest = BuySum(J.m(j["suggest"])); round = BuyRound(J.m(j["round"]))
        rows = J.i(j["rows"]); items = J.ml(j["items"]).map(BuySet.init); set = (j["set"] as? JSON).map(BuySet.init); cards = J.ml(j["cards"]).map(BuyCard.init)
        goal = J.s(j["goal"]); order = J.s(j["order"]); gain = (j["gain"] as? JSON).map(BuyGain.init); steam = (j["steam"] as? JSON).map(BuySteam.init)
    }
    static func query(words: String, offset: Int, limit: Int, key: String, opened: Bool, goal: String = "", order: String = "") -> String {
        var all: [(String, String)] = key.isEmpty ? [("offset", "\(offset)"), ("limit", "\(limit)")] : [("key", key)]
        let q = words.trimmingCharacters(in: .whitespaces)
        if key.isEmpty, !q.isEmpty { all.append(("q", q)) }
        if !goal.isEmpty { all.append(("goal", goal)) } // "" = as the PC wants it
        if !order.isEmpty { all.append(("order", order)) }
        if opened { all.append(("open", "1")) } // the PC may read again what is too old
        return all.map { "\($0.0)=\($0.1.addingPercentEncoding(withAllowedCharacters: .alphanumerics) ?? "")" }.joined(separator: "&")
    }
}

/// One of Steam's pages with the right numbers filled in.
struct BuySheet: Equatable { var url: URL, pieces: Int, cents: Int, keys: [String] }

/// What the PC put together. Not `ready`: the prices of the sets in `missing` have to be asked first.
struct BuyBasket: Equatable {
    static let steam = "https://steamcommunity.com/market/multibuy?"
    var ready = false, currency = "EUR", missing: [String] = []
    /// Only Steam's own page for buying several items, and never any other address.
    var pages: [BuySheet] = []
    init(_ j: JSON) {
        ready = J.b(j["ready"]); currency = J.s(j["currency"], "EUR"); missing = j["missing"] as? [String] ?? []
        pages = J.ml(j["pages"]).compactMap { p in
            let link = J.s(p["url"])
            guard link.hasPrefix(Self.steam), let url = URL(string: link) else { return nil }
            return BuySheet(url: url, pieces: J.i(p["pieces"]), cents: J.i(p["cost"]), keys: p["keys"] as? [String] ?? [])
        }
    }
    var pieces: Int { pages.reduce(0) { $0 + $1.pieces } }
    var cents: Int { pages.reduce(0) { $0 + $1.cents } }
    var sets: Int { Set(pages.flatMap(\.keys)).count }
    /// The sets that are through once page `at` is open. One that goes on over the next page is not.
    func through(_ at: Int) -> [String] {
        guard pages.indices.contains(at) else { return [] }
        let later = pages.dropFirst(at + 1).flatMap(\.keys)
        return pages[at].keys.filter { !later.contains($0) }
    }
}
