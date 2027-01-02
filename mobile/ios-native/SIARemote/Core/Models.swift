import Foundation

/// Data of the phone remote API v1 (docs/REMOTE_API.md). Every field has a default and
/// unknown fields are ignored, because the PC may add fields at any time inside API 1.
typealias JSON = [String: Any]

enum J {
    /// `is Bool` is also true for the plain numbers 0 and 1 of a JSON answer, so the kind of the NSNumber decides (v2.7.6).
    private static func number(_ v: Any?) -> NSNumber? {
        guard let n = v as? NSNumber, CFGetTypeID(n) != CFBooleanGetTypeID() else { return nil }
        return n
    }
    static func i(_ v: Any?, _ d: Int = 0) -> Int {
        if let n = number(v) { return n.intValue }
        if let s = v as? String { return Int(s) ?? d }
        return d
    }
    static func d(_ v: Any?, _ def: Double = 0) -> Double {
        if let n = number(v) { return n.doubleValue }
        if let s = v as? String { return Double(s) ?? def }
        return def
    }
    static func dn(_ v: Any?) -> Double? { number(v)?.doubleValue }
    static func s(_ v: Any?, _ d: String = "") -> String {
        guard let v, !(v is NSNull) else { return d }
        if let s = v as? String { return s }
        return "\(v)"
    }
    static func b(_ v: Any?, _ d: Bool = false) -> Bool {
        if let n = v as? NSNumber, CFGetTypeID(n) == CFBooleanGetTypeID() { return n.boolValue }
        if let b = v as? Bool { return b }
        return d
    }
    static func m(_ v: Any?) -> JSON { v as? JSON ?? [:] }
    static func ml(_ v: Any?) -> [JSON] { (v as? [Any])?.compactMap { $0 as? JSON } ?? [] }
}

/// One paired PC, as stored on the phone (same JSON as the Flutter app until 1.3.7, so its pairings move over).
struct PC: Codable, Equatable, Identifiable {
    var id: String
    var host: String
    var port: Int
    var token: String
    var name: String
    var app: String = ""
    /// "Windows 11", "Ubuntu 24.04", … (sent by the PC since v2.4.1).
    var os: String = ""
    var version: String = ""
    var notify: Bool = true
    var lastSeq: Int = -1
    /// Pinned SHA-256 fingerprint of the PC's certificate (hex); empty = plain HTTP.
    var fp: String = ""
    /// Pairing secret: lets the phone check a renewed certificate without a new QR code.
    var secret: String = ""
    var offlineAlarm: Bool = true
    var offlineMinutes: Int = 30
    var lastOkMs: Int = 0
    var offlineAlerted: Bool = false
    /// The way to this PC on the road, learned from it at home (v2.1.6); nil = none.
    var relay: RelayWay?
    /// The secret only this phone knows; the PC gets it once and then lets this phone in by it (v2.5.7).
    var key: String = ""
    /// The number the PC gave this phone; empty = it still signs with the shared pairing secret.
    var phone: String = ""
    /// Somebody signed this phone off.
    var gone: Bool = false
    /// Which way on the road [relay] stands for, as the PC names it.
    var road: String = ""
    /// Name, model, iOS and app version as the PC heard them last (v2.7.3).
    var told: String = ""

    init(id: String, host: String, port: Int, token: String, name: String? = nil) {
        self.id = id; self.host = host; self.port = port; self.token = token; self.name = name ?? host
    }

    enum CodingKeys: String, CodingKey {
        case id, host, port, token, name, app, os, version, notify, lastSeq, fp, secret, offlineAlarm, offlineMinutes, lastOkMs, offlineAlerted, relay, key, phone, gone, road, told
    }

    init(from decoder: Decoder) throws {
        let c = try decoder.container(keyedBy: CodingKeys.self)
        id = (try? c.decode(String.self, forKey: .id)) ?? UUID().uuidString
        host = (try? c.decode(String.self, forKey: .host)) ?? ""
        port = (try? c.decode(Int.self, forKey: .port)) ?? 8765
        token = (try? c.decode(String.self, forKey: .token)) ?? ""
        name = (try? c.decode(String.self, forKey: .name)) ?? host
        app = (try? c.decode(String.self, forKey: .app)) ?? ""
        os = (try? c.decode(String.self, forKey: .os)) ?? ""
        version = (try? c.decode(String.self, forKey: .version)) ?? ""
        notify = (try? c.decode(Bool.self, forKey: .notify)) ?? true
        lastSeq = (try? c.decode(Int.self, forKey: .lastSeq)) ?? -1
        fp = (try? c.decode(String.self, forKey: .fp)) ?? ""
        secret = (try? c.decode(String.self, forKey: .secret)) ?? ""
        offlineAlarm = (try? c.decode(Bool.self, forKey: .offlineAlarm)) ?? true
        offlineMinutes = min(24 * 60, max(15, (try? c.decode(Int.self, forKey: .offlineMinutes)) ?? 30))
        lastOkMs = (try? c.decode(Int.self, forKey: .lastOkMs)) ?? 0
        offlineAlerted = (try? c.decode(Bool.self, forKey: .offlineAlerted)) ?? false
        relay = try? c.decode(RelayWay.self, forKey: .relay)
        key = (try? c.decode(String.self, forKey: .key)) ?? ""
        phone = (try? c.decode(String.self, forKey: .phone)) ?? ""
        gone = (try? c.decode(Bool.self, forKey: .gone)) ?? false
        road = (try? c.decode(String.self, forKey: .road)) ?? ""
        told = (try? c.decode(String.self, forKey: .told)) ?? ""
    }

    var encrypted: Bool { !fp.isEmpty }
    /// The PC knows this phone by its own key.
    var own: Bool { !phone.isEmpty && !key.isEmpty }
    /// What the one-time codes and the letters are made with.
    var sign: String { own ? key : secret }
    var watched: Bool { notify && !gone }
    var baseURL: String { "\(encrypted ? "https" : "http")://\(host.contains(":") ? "[\(host)]" : host):\(port)" }
    var programLabel: String {
        app.isEmpty && os.isEmpty ? "" : t("app_desktop") + (os.isEmpty ? "" : " (\(os))")
    }
}

struct Ping {
    var app = "", version = "", name = ""
    var api = 1
    var tls = false
    var capabilities: Set<String> = []

    /// The PC can send push messages through ntfy (an old PC cannot).
    var canPush: Bool { capabilities.contains("push") }
    /// The PC sends a test the way all news go (v2.3.7+).
    var canNotifyTest: Bool { capabilities.contains("action:notify_test") }
    /// Every phone has a key and rights of its own (v2.5.7+).
    var canPhones: Bool { capabilities.contains("phones") }
    /// The settings of the program (PC v2.9.8+).
    var canSettings: Bool { capabilities.contains("settings") }
    /// The PC understands sentences (v3.1.1+).
    var canVoice: Bool { capabilities.contains("voice") }
    /// The messenger is switched on there (v2.5.8+).
    var canChat: Bool { capabilities.contains("chat") }
    /// The PC can be reached on the road (v2.1.6+).
    var canRelay: Bool { capabilities.contains("relay") }
    /// The PC answers `details`, `game` and `achievements` (v2.0.5+).
    var canDetails: Bool { capabilities.contains("details") }
    /// The PC hands out its year in review (v2.7.7+).
    var canReview: Bool { capabilities.contains("review") }
    /// The PC compares the hours with those of the friends (v3.2.1+).
    var canFriends: Bool { capabilities.contains("friends") }
    /// What was paid for the games (PC v3.3.0+).
    var canPaid: Bool { capabilities.contains("paid") }
    /// The wishlist with its prices (PC v3.3.3+).
    var canWishes: Bool { capabilities.contains("wishes") }
    /// The savegame backups (PC v3.3.4+).
    var canSaves: Bool { capabilities.contains("saves") }
    /// Room on full drives (PC v3.4.0+).
    var canRoom: Bool { capabilities.contains("room") }
    /// What was really played (PC v3.4.1+).
    var canDiary: Bool { capabilities.contains("diary") }
    /// The rarest achievements (PC v3.4.3+).
    var canTrophies: Bool { capabilities.contains("trophies") }
    /// What still waits to be played (PC v3.4.4+).
    var canPile: Bool { capabilities.contains("pile") }
    /// What Steam loads and has loaded (PC v3.4.6+).
    var canDownloads: Bool { capabilities.contains("downloads") }
    /// What can no longer be bought (PC v3.4.7+).
    var canGone: Bool { capabilities.contains("gone") }
    /// The DLCs of the own games (PC v3.4.9+).
    var canAddons: Bool { capabilities.contains("addons") }
    /// Steam's launch options (PC v3.5.0+).
    var canLaunch: Bool { capabilities.contains("launch") }
    /// The own notes about the games (PC v3.5.5+).
    var canJotter: Bool { capabilities.contains("jotter") }
    /// The mods from the Steam Workshop (PC v3.5.9+).
    var canMods: Bool { capabilities.contains("mods") }
    /// The games from other shops (PC v3.5.6+).
    var canShops: Bool { capabilities.contains("shops") }
    /// The programs that start with the games (PC v3.5.8+).
    var canCompanions: Bool { capabilities.contains("companions") }
    /// How many people are playing the own games (PC v3.5.2+).
    var canLadder: Bool { capabilities.contains("ladder") }
    var canPlayers: Bool { capabilities.contains("players") }
    /// The savegames in the Steam Cloud (PC v3.5.3+).
    var canCloud: Bool { capabilities.contains("cloud") }
    /// The screenshots and copies of them (PC v3.3.8+).
    var canShots: Bool { capabilities.contains("shots") }
    /// The Steam level (PC v3.3.5+).
    var canLevel: Bool { capabilities.contains("level") }
    /// The Steam check (PC v3.3.7+).
    var canCheck: Bool { capabilities.contains("steamcheck") }
    /// The same as `canFriends` for the achievements (v3.2.6+).
    var canFriendAch: Bool { capabilities.contains("friend_ach") }
    /// What several friends can play together (v3.6.7+).
    var canNight: Bool { capabilities.contains("night") }
    /// The PC puts missing trading cards together (v3.2.7+).
    var canBuy: Bool { capabilities.contains("buy") }
    /// The PC collects the news of the own games (v3.2.4+).
    var canNews: Bool { capabilities.contains("news") }
    /// The PC keeps a history of the pings and measures the way to the phone (v2.3.3+).
    var canPings: Bool { capabilities.contains("pings") }
    /// The PC keeps a history of its outages and tells its addresses (v2.8.5+).
    var canNet: Bool { capabilities.contains("net") }

    /// Buttons are shown only for actions the PC announces (empty list = old PC, show all).
    func can(_ action: String) -> Bool { capabilities.isEmpty || capabilities.contains("action:\(action)") }

    init() {}
    init(_ j: JSON) {
        app = J.s(j["app"]); version = J.s(j["version"]); api = J.i(j["api"], 1); name = J.s(j["name"]); tls = J.b(j["tls"])
        capabilities = Set(((j["capabilities"] as? [Any]) ?? []).map { "\($0)" })
    }
}

/// Answer of `GET /api/v1/push` (PC v1.8.8+). `topic` is empty when the line is not encrypted.
struct PushInfo: Equatable {
    static let defaultServer = "https://ntfy.sh"
    static let appStore = URL(string: "https://apps.apple.com/us/app/ntfy/id1625396347")!
    var enabled = false
    var topic = "", server = "", state = "", error = ""
    var whenTo: WhenTo? = nil

    init() {}
    init(_ j: JSON) {
        enabled = J.b(j["enabled"]); topic = J.s(j["topic"]); server = J.s(j["server"])
        state = J.s(j["state"]); error = J.s(j["error"])
        if let w = j["when"] as? JSON { whenTo = WhenTo(w) }
    }
}

/// One by one or combined: the PC (v2.9.6+) collects for all its phones.
struct WhenTo: Equatable {
    var way: String, quiet: Int, most: Int, every: Int, hour: Int
    /// The same for new versions of the program, "" = an older PC (v4.0.2).
    var versions: String, versionHours: Int, versionHour: Int

    init(_ j: JSON) {
        way = J.s(j["way"], "calm"); quiet = J.i(j["quiet_minutes"]); most = J.i(j["max_minutes"])
        every = J.i(j["every_minutes"]); hour = J.i(j["hour"])
        versions = J.s(j["ver_way"]); versionHours = J.i(j["ver_hours"]); versionHour = J.i(j["ver_hour"])
    }
}

/// Answer of `GET /api/v1/steam_login` (PC v2.0.3+). `url` is nil until Steam has answered and when the line is not encrypted.
struct LoginInfo: Equatable {
    var login = "", state = "idle", device = "", text = ""
    var url: URL? = nil
    /// v3.7.3: the PC shows the code on its own screen. Steam only takes a code scanned from a screen, never a tapped link.
    var screen = false
    var busy: Bool { !["idle", "done", "failed"].contains(state) }

    init() {}
    init(_ j: JSON) {
        login = J.s(j["login"]); state = J.s(j["state"], "idle"); device = J.s(j["device"]); text = J.s(j["text"]); screen = J.b(j["screen"])
        let link = J.s(j["url"])
        // only ever Steam's own sign-in
        if link.range(of: #"\Ahttps://s\.team/q/[0-9]{1,4}/[0-9]{1,20}\z"#, options: .regularExpression) != nil { url = URL(string: link) }
    }
}

/// What this phone may do. The PC checks it at every request; this only hides what would be refused.
struct Me: Equatable {
    var id = "", role = "", road = "-"
    var login = true, friends = false, friendAch = false, paid = false, wishes = false, saves = false, level = false, check = false, shots = false, room = false, diary = false, trophies = false, pile = false, downloads = false, gone = false, addons = false, launch = false, players = false, cloud = false, jotter = false, shops = false, companions = false, mods = false, night = false

    init(_ j: JSON) {
        id = J.s(j["id"]); role = J.s(j["role"]); login = J.b(j["login"], true); friends = J.b(j["friends"]); friendAch = J.b(j["friend_ach"]); paid = J.b(j["paid"]); wishes = J.b(j["wishes"]); saves = J.b(j["saves"]); level = J.b(j["level"]); check = J.b(j["steam_check"]); shots = J.b(j["shots"]); room = J.b(j["room"]); diary = J.b(j["diary"]); trophies = J.b(j["trophies"]); pile = J.b(j["pile"]); downloads = J.b(j["downloads"]); gone = J.b(j["gone"]); addons = J.b(j["addons"]); launch = J.b(j["launch"]); players = J.b(j["players"]); cloud = J.b(j["cloud"]); jotter = J.b(j["jotter"]); shops = J.b(j["shops"]); companions = J.b(j["companions"]); mods = J.b(j["mods"]); night = J.b(j["night"])
        let way = J.s(j["road"]); road = way.isEmpty ? "-" : way
    }
    var admin: Bool { role == "admin" }
    func may(_ action: String) -> Bool { role != "read" && (login || !action.hasPrefix("steam_login")) }
}

/// A paired phone, as an admin phone sees it.
struct Paired: Identifiable, Equatable {
    var id = "", name = "", facts = "", role = "", seen = 0, way = ""

    init(_ j: JSON) {
        id = J.s(j["id"]); name = J.s(j["name"]); role = J.s(j["role"]); seen = J.i(j["seen"]); way = J.s(j["way"])
        let model = J.s(j["model"]), app = J.s(j["app"])
        facts = [model == name ? "" : model, J.s(j["os"]), app.isEmpty ? "" : "v\(app)"].filter { !$0.isEmpty }.joined(separator: " · ")
    }
}

/// The QR code with which an admin phone lets another one in (v2.8.8); `link` is empty while there is none, `why` says why there can be none.
struct Invitation: Equatable {
    var why = "", link = "", role = "control", until = 0, left = 0, minutes = 10, count = 1

    init(_ j: JSON) {
        why = J.s(j["why"]); link = J.s(j["link"]); role = J.s(j["role"]) == "read" ? "read" : "control"
        until = J.i(j["until"]); left = J.i(j["left"]); minutes = max(1, J.i(j["minutes"])); count = max(1, J.i(j["count"]))
    }

    /// Somebody can still come in with it.
    var waiting: Bool { !link.isEmpty && left > 0 }
}

/// `shared`: everybody who comes in with the shared pairing code, nil while nobody does. `invite`: nil on a PC before v2.8.8.
struct Fleet: Equatable {
    var phones: [Paired], shared: Paired?, invite: Invitation?

    init(_ j: JSON) {
        phones = J.ml(j["phones"]).map(Paired.init)
        let all = Paired(J.m(j["shared"]))
        shared = all.seen > 0 ? all : nil
        invite = j["invite"] is JSON ? Invitation(J.m(j["invite"])) : nil
    }
}

struct Library { var total = 0; var loading = false; var source = "" }

struct Playtime {
    var running = false, standby = false
    var slots = 0, active = 0, open = 0, done = 0, total = 0
    var progress = 0.0
    var eta = "", etaSub = ""
    /// With everything Free Packages still brings (v3.7.2); empty while nothing is to come and on an older PC.
    var etaAll = "", etaAllSub = "", coming = 0, progressAll = 0.0
    /// Why a running mode waits: own_play, other_device, schedule, steam, cards, downloads or "".
    var paused = ""
}

struct Achievements {
    var running = false, standby = false
    var slots = 0, active = 0, openGames = 0, unlocked = 0, total = 0
    var eta = "", etaSub = "", paused = ""
    var progress: Double { total > 0 ? Double(unlocked) / Double(total) : 0 }
}

struct Free {
    var running = false, available = true
    var waiting = 0, claimed = 0, skipped = 0, total = 0, claimedSession = 0
    var pauseReason = ""
    var pauseUntil: Int? = nil
    /// v2.0.3: "" (older PC), off, ok, none, needed or running.
    var login = ""
    /// v3.7.3: when a sign-in ends that can no longer renew itself (seconds since 1970); 0 = all is well.
    var loginEnds = 0
    /// Full hours until then, at least 1; 0 = nothing to warn about.
    func endsIn(_ now: Date = .now) -> Int {
        let left = Double(loginEnds) - now.timeIntervalSince1970
        return loginEnds > 0 && left > 0 && login == "ok" ? max(1, Int((left / 3600).rounded())) : 0
    }
}

/// One row of a list: a playtime/achievements game or a free package.
struct Game: Identifiable, Equatable {
    var appid: Int
    var name: String
    var mode = "", state = "", detail = ""
    var hours: Double? = nil, targetHours: Double? = nil
    var progress = 0.0
    var achUnlocked = 0, achTotal = -1, subid = 0

    var id: String { "\(appid)-\(subid)-\(mode)" }
    var headerURL: URL? { Demo.isDemo(appid) ? nil : URL(string: "https://cdn.cloudflare.steamstatic.com/steam/apps/\(appid)/header.jpg") }
    var capsuleURL: URL? { Demo.isDemo(appid) ? nil : URL(string: "https://cdn.cloudflare.steamstatic.com/steam/apps/\(appid)/capsule_184x69.jpg") }
    var route: Route { .game(appid: appid, name: name) }

    init(appid: Int, name: String) { self.appid = appid; self.name = name }
    init(_ j: JSON) {
        appid = J.i(j["appid"]); name = J.s(j["name"], "\(J.i(j["appid"]))"); mode = J.s(j["mode"]); state = J.s(j["state"])
        hours = J.dn(j["hours"]); targetHours = J.dn(j["target_hours"]); progress = J.d(j["progress"])
        achUnlocked = J.i(j["ach_unlocked"]); achTotal = J.i(j["ach_total"], -1); subid = J.i(j["subid"]); detail = J.s(j["detail"])
    }
}

/// One line of the check list after an outage: `mark` is ok, waiting, missing, unsure or info, `key` the name of its text.
struct NetLine: Equatable { var mark = "", key = "", count = 0 }

/// What came of an outage of the PC's internet (PC v2.5.1+): how long it was gone and what arrived at Steam.
/// The PC words it with the names of the texts, the phone only translates.
struct NetReport: Identifiable, Equatable {
    var id = 0, start = 0, end = 0, seconds = 0
    var done = false
    var verdict = "", title = "", sub = ""
    var lines: [NetLine] = []

    init(_ j: JSON) {
        id = J.i(j["id"]); start = J.i(j["start"]); end = J.i(j["end"]); seconds = J.i(j["seconds"]); done = J.s(j["state"]) == "done"
        verdict = J.s(j["verdict"]); title = J.s(j["title"]); sub = J.s(j["sub"])
        lines = ((j["lines"] as? [Any]) ?? []).compactMap { $0 as? [Any] }.filter { $0.count >= 3 }
            .map { NetLine(mark: J.s($0[0]), key: J.s($0[1]), count: J.i($0[2])) }
    }
}

/// `state`: off, online, offline or checking. `board`: the user wants to see the report over the app once.
struct Net: Equatable {
    var state = "", seconds = 0, board = true
    var report: NetReport?

    init(_ j: JSON) {
        state = J.s(j["state"]); seconds = J.i(j["seconds"]); board = J.b(j["board"], true); report = (j["report"] as? JSON).map(NetReport.init)
    }
}

struct Status {
    var app = "", os = "", version = "", host = ""
    var time = 0
    var library = Library()
    var playtime = Playtime()
    var achievements = Achievements()
    var free = Free()
    var active: [Game] = []
    var tripwire: Tripwire?      // PC v1.9.4+
    var events: SteamEvents?     // PC v1.6.2+, not in server mode
    var net: Net?                // PC v2.5.1+
    var me: Me?                  // PC v2.5.7+
    var boom: Boom?              // PC v2.6.6+
    var sale: Sale?              // PC v3.2.5+, only while one runs
    var lists: JSON = [:]        // PC v3.0.3+: the filter each list begins with
    var hidden = 0               // PC v3.2.2+: games the PC leaves out of its lists

    /// The filter this list begins with, as set on the PC.
    func startFilter(_ l: GameList) -> String {
        let f = J.s(lists[l.rawValue])
        return l.filters.contains(f) ? f : "all"
    }

    init() {}
    init(_ j: JSON) {
        app = J.s(j["app"]); os = J.s(j["os"]); version = J.s(j["version"]); host = J.s(j["host"]); time = J.i(j["time"])
        let lib = J.m(j["library"]), pt = J.m(j["playtime"]), ach = J.m(j["achievements"]), fr = J.m(j["free"])
        library = Library(total: J.i(lib["total"]), loading: J.b(lib["loading"]), source: J.s(lib["source"]))
        playtime = Playtime(running: J.b(pt["running"]), standby: J.b(pt["standby"]), slots: J.i(pt["slots"]), active: J.i(pt["active"]),
                            open: J.i(pt["open"]), done: J.i(pt["done"]), total: J.i(pt["total"]), progress: J.d(pt["progress"]),
                            eta: J.s(pt["eta"]), etaSub: J.s(pt["eta_sub"]),
                            etaAll: J.s(pt["eta_all"]), etaAllSub: J.s(pt["eta_all_sub"]), coming: J.i(pt["coming"]), progressAll: J.d(pt["progress_all"]), paused: J.s(pt["paused"]))
        achievements = Achievements(running: J.b(ach["running"]), standby: J.b(ach["standby"]), slots: J.i(ach["slots"]),
                                    active: J.i(ach["active"]), openGames: J.i(ach["open_games"]), unlocked: J.i(ach["unlocked"]),
                                    total: J.i(ach["total"]), eta: J.s(ach["eta"]), etaSub: J.s(ach["eta_sub"]), paused: J.s(ach["paused"]))
        free = Free(running: J.b(fr["running"]), available: J.b(fr["available"], true), waiting: J.i(fr["waiting"]),
                    claimed: J.i(fr["claimed"]), skipped: J.i(fr["skipped"]), total: J.i(fr["total"]),
                    claimedSession: J.i(fr["claimed_session"]), pauseReason: J.s(fr["pause_reason"]),
                    pauseUntil: (fr["pause_until"] as? NSNumber)?.intValue, login: J.s(fr["login"]), loginEnds: J.i(fr["login_ends"]))
        active = J.ml(j["active"]).map(Game.init)
        lists = J.m(j["lists"]); hidden = J.i(j["hidden"])
        tripwire = (j["tripwire"] as? JSON).map(Tripwire.init)
        events = (j["steam_events"] as? JSON).map(SteamEvents.init)
        net = (j["net"] as? JSON).map(Net.init)
        me = (j["me"] as? JSON).map(Me.init)
        boom = (j["boom"] as? JSON).map(Boom.init)
        sale = (j["sale"] as? JSON).map(Sale.init)
    }
}

/// v3.2.5: the PC is listing the inventory on the market, piece by piece. `why`: pause, rest, full, held or "" while one goes out.
/// `open`: listings that still wait for the owner's confirmation in the Steam app, nil = not counted; from `limit` on the PC waits. Seconds: `next`, `left`, `pause`.
struct Sale: Equatable {
    var done = 0, total = 0, held = false, why = "", next = 0, left = 0, open: Int?, limit = 0, pause = 10.0

    /// What minus and plus go through; every other number is set on the settings page.
    static let steps = [2, 5, 10, 15, 20, 30, 45, 60, 90, 120, 180, 300, 600]
    var slower: Int? { Sale.steps.first { Double($0) > pause } }
    var faster: Int? { Sale.steps.last { Double($0) < pause } }

    init(_ j: JSON) {
        done = J.i(j["done"]); total = J.i(j["total"]); held = J.b(j["held"]); why = J.s(j["why"]); next = J.i(j["next"]); left = J.i(j["left"])
        open = (j["open"] as? NSNumber)?.intValue; limit = J.i(j["limit"]); pause = (j["pause"] as? NSNumber)?.doubleValue ?? 10
    }
}

/// v2.6.6: the self-destruct mode of the PC. `phase` is "", clearing, running or stopping.
struct Boom: Equatable {
    /// What the PC's crash log still knows about the last time.
    struct Crash: Equatable {
        var crashed = false, rebooted = false, began = "", seconds = 0, peak = 0, total = 0, last = "", freeMB = -1
        init(_ j: JSON) {
            crashed = J.b(j["crashed"]); rebooted = J.b(j["rebooted"]); began = J.s(j["began"]); seconds = J.i(j["seconds"]); peak = J.i(j["peak"])
            total = J.i(j["total"]); last = J.s(j["last"]); freeMB = J.i(j["ram_free_mb"], -1)
        }
    }

    var phase = "", ready = false, count = 0, running = 0, failed = 0, freeMB = -1
    var phone = true             // may a phone start it? PC v3.0.2+, before that it always could
    var before: Crash?
    var on: Bool { !phase.isEmpty }

    init(_ j: JSON) {
        phase = J.s(j["phase"]); ready = J.b(j["ready"]); count = J.i(j["count"]); running = J.i(j["running"]); failed = J.i(j["failed"])
        freeMB = J.i(j["ram_free_mb"], -1); phone = j["phone"] == nil || J.b(j["phone"]); before = (j["before"] as? JSON).map(Crash.init)
    }
}

/// The PC's answer to "arm": a key that works only after `seconds` and is forgotten `open` seconds later.
struct Armed: Identifiable, Equatable {
    var token = "", seconds = 120, open = 600, count = 0, needMB = 0, freeMB = -1, totalMB = -1
    var what = "", real = 0         // PC v3.0.2+: idle, real or both; so many games really start
    var at: ContinuousClock.Instant // this phone's own clock, it also runs while the phone sleeps
    var id: String { token }

    init(_ j: JSON, at: ContinuousClock.Instant = .now) {
        token = J.s(j["token"]); seconds = max(120, J.i(j["seconds"], 120)); open = J.i(j["open"], 600); count = J.i(j["count"])
        needMB = J.i(j["need_mb"]); freeMB = J.i(j["ram_free_mb"], -1); totalMB = J.i(j["ram_total_mb"], -1)
        what = J.s(j["what"]); real = J.i(j["real"]); self.at = at
    }

    /// Seconds until "Start" works, rounded up.
    func left(_ now: ContinuousClock.Instant = .now) -> Int { min(seconds, max(0, Int((Double(seconds) - (now - at) / .seconds(1)).rounded(.up)))) }
    func over(_ now: ContinuousClock.Instant = .now) -> Bool { now - at > .seconds(seconds + open) }
}

struct GamePage { var total: Int; var offset: Int; var items: [Game] }

struct RemoteEvent {
    var seq = 0, time = 0, appid = 0, count = 0
    var kind = "", name = "", mode = ""
    var text = ""  // a ready-made message of the PC program (kind "notice"), in its language
    var names: [String] = []  // several packages or games in one event (PC v2.9.6+)
    var test = false  // asked for by the user
    var single = false  // wanted as a message of its own
    init(_ j: JSON) {
        text = J.s(j["text"])
        seq = J.i(j["seq"]); time = J.i(j["time"]); kind = J.s(j["kind"]); appid = J.i(j["appid"])
        name = J.s(j["name"]); mode = J.s(j["mode"]); count = J.i(j["count"])
        test = J.b(j["test"]); single = J.b(j["single"])
        names = ((j["names"] as? [Any]) ?? []).map { J.s($0) }.filter { !$0.isEmpty }
    }
}

/// `single`: the user wants every message on its own.
struct EventPage { var seq: Int; var events: [RemoteEvent]; var single = false }

/// The lists of `GET /api/v1/games` and their filter values.
enum GameList: String, CaseIterable, Identifiable {
    case playtime, achievements, free
    var id: String { rawValue }
    var filters: [String] {
        switch self {
        case .playtime: return ["all", "running", "open", "done"]
        case .achievements: return ["all", "open", "done", "checked", "skipped"]
        case .free: return ["all", "waiting", "claimed", "cooldown", "skipped"]
        }
    }
    var label: String {
        switch self { case .playtime: return t("sec_playtime"); case .achievements: return t("sec_achievements"); case .free: return t("sec_free") }
    }
}

/// Used by the app and its widgets.
enum AppInfo {
    static var version: String { Bundle.main.object(forInfoDictionaryKey: "CFBundleShortVersionString") as? String ?? "?" }
}
