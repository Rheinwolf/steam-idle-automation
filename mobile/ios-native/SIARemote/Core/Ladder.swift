import Foundation

// The whole ranking as Steam Ladder named it: `GET /api/v1/ladder` (PC v4.0.7+). The PC has the list; the phone keeps nothing.

/// Which list, and the search in it. `area` "" = the one chosen on the PC.
struct LadderList: Hashable {
    var area = "", words = ""

    func query(offset: Int, limit: Int) -> String {
        var all: [(String, String)] = area.isEmpty ? [] : [("area", area)]
        let q = words.trimmingCharacters(in: .whitespaces)
        if !q.isEmpty { all.append(("q", q)) }
        all += [("offset", "\(offset)"), ("limit", "\(limit)")]
        return all.map { "\($0.0)=\($0.1.addingPercentEncoding(withAllowedCharacters: .alphanumerics) ?? "")" }.joined(separator: "&")
    }
}

/// One player. `gap`: to the own hours, above 0 = ahead, nil = the PC does not know them. `speed`: hours a day, nil = not known yet.
struct LadderRow: Equatable, Identifiable {
    var place = 0, steamId = "", name = "", hours = 0.0, gap: Double?, speed: Double?, me = false
    var id: Int { place }
    /// The Steam profile, nil = the PC did not say a Steam ID.
    var profile: URL? { !steamId.isEmpty && steamId.allSatisfy { ("0"..."9").contains($0) } ? URL(string: "https://steamcommunity.com/profiles/\(steamId)") : nil }

    init(_ j: JSON) {
        place = J.i(j["place"]); steamId = J.s(j["id"]); name = J.s(j["name"]); hours = J.d(j["hours"]); gap = J.dn(j["gap"]); speed = J.dn(j["speed"]); me = J.b(j["me"])
    }
}

/// One answer. `at` 0 = nothing known, `areas`: those with names, `names`: all of this area, `missing`: hours to the last of them, 0 = the own account is among them.
struct LadderPage: Equatable {
    var at = 0, area = "", areas: [String] = [], names = 0, missing = 0.0, total = 0, offset = 0, items: [LadderRow] = []
    init(_ j: JSON) {
        let known = j["areas"] as? [String] ?? []
        at = J.i(j["at"]); area = J.s(j["area"]); areas = LadderPlaces.order.filter(known.contains); names = J.i(j["names"]); missing = J.d(j["missing"])
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(LadderRow.init)
    }
}
