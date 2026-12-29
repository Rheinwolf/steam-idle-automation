import Foundation

// News of the own games: `GET /api/v1/news` (PC v3.2.4+). Android: `News.kt`.

/// What the list shows; `appid` 0 = all games.
struct NewsAsk: Equatable {
    static let page = 40
    var appid = 0, view = "all", unread = false, stars = false, words = ""
}

/// One post about a game. `kind`: `patch`, `news` or `press`.
struct NewsPost: Identifiable, Hashable {
    var appid: Int, game: String, id: String, title: String, date: Date, kind: String, source: String, text: String
    var url: URL?
    var read: Bool, star: Bool
    init(_ j: JSON) {
        appid = J.i(j["appid"]); game = J.s(j["game"]); id = J.s(j["id"]); title = J.s(j["title"]); date = Date(timeIntervalSince1970: J.d(j["date"]))
        kind = J.s(j["kind"], "news"); source = J.s(j["source"]); text = J.s(j["text"]); read = J.b(j["read"]); star = J.b(j["star"])
        let link = J.s(j["url"])
        url = link.hasPrefix("https://") ? URL(string: link) : nil
    }
}

/// The posts that were loaded so far, and how far the PC is with asking Steam.
struct NewsPage: Equatable {
    var items: [NewsPost], total: Int, unread: Int, press: Bool, games: Int, asked: Int, running: Bool, done: Int, all: Int, error: String, star: Bool
    init(_ j: JSON) {
        items = J.ml(j["items"]).map(NewsPost.init); total = J.i(j["total"]); unread = J.i(j["unread"]); press = J.b(j["press"])
        games = J.i(j["games"]); asked = J.i(j["read"]); running = J.b(j["running"]); done = J.i(j["done"]); all = J.i(j["all"])
        error = J.s(j["error"]); star = J.b(j["star"])
    }

    /// This is the next piece of `first`. A new post on the PC moves the pieces, so nothing may come twice.
    func after(_ first: NewsPage?) -> NewsPage {
        var out = self, seen = Set<String>()
        out.items = ((first?.items ?? []) + items).filter { seen.insert($0.id).inserted }
        return out
    }

    /// The same list once more, `first` is what the phone had: what was loaded behind this piece stays, else reading further down would jump back.
    func again(_ first: NewsPage?, _ ask: NewsAsk) -> NewsPage {
        var out = self, seen = Set<String>()
        let old = first?.items ?? [], end = old.lastIndex { $0.id == items.last?.id }
        let behind = old.dropFirst(end.map { $0 + 1 } ?? items.count).filter { !ask.unread || !$0.read }
        out.items = Array((items + behind).filter { seen.insert($0.id).inserted }.prefix(max(0, total)))
        return out
    }

    mutating func mark(_ id: String, _ on: Bool) {
        guard let i = items.firstIndex(where: { $0.id == id }), items[i].read != on else { return }
        items[i].read = on
        unread = max(0, unread + (on ? -1 : 1))
    }

    mutating func star(_ appid: Int, _ on: Bool) { for i in items.indices where items[i].appid == appid { items[i].star = on } }

    /// What stands below the list: the round that runs, a problem, or how many games the PC has asked for so far.
    var line: String {
        if running { return t("nw_reading", "\(min(done + 1, all))", "\(all)") }
        if ["net", "busy", "changed"].contains(error) { return t("nw_err_\(error)") }
        return asked < games ? t("nw_progress", "\(asked)", "\(games)") : ""
    }
}

/// One whole post. The blocks are plain text; nothing in them is ever run or loaded.
struct NewsText: Equatable {
    struct Block: Equatable { var kind: String, text: String }
    var post: NewsPost, blocks: [Block], cut: Bool, opens: Bool
    init(_ j: JSON) {
        post = NewsPost(j); cut = J.b(j["cut"]); opens = J.b(j["open_reads"], true)
        blocks = ((j["blocks"] as? [Any]) ?? []).compactMap { $0 as? [Any] }.filter { $0.count > 1 }.map { Block(kind: J.s($0[0]), text: J.s($0[1])) }
            .filter { !$0.text.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty }
    }
}
