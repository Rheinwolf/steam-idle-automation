import Foundation

// How many people are playing the games of the library: `GET /api/v1/players` (PC v3.5.2+). The PC asks Steam; the phone keeps nothing.

/// What the page wants to see: all of them, one state, the games that wake up or fall asleep, or what was noticed lately.
struct PlayersAsk: Hashable {
    static let all = "all", news = "news", unknown = "unknown"
    static let states = ["crowd", "alive", "tiny", "alone", "empty", unknown], moods = ["wake", "fall"], shows = [all] + states + moods + [news]
    var show = PlayersAsk.all, words = ""

    func query(offset: Int, limit: Int, opened: Bool = false) -> String { WishAsk(show: show, words: words).query(offset: offset, limit: limit) + (opened ? "&open=1" : "") }
}

/// One game. `n` players, -1 = Steam does not count it; `usual` -1 = not known yet; `peak` the highest number the PC has seen, at `peakAt`, 0 = none.
/// In the list of what is new `state` is wake or fall.
struct PlayersRow: Equatable, Identifiable {
    var appid = 0, name = "", state = "", mood = "", n = -1, usual = -1, peak = 0, peakAt = 0, at = 0, minutes = 0
    var news: Bool { PlayersAsk.moods.contains(state) }
    var id: String { "\(appid)/\(state)/\(news ? at : 0)" }
    /// Percent above or below the usual number.
    var change: Int? { usual > 0 && n >= 0 ? Int((Double(n - usual) * 100 / Double(usual)).rounded()) : nil }

    init(_ j: JSON) {
        let s = J.s(j["state"]), m = J.s(j["mood"])
        appid = J.i(j["appid"]); name = J.s(j["name"]); state = PlayersAsk.states.contains(s) || PlayersAsk.moods.contains(s) ? s : PlayersAsk.unknown; mood = PlayersAsk.moods.contains(m) ? m : ""
        n = J.i(j["n"], -1); usual = J.i(j["usual"], -1); peak = J.i(j["peak"]); peakAt = J.i(j["peak_at"]); at = J.i(j["at"]); minutes = J.i(j["minutes"])
    }
}

/// One answer: the numbers and one part of the list. `at` 0 = Steam has never been asked, `waiting`: far from usual, a second look decides.
struct PlayersPage: Equatable {
    private static let errors = ["", "nogames", "net", "limit", "changed"]
    var at = 0, running = false, done = 0, todo = 0, error = "", players = 0, waiting = 0, counts: [String: Int] = [:], total = 0, offset = 0, items: [PlayersRow] = []
    init(_ j: JSON) {
        let e = J.s(j["error"])
        at = J.i(j["at"]); running = J.b(j["running"]); done = J.i(j["done"]); todo = J.i(j["todo"]); error = Self.errors.contains(e) ? e : "net"; players = J.i(j["players"]); waiting = J.i(j["waiting"])
        let n = j["counts"] as? JSON ?? [:]
        for show in PlayersAsk.shows { counts[show] = J.i(n[show]) }
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(PlayersRow.init)
    }
}
