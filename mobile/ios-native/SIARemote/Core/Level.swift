import Foundation

// The Steam level and the cheapest way to the next one, `GET /api/v1/level` (PC v3.3.5+). The PC asks Steam and does the sums; nothing is ever bought.

/// Badge levels to make for one badge: `more` of them for `cents`, which takes `pieces` cards. `current`: its prices are young enough to buy by them.
struct LevelRow: Equatable, Identifiable {
    var key = "", appid = 0, name = "", foil = false, level = 0, more = 0, cents = 0, pieces = 0, current = false
    var id: String { key }
    init(_ j: JSON) {
        key = J.s(j["key"]); appid = J.i(j["appid"]); name = J.s(j["name"]); foil = J.b(j["foil"])
        level = J.i(j["level"]); more = J.i(j["more"]); cents = J.i(j["cost"]); pieces = J.i(j["pieces"]); current = J.b(j["current"])
    }
}

struct LevelReason: Equatable { var why: String, count: Int }

/// One answer: the level, the way to `goal` and one part of the list. `at` 0 = Steam has never been asked, `cardsAt` 0 = the badges have never been read.
struct LevelPage: Equatable {
    static let next = "next", ten = "ten", own = "own", goals = [next, ten, own], top = 5000
    private static let errors = ["", "nokey", "noid", "key", "net", "private"], troubles = ["", "login", "limit", "offline", "refused", "unknown", "changed"]
    /// Why a badge is left out of the list (PC v3.7.5), as the PC sorts them.
    private static let reasons = ["drops", "foil", "level", "skipped", "dear", "sale"]

    var at = 0, running = false, error = "", level = 0, xp = 0, into = 0, span = 100, gained = 0, days = 0, on = ""
    var goal = 0, need = 0, steps = 0, free = 0, cents = 0, reaches = 0, held = false, unpriced = 0, opened = 0
    var friends = 0, showcases = 0, booster = 0, badges = 0, cardsXp = 0, foilXp = 0, otherXp = 0, rare = "", rarePeople = 0
    var login = false, job = "", done = 0, of = 0, wait = 0, trouble = "", cardsAt = 0, currency = "EUR"
    /// Reasons and how many badges each holds back, nil = the PC is too old to say.
    var out: [LevelReason]?
    var total = 0, offset = 0, items: [LevelRow] = []

    init(_ j: JSON) {
        let e = J.s(j["error"]), why = J.s(j["trouble"])
        at = J.i(j["at"]); running = J.b(j["running"]); error = Self.errors.contains(e) ? e : "net"
        level = J.i(j["level"]); xp = J.i(j["xp"]); into = J.i(j["into"]); span = max(1, J.i(j["span"], 100)); gained = J.i(j["gained"]); days = J.i(j["days"]); on = J.s(j["on"])
        goal = J.i(j["goal"]); need = J.i(j["need"]); steps = J.i(j["steps"]); free = J.i(j["free"]); cents = J.i(j["cost"]); reaches = J.i(j["reaches"])
        held = J.b(j["held"]); unpriced = J.i(j["unpriced"]); opened = J.i(j["opened"])
        friends = J.i(j["friends"]); showcases = J.i(j["showcases"]); booster = J.i(j["booster"])
        badges = J.i(j["badges"]); cardsXp = J.i(j["cards_xp"]); foilXp = J.i(j["foil_xp"]); otherXp = J.i(j["other_xp"]); rare = J.s(j["rare"]); rarePeople = J.i(j["rare_people"])
        login = J.b(j["login"]); job = J.s(j["job"]); done = J.i(j["done"]); of = J.i(j["of"]); wait = J.i(j["wait"]); trouble = Self.troubles.contains(why) ? why : "unknown"
        cardsAt = J.i(j["cards_at"]); currency = J.s(j["currency"], "EUR")
        if currency.isEmpty { currency = "EUR" }
        if let o = j["out"] as? JSON { out = Self.reasons.map { LevelReason(why: $0, count: J.i(o[$0])) }.filter { $0.count > 0 } }
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = J.ml(j["items"]).map(LevelRow.init)
    }

    var left: Int { max(0, span - into) }
    var reading: Bool { !job.isEmpty }
    /// The PC is still at it: ask again soon.
    var busy: Bool { running || reading }

    /// The next level that ends in 0.
    static func nextTen(_ level: Int) -> Int { (level / 10 + 1) * 10 }
    /// Which of `goals` a goal is.
    static func kind(_ goal: Int, _ level: Int) -> String { goal == level + 1 ? next : goal == nextTen(level) ? ten : own }
    /// A typed level, nil = none.
    static func typed(_ words: String) -> Int? { Int(words.trimmingCharacters(in: .whitespaces)).flatMap { (1...top).contains($0) ? $0 : nil } }

    /// `goal` 0 = as the PC wants it, `opened`: the page has just been opened.
    static func query(goal: Int, offset: Int, limit: Int, opened: Bool) -> String {
        (goal > 0 ? "goal=\(goal)&" : "") + (opened ? "open=1&" : "") + "offset=\(offset)&limit=\(limit)"
    }
}
