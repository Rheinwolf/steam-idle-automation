import Foundation

// Programs that start and end with the games: `GET /api/v1/companions` (PC v3.5.8+). The phone sees names, never a file, and it can only switch one on or off.

/// One program. `scope`: "all" games, "but" = all except `games`, "only" = these. `trouble`: why it could not start, "" = nothing is wrong. What a newer PC calls differently counts as harmless.
struct Companion: Equatable, Identifiable {
    static let states = ["running", "waiting", "ready", "off", "failed"], scopes = ["all", "but", "only"], ends = ["leave", "close", "force"]
    static let whats = ["started", "there", "closed", "forced", "stays", "missing", "denied", "admin", "args", "broken"]
    /// The person should see these in another colour.
    static let bad = Set(whats.dropFirst(4))
    var id = "", name = "", on = true, state = "ready", trouble = "", scope = "all", games: [String] = [], more = 0, after = false, wait = 0, end = "close"

    init(_ j: JSON) {
        func one(_ key: String, _ allowed: [String], _ usual: String) -> String { let v = J.s(j[key]); return allowed.contains(v) ? v : usual }
        id = J.s(j["id"]); name = J.s(j["name"]); on = J.b(j["on"], true); state = one("state", Self.states, "ready"); trouble = one("trouble", Self.whats, "")
        scope = one("scope", Self.scopes, "all"); games = (j["games"] as? [Any] ?? []).map { J.s($0) }.filter { !$0.isEmpty }; more = max(0, J.i(j["more"]))
        after = J.s(j["when"]) == "stop"; wait = max(0, J.i(j["wait"])); end = one("end", Self.ends, "close")
    }
    init(_ id: String, _ name: String, _ state: String, _ scope: String, after: Bool = false, wait: Int = 0, end: String = "close", trouble: String = "") {
        self.id = id; self.name = name; on = state != "off"; self.state = state; self.scope = scope; self.after = after; self.wait = wait; self.end = end; self.trouble = trouble
    }
}

/// What happened to a program. `game` "" = it was started by hand.
struct CompanionPast: Equatable {
    var at = 0, name = "", game = "", what = ""
    init(_ j: JSON) { at = J.i(j["at"]); name = J.s(j["name"]); game = J.s(j["game"]); what = J.s(j["what"]) }
}

/// The whole answer. `auto`: the PC starts them by itself; not `watch`: its system does not say which game is running.
struct CompanionPage: Equatable {
    var loaded = false, auto = true, watch = true, items: [Companion] = [], past: [CompanionPast] = []
    init(_ j: JSON) {
        loaded = J.b(j["loaded"]); auto = J.b(j["auto"], true); watch = J.b(j["watch"], true)
        items = (j["items"] as? [JSON] ?? []).map { Companion($0) }.filter { !$0.id.isEmpty }
        past = (j["past"] as? [JSON] ?? []).map(CompanionPast.init).filter { Companion.whats.contains($0.what) }
    }
}
