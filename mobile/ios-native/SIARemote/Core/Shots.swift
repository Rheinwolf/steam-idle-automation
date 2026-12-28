import Foundation

// The screenshots of the PC: `GET /api/v1/shots` (PC v3.3.8+). Names, numbers and dates; Steam's small pictures only if the PC allows them. The phone stores none of it.

/// What the page wants to see. `show`: all, open = games with pictures that have no copy yet, saved = games with copies.
struct ShotAsk: Hashable {
    static let all = "all", open = "open", saved = "saved"
    var show = ShotAsk.all, words = ""

    func query(offset: Int, limit: Int) -> String { WishAsk(show: show, words: words).query(offset: offset, limit: limit) }

    /// Only digits, as Steam numbers its games: it becomes part of an address.
    static func valid(_ game: String) -> Bool { game.range(of: #"\A[0-9]{1,20}\z"#, options: .regularExpression) != nil }
}

/// One game. `game` is text: the number of a game that is not from Steam is too long for an Int. `kept`: copies whose picture is gone from Steam.
struct ShotRow: Equatable, Identifiable {
    var game = "", name = "", last = 0, count = 0, saved = 0, kept = 0, size = 0
    var id: String { game }
    init(_ j: JSON) {
        game = J.s(j["game"]); name = J.s(j["name"]); last = J.i(j["last"])
        count = J.i(j["n"]); saved = J.i(j["saved"]); kept = J.i(j["kept"]); size = J.i(j["size"])
    }
}

/// How the last look of the PC ended. `at` 0 = none since the program started.
struct ShotLast: Equatable {
    var at = 0, done = 0, size = 0, bad = 0
    init(_ j: JSON) { at = J.i(j["at"]); done = J.i(j["done"]); size = J.i(j["size"]); bad = J.i(j["bad"]) }
}

/// One answer: the counts and one part of the list. `on`: the PC copies by itself, `pics`: it hands out small pictures, `loaded`: it has read Steam's folders.
struct ShotPage: Equatable {
    var on = false, pics = false, loaded = false, running = false, error = "", games = 0, open = 0, copied = 0, shots = 0, saved = 0, size = 0
    var last = ShotLast([:]), total = 0, offset = 0, items: [ShotRow] = []
    init(_ j: JSON) {
        on = J.b(j["on"]); pics = J.b(j["pics"]); loaded = J.b(j["loaded"]); running = J.b(j["running"])
        let e = J.s(j["error"]); error = ["", "nosteam", "account", "full"].contains(e) ? e : "failed"
        games = J.i(j["games"]); open = J.i(j["open"]); copied = J.i(j["copied"]); shots = J.i(j["shots"]); saved = J.i(j["saved"]); size = J.i(j["size"])
        last = ShotLast(j["last"] as? JSON ?? [:])
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(ShotRow.init)
    }
    /// The PC is still at it: ask again soon.
    var busy: Bool { running || (!loaded && error.isEmpty) }
}

/// One screenshot. `pic`: Steam's small copy of it, nil = none.
struct Shot: Equatable {
    var at = 0, size = 0, wide = 0, high = 0, saved = false, up = false, pic: Data?
    init(_ j: JSON) {
        at = J.i(j["at"]); size = J.i(j["size"]); wide = J.i(j["w"]); high = J.i(j["h"]); saved = J.b(j["saved"]); up = J.b(j["up"])
        let text = J.s(j["pic"]); pic = text.isEmpty ? nil : Data(base64Encoded: text)
    }
}

/// The screenshots of one game, the newest first, a few at a time.
struct ShotAlbum: Equatable {
    var name = "", pics = false, total = 0, offset = 0, items: [Shot] = []
    init(_ j: JSON) { name = J.s(j["name"]); pics = J.b(j["pics"]); total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(Shot.init) }
}
