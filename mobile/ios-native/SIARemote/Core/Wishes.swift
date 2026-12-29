import Foundation

// The wishlist with today's prices and the own wishes: `GET /api/v1/wishes` (PC v3.3.3+). The PC asks Steam and decides what fits, the phone only shows it and keeps nothing.

/// What the page wants to see. `show`: all, sale, fits = a wish or a rule is met today, own = with a wish of its own.
struct WishAsk: Hashable {
    static let all = "all", sale = "sale", fits = "fits", own = "own"
    var show = WishAsk.all, words = ""

    func query(offset: Int, limit: Int) -> String {
        var all: [(String, String)] = [("show", show)]
        let q = words.trimmingCharacters(in: .whitespaces)
        if !q.isEmpty { all.append(("q", q)) }
        all += [("offset", "\(offset)"), ("limit", "\(limit)")]
        return all.map { "\($0.0)=\($0.1.addingPercentEncoding(withAllowedCharacters: .alphanumerics) ?? "")" }.joined(separator: "&")
    }
}

/// What one game may cost: at most `most` cents of `currency`, from `cut` % off, at its lowest price; one of them is enough. `mute`: never a word about it.
struct Wish: Equatable {
    static let maxCents = 1_000_000
    var most = 0, currency = "", cut = 0, low = false, mute = false

    var isEmpty: Bool { most <= 0 && cut <= 0 && !low && !mute }
    func body(_ appid: Int) -> JSON { ["appid": appid, "most": most, "cut": cut, "low": low, "mute": mute] }

    /// What somebody typed, "9,99" as well as "9.99"; nothing at all is 0, nil = no price.
    static func cents(_ typed: String) -> Int? {
        let text = typed.trimmingCharacters(in: .whitespaces).replacingOccurrences(of: ",", with: ".")
        if text.isEmpty { return 0 }
        let parts = text.split(separator: ".", omittingEmptySubsequences: false).map(String.init)
        let digits = { (s: String) in s.allSatisfy { "0123456789".contains($0) } }
        guard parts.count <= 2, parts.allSatisfy(digits), parts[0].count <= 6 else { return nil }
        let part = parts.count == 2 ? parts[1] : ""
        guard part.count <= 2, !(parts[0].isEmpty && part.isEmpty) else { return nil }
        let sum = (Int(parts[0]) ?? 0) * 100 + (Int(part + String(repeating: "0", count: 2 - part.count)) ?? 0)
        return sum <= maxCents ? sum : nil
    }

    static func percent(_ typed: String) -> Int? {
        let text = typed.trimmingCharacters(in: .whitespaces)
        if text.isEmpty { return 0 }
        guard let n = Int(text), (0...100).contains(n) else { return nil }
        return n
    }
}

/// One game of the wishlist. `price` in cents, `text` and `was` as Steam writes them, `until`: when the sale ends, 0 = not known. `low` 0 = nobody knows its lowest price.
struct WishRow: Equatable, Identifiable {
    var appid = 0, name = "", price = 0, text = "", was = "", cut = 0, free = false, until = 0, currency = ""
    var low = 0, lowEver = false, lowAt = 0, lowSince = 0, why = "", wish = Wish()
    var id: Int { appid }
    init(_ j: JSON) {
        appid = J.i(j["appid"]); name = J.s(j["name"]); price = J.i(j["price"]); text = J.s(j["text"]); was = J.s(j["was"]); cut = J.i(j["cut"]); free = J.b(j["free"]); until = J.i(j["until"])
        currency = J.s(j["currency"]); low = J.i(j["lowest"]); lowEver = J.s(j["low_kind"]) == "ever"; lowAt = J.i(j["low_at"]); lowSince = J.i(j["low_since"]); why = J.s(j["why"])
        wish = Wish(most: J.i(j["most"]), currency: J.s(j["most_in"]), cut: J.i(j["wish_cut"]), low: J.b(j["wish_low"]), mute: J.b(j["mute"]))
    }
}

/// One answer: the counts and one part of the list. `at`: when the PC last had prices, 0 = never.
struct WishPage: Equatable {
    var at = 0, running = false, error = "", currency = "EUR", games = 0, sale = 0, fits = 0, own = 0, total = 0, offset = 0, items: [WishRow] = []
    init(_ j: JSON) {
        at = J.i(j["at"]); running = J.b(j["running"])
        let e = J.s(j["error"]); error = e.isEmpty || ["net", "empty", "noid"].contains(e) ? e : "net"
        let c = J.s(j["currency"]); currency = c.isEmpty ? "EUR" : c
        games = J.i(j["games"]); sale = J.i(j["sale"]); fits = J.i(j["fits"]); own = J.i(j["own"])
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(WishRow.init)
    }
}
