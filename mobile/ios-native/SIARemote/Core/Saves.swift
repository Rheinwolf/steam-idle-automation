import Foundation

// The savegame backups of the PC: `GET /api/v1/saves` (PC v3.3.4+). Names, dates and sizes only: no file comes to the phone, and nothing is put back from here.

/// What the page wants to see. `show`: all, auto = made by the program after playing, hand = made by the person or before a restore.
struct SaveAsk: Hashable {
    static let all = "all", auto = "auto", hand = "hand"
    var show = SaveAsk.all, words = ""

    func query(offset: Int, limit: Int) -> String { WishAsk(show: show, words: words).query(offset: offset, limit: limit) }
}

/// One backup. `tag`: the text key of its kind.
struct SaveCopy: Equatable {
    var at = 0, tag = "", files = 0, size = 0
    init(_ j: JSON) {
        at = J.i(j["at"]); files = J.i(j["files"]); size = J.i(j["size"])
        let kind = J.s(j["tag"]); tag = kind == "auto" ? "sv_tag_auto" : kind == "before-restore" ? "sv_tag_before" : "sv_tag_manual"
    }
}

/// One game with its backups, the newest first. `count` may be more than `copies` holds.
struct SaveRow: Equatable, Identifiable {
    var appid = 0, name = "", last = 0, count = 0, auto = 0, size = 0, copies: [SaveCopy] = []
    var id: Int { appid }
    init(_ j: JSON) {
        appid = J.i(j["appid"]); name = J.s(j["name"]); last = J.i(j["last"]); count = J.i(j["n"]); auto = J.i(j["auto"]); size = J.i(j["size"])
        copies = (j["copies"] as? [JSON] ?? []).map(SaveCopy.init)
    }
}

/// How the last look of the PC ended. `at` 0 = none since the program started.
struct SaveLast: Equatable {
    var at = 0, done = 0, same = 0, size = 0, bad = 0
    init(_ j: JSON) { at = J.i(j["at"]); done = J.i(j["done"]); same = J.i(j["same"]); size = J.i(j["size"]); bad = J.i(j["bad"]) }
}

/// One answer: the counts and one part of the list. `on`: the PC backs up by itself, `watch`: it can tell which game runs, `loaded`: it has read its folder.
struct SavePage: Equatable {
    var on = false, watch = true, loaded = false, running = false, error = "", playing = 0, games = 0, auto = 0, hand = 0, size = 0
    var last = SaveLast([:]), total = 0, offset = 0, items: [SaveRow] = []
    init(_ j: JSON) {
        on = J.b(j["on"]); watch = J.b(j["watch"], true); loaded = J.b(j["loaded"]); running = J.b(j["running"])
        let e = J.s(j["error"]); error = e.isEmpty || e == "nosteam" ? e : "failed"
        playing = J.i(j["playing"]); games = J.i(j["games"]); auto = J.i(j["auto"]); hand = J.i(j["hand"]); size = J.i(j["size"])
        last = SaveLast(j["last"] as? JSON ?? [:])
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(SaveRow.init)
    }
    /// The PC is still at it: ask again soon.
    var busy: Bool { running || (!loaded && error.isEmpty) }
}

/// "1.2 MB", counted like on the PC.
func sizeText(_ bytes: Int) -> String {
    var v = Double(max(0, bytes)), i = 0
    let units = ["B", "KB", "MB", "GB", "TB"]
    while v >= 1024, i < units.count - 1 { v /= 1024; i += 1 }
    return v.formatted(.number.precision(.fractionLength(i < 2 ? 0 : 1))) + " " + units[i]
}
