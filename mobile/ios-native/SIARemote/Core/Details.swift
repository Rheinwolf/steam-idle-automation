import Foundation

// What the detail views show (PC v2.0.5+): `GET /details`, `GET /game`, `GET /achievements`.
// Same rules as Models.swift: every field has a default, unknown fields are ignored.

/// A game in one of the short lists of the statistics.
struct RankedGame: Identifiable, Equatable {
    var appid = 0, name = ""
    var hours = 0.0
    var price: Double?, perHour: Double?
    var id: Int { appid }
    init(_ j: JSON) {
        appid = J.i(j["appid"]); name = J.s(j["name"]); hours = J.d(j["hours"]); price = J.dn(j["price"]); perHour = J.dn(j["per_hour"])
    }
}

struct HourBucket: Identifiable, Equatable {
    var key = "", from = 0.0, count = 0
    var to: Double?
    var id: String { key }
    init(_ j: JSON) { key = J.s(j["key"]); from = J.d(j["from"]); to = J.dn(j["to"]); count = J.i(j["count"]) }

    /// "0", "1–5", "100+": reads the same in every language.
    var label: String {
        if key == "never" { return "0" }
        guard let to else { return "\(Int(from))+" }
        return from <= 0 ? "<\(Int(to))" : "\(Int(from))–\(Int(to))"
    }
}

struct LibraryStats: Equatable {
    var games = 0, played = 0, unplayed = 0
    var hours = 0.0, avgHours = 0.0, medianHours = 0.0, recentHours = 0.0
    var buckets: [HourBucket] = []
    var top: [RankedGame] = [], closest: [RankedGame] = [], worst: [RankedGame] = []
    var achGames = 0, achUnlocked = 0, achTotal = 0, perfect = 0, started = 0, achPercent = 0.0
    var currency = "EUR", priced = 0, atGoal = 0
    var regular = 0.0, currentValue = 0.0, chosen = 0.0, unplayedValue = 0.0
    var lowest: Double?, perHour: Double?

    init() {}
    init(_ j: JSON) {
        games = J.i(j["games"]); played = J.i(j["played"]); unplayed = J.i(j["unplayed"])
        hours = J.d(j["hours"]); avgHours = J.d(j["avg_hours"]); medianHours = J.d(j["median_hours"]); recentHours = J.d(j["recent_hours"])
        buckets = J.ml(j["buckets"]).map(HourBucket.init)
        top = J.ml(j["top"]).map(RankedGame.init); closest = J.ml(j["closest"]).map(RankedGame.init); worst = J.ml(j["worst"]).map(RankedGame.init)
        let a = J.m(j["achievements"]), v = J.m(j["value"])
        achGames = J.i(a["games"]); achUnlocked = J.i(a["unlocked"]); achTotal = J.i(a["total"])
        perfect = J.i(a["perfect"]); started = J.i(a["started"]); achPercent = J.d(a["percent"])
        currency = J.s(v["currency"], "EUR"); priced = J.i(v["priced"]); atGoal = J.i(v["at_goal"])
        regular = J.d(v["regular"]); currentValue = J.d(v["current"]); chosen = J.d(v["chosen"]); unplayedValue = J.d(v["unplayed"])
        lowest = J.dn(v["lowest"]); perHour = J.dn(v["per_hour"])
    }
}

/// The way to the next round number of total hours.
struct RankInfo: Equatable {
    struct Step: Identifiable, Equatable {
        var hours = 0.0, name = "", place = 0, missing = 0.0
        var days: Double?
        var beyond = false
        var id: String { "\(hours)-\(name)" }
        init(_ j: JSON) {
            hours = J.d(j["hours"]); name = J.s(j["name"]); place = J.i(j["place"]); missing = J.d(j["missing"])
            days = J.dn(j["days"]); beyond = J.b(j["beyond"])
        }
    }
    var total = 0.0, perDay = 0.0, reached = 0.0
    /// So many games add an hour per hour to `total` (PC v2.4.9+).
    var running = 0
    /// How many decimals the PC program shows (v2.7.3, up to 20 since v2.7.6).
    var decimals = 2
    /// From the fourth decimal on: hours, minutes, seconds, milliseconds ... `rate` times a second (PC v2.7.6+).
    var split = false, rate = 1
    var steps: [Step] = []

    init() {}
    init(_ j: JSON) {
        total = J.d(j["total_hours"]); perDay = J.d(j["per_day"]); reached = J.d(j["reached"]); running = J.i(j["running"])
        decimals = min(RankDigits.most, max(0, J.i(j["decimals"], 2)))
        split = J.b(j["split"]); rate = min(30, max(1, J.i(j["rate"], 1)))
        steps = J.ml(j["steps"]).map(Step.init)
    }

    /// The total of this very second. Without news from the PC the count stops after ten minutes: nobody knows then.
    func live(since read: Date, now: Date = .now) -> Double {
        total + Double(running) * min(600, max(0, now.timeIntervalSince(read))) / 3600
    }

    /// The big number of this very moment and the line below it for everything finer than a second.
    func exact(since read: Date, now: Date = .now) -> (big: String, fine: String) {
        if decimals <= RankDigits.plain { return (fmtHours2(live(since: read, now: now), decimals), "") }
        let ns = RankDigits.nanoseconds(total, running: running, seconds: min(600, max(0, now.timeIntervalSince(read))))
        if !split { return ((ns / RankDigits.hour).formatted() + (Locale.current.decimalSeparator ?? ".") + RankDigits.fraction(ns, decimals) + " h", "") }
        let s = RankDigits.split(ns, decimals) { running > 0 ? Int.random(in: 0..<1000) : 0 }
        return ("\(s.hours.formatted()) h · \(s.clock)", s.small)
    }

    /// Seconds between two updates of the big number.
    var beat: Double { split && decimals > RankDigits.plain && running > 0 ? 1 / Double(rate) : 1 }

    /// How far it is from the last goal to the next one.
    var share: Double { share(at: total) }
    func share(at total: Double) -> Double {
        guard let next = steps.first(where: { $0.place == 0 }) ?? steps.first, next.hours > reached else { return 0 }
        return min(1, max(0, (total - reached) / (next.hours - reached)))
    }
}

/// Does Steam really count? (the tripwire of the PC program)
struct Tripwire: Equatable {
    var state = "", checked = 0, games = 0, learned = 0
    // PC v2.8.6+: minutes unless it says otherwise
    var wait = 0, missing = 0, cases: [TripwireCase] = [], fixed: [TripwireRepair] = [], unknown: [String] = [], actions: [String] = [], auto = false
    init() {}
    init(_ j: JSON) {
        state = J.s(j["state"]); checked = J.i(j["checked"]); games = J.i(j["games"]); learned = J.i(j["learned_minutes"])
        wait = J.i(j["wait_minutes"]); missing = J.i(j["missing"])
        cases = J.ml(j["cases"]).map(TripwireCase.init); fixed = J.ml(j["fixed"]).map(TripwireRepair.init)
        unknown = (j["unknown"] as? [Any] ?? []).map { J.s($0) }; actions = (j["actions"] as? [Any] ?? []).map { J.s($0) }
        let both = j["auto"] as? JSON ?? [:]
        auto = J.b(both["restart"]) && J.b(both["catch_up"])
    }
    var alarm: Bool { state == "bad" }
}

/// One game whose hours at Steam are wrong (v2.8.6).
struct TripwireCase: Identifiable, Equatable {
    var id = 0, name = "", running = false, app = 0, steam = 0, missing = 0, stopped = 0, why = "", from = 0, to = 0, tries = 0, canFix = false, next = ""
    init(_ j: JSON) {
        id = J.i(j["appid"]); name = J.s(j["name"]); running = J.b(j["running"]); app = J.i(j["app"]); steam = J.i(j["steam"])
        missing = J.i(j["missing"]); stopped = J.i(j["stopped"]); why = J.s(j["why"]); tries = J.i(j["tries"]); canFix = J.b(j["can_fix"]); next = J.s(j["next"])
        if let cut = j["outage"] as? [Any], cut.count == 2 { from = J.i(cut[0]); to = J.i(cut[1]) }
    }
    /// The key of what helps, "" = nothing to do.
    var help: String {
        if !canFix { return "" }
        if next == "gave_up" { return "tw_help_gave_up" }
        if tries > 0 { return "tw_help_tried" }
        if !running { return "tw_help_ended" }
        return next == "auto" ? "tw_help_auto" : "tw_help_you"
    }
}

struct TripwireRepair: Equatable {
    var name = "", minutes = 0, at = 0, restart = false, ok = false
    init(_ j: JSON) { name = J.s(j["name"]); minutes = J.i(j["minutes"]); at = J.i(j["at"]); restart = J.b(j["restart"]); ok = J.b(j["ok"]) }
}

/// "cards" in the details of the PC (v3.0.4): every open trading card in one sweep.
struct TradingCards: Equatable {
    /// state: running, warming or waiting; warm and next in minutes, nil = the PC does not know.
    struct Entry: Identifiable, Equatable {
        var id = 0, name = "", drops = 0, state = "", warm: Int?, next: Int?
        init(_ j: JSON) {
            id = J.i(j["appid"]); name = J.s(j["name"]); drops = J.i(j["drops"]); state = J.s(j["state"])
            warm = J.dn(j["warm"]).map { Int($0) }; next = J.dn(j["next"]).map { Int($0) }
        }
    }
    /// A card that has arrived; `card` is empty when Steam did not say which one.
    struct Came: Equatable {
        var at = 0, name = "", card = "", left = 0
        init(_ j: JSON) { at = J.i(j["at"]); name = J.s(j["name"]); card = J.s(j["card"]); left = J.i(j["left"]) }
    }
    /// The card watch of the PC (v3.3.1). at and next in Unix seconds, 0 = not yet; why: play, schedule, refund, few, stopped or empty; least: cards it waits for.
    struct Watch: Equatable {
        var on = false, at = 0, next = 0, games = 0, drops = 0, why = "", least = 1, onlyNew = false
        init(_ j: JSON) {
            on = J.b(j["on"]); at = J.i(j["at"]); next = J.i(j["next"]); games = J.i(j["games"]); drops = J.i(j["drops"])
            why = J.s(j["why"]); least = max(1, J.i(j["min"])); onlyNew = J.s(j["which"]) == "new"
        }
    }
    var on = false, stopping = false, paused = false, loading = false, loaded = false, ready = false, hold = false, error = ""
    var watch: Watch? // nil: a PC before v3.3.1
    var games: [Entry] = [], count = 0, drops = 0, minutes: Int?, arrived = 0, came: [Came] = []
    init(_ j: JSON) {
        on = J.b(j["on"]); stopping = J.b(j["stopping"]); paused = J.b(j["paused"]); loading = J.b(j["loading"]); loaded = J.b(j["loaded"])
        ready = J.b(j["ready"]); hold = J.b(j["hold"]); error = J.s(j["error"])
        games = J.ml(j["games"]).map(Entry.init); count = J.i(j["count"]); drops = J.i(j["drops"]); minutes = J.dn(j["minutes"]).map { Int($0) }
        arrived = J.i(j["arrived"]); came = J.ml(j["came"]).map(Came.init)
        watch = (j["watch"] as? JSON).map(Watch.init)
    }
    /// The next card comes from this one.
    var now: Entry? {
        games.filter { $0.state == "running" && $0.next != nil }.min { ($0.next ?? 0) < ($1.next ?? 0) } ?? games.first { $0.state != "waiting" }
    }
}

/// "perfect" in the details of the PC (v3.2.0): games that lost their 100 %. All times in Unix seconds.
struct PerfectGames: Equatable {
    /// kind: new (more achievements), gone (reset) or old (open since before the PC began to watch); back and free: 0 = no.
    struct Lost: Identifiable, Equatable {
        var id = 0, name = "", kind = "", before = 0, total = 0, unlocked = 0, at = 0, back = 0, free = 0, muted = false
        init(_ j: JSON) {
            id = J.i(j["appid"]); name = J.s(j["name"]); kind = J.s(j["kind"]); before = J.i(j["before"]); total = J.i(j["total"]); unlocked = J.i(j["unlocked"])
            at = J.i(j["at"]); back = J.i(j["back"]); free = J.i(j["free"]); muted = J.b(j["muted"])
        }
        /// The achievements mode of the PC can still be told to take it.
        var waits: Bool { back == 0 && free == 0 }
    }
    /// good: when Steam answered last.
    var on = false, count = 0, open = 0, good = 0, busy = false, error = "", again = "", waitDays = 0, games: [Lost] = []
    init(_ j: JSON) {
        on = J.b(j["on"]); count = J.i(j["perfect"]); open = J.i(j["open"]); good = J.i(j["good"]); busy = J.b(j["busy"])
        error = J.s(j["error"]); again = J.s(j["again"]); waitDays = J.i(j["wait_days"]); games = J.ml(j["games"]).map(Lost.init)
    }
    /// Until when the PC waits with this game; 0 = it waits for the person.
    func until(_ g: Lost) -> Int { on && again == "wait" && g.kind != "old" ? g.at + waitDays * 86_400 : 0 }
}

struct SteamEvents: Equatable {
    struct Entry: Identifiable, Equatable {
        var kind = "", name = "", start = 0, end = 0, now = false
        var id: String { "\(name)-\(start)" }
        init(_ j: JSON) { kind = J.s(j["kind"]); name = J.s(j["name"]); start = J.i(j["start"]); end = J.i(j["end"]); now = J.b(j["now"]) }
    }
    var mode = "off", running = false, total = 0, earned = 0, ends = 0, checked = 0, error = ""
    var entries: [Entry] = []
    init() {}
    init(_ j: JSON) {
        mode = J.s(j["mode"], "off"); running = J.b(j["running"]); total = J.i(j["items_total"]); earned = J.i(j["items_earned"])
        ends = J.i(j["ends"]); checked = J.i(j["checked"]); error = J.s(j["error"])
        entries = J.ml(j["events"]).map(Entry.init)
    }
}

struct ScheduleInfo: Equatable {
    struct Mode: Equatable { var allowed = true, next = 0 }
    var enabled = false, rules = 0
    var modes: [String: Mode] = [:]
    init() {}
    init(_ j: JSON) {
        enabled = J.b(j["enabled"]); rules = J.i(j["rules"])
        modes = J.m(j["modes"]).mapValues { let m = J.m($0); return Mode(allowed: J.b(m["allowed"], true), next: J.i(m["next"])) }
    }
}

/// The own places on Steam Ladder and the next ones, also far below the named players (PC v2.9.2+).
struct LadderPlaces: Equatable {
    struct Own: Identifiable, Equatable {
        var id = "", place = 0, since = 0
        /// nil = nothing to compare with yet.
        var gain: Int?
        init(_ j: JSON) { id = J.s(j["area"]); place = J.i(j["place"]); since = J.i(j["since"]); gain = J.dn(j["gain"]).map { Int($0) } }
    }
    struct Next: Identifiable, Equatable {
        var id = 0
        var days: Double?
        init(_ j: JSON) { id = J.i(j["place"]); days = J.dn(j["days"]) }
    }
    var area = "", measured = 0
    var own: [Own] = [], next: [Next] = []
    /// The next places of every area (PC v3.0.0+): all of them are here already, nobody has to be asked.
    var areas: [String: LadderPlaces] = [:]
    static let order = ["country", "region", "world"]
    init() {}
    func of(_ area: String) -> LadderPlaces { areas[area] ?? self }
    init(_ j: JSON) {
        area = J.s(j["area"]); measured = J.i(j["measured"])
        own = J.ml(j["ranks"]).map(Own.init); next = J.ml(j["next"]).map(Next.init)
        for (name, one) in J.m(j["areas"]) where Self.order.contains(name) {
            var place = LadderPlaces(J.m(one))
            place.area = name
            areas[name] = place
        }
    }
}

/// The button of Steam Ladder (PC v3.0.0+). The PC asks, the phone only shows it.
struct LadderAsk: Equatable {
    /// `wait`: seconds until it works again, `freshAt`: when Steam Ladder reads the hours again (0 = right away), `error`: how the last look went, `requests` of `most` were sent in the last hour, `rereads`: the button may have the profile read again (off for patrons, PC v4.0.7).
    var busy = false, error = "", wait = 0, freshAt = 0, requests = 0, most = 0, rereads = true
    init(_ j: JSON) { busy = J.b(j["busy"]); error = J.s(j["error"]); wait = J.i(j["wait"]); freshAt = J.i(j["fresh_at"]); requests = J.i(j["requests"]); most = J.i(j["most"]); rereads = j["rereads"] as? Bool ?? true }

    /// Whether a tap works at `now`, when the PC said this at `read`.
    func free(since read: Date, now: Date = .now) -> Bool { now.timeIntervalSince(read) >= Double(wait) }
}

/// "invisible" in the details of the PC (v3.2.9): what the Steam friends see while games idle.
struct Invisible: Equatable {
    /// `phase`: idle, hiding, hidden, back (the old status comes back in `left` seconds), showing or failed (`why`).
    var phase = "idle", status = "", why = "", left = 0
    /// `sure`: Steam has confirmed the status. `skip`: the person wants to be seen until this run is over.
    var on = false, sure = false, skip = false
    init(_ j: JSON) {
        on = J.b(j["on"]); phase = J.s(j["phase"], "idle"); status = J.s(j["status"]); why = J.s(j["why"]); left = J.i(j["left"])
        sure = J.b(j["sure"]); skip = J.b(j["skip"])
    }
    var hidden: Bool { phase == "hidden" || phase == "back" }
    var failed: Bool { phase == "failed" }
    /// Steam shows the odd ones (trade, play) as online too.
    private var name: String { t("iv_s_\(["invisible", "offline", "away", "busy"].contains(status) ? status : "online")") }
    /// One or two sentences for the page.
    var text: String {
        if failed { return why == "stuck" ? t("iv_why_stuck", name) : t("iv_why_\(["unknown", "refused"].contains(why) ? why : "open")") }
        if hidden, !status.isEmpty {
            let first = t("iv_st_hidden", name)
            if phase == "back" { return first + " " + t("iv_st_back", "\(left)") }
            return sure ? first : first + " " + t("iv_unsure")
        }
        if phase != "idle" { return t("iv_st_busy") }
        return t(skip ? "iv_st_skip" : "iv_st_idle")
    }
}

/// What idling costs in electricity (PC v3.0.9+). The PC estimates it, the phone only shows it.
struct PowerCost: Equatable {
    struct Period: Identifiable, Equatable { var id = "", cost = 0.0, kwh = 0.0 }
    static let keys = ["today", "week", "month", "year", "all"]
    /// `main`: the period its owner wants to see first. `around`: 30 days day and night.
    var currency = "EUR", main = "", typical = false, since = 0, watts = 0.0, price = 0.0, around = 0.0
    /// What counts while the PC would be on anyway; nil = never the case.
    var extraWatts: Double?
    /// 1,000 game hours.
    var perThousand: Double?
    var periods: [Period] = []
    init(_ j: JSON) {
        currency = J.s(j["currency"], "EUR"); main = J.s(j["main"]); typical = J.b(j["typical"]); since = J.i(j["since"])
        watts = J.d(j["watts"]); price = J.d(j["price"]); around = J.d(j["around"]); extraWatts = J.dn(j["extra_watts"]); perThousand = J.dn(j["per_thousand"])
        let all = J.m(j["periods"])
        periods = Self.keys.compactMap { key in (all[key] as? JSON).map { Period(id: key, cost: J.d($0["cost"]), kwh: J.d($0["kwh"])) } }
    }
    /// The amount for the headline.
    var first: Period? { periods.first { $0.id == main } ?? periods.first }
}

struct Details: Equatable {
    /// Hidden from the Steam friends? nil = switched off on the PC, or a PC before v3.2.9.
    var invisible: Invisible?
    /// What idling costs in electricity; nil = switched off on the PC, or a PC older than v3.0.9.
    var cost: PowerCost?
    var stats: LibraryStats?
    var rank: RankInfo?
    /// The same for the games that cost money; nil = the PC has no prices or is older than v2.4.9.
    var paidRank: RankInfo?
    /// The same without the games Steam "is learning about"; nil = nothing checked yet or a PC older than v2.7.3.
    var knownRank: RankInfo?
    /// How many games `knownRank` leaves out.
    var learning = 0
    /// What Steam Ladder knows, in hours. Its conditions want a link to steamladder.com wherever this is shown.
    var ladderHours: Double?
    /// When the PC asked it, in Unix seconds.
    var ladderAt = 0
    /// nil = switched off on the PC, or a PC older than v3.0.0.
    var ladderAsk: LadderAsk?
    var places = LadderPlaces()
    var read = Date.now
    var schedule = ScheduleInfo()
    /// nil = a PC older than v3.0.4.
    var cards: TradingCards?
    /// nil = a PC older than v3.2.0.
    var perfect: PerfectGames?
    /// The year the PC looks back on, only around New Year (v2.7.7); else 0.
    var review = 0
    /// The goals that are behind (PC v3.0.7+), nil = none yet.
    var party: Party?
    init() {}
    init(_ j: JSON) {
        stats = (j["stats"] as? JSON).map(LibraryStats.init)
        rank = (j["rank"] as? JSON).map(RankInfo.init)
        paidRank = (J.m(j["rank"])["paid"] as? JSON).map(RankInfo.init)
        let known = J.m(j["rank"])["known"] as? JSON
        knownRank = known.map(RankInfo.init); learning = J.i(known?["left_out"])
        ladderHours = J.dn(J.m(J.m(j["rank"])["ladder"])["hours"])
        ladderAt = J.i(J.m(J.m(j["rank"])["ladder"])["at"])
        ladderAsk = (J.m(j["rank"])["ladder_ask"] as? JSON).map(LadderAsk.init)
        places = LadderPlaces(J.m(J.m(j["rank"])["ladder"]))
        schedule = ScheduleInfo(J.m(j["schedule"])); review = J.i(j["review"])
        party = (j["party"] as? JSON).map { Party($0) }.flatMap { $0.reached.isEmpty ? nil : $0 }
        cards = (j["cards"] as? JSON).map(TradingCards.init)
        perfect = (j["perfect"] as? JSON).map(PerfectGames.init)
        cost = (j["cost"] as? JSON).map(PowerCost.init)
        invisible = (j["invisible"] as? JSON).map { Invisible($0) }.flatMap { $0.on ? $0 : nil }
    }
}

// MARK: - one game

struct GameDetails: Equatable {
    struct Run: Equatable { var elapsed = 0, remaining = 0, unlocked = 0 }
    struct Price: Equatable {
        var currency = "EUR", free = false
        var regular: Double?, current: Double?, lowest: Double?, own: Double?, chosen: Double?, perHour: Double?, targetHours: Double?
    }
    struct Beat: Equatable { var main: Double?, extra: Double?, full: Double?, own: Double? }
    /// One player of the catch-up calculator (v3.0.8), and when they are passed in each case the PC sends.
    struct Rival: Equatable {
        struct Case: Equatable { var id = "", kind = "", days: Double? }
        var name = "", hours = 0.0, cases: [Case] = []
    }

    var appid = 0, name = "", kind = ""
    var hours = 0.0, recentHours = 0.0
    var playtime: Game?, achievements: Game?
    var protected = 0
    var playRun: Run?, achRun: Run?
    var price: Price?, beat: Beat?
    var proton = "", protonReports = 0
    var pace: Double?, rivals: [Rival] = []
    var hidden: Bool?            // PC v3.2.2+; nil = the PC cannot hide games

    init() {}
    init(_ j: JSON) {
        appid = J.i(j["appid"]); name = J.s(j["name"]); kind = J.s(j["kind"]); hours = J.d(j["hours"]); recentHours = J.d(j["recent_hours"])
        hidden = j["hidden"] as? Bool
        func run(_ v: Any?) -> Run? {
            (v as? JSON).map { Run(elapsed: J.i($0["elapsed"]), remaining: J.i($0["remaining"]), unlocked: J.i($0["unlocked_now"])) }
        }
        if let p = j["playtime"] as? JSON { playtime = Game(p); playRun = run(p["run"]) }
        if let a = j["achievements"] as? JSON { achievements = Game(a); achRun = run(a["run"]); protected = J.i(a["protected"]) }
        if let p = j["price"] as? JSON {
            price = Price(currency: J.s(p["currency"], "EUR"), free: J.b(p["free"]), regular: J.dn(p["regular"]), current: J.dn(p["current"]),
                          lowest: J.dn(p["lowest"]), own: J.dn(p["own"]), chosen: J.dn(p["chosen"]), perHour: J.dn(p["per_hour"]),
                          targetHours: J.dn(p["target_hours"]))
        }
        if let b = j["beat"] as? JSON { beat = Beat(main: J.dn(b["main"]), extra: J.dn(b["extra"]), full: J.dn(b["full"]), own: J.dn(b["own"])) }
        let pr = J.m(j["proton"]); proton = J.s(pr["tier"]); protonReports = J.i(pr["reports"])
        let race = J.m(j["chase"]); pace = J.dn(race["pace"])
        rivals = (race["players"] as? [JSON] ?? []).map { p in
            let cases = (p["cases"] as? [JSON] ?? []).map { Rival.Case(id: J.s($0["case"]), kind: J.s($0["kind"]), days: J.dn($0["days"])) }
            return Rival(name: J.s(p["name"]), hours: J.d(p["hours"]), cases: cases.filter {     // the rest comes from a newer PC
                ["still", "same", "nonstop"].contains($0.id) && ($0.days != nil || ["passed", "keeps", "grows", "unknown"].contains($0.kind))
            })
        }
    }
}

struct AchievementItem: Identifiable, Equatable {
    var name = "", display = "", desc = ""
    var hidden = false
    var unlocked: Bool?          // nil = the PC does not know
    var time = 0
    var percent: Double?
    var icon: URL?
    var id: String { name }

    init(_ j: JSON) {
        name = J.s(j["name"]); display = J.s(j["display"], name); desc = J.s(j["desc"]); hidden = J.b(j["hidden"])
        unlocked = (j["unlocked"] is NSNull || j["unlocked"] == nil) ? nil : J.b(j["unlocked"])
        time = J.i(j["time"]); percent = J.dn(j["percent"])
        let locked = J.s(j["icon_locked"])
        icon = URL(string: unlocked == false && !locked.isEmpty ? locked : J.s(j["icon"]))
    }

    /// Worldwide under 10 %: worth a golden frame.
    var rare: Bool { (percent ?? 100) < 10 }
}

struct AchievementList: Equatable { var items: [AchievementItem] = []; var error = "" }

// MARK: - where a tap leads

/// Every card and every row leads to one of these.
enum Route: Hashable {
    case playtime, achievements, free, library, rank, party, tripwire, events, cards, perfect, ping, internet, changelog, voice, hidden
    case game(appid: Int, name: String)
    /// The messenger (v2.5.8): all chats, and one of them.
    case chats, talk(id: String)
    /// The year in review (v2.7.7), open at one of its sheets.
    case review(ReviewSheet)
    /// News of the own games (v3.2.4); `appid` 0 = of all. And one of the posts.
    case news(appid: Int, name: String), post(NewsPost)
    /// What the widgets can do and why one may be empty (v3.1.3).
    case widget
    /// The comparison with friends (v3.2.1), and one of them.
    case friends, friend(FriendRow)
    /// Their achievements (v3.2.6): the ranking, one friend, one game.
    case feats, friendFeats(AchPerson), gameFeats(appid: Int, name: String, with: String)
    /// What the games have cost (v3.3.0).
    case paid
    /// The wishlist and what its games may cost (v3.3.3).
    case wishes
    /// The savegame backups of the PC (v3.3.4).
    case saves
    /// The screenshots of the PC (v3.3.8), and those of one game.
    case shots, shotsOf(game: String, name: String)
    /// Room on full drives (v3.4.0).
    case room
    /// What was really played (v3.4.1).
    case diary
    /// The rarest achievements of the whole library (v3.4.3).
    case trophies
    /// What still waits to be played (v3.4.4).
    case pile
    /// What Steam loads and has loaded (v3.4.6).
    case downloads
    /// What can no longer be bought (v3.4.7).
    case gone
    /// The DLCs of the own games (v3.4.9).
    case addons
    /// Steam's launch options (v3.5.0).
    case launch
    /// How many people are playing the own games (v3.5.2).
    case players
    /// The whole ranking of Steam Ladder (v4.0.7).
    case ladder
    /// What several friends can play together (v3.6.7).
    case night
    /// The savegames in the Steam Cloud (v3.5.3).
    case cloud
    /// The own notes about the games (v3.5.5).
    case jotter
    /// The mods from the Steam Workshop (v3.5.9).
    case mods
    /// The games from other shops (v3.5.6).
    case shops
    /// The programs that start with the games (v3.5.8).
    case companions
    /// The Steam level and the cheapest way to the next one (v3.3.5).
    case level
    /// Does Steam still answer the PC as expected (v3.3.7)?
    case steamcheck
    /// Missing trading cards (v3.2.7), and the cards of one set.
    case buy, buySet(key: String, name: String)

    /// `steamidle://game/440`, `steamidle://playtime`: used by widgets, the Live Activity and Shortcuts.
    init?(url: URL) {
        guard url.scheme == "steamidle", let host = url.host() else { return nil }
        switch host {
        case "playtime": self = .playtime
        case "achievements": self = .achievements
        case "free": self = .free
        case "library": self = .library
        case "rank": self = .rank
        case "party": self = .party
        case "tripwire": self = .tripwire
        case "events": self = .events
        case "cards": self = .cards
        case "perfect": self = .perfect
        case "ping": self = .ping
        case "internet": self = .internet
        case "changelog": self = .changelog
        case "voice": self = .voice
        case "hidden": self = .hidden
        case "chats": self = .chats
        case "widget": self = .widget
        case "friends": self = .friends
        case "feats": self = .feats
        case "paid": self = .paid
        case "wishes": self = .wishes
        case "saves": self = .saves
        case "shots": self = .shots
        case "shotsof":
            guard ShotAsk.valid(url.lastPathComponent) else { return nil }
            self = .shotsOf(game: url.lastPathComponent, name: "")
        case "room": self = .room
        case "diary": self = .diary
        case "trophies": self = .trophies
        case "pile": self = .pile
        case "downloads": self = .downloads
        case "gone": self = .gone
        case "addons": self = .addons
        case "launch": self = .launch
        case "players": self = .players
        case "ladder": self = .ladder
        case "night": self = .night
        case "cloud": self = .cloud
        case "jotter": self = .jotter
        case "shops": self = .shops
        case "companions": self = .companions
        case "mods": self = .mods
        case "level": self = .level
        case "steamcheck": self = .steamcheck
        case "buy": self = .buy
        case "buyset":
            let key = url.lastPathComponent
            guard key.range(of: #"\A[0-9]{1,10}f?\z"#, options: .regularExpression) != nil else { return nil }
            self = .buySet(key: key, name: "")
        case "gamefeats":
            guard let id = Int(url.lastPathComponent), id > 0 else { return nil }
            self = .gameFeats(appid: id, name: "", with: "")
        #if DEBUG
        case "friend": self = .friend(FriendRow(["id": "toast", "name": "Captain Toast", "state": "ok", "place": 1, "minutes": 14495, "recent": 4831, "games": 10, "shared": 10, "ahead": 6180])) // only for the pictures of the simulator: a friend of the demo
        case "friendfeats": self = .friendFeats(AchPerson(["id": "toast", "name": "Captain Toast", "state": "ok", "place": 1, "unlocked": 171, "perfect": 0, "average": 61.4, "started": 8, "shared": 10, "ahead": 22])) // the same
        #endif
        case "news": self = .news(appid: Int(url.lastPathComponent) ?? 0, name: "")
        case "review": self = .review(ReviewSheet(rawValue: url.lastPathComponent) ?? .cover)
        case "talk":
            let id = url.lastPathComponent
            guard !id.isEmpty, id != "/" else { return nil }
            self = .talk(id: id)
        case "game":
            guard let id = Int(url.lastPathComponent), id > 0 else { return nil }
            self = .game(appid: id, name: "")
        default: return nil
        }
    }

    var url: URL {
        switch self {
        case .game(let id, _): return URL(string: "steamidle://game/\(id)")!
        case .news(let id, _): return URL(string: "steamidle://news/\(id)")!
        case .post(let p): return URL(string: "steamidle://news/\(p.appid)")!
        case .review(let sheet): return URL(string: "steamidle://review/\(sheet.rawValue)")!
        case .talk(let id): return URL(string: "steamidle://talk/\(id.addingPercentEncoding(withAllowedCharacters: .alphanumerics) ?? "")")!
        case .friend: return URL(string: "steamidle://friends")! // names of other people stay out of links
        case .buySet(let key, _): return URL(string: "steamidle://buyset/\(key)") ?? Route.buy.url
        case .shotsOf(let game, _): return ShotAsk.valid(game) ? URL(string: "steamidle://shotsof/\(game)")! : Route.shots.url
        case .friendFeats: return URL(string: "steamidle://feats")!
        case .gameFeats(let id, _, _): return URL(string: "steamidle://gamefeats/\(id)")!
        default: return URL(string: "steamidle://\(self)")!
        }
    }
}
