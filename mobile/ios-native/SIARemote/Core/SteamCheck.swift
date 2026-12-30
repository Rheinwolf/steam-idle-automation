import Foundation

// Does Steam still answer the PC as expected? `GET /api/v1/steamcheck` (PC v3.3.7+). The PC asks Steam and sends every text in the language of the phone.

/// One question to Steam: what the PC asked, what became of it and what needs the answer. `good`: when everything was as expected for the last time, 0 = never.
struct CheckRow: Equatable, Identifiable {
    var id = "", group = "", name = "", uses = "", state = "", text = "", why = "", tech = "", slow = false, good = 0
    init(_ j: JSON) {
        id = J.s(j["id"]); group = J.s(j["group"]); name = J.s(j["name"]); uses = J.s(j["uses"]); state = J.s(j["state"])
        text = J.s(j["text"]); why = J.s(j["why"]); tech = J.s(j["tech"]); slow = J.b(j["slow"]); good = J.i(j["good"])
    }

    var fine: Bool { ["ok", "empty"].contains(state) }
    /// Nobody asked: nothing to ask with, switched off, or not yet.
    var skipped: Bool { ["nokey", "nologin", "off", "new"].contains(state) }
    var changed: Bool { state == "changed" }
}

/// One answer. `at` 0 = Steam has never been checked; while `running` the question `n` of `of` is on its way.
struct CheckPage: Equatable {
    struct Group: Equatable, Identifiable { var id: String, title: String, rows: [CheckRow] }

    var at = 0, running = false, asking = "", n = 0, of = 0, good = 0, changed = 0, trouble = 0, skipped = 0, report = ""
    /// The rows under their headlines, in the PC's order.
    var groups: [Group] = []

    init(_ j: JSON) {
        at = J.i(j["at"]); running = J.b(j["running"]); asking = J.s(j["asking"]); n = J.i(j["n"]); of = J.i(j["of"])
        good = J.i(j["good"]); changed = J.i(j["changed"]); trouble = J.i(j["trouble"]); skipped = J.i(j["skipped"]); report = J.s(j["report"])
        let names = j["groups"] as? JSON ?? [:]
        for row in J.ml(j["items"]).map(CheckRow.init) {
            if let i = groups.firstIndex(where: { $0.id == row.group }) { groups[i].rows.append(row) } else { groups.append(Group(id: row.group, title: J.s(names[row.group], row.group), rows: [row])) }
        }
    }

    var items: [CheckRow] { groups.flatMap(\.rows) }
}
