import Foundation

// Steam's launch options: `GET /api/v1/launch` (PC v3.5.0+). Only to read: they can start any program, so they are changed on the PC alone.

/// What the page wants to see: every game that has some, what waits to be written, or what looks like a slip.
struct LaunchAsk: Hashable {
    static let with = "set", waiting = "planned", odd = "odd", shows = [with, waiting, odd]
    var show = LaunchAsk.with, words = ""

    func query(offset: Int, limit: Int, opened: Bool = false) -> String { WishAsk(show: show, words: words).query(offset: offset, limit: limit) + (opened ? "&open=1" : "") }
}

/// One game. `planned` nil = nothing waits, empty = the launch options will be removed. A hint this app does not know is left out.
struct LaunchRow: Equatable, Identifiable {
    static let known = ["quote", "twice", "command", "linux"]
    var appid = 0, name = "", text = "", planned: String?, minutes = 0, hints: [String] = []
    var id: Int { appid }
    init(_ j: JSON) {
        let said = j["hints"] as? [String] ?? []
        appid = J.i(j["appid"]); name = J.s(j["name"]); text = J.s(j["text"]); planned = j["planned"] as? String; minutes = J.i(j["minutes"]); hints = Self.known.filter(said.contains)
    }
}

/// One answer: the numbers and one part of the list. `at` 0 = the PC has not read Steam's file yet, `auto`: a change is written by itself as soon as Steam is closed.
struct LaunchPage: Equatable {
    private static let errors = ["", "nosteam", "noaccount", "nofile", "changed", "write", "running"]
    var at = 0, running = false, auto = true, error = "", games = 0, using = 0, counts: [String: Int] = [:], total = 0, offset = 0, items: [LaunchRow] = []
    init(_ j: JSON) {
        let e = J.s(j["error"])
        at = J.i(j["at"]); running = J.b(j["running"]); auto = J.b(j["auto"], true); error = Self.errors.contains(e) ? e : "nofile"; games = J.i(j["games"]); using = J.i(j["using"])
        let n = j["counts"] as? JSON ?? [:]
        for show in LaunchAsk.shows { counts[show] = J.i(n[show]) }
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(LaunchRow.init)
    }
}
