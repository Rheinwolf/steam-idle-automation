import Foundation

// The savegames in the Steam Cloud: `GET /api/v1/cloud` (PC v3.5.3+). The PC asks Steam and keeps the copies; the phone sees games, numbers and sizes, never a file.

/// What the page wants to see: all games, those without a current copy, those not installed on the PC, or those that are only left in the copies.
struct CloudAsk: Hashable {
    static let all = "all", open = "open", absent = "absent", gone = "gone", shows = [all, open, absent, gone]
    var show = CloudAsk.all, words = ""

    func query(offset: Int, limit: Int, opened: Bool = false) -> String { WishAsk(show: show, words: words).query(offset: offset, limit: limit) + (opened ? "&open=1" : "") }
}

/// One game. `copied` 0 = there is no whole copy yet, `fresh`: nothing has changed in the cloud since.
struct CloudRow: Equatable, Identifiable {
    var appid = 0, name = "", files = 0, size = "", copied = 0, fresh = false, gone = false, installed = false
    var id: Int { appid }
    init(_ j: JSON) {
        appid = J.i(j["appid"]); name = J.s(j["name"]); files = J.i(j["files"]); size = J.s(j["size"]); copied = J.i(j["copied"])
        fresh = J.b(j["fresh"]); gone = J.b(j["gone"]); installed = J.b(j["installed"])
    }
}

/// One answer: the numbers and one part of the list. `at` 0 = Steam has never been asked, `copied`: games with a current copy, `game`: the one being copied right now.
struct CloudPage: Equatable {
    private static let errors = ["", "login", "page", "net", "limit", "other", "inside", "full", "failed"]
    var at = 0, running = false, copying = false, done = 0, todo = 0, game = "", error = "", games = 0, files = 0, size = "", copied = 0
    var counts: [String: Int] = [:], total = 0, offset = 0, items: [CloudRow] = []
    init(_ j: JSON) {
        let e = J.s(j["error"])
        at = J.i(j["at"]); running = J.b(j["running"]); copying = J.b(j["copying"]); done = J.i(j["done"]); todo = J.i(j["todo"]); game = J.s(j["game"]); error = Self.errors.contains(e) ? e : "failed"
        games = J.i(j["games"]); files = J.i(j["files"]); size = J.s(j["size"]); copied = J.i(j["copied"])
        let n = j["counts"] as? JSON ?? [:]
        for show in CloudAsk.shows { counts[show] = J.i(n[show]) }
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(CloudRow.init)
    }

    /// The text for an error; the reason itself may hold a folder of the PC, so it stays there.
    static func errorKey(_ error: String) -> String {
        switch error {
        case "login", "other": return "pay_err_" + error
        case "net", "limit": return "go_err_" + error
        case "page": return "cf_err_page"
        default: return "cf_err_failed"
        }
    }
}
