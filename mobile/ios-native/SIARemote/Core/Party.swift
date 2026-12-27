import Foundation

// The party at a goal of the total playtime (PC v3.0.7+). The PC decides when, the phone only shows it.

/// A goal that is behind. `at`: Unix seconds, 0 = nobody knows. `view`: all, paid or known games.
struct Reached: Identifiable, Equatable {
    var hours = 0.0, name = "", at = 0, total = 0.0, games = 0, view = "all"
    var id: Double { hours }
    init(_ j: JSON) {
        hours = J.d(j["hours"]); name = J.s(j["name"]); at = J.i(j["at"]); total = J.d(j["total"]); games = J.i(j["games"]); view = J.s(j["view"], "all")
    }

    var number: String { "\(Int(hours).formatted()) h" }
    var title: String { name.isEmpty ? number : "\(name) · \(number)" }
    var day: String { at > 0 ? Date(timeIntervalSince1970: Double(at)).formatted(date: .abbreviated, time: .omitted) : "" }
    /// "20,000 h reached on …"
    var line: String { at > 0 ? t("pty_line", title, day) : t("pty_line_old", title) }
    /// "833.3 days", never rounded up.
    var days: String {
        let tenths = Int(hours / 24 * 10 + 1e-6)
        if tenths == 10 { return t("pty_day") }
        return t("pty_days", tenths % 10 == 0 ? (tenths / 10).formatted() : (Double(tenths) / 10).formatted(.number.precision(.fractionLength(1))))
    }
    /// Always the same one for the same goal, and the same as on the PC.
    var joke: String { t("pty_joke_\(Int(hours / 5000) % 3)") }
}

struct Party: Equatable {
    enum Form: String, CaseIterable, Identifiable {
        case wide, square, story
        var id: String { rawValue }
        var size: CGSize {
            switch self {
            case .wide: return CGSize(width: 1920, height: 1080)
            case .square: return CGSize(width: 1080, height: 1080)
            case .story: return CGSize(width: 1080, height: 1920)
            }
        }
    }
    var reached: [Reached] = []
    var animate = true, humor = true, form = Form.wide, look = "auto", name = "", date = true, days = true, games = true
    init(_ j: JSON) {
        let p = J.m(j["picture"])
        reached = J.ml(j["reached"]).map(Reached.init).filter { $0.hours > 0 }
        animate = J.b(j["animate"], true); humor = J.b(j["humor"], true)
        form = Form(rawValue: J.s(p["form"])) ?? .wide; look = J.s(p["look"], "auto"); name = J.s(p["name"])
        date = J.b(p["date"], true); days = J.b(p["days"], true); games = J.b(p["games"], true)
    }

    /// The one that was reached last.
    var newest: Reached? { reached.max { ($0.at, $0.hours) < ($1.at, $1.hours) } }

    /// The newest one, unless it was seen or is older than two weeks.
    func fresh(seen: Int, now: Date = .now) -> Reached? {
        guard let last = newest, last.at > seen, last.at > Int(now.timeIntervalSince1970) - 14 * 86_400 else { return nil }
        return last
    }

    /// Everything that is written on the picture; "" = left out.
    func words(_ g: Reached) -> PartyWords {
        let facts = [date ? g.day : "", games && g.games > 0 ? t("pty_pic_games", g.games.formatted()) : ""].filter { !$0.isEmpty }
        return PartyWords(head: t("pty_pic_total") + (g.view == "all" ? "" : " · " + t("d_rank_\(g.view)")), name: g.name, number: g.number,
                          days: days ? t("pty_pic_days", g.days) : "", joke: humor ? g.joke : "", facts: facts.joined(separator: " · "), who: name)
    }
}

struct PartyWords: Equatable {
    var head = "", name = "", number = "", days = "", joke = "", facts = "", who = ""
    var spoken: String { [head, name, number, days, joke, facts, who].filter { !$0.isEmpty }.joined(separator: ". ") }
}

/// The same dice every time, so that the confetti on a picture stays where it is.
struct SteadyDice: RandomNumberGenerator {
    var state: UInt64
    mutating func next() -> UInt64 { // SplitMix64
        state &+= 0x9E37_79B9_7F4A_7C15
        var z = state
        z = (z ^ (z >> 30)) &* 0xBF58_476D_1CE4_E5B9
        z = (z ^ (z >> 27)) &* 0x94D0_49BB_1331_11EB
        return z ^ (z >> 31)
    }
}
