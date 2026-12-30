import Foundation

// The play diary: `GET /api/v1/diary` (PC v3.4.1+), what was really played, without the idling. The phone only shows it and keeps nothing.

/// What the page wants to see. `show`: one of the four lists. `period`: the days up to today; the library belongs to none.
struct DiaryAsk: Hashable {
    static let games = "games", days = "days", sessions = "sessions", library = "library", shows = [games, days, sessions, library]
    static let today = "today", week = "week", month = "month", year = "year", all = "all", periods = [today, week, month, year, all]
    var show = DiaryAsk.games, period = DiaryAsk.week, words = ""

    func query(offset: Int, limit: Int) -> String { WishAsk(show: show, words: words).query(offset: offset, limit: limit) + "&period=" + period }
}

/// One line of any of the lists; what a list does not have stays 0. `day`: "2026-12-29", `total`, `idled` and `own` in minutes, `own` -1 = unknown.
struct DiaryRow: Equatable, Identifiable {
    var appid = 0, name = "", seconds = 0, sessions = 0, longest = 0, start = 0, end = 0, day = "", total = 0, idled = 0, own = -1
    var id: String { "\(appid)/\(start)/\(day)" }
    init(_ j: JSON) {
        appid = J.i(j["appid"]); name = J.s(j["name"]); seconds = J.i(j["seconds"]); sessions = J.i(j["sessions"]); longest = J.i(j["longest"])
        start = J.i(j["start"]); end = J.i(j["end"]); day = J.s(j["day"]); total = J.i(j["total_min"]); idled = J.i(j["idled"])
        if j["own"] != nil { own = J.i(j["own"]) }
    }

    /// The day as the PC writes it, at noon so that no time zone moves it.
    static let days: DateFormatter = {
        let f = DateFormatter(); f.locale = Locale(identifier: "en_US_POSIX"); f.calendar = Calendar(identifier: .gregorian); f.dateFormat = "yyyy-MM-dd HH"
        return f
    }()
    /// 0 = not a day.
    var noon: Int { DiaryRow.days.date(from: day + " 12").map { Int($0.timeIntervalSince1970) } ?? 0 }
}

/// One answer: the sums and one part of the list. `on`: the PC notes, `watch`: it can tell which game runs, `before` -1 = the diary does not reach that far back.
struct DiaryPage: Equatable {
    var on = false, watch = true, loaded = false, running = false, failed = false, now = 0, since = 0, idleSince = 0, playing: [DiaryRow] = []
    var seconds = 0, days = 0, longest = 0, before = -1, counts: [String: Int] = [:], libraryTotal = 0, libraryIdled = 0, total = 0, offset = 0, items: [DiaryRow] = []
    init(_ j: JSON) {
        on = J.b(j["on"]); watch = J.b(j["watch"], true); loaded = J.b(j["loaded"]); running = J.b(j["running"]); failed = J.b(j["failed"])
        now = J.i(j["now"]); since = J.i(j["since"]); idleSince = J.i(j["idle_since"]); playing = (j["playing"] as? [JSON] ?? []).map(DiaryRow.init)
        let sum = j["sum"] as? JSON ?? [:]
        seconds = J.i(sum["seconds"]); days = J.i(sum["days"]); longest = J.i(sum["longest"])
        if sum["before"] != nil { before = J.i(sum["before"]) }
        let n = j["counts"] as? JSON ?? [:]
        for show in DiaryAsk.shows { counts[show] = J.i(n[show]) }
        let library = j["library"] as? JSON ?? [:]
        libraryTotal = J.i(library["total"]); libraryIdled = J.i(library["idled"])
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(DiaryRow.init)
    }
    /// The PC still adds up the library: ask again soon.
    var busy: Bool { running || (!loaded && !failed) }
}
