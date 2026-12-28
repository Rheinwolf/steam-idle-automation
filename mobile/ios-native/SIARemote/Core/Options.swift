import Foundation

/// The settings of the program on the PC (v2.9.8). The PC describes every option in the language of this phone, with its limits and its
/// recommendation; this app only draws them. So an option that is new on the PC appears here without an update.
enum OptionValue: Hashable {
    case nothing, flag(Bool), number(Double), text(String), many([OptionValue])

    init(_ v: Any?) {
        if let list = v as? [Any] { self = .many(list.map { OptionValue($0) }) }
        else if let s = v as? String { self = .text(s) }
        else if let n = J.dn(v) { self = .number(n) } // before the flag: 0 and 1 are numbers, see `J`
        else if let b = v as? Bool { self = .flag(b) }
        else { self = .nothing }
    }

    /// As the PC wants it back: a whole number without a decimal point.
    var json: Any {
        switch self {
        case .nothing: return NSNull()
        case .flag(let b): return b
        case .number(let n):
            if n == n.rounded() && abs(n) < 1e15 { return Int(n) }
            return n
        case .text(let s): return s
        case .many(let all): return all.map(\.json)
        }
    }
    var isOn: Bool { self == .flag(true) }
    var number: Double { if case .number(let n) = self { return n }; return 0 }
    var text: String { if case .text(let s) = self { return s }; return "" }
    var many: [OptionValue] { if case .many(let all) = self { return all }; return [] }
}

struct PcOption: Identifiable {
    struct Choice: Hashable { let value: OptionValue, text: String }

    let key: String, kind: String, name: String, hint: String
    /// Why it cannot be changed from here: "pc", "admin", "look" or "long"; empty when it can.
    let lock: String
    /// false: another option makes this one do nothing right now.
    let on: Bool
    var value: OptionValue
    let normal: OptionValue, normalText: String
    let low: Double, high: Double, digits: Int
    let choices: [Choice]
    /// Of something secret, only this ever arrives: is there one?
    let stored: Bool
    let warn: Bool
    /// v3.1.6: builds the running list anew, so it waits here until "Save" is pressed.
    let save: Bool
    /// v3.1.7: a button that moves, adds or removes a block of Playtime ("up", "down", "add", "drop", "gone"): it only puts `value` into the drafts.
    let step: String

    init(_ j: JSON) {
        key = J.s(j["key"]); kind = J.s(j["kind"]); name = J.s(j["name"] ?? j["text"]); hint = J.s(j[J.s(j["kind"]) == "pc" ? "text" : "hint"]); lock = J.s(j["lock"]); on = J.b(j["on"], true)
        value = OptionValue(j["value"]); normal = OptionValue(j["default"]); normalText = J.s(j["default_text"])
        low = J.d(j["low"]); high = J.d(j["high"]); digits = J.i(j["digits"])
        choices = J.ml(j["choices"]).map { Choice(value: OptionValue($0["v"]), text: J.s($0["text"])) }
        stored = J.b(j["set"]); warn = J.b(j["warn"]); save = J.b(j["save"]); step = J.s(j["kind"]) == "action" ? J.s(j["step"]) : "" // of a number, "step" is how far one press goes
    }

    var id: String { key.isEmpty ? name : step.isEmpty ? key : "\(key) \(step)" }
    /// Can this app draw it so that it can be changed? A kind that a later PC invents can only be looked at.
    var open: Bool { lock.isEmpty && on && ["switch", "number", "choice", "multi", "text", "ids", "words"].contains(kind) }
    /// Not a setting: a button of the PC's window ("action", v3.1.5). "pc" names what of the page exists only there.
    var button: Bool { kind == "action" }
    var recommended: Bool { normalText.isEmpty || value == normal }

    /// The same option with what was chosen here.
    func with(_ v: OptionValue?) -> PcOption { var o = self; if let v { o.value = v }; return o }

    /// The number that somebody typed, nil when it does not fit. A comma and a point both count as the decimal sign,
    /// so a whole number has neither.
    func read(_ typed: String) -> OptionValue? {
        var plain = ""
        for c in typed.trimmingCharacters(in: .whitespacesAndNewlines) {
            if let digit = c.wholeNumberValue { plain += "\(digit)" } // ٣ is a 3 as well
            else if digits > 0 && (c == "," || c == "." || c == "٫") { plain += "." }
            else if c == "-" && plain.isEmpty { plain += "-" }
            else { return nil }
        }
        guard let n = Double(plain), n >= low, n <= high else { return nil }
        return .number(n)
    }

    /// A number as it is typed: without separators between the thousands.
    func typing(_ n: Double) -> String { n.formatted(.number.grouping(.never).precision(.fractionLength(0...max(0, digits)))) }
    func shown(_ n: Double) -> String { n.formatted(.number.precision(.fractionLength(0...max(0, digits)))) }

    /// A value in words.
    func words(_ v: OptionValue) -> String {
        switch kind {
        case "switch": return t(v.isOn ? "in_on" : "upd_off")
        case "number": return shown(v.number)
        case "choice": return choices.first { $0.value == v }?.text ?? v.text
        case "multi":
            let all = choices.filter { v.many.contains($0.value) }.map(\.text).joined(separator: ", ")
            return all.isEmpty ? "–" : all
        case "secret": return t(stored ? "pcset_set" : "pcset_unset")
        default: return v.text.isEmpty ? "–" : v.text.count > 120 ? "\(v.text.prefix(120)) …" : v.text
        }
    }
}

/// One page of the settings. `more`: the window on the PC has tables, sign-ins or buttons there as well.
struct OptionPage {
    struct Part { let title: String, hint: String, advanced: Bool, options: [PcOption] }
    let key: String, title: String, hint: String, change: Bool, parts: [Part], more: Bool

    /// What stands in one row: every setting alone, but the buttons of a block (v3.1.7) side by side.
    static func rows(_ all: [PcOption]) -> [[PcOption]] {
        var out: [[PcOption]] = []
        for o in all {
            if !o.step.isEmpty, let last = out.last?.last, !last.step.isEmpty { out[out.count - 1].append(o) } else { out.append([o]) }
        }
        return out
    }

    init(_ j: JSON) {
        key = J.s(j["key"]); title = J.s(j["title"]); hint = J.s(j["hint"]); change = J.b(j["change"]); more = J.b(j["rest"])
        parts = J.ml(j["sections"]).map { Part(title: J.s($0["title"]), hint: J.s($0["hint"]), advanced: J.b($0["advanced"]), options: J.ml($0["items"]).map(PcOption.init)) }
    }
}

/// The menu: areas with their pages, and how many pages only admin phones see.
struct OptionMenu {
    struct Entry: Identifiable, Hashable { let key: String, title: String; var id: String { key } }
    struct Area { let title: String, pages: [Entry] }
    let change: Bool, hidden: Int, areas: [Area]

    init(_ j: JSON) {
        change = J.b(j["change"]); hidden = J.i(j["hidden"])
        areas = J.ml(j["areas"]).map { a in Area(title: J.s(a["title"]), pages: J.ml(a["groups"]).map { Entry(key: J.s($0["key"]), title: J.s($0["title"])) }) }
    }
}

/// What a search found, page by page.
struct OptionHits {
    struct Group: Identifiable { let page: OptionMenu.Entry; var options: [PcOption]; var id: String { page.key } }
    var groups: [Group]
    let more: Bool

    init(_ j: JSON) {
        groups = J.ml(j["found"]).map { Group(page: .init(key: J.s($0["key"]), title: J.s($0["title"])), options: J.ml($0["items"]).map(PcOption.init)) }
        more = J.b(j["more"])
    }

    /// The same hits with the values of a page that has just changed.
    mutating func take(_ page: OptionPage) {
        guard let at = groups.firstIndex(where: { $0.id == page.key }) else { return }
        let now = page.parts.flatMap(\.options)
        groups[at].options = groups[at].options.map { old in now.first { $0.key == old.key } ?? old }
    }
}
