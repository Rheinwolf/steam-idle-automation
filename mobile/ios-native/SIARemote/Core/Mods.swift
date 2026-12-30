import Foundation

// The mods from the Steam Workshop: `GET /api/v1/mods` (PC v3.5.9+). The PC asks Steam and keeps the copies; the phone sees names, states and sizes, never a folder.

/// What the page wants to see: all mods on the PC, those in one state, those changed since the game was played last, those without a current copy, or those that are only left in the copies.
struct ModAsk: Hashable {
    static let all = "all", gone = "gone", waits = "waits", fresh = "fresh", since = "since", open = "open", left = "left", shows = [all, gone, waits, fresh, since, open, left]
    var show = ModAsk.all, words = ""

    func query(offset: Int, limit: Int, opened: Bool = false) -> String { WishAsk(show: show, words: words).query(offset: offset, limit: limit) + (opened ? "&open=1" : "") }
}

/// One mod. `item` is its number in the Workshop, `here`: its files are on the PC, `copy`: none, old or good, `moved`: when it vanished or was changed last, 0 = not known.
struct ModRow: Equatable, Identifiable {
    var item = "", name = "", game = "", state = "", sure = false, moved = 0, size = "", here = false, copy = "none", copied = 0, since = false
    var id: String { item }
    init(_ j: JSON) {
        item = J.s(j["item"]); name = J.s(j["name"]); game = J.s(j["game"]); state = J.s(j["state"]); sure = J.b(j["sure"]); size = J.s(j["size"]); here = J.b(j["here"])
        let gone = J.i(j["gone_at"]), kind = J.s(j["copy"])
        moved = gone > 0 ? gone : J.i(j["changed"]); copy = ["old", "good"].contains(kind) ? kind : "none"; copied = J.i(j["copied"]); since = J.b(j["since"])
    }

    var stateKey: String {
        if state == ModAsk.gone, !sure { return "mo_state_unsure" }
        if state == ModAsk.gone, !here { return "mo_state_lost" }
        return ["gone", "waits", "fresh", "ok", "left"].contains(state) ? "mo_state_\(state)" : "mo_state_unknown"
    }
    /// Its page in the Workshop; nothing but a number becomes an address.
    var url: URL? { !item.isEmpty && item.allSatisfy { ("0"..."9").contains($0) } ? URL(string: "https://steamcommunity.com/sharedfiles/filedetails/?id=" + item) : nil }
}

/// One answer: the numbers and one part of the list. `at` 0 = Steam has never been asked, `copied`: mods with a current copy, `mod`: the one being copied right now.
struct ModPage: Equatable {
    private static let errors = ["", "net", "limit", "page", "doubt", "nosteam", "inside", "full", "failed"]
    var at = 0, running = false, copying = false, done = 0, todo = 0, mod = "", error = "", mods = 0, games = 0, size = "", gone = 0, copied = 0
    var counts: [String: Int] = [:], total = 0, offset = 0, items: [ModRow] = []
    init(_ j: JSON) {
        let e = J.s(j["error"])
        at = J.i(j["at"]); running = J.b(j["running"]); copying = J.b(j["copying"]); done = J.i(j["done"]); todo = J.i(j["todo"]); mod = J.s(j["mod"]); error = Self.errors.contains(e) ? e : "failed"
        mods = J.i(j["mods"]); games = J.i(j["games"]); size = J.s(j["size"]); gone = J.i(j["gone"]); copied = J.i(j["copied"])
        let n = j["counts"] as? JSON ?? [:]
        for show in ModAsk.shows { counts[show] = J.i(n[show]) }
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(ModRow.init)
    }

    /// The text for an error; the reason itself may hold a folder of the PC, so it stays there.
    static func errorKey(_ error: String) -> String {
        switch error {
        case "net", "limit": return "go_err_\(error)"
        case "page", "doubt", "nosteam": return "mo_err_\(error)"
        default: return "mo_err_failed"
        }
    }
}
