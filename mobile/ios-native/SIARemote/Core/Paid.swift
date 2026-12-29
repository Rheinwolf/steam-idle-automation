import Foundation

// What was paid for the games: `GET /api/v1/paid` (PC v3.3.0+). The PC reads it from Steam and counts, the phone only shows it and keeps nothing.

/// What the page wants to see. `show`: all, refund = what Steam still takes back, unknown = no game found for it.
struct PaidAsk: Hashable {
    static let all = "all", refund = "refund", unknown = "unknown"
    var show = PaidAsk.all, words = ""

    func query(offset: Int, limit: Int) -> String {
        var all: [(String, String)] = [("show", show)]
        let q = words.trimmingCharacters(in: .whitespaces)
        if !q.isEmpty { all.append(("q", q)) }
        all += [("offset", "\(offset)"), ("limit", "\(limit)")]
        return all.map { "\($0.0)=\($0.1.addingPercentEncoding(withAllowedCharacters: .alphanumerics) ?? "")" }.joined(separator: "&")
    }
}

/// One bought item. `of`: the game when it is called otherwise. `guess`: shared out of a cart. `perHour` nil = not known. `until`: Steam takes it back until then, 0 = no longer.
struct PaidRow: Equatable {
    var appid = 0, name = "", of = "", at = 0, kind = "", cents = 0, currency = "EUR"
    var guess = false, back = false, extra = false, known = true, hours = 0.0, perHour: Double?, until = 0
    init(_ j: JSON) {
        appid = J.i(j["appid"]); name = J.s(j["name"]); of = J.s(j["of"]); at = J.i(j["at"]); kind = J.s(j["kind"]); cents = J.i(j["cents"]); currency = PaidPage.currency(j)
        guess = J.b(j["guess"]); back = J.b(j["back"]); extra = J.b(j["extra"]); known = J.b(j["known"], true); hours = J.d(j["hours"]); perHour = PaidPage.rate(j); until = J.i(j["until"])
    }
}

/// One answer: the sums and one part of the list. `at`: when the PC read Steam's page, 0 = never.
struct PaidPage: Equatable {
    struct Year: Equatable { var year = 0, cents = 0 }
    var at = 0, running = false, error = "", currency = "EUR", spent = 0, refunded = 0, games = 0, unknown = 0, refundable = 0, perHour: Double?
    var years: [Year] = [], total = 0, offset = 0, items: [PaidRow] = []
    init(_ j: JSON) {
        at = J.i(j["at"]); running = J.b(j["running"]); currency = Self.currency(j)
        let e = J.s(j["error"]); error = e.isEmpty || ["login", "page", "net", "other"].contains(e) ? e : "net"
        spent = J.i(j["spent"]); refunded = J.i(j["refunded"]); games = J.i(j["games"]); unknown = J.i(j["unknown"]); refundable = J.i(j["refundable"]); perHour = Self.rate(j)
        years = (j["years"] as? [JSON] ?? []).map { Year(year: J.i($0["year"]), cents: J.i($0["cents"])) }
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(PaidRow.init)
    }
    static func currency(_ j: JSON) -> String { let c = J.s(j["currency"]); return c.isEmpty ? "EUR" : c }
    static func rate(_ j: JSON) -> Double? { J.dn(j["per_hour"]).flatMap { $0 >= 0 ? $0 : nil } }
}
