import Foundation

// The personnel file of the PC: `GET /api/v1/review` (PC v5.1.5+).

/// A day in the calendar of the PC, sent as `2026-12-14`. The phone may be in another time zone, so it never becomes a moment.
struct CalendarDay: Hashable, Comparable {
    var year: Int, month: Int, day: Int

    init(_ year: Int, _ month: Int, _ day: Int) { self.year = year; self.month = month; self.day = day }
    init?(_ text: String) {
        let parts = text.split(separator: "-", omittingEmptySubsequences: false), n = parts.compactMap { Int($0) }
        guard parts.map(\.count) == [4, 2, 2], n.count == 3, (1...12).contains(n[1]), n[2] >= 1, n[2] <= Self.length(n[0], n[1]) else { return nil }
        self.init(n[0], n[1], n[2])
    }

    static func < (a: Self, b: Self) -> Bool { (a.year, a.month, a.day) < (b.year, b.month, b.day) }

    private static let gregorian = Calendar(identifier: .gregorian)
    private static func noon(_ year: Int, _ month: Int, _ day: Int) -> Date { gregorian.date(from: DateComponents(year: year, month: month, day: day, hour: 12)) ?? .now }
    static func length(_ year: Int, _ month: Int) -> Int { gregorian.range(of: .day, in: .month, for: noon(year, month, 1))?.count ?? 31 }
    /// "Jan", "Feb", … as the phone writes them.
    static var months: [String] { var c = gregorian; c.locale = .current; return c.shortStandaloneMonthSymbols }
    /// As the phone writes dates.
    var text: String { Self.noon(year, month, day).formatted(date: .numeric, time: .omitted) }
}

/// The pages of the file, in their order.
enum ReviewSheet: String, CaseIterable, Identifiable {
    case cover, card, shift, duty, medal, letter, replay
    var id: String { rawValue }
}

struct YearReview: Equatable {
    /// One game with its seconds; `appid` 0 = the PC hides the names.
    struct Duty: Equatable {
        var appid = 0, name = "", seconds = 0
        init(_ j: JSON) { appid = J.i(j["appid"]); name = J.s(j["name"]); seconds = J.i(j["seconds"]) }
    }
    struct Best: Equatable { var day: CalendarDay, count: Int }

    /// Steam's own look at the year. `state`: ready, loading (ask again), signin, none, network, changed.
    struct Replay: Equatable {
        var state = "changed", page: URL?
        var seconds = 0, sessions = 0, games = 0, fresh = 0, streak = 0
        var achievements: Int?
        var months: [Int] = [], top: [Duty] = []
        init(_ j: JSON) {
            let said = J.s(j["state"])
            if ["ready", "loading", "signin", "none", "network", "changed"].contains(said) { state = said }
            let address = J.s(j["page"]) // Steam's page, and never any other
            if address.hasPrefix("https://store.steampowered.com/replay/") { page = URL(string: address) }
            seconds = J.i(j["seconds"]); sessions = J.i(j["sessions"]); games = J.i(j["games"]); fresh = J.i(j["new_games"]); streak = J.i(j["streak"])
            achievements = J.dn(j["achievements"]).map { Int($0) }
            months = YearReview.numbers(j["months"]); top = J.ml(j["top"]).map(Duty.init)
        }
    }

    var year = 0, years: [Int] = []
    var humor = true, moves = true, steam = false, compare = true
    var since: CalendarDay?, until: CalendarDay?, fromLog = false
    var seconds = 0, clock = 0, factor = 0.0, games = 0, most = 0, longest = 0
    var days: [CalendarDay: Int] = [:], bestDay: Best?
    var hours: [Int] = [], top: [Duty] = []
    var unlocked = 0, unlockedGames = 0, unlockMonths: [Int] = [], unlockDay: Best?, unlockRead = 0, unlockTotal = 0
    var free = 0
    var replay: Replay?

    init(_ j: JSON) {
        let o = J.m(j["options"])
        year = J.i(j["year"]); years = Self.numbers(j["years"])
        humor = J.b(o["humor"], true); moves = J.b(o["animate"], true); steam = J.b(o["steam"]); compare = J.b(o["compare"], true)
        since = CalendarDay(J.s(j["since"])); until = CalendarDay(J.s(j["until"])); fromLog = J.b(j["from_log"])
        seconds = J.i(j["seconds"]); clock = J.i(j["clock"]); factor = J.d(j["factor"]); games = J.i(j["games"]); most = J.i(j["most"]); longest = J.i(j["longest"])
        for (key, value) in J.m(j["days"]) { if let day = CalendarDay(key) { days[day] = J.i(value) } }
        bestDay = Self.best(j["best_day"], "seconds")
        hours = Self.numbers(j["hours"], 24); top = J.ml(j["top"]).map(Duty.init)
        unlocked = J.i(j["unlocked"]); unlockedGames = J.i(j["unlocked_games"]); unlockMonths = Self.numbers(j["unlock_months"], 12)
        unlockDay = Self.best(j["unlock_day"], "count"); unlockRead = J.i(j["unlock_read"]); unlockTotal = J.i(j["unlock_total"])
        free = J.i(j["free"])
        replay = (j["replay"] as? JSON).map(Replay.init)
    }

    private static func best(_ v: Any?, _ key: String) -> Best? {
        let j = J.m(v)
        return CalendarDay(J.s(j["day"])).map { Best(day: $0, count: J.i(j[key])) }
    }
    /// `size` 0 = as many as there are.
    fileprivate static func numbers(_ v: Any?, _ size: Int = 0) -> [Int] {
        let all = ((v as? [Any]) ?? []).map { J.i($0) }
        return size == 0 ? all : (0..<size).map { $0 < all.count ? all[$0] : 0 }
    }

    /// Steam has not answered yet, so ask again.
    var asking: Bool { steam && (replay?.state ?? "loading") == "loading" }
    var empty: Bool { seconds == 0 && unlocked == 0 && free == 0 }
    var sheets: [ReviewSheet] { ReviewSheet.allCases.filter { $0 != .replay || steam } }

    /// Nothing was recorded yet on this day.
    func unknown(_ day: CalendarDay) -> Bool { since.map { day < $0 } ?? true }
    /// A day on the time card as the share of the busiest day; nil = no records or the day has not come.
    func share(_ day: CalendarDay) -> Double? {
        guard let since, let until, day >= since, day <= until else { return nil }
        return Double(days[day] ?? 0) / Double(max(1, days.values.max() ?? 1))
    }

    /// The letter of reference: only sentences whose numbers exist.
    func letter(hours: (Int) -> String) -> [String] {
        var out: [String] = []
        if seconds > 0, let since, let until {
            out.append(t("rv_l_start", since.text, until.text))
            out.append(t("rv_l_hours", hours(seconds), hours(clock)))
            if most > 1 { out.append(t("rv_l_most", most.formatted())) }
            if longest >= 3600 { out.append(t("rv_l_long", hours(longest))) }
        } else { out.append(t("rv_note_none")) }
        if unlocked > 0 { out.append(t("rv_l_unlocked", unlocked.formatted())) }
        if free > 0 { out.append(t("rv_l_free", free.formatted())) }
        if seconds > 0 { out.append(t("rv_l_end")) }
        return out
    }
}
