import Foundation
import Security
import UIKit

/// Why a call failed, so the screen can say it in the user's words.
enum ApiError: Error, Equatable {
    case offline(String)
    /// The way through the letter box failed too (v2.1.6): offline, silent, key, limit, gone, net or http.
    case road(String)
    /// [serverTime]: Unix time the PC sent with the refusal; [otp] false = the PC takes no one-time codes.
    case auth(serverTime: Int?, otp: Bool)
    /// Somebody signed this phone off, on the PC or on an admin phone (v2.5.7).
    case signedOut
    case locked
    case tooNew(Int)
    /// The PC showed another certificate than the pinned one and could not prove it.
    case cert(seen: String)
    case server(code: Int, text: String)

    /// Worth asking again: the line was gone, too slow or too full. The others stay as they are until somebody does something.
    var passes: Bool {
        switch self {
        case .offline: true
        case .road(let code): ["net", "offline", "silent", "limit"].contains(code)
        case .server(let code, _): code >= 500 || code == 413 // 413 = more than fits into one answer
        default: false
        }
    }

    /// The same in the user's words.
    var reason: String {
        switch self {
        case .server(_, let text): return text // e.g. switched off on the road
        case .signedOut: return t("fleet_out_title")
        case .auth: return t("err_auth")
        case .locked: return t("err_locked")
        case .tooNew: return t("err_api")
        case .cert: return t("conn_cert")
        case .road("offline"), .road("silent"): return t("road_offline")
        case .road(let code) where ["key", "limit", "gone"].contains(code): return t("road_\(code)")
        default: return t("offline_banner")
        }
    }
}

/// Remembers per PC address how far the PC's clock is ahead and which PCs take no one-time codes.
final class ApiMemory: @unchecked Sendable {
    static let shared = ApiMemory()
    private let lock = NSLock()
    private var clockOffset: [String: Int] = [:]
    private var noOtp: Set<String> = []
    private var doubted: Set<String> = []

    func offset(_ url: String) -> Int { lock.lock(); defer { lock.unlock() }; return clockOffset[url] ?? 0 }
    func setOffset(_ url: String, _ v: Int) { lock.lock(); clockOffset[url] = v; lock.unlock() }
    func isNoOtp(_ url: String) -> Bool { lock.lock(); defer { lock.unlock() }; return noOtp.contains(url) }
    @discardableResult
    func markNoOtp(_ url: String) -> Bool { lock.lock(); defer { lock.unlock() }; return noOtp.insert(url).inserted }
    /// A key the PC did not know: true only the first time.
    func doubt(_ phone: String) -> Bool { lock.lock(); defer { lock.unlock() }; return doubted.insert(phone).inserted }
}

/// Checks the PC's self-made certificate: accepted only when its SHA-256 is the pinned fingerprint.
private final class PinDelegate: NSObject, URLSessionDelegate, @unchecked Sendable {
    let expected: String
    let trustAny: Bool
    private(set) var seen = ""

    init(expected: String, trustAny: Bool) { self.expected = expected.lowercased(); self.trustAny = trustAny }

    func urlSession(_ session: URLSession, didReceive challenge: URLAuthenticationChallenge,
                    completionHandler: @escaping (URLSession.AuthChallengeDisposition, URLCredential?) -> Void) {
        guard challenge.protectionSpace.authenticationMethod == NSURLAuthenticationMethodServerTrust,
              let trust = challenge.protectionSpace.serverTrust else {
            completionHandler(.performDefaultHandling, nil); return
        }
        var leaf: SecCertificate?
        if let chain = SecTrustCopyCertificateChain(trust) as? [SecCertificate] { leaf = chain.first }
        if let leaf { seen = SiaCrypto.sha256Hex(SecCertificateCopyData(leaf) as Data) }
        if trustAny || (!expected.isEmpty && SiaCrypto.sameText(seen, expected)) {
            completionHandler(.useCredential, URLCredential(trust: trust))
        } else {
            completionHandler(.cancelAuthenticationChallenge, nil)
        }
    }
}

/// Client for the remote API v1 of one PC (docs/REMOTE_API.md), the same rules as the Android app:
/// certificate pinning, renewal by proof, one-time codes with clock correction, pairing-code fallback.
/// Since v2.5.7 the shared pairing code only opens the door: the phone brings a secret of its own (`settle`) and
/// signs with that from then on, so the PC can give it rights of its own and sign off this phone alone.
final class API: @unchecked Sendable {
    static let supportedApi = 1

    /// Stores what the PC taught about itself.
    typealias Keep = @Sendable (@escaping @Sendable (inout PC) -> Void) -> Void

    private var pc: PC
    private let keep: Keep

    init(pc: PC, keep: @escaping Keep = { _ in }) { self.pc = pc; self.keep = keep }

    convenience init(target: PairTarget) {
        var pc = PC(id: "", host: target.host, port: target.port, token: target.token)
        pc.fp = target.fp; pc.secret = target.secret
        self.init(pc: pc)
    }

    private var baseURL: String { pc.baseURL }
    private var secret: String { pc.sign }
    private var relay: RelayWay? { pc.relay }
    private func learn(_ work: @escaping @Sendable (inout PC) -> Void) { work(&pc); keep(work) }

    private var useOtp: Bool { !secret.isEmpty && !ApiMemory.shared.isNoOtp(baseURL) }

    /// The `Authorization` header of the next call.
    func authHeader(now: Int64 = Int64(Date().timeIntervalSince1970)) -> String {
        if !pc.own && !useOtp { return "Bearer \(pc.token)" }
        let code = SiaCrypto.otpCode(secret: secret, at: now + Int64(ApiMemory.shared.offset(baseURL)))
        return pc.own ? "SIA-PHONE \(pc.phone) \(code)" : "SIA-OTP \(code)"
    }

    /// Connects without a pin and reports the certificate fingerprint – only to show it before pairing.
    static func probe(host: String, port: Int) async throws -> (Ping, String) {
        var pc = PC(id: "", host: host, port: port, token: ""); pc.fp = "x"
        let api = API(pc: pc)
        let (json, seen) = try await api.once("GET", "ping", auth: false, trustAny: true)
        let p = Ping(json)
        if p.api > supportedApi { throw ApiError.tooNew(p.api) }
        return (p, seen)
    }

    func ping() async throws -> Ping {
        let p = Ping(try await call("GET", "ping", auth: false))
        if p.api > API.supportedApi { throw ApiError.tooNew(p.api) }
        return p
    }

    func pairingSecret() async throws -> String { J.s(try await call("GET", "pairing")["secret"]) }
    func status() async throws -> Status { Status(try await call("GET", "status")) }

    func games(_ list: GameList, filter: String, query: String, offset: Int, limit: Int = 50) async throws -> GamePage {
        var c = URLComponents()
        c.queryItems = [.init(name: "list", value: list.rawValue), .init(name: "filter", value: filter),
                        .init(name: "q", value: query), .init(name: "offset", value: "\(offset)"), .init(name: "limit", value: "\(limit)")]
        let j = try await call("GET", "games?" + (c.percentEncodedQuery ?? ""))
        return GamePage(total: J.i(j["total"]), offset: J.i(j["offset"]), items: J.ml(j["items"]).map(Game.init))
    }

    /// Every hidden game (v3.2.2), however many pages that takes.
    func hidden() async throws -> [Game] {
        var all: [Game] = [], total = 0
        repeat {
            let j = try await call("GET", "games?list=hidden&offset=\(all.count)&limit=200"), page = J.ml(j["items"]).map(Game.init)
            if page.isEmpty { break }
            all += page; total = J.i(j["total"])
        } while all.count < total
        return all
    }

    /// From line number [after] on, or the newest. A PC before v2.4.8 always sends the newest. `src`: `file` or `app`.
    /// The PC may `wait` so many seconds for a new line, on every way.
    func logPage(_ n: Int = 150, after: Int? = nil, wait: Int = 0, src: String = "") async throws -> LogPage {
        let path = "log?page=1&n=\(n)" + (after.map { "&after=\($0)" } ?? "") + (src.isEmpty ? "" : "&src=\(src)") + (wait > 0 ? "&wait=\(wait)" : "")
        var page = LogPage(try await call("GET", path))
        if wait > 0, Demo.handles(baseURL) { // the demo cannot wait by itself
            for _ in 0..<wait * 4 where page.lines.isEmpty { try await Task.sleep(for: .milliseconds(250)); page = LogPage(try await call("GET", path)) }
        }
        return page
    }

    /// State and channel of the push messages (PC v1.8.8+).
    func push() async throws -> PushInfo { PushInfo(try await call("GET", "push")) }

    /// Statistics, rank and schedules (PC v2.0.5+).
    func details() async throws -> Details { Details(try await call("GET", "details")) }
    /// News of the own games (PC v3.2.4+): a piece of the list, one whole post, or a mark.
    func news(_ ask: NewsAsk, offset: Int, limit: Int) async throws -> NewsPage {
        var c = URLComponents()
        c.queryItems = [.init(name: "view", value: ask.view), .init(name: "offset", value: "\(offset)"), .init(name: "limit", value: "\(limit)")]
        let words = ask.words.trimmingCharacters(in: .whitespaces)
        if !words.isEmpty { c.queryItems?.append(.init(name: "q", value: words)) }
        if ask.appid > 0 { c.queryItems?.append(.init(name: "appid", value: "\(ask.appid)")) }
        if ask.unread { c.queryItems?.append(.init(name: "unread", value: "1")) }
        if ask.stars { c.queryItems?.append(.init(name: "stars", value: "1")) }
        return NewsPage(try await call("GET", "news?" + (c.percentEncodedQuery ?? "")))
    }
    func newsPost(_ appid: Int, _ id: String) async throws -> NewsText {
        var c = URLComponents()
        c.queryItems = [.init(name: "appid", value: "\(appid)"), .init(name: "id", value: id)]
        return NewsText(try await call("GET", "news?" + (c.percentEncodedQuery ?? "")))
    }
    func markNews(_ what: String, _ more: JSON = [:]) async throws { _ = try await call("POST", "news", body: more.merging(["do": what]) { $1 }) }

    /// The year in review; `year` 0 = the one the PC looks back on.
    func review(_ year: Int) async throws -> YearReview { YearReview(try await call("GET", year > 0 ? "review?year=\(year)" : "review")) }
    /// The hours of the friends beside the own ones (PC v3.2.1+).
    func friends(_ ask: FriendAsk, offset: Int = 0, limit: Int = 50, opened: Bool = false) async throws -> FriendPage {
        FriendPage(try await call("GET", "friends?" + ask.query(offset: offset, limit: limit, opened: opened)))
    }

    /// Missing trading cards (PC v3.2.7+): a piece of the list, the cards of one set, or something to do for the PC. Nothing of it buys.
    func buy(words: String = "", offset: Int = 0, limit: Int = 50, key: String = "", opened: Bool = false, goal: String = "", order: String = "") async throws -> BuyList {
        BuyList(try await call("GET", "buy?" + BuyList.query(words: words, offset: offset, limit: limit, key: key, opened: opened, goal: goal, order: order)))
    }
    func buyDo(_ what: String, _ keys: [String]? = nil, goal: String = "", order: String = "") async throws -> JSON {
        var body: JSON = ["do": what]
        if let keys { body["keys"] = keys }
        if !goal.isEmpty { body["goal"] = goal }
        if !order.isEmpty { body["order"] = order }
        return try await call("POST", "buy", body: body)
    }

    /// The Steam check (PC v3.3.7+), its texts in `lang`.
    func steamCheck(_ lang: String = L10n.language) async throws -> CheckPage { CheckPage(try await call("GET", "steamcheck?lang=" + lang)) }

    /// What was paid for the games (PC v3.3.0+).
    func paid(_ ask: PaidAsk, offset: Int = 0, limit: Int = 50) async throws -> PaidPage { PaidPage(try await call("GET", "paid?" + ask.query(offset: offset, limit: limit))) }
    /// The wishlist with today's prices (PC v3.3.3+).
    func wishes(_ ask: WishAsk, offset: Int = 0, limit: Int = 50) async throws -> WishPage { WishPage(try await call("GET", "wishes?" + ask.query(offset: offset, limit: limit))) }
    /// The savegame backups (PC v3.3.4+).
    func saves(_ ask: SaveAsk, offset: Int = 0, limit: Int = 50) async throws -> SavePage { SavePage(try await call("GET", "saves?" + ask.query(offset: offset, limit: limit))) }
    /// The screenshots (PC v3.3.8+).
    func shots(_ ask: ShotAsk, offset: Int = 0, limit: Int = 50) async throws -> ShotPage { ShotPage(try await call("GET", "shots?" + ask.query(offset: offset, limit: limit))) }
    /// Those of one game, twelve at a time, with small pictures if the PC allows them.
    func shotsOf(_ game: String, offset: Int = 0) async throws -> ShotAlbum { ShotAlbum(try await call("GET", "shots?game=\(ShotAsk.valid(game) ? game : "0")&offset=\(offset)")) }
    /// Room on full drives (PC v3.4.0+).
    func room(_ ask: RoomAsk, offset: Int = 0, limit: Int = 50) async throws -> RoomPage { RoomPage(try await call("GET", "room?" + ask.query(offset: offset, limit: limit))) }
    /// What was really played (PC v3.4.1+).
    func diary(_ ask: DiaryAsk, offset: Int = 0, limit: Int = 50) async throws -> DiaryPage { DiaryPage(try await call("GET", "diary?" + ask.query(offset: offset, limit: limit))) }
    /// The rarest achievements (PC v3.4.3+). `opened`: the page has just been opened.
    func trophies(_ ask: TrophyAsk, offset: Int = 0, limit: Int = 50, opened: Bool = false) async throws -> TrophyPage {
        TrophyPage(try await call("GET", "trophies?" + ask.query(offset: offset, limit: limit, opened: opened)))
    }
    /// What still waits to be played (PC v3.4.4+).
    func pile(_ ask: PileAsk, offset: Int = 0, limit: Int = 50) async throws -> PilePage { PilePage(try await call("GET", "pile?" + ask.query(offset: offset, limit: limit))) }
    /// What Steam loads and has loaded (PC v3.4.6+).
    func downloads(_ words: String = "", offset: Int = 0, limit: Int = 50) async throws -> LoadPage { LoadPage(try await call("GET", "downloads?" + WishAsk(words: words).query(offset: offset, limit: limit))) }
    /// What can no longer be bought (PC v3.4.7+). `opened`: the page has just been opened.
    func gone(_ ask: GoneAsk, offset: Int = 0, limit: Int = 50, opened: Bool = false) async throws -> GonePage {
        GonePage(try await call("GET", "gone?" + ask.query(offset: offset, limit: limit, opened: opened)))
    }
    /// The DLCs of the own games (PC v3.4.9+). `opened`: the page has just been opened.
    func addons(_ ask: AddonAsk, offset: Int = 0, limit: Int = 50, opened: Bool = false) async throws -> AddonPage {
        AddonPage(try await call("GET", "addons?" + ask.query(offset: offset, limit: limit, opened: opened)))
    }
    /// The own notes about the games (PC v3.5.5+).
    func jotter(_ ask: JotterAsk, offset: Int = 0, limit: Int = 50) async throws -> JotterPage {
        JotterPage(try await call("GET", "jotter?" + ask.query(offset: offset, limit: limit)))
    }
    /// The mods from the Steam Workshop (PC v3.5.9+). `opened`: the page has just been opened.
    func mods(_ ask: ModAsk, offset: Int = 0, limit: Int = 50, opened: Bool = false) async throws -> ModPage {
        ModPage(try await call("GET", "mods?" + ask.query(offset: offset, limit: limit, opened: opened)))
    }
    /// The games from other shops (PC v3.5.6+). `opened`: the page has just been opened.
    func shops(_ ask: OtherAsk, offset: Int = 0, limit: Int = 50, opened: Bool = false) async throws -> OtherPage {
        OtherPage(try await call("GET", "shops?" + ask.query(offset: offset, limit: limit, opened: opened)))
    }
    /// The programs that start with the games (PC v3.5.8+).
    func companions() async throws -> CompanionPage { CompanionPage(try await call("GET", "companions")) }
    /// The whole ranking of Steam Ladder (PC v4.0.7+).
    func ladder(_ ask: LadderList, offset: Int = 0, limit: Int = 50) async throws -> LadderPage { LadderPage(try await call("GET", "ladder?" + ask.query(offset: offset, limit: limit))) }
    /// How many people are playing the own games (PC v3.5.2+). `opened`: the page has just been opened.
    func players(_ ask: PlayersAsk, offset: Int = 0, limit: Int = 50, opened: Bool = false) async throws -> PlayersPage {
        PlayersPage(try await call("GET", "players?" + ask.query(offset: offset, limit: limit, opened: opened)))
    }
    /// Steam's launch options (PC v3.5.0+). `opened`: the page has just been opened.
    func launch(_ ask: LaunchAsk, offset: Int = 0, limit: Int = 50, opened: Bool = false) async throws -> LaunchPage {
        LaunchPage(try await call("GET", "launch?" + ask.query(offset: offset, limit: limit, opened: opened)))
    }
    /// The savegames in the Steam Cloud (PC v3.5.3+). `opened`: the page has just been opened.
    func cloud(_ ask: CloudAsk, offset: Int = 0, limit: Int = 50, opened: Bool = false) async throws -> CloudPage {
        CloudPage(try await call("GET", "cloud?" + ask.query(offset: offset, limit: limit, opened: opened)))
    }
    /// The Steam level (PC v3.3.5+). `goal` 0 = as the PC wants it, `opened`: the page has just been opened.
    func level(_ goal: Int = 0, offset: Int = 0, limit: Int = 50, opened: Bool = false) async throws -> LevelPage {
        LevelPage(try await call("GET", "level?" + LevelPage.query(goal: goal, offset: offset, limit: limit, opened: opened)))
    }
    /// The achievements of the friends beside the own ones (PC v3.2.6+).
    func friendAch(_ ask: AchAsk, offset: Int = 0, limit: Int = 50, opened: Bool = false, again: Bool = false) async throws -> AchPage {
        AchPage(try await call("GET", "friend_ach?" + ask.query(offset: offset, limit: limit, opened: opened, again: again)))
    }
    /// What several friends can play together (PC v3.6.7+).
    func night(_ ask: NightAsk, offset: Int = 0, limit: Int = 50, opened: Bool = false, roll: Bool = false, text: Bool = false) async throws -> NightPage {
        NightPage(try await call("GET", "night?" + ask.query(offset: offset, limit: limit, opened: opened, roll: roll, text: text)))
    }
    func game(_ appid: Int) async throws -> GameDetails { GameDetails(try await call("GET", "game?appid=\(appid)")) }
    func achievements(_ appid: Int) async throws -> AchievementList {
        let j = try await call("GET", "achievements?appid=\(appid)")
        return AchievementList(items: J.ml(j["items"]).map(AchievementItem.init), error: J.s(j["error"]))
    }
    /// The Steam sign-in the PC hands to this phone (PC v2.0.3+).
    func steamLogin() async throws -> LoginInfo { LoginInfo(try await call("GET", "steam_login")) }

    func events(since: Int) async throws -> EventPage {
        let j = try await call("GET", "events?since=\(max(0, since))")
        return EventPage(seq: J.i(j["seq"]), events: J.ml(j["events"]).map(RemoteEvent.init), single: J.b(j["single"]))
    }

    /// Runs a command; returns the PC's (translated) message. A refusal throws `.server`.
    @discardableResult
    func action(_ name: String, _ extra: JSON = [:]) async throws -> String {
        var body = extra; body["action"] = name
        return J.s(try await call("POST", "action", body: body)["message"])
    }

    /// Asks the PC for a key of the self-destruct mode; its timer starts there, right now (v2.6.6).
    func arm() async throws -> Armed { Armed(try await call("POST", "action", body: ["action": "boom_arm"])) }

    /// The letter box of the PC, nil = none (v2.1.6).
    func road() async throws -> RelayWay? { RelayWay(try await call("GET", "relay")) }

    /// One round trip phone → PC → phone with a stopwatch (v2.2.6), over the way every call takes right now.
    /// Finding out which way that is does not count; connecting, encrypting and the PC's answer do.
    func timedPing() async throws -> (ms: Double, far: Bool) {
        func stop(_ work: () async throws -> JSON) async throws -> Double {
            let start = ContinuousClock.now
            _ = try await work()
            return (ContinuousClock.now - start) / .milliseconds(1)
        }
        let roads = Roads.shared, mode = roads.mode
        let box = secret.isEmpty || mode == "home" ? nil : relay
        let known = roads.way(secret)
        var direct = box == nil || (mode != "only" && known?.far != true)
        if direct, box != nil, known?.fresh != true { direct = await knock() }
        if direct {
            do {
                return (try await stop { try await callPinned("GET", "ping", body: nil, auth: false) }, false)
            } catch let e as ApiError {
                guard box != nil else { throw e }
                switch e { case .offline, .cert: roads.set(secret, far: nil); default: throw e }
            }
        }
        guard let box else { throw ApiError.offline("") }
        do {
            let ms = try await stop { try await far(box, "GET", "ping", nil) }
            if mode != "only", roads.way(secret) == nil { roads.set(secret, far: true) }
            return (ms, true)
        } catch ApiError.road(let code) {
            if mode != "only" { roads.set(secret, far: nil) } // look again next time
            throw ApiError.road(code)
        }
    }

    /// The PC's history of the pings from `since` (milliseconds, 0 = all) on (PC v2.3.3+).
    func pings(since: Int = 0, limit: Int = 200) async throws -> PingHistory {
        PingHistory(try await call("GET", "pings?since=\(since)&limit=\(limit)"))
    }

    /// Brings measurements to the PC, gives a mark back or asks for one: docs/REMOTE_API.md, "Pings".
    func sendPings(_ body: JSON) async throws -> JSON { try await call("POST", "pings", body: body) }

    /// The PC's addresses and its outages, the newest `limit` of them (PC v2.8.5+).
    func net(limit: Int) async throws -> NetBook { NetBook(try await call("GET", "net?limit=\(limit)")) }

    /// The report about an outage was read here.
    func readNet(_ id: Int) async throws { _ = try await call("POST", "net", body: ["do": "read", "id": id]) }

    func sendAddresses(_ body: JSON) async throws { _ = try await call("POST", "net", body: body) }

    // MARK: - the phones of the PC (v2.5.7)

    /// Only an admin phone gets them.
    func phones() async throws -> Fleet { Fleet(try await call("GET", "phones")) }

    /// A QR code that lets another phone in, only for an admin phone (PC v2.8.8+). The one before is void.
    func invite(role: String, minutes: Int, count: Int) async throws -> Invitation {
        Invitation(J.m(try await call("POST", "phones", body: ["do": "invite", "role": role, "minutes": minutes, "count": count])["invite"]))
    }

    /// `rename`, `role` or `remove` another phone, `leave` with this one.
    func manage(_ what: String, _ id: String = "", _ more: JSON = [:]) async throws {
        _ = try await call("POST", "phones", body: more.merging(["do": what, "id": id]) { $1 })
    }

    /// What the PC makes of a spoken sentence (v3.1.1). It only answers, nothing happens yet.
    func voice(_ text: String, _ lang: String) async throws -> Heard {
        Heard(try await call("GET", "voice?q=\(text.addingPercentEncoding(withAllowedCharacters: .alphanumerics) ?? "")&lang=\(lang)"))
    }
    /// Names of games, so that the speech recognition expects them.
    func voiceHints() async throws -> [String] { try await call("GET", "voice")["hints"] as? [String] ?? [] }

    // MARK: - the settings of the program (v2.9.8), in the language of this phone

    private func options(_ name: String = "", _ value: String = "") async throws -> JSON {
        let more = name.isEmpty ? "" : "&\(name)=\(value.addingPercentEncoding(withAllowedCharacters: .alphanumerics) ?? "")"
        return try await call("GET", "settings?lang=\(L10n.language)&parts=1&saves=1&steps=1\(more)") // this app knows buttons and what is only on the PC (v3.1.5), the Save button (v3.1.6) and the blocks of Playtime (v3.1.7)
    }
    func optionMenu() async throws -> OptionMenu { OptionMenu(try await options()) }
    func optionPage(_ key: String) async throws -> OptionPage { OptionPage(try await options("group", key)) }
    func findOptions(_ words: String) async throws -> OptionHits { OptionHits(try await options("q", words)) }
    /// The page as it is after the change, or the question that the PC wants answered first (`ask`).
    func setOption(_ key: String, _ value: OptionValue, sure: Bool) async throws -> JSON {
        try await call("POST", "settings", body: ["key": key, "value": value.json, "lang": L10n.language, "sure": sure, "parts": true, "saves": true, "steps": true])
    }
    /// v3.1.6: the page as it would look with these values (`save` false: the PC keeps nothing), or all of them saved in one go.
    func sendOptions(_ values: [String: OptionValue], _ group: String, save: Bool) async throws -> JSON {
        try await call("POST", "settings", body: [save ? "values" : "try": values.mapValues(\.json), "group": group, "lang": L10n.language, "parts": true, "saves": true, "steps": true])
    }
    /// Presses a button of the settings on the PC (v3.1.5).
    func pressOption(_ key: String) async throws -> JSON {
        try await call("POST", "settings", body: ["action": key, "lang": L10n.language, "parts": true, "saves": true, "steps": true])
    }

    /// The post office of the messenger (v2.5.8); what goes through is sealed already.
    func chat(_ method: String, _ what: String, _ body: JSON? = nil) async throws -> JSON { try await call(method, "chat/\(what)", body: body) }

    /// What a new phone brings to the PC: the `key` it signs with from now on, and how it is shown there.
    private static func joining(_ key: String) async -> JSON { await facts().merging(["do": "join", "secret": key]) { $1 } }

    private static func facts() async -> JSON {
        let v = ProcessInfo.processInfo.operatingSystemVersion
        let (name, kind, system) = await MainActor.run { (PhoneName.now(), PhoneName.shown(Store.shared.loadPrefs(), PhoneName.model), UIDevice.current.systemName) }
        return ["name": name, "model": kind, "os": "\(system) \(v.majorVersion).\(v.minorVersion)", "app": AppInfo.version]
    }

    /// The same as one line, to notice that something of it changed.
    private static func line(_ facts: JSON) -> String { ["name", "model", "os", "app"].map { J.s(facts[$0]) }.joined(separator: "\n") }

    /// Pairs through the letter box (v2.7.2): the PC lets this phone in with its own `key` and tells what it would have learned at home.
    static func join(_ invite: RelayWay, key: String) async throws -> JSON {
        let (code, json) = try await invite.call(pairSecret: invite.access, "POST", "phones", body: joining(key))
        if code == 429 { throw ApiError.locked }
        if code == 408 { throw ApiError.road("key") }
        let err = J.s(json["error"])
        if code >= 400 || !J.b(json["ok"], true) { throw ApiError.server(code: code, text: err.isEmpty ? "HTTP \(code)" : err) }
        return json
    }

    /// Gets this phone a key of its own, tells the PC when its name or iOS changed (v2.7.3), and gets the way to the letter box that belongs to it. `p` and `s`: what the PC just said.
    func settle(_ p: Ping, _ s: Status) async throws {
        var me = s.me
        let told = API.line(await API.facts()), first = !pc.own
        if pc.encrypted, !pc.key.isEmpty, p.canPhones, first || pc.told != told {
            do {
                let row = J.m(try await call("POST", "phones", body: API.joining(pc.key))["phone"]) // the same key again = the same phone
                let id = J.s(row["id"])
                if !id.isEmpty { learn { $0.phone = id; $0.told = told }; if first { me = try await status().me } }
            } catch ApiError.server {} // the list is full: the shared code still works
        }
        if p.canRelay, pc.encrypted, !pc.own || me?.road != pc.road {
            let way = try await road(), name = me?.road ?? ""
            learn { $0.relay = way; $0.road = name }
        }
    }

    private func signedOut() -> ApiError {
        learn { $0.gone = true; $0.relay = nil; $0.road = "" }
        return .signedOut
    }

    // MARK: - plumbing

    /// Directly, or through the letter box when the PC does not answer (docs/REMOTE_API.md, "On the road").
    private func call(_ method: String, _ path: String, body: JSON? = nil, auth: Bool = true) async throws -> JSON {
        let roads = Roads.shared, mode = roads.mode
        let live = method == "GET" && !Demo.handles(baseURL) ? Live.now : nil, page = "\(secret)|\(baseURL)|\(path)"
        func near() async throws -> JSON {
            guard let live else { return try await self.near(method, path, body: body, auth: auth) }
            return try await live.through(page, wait: Live.home) { try await self.near(method, Live.path(path, known: $0, wait: $1), body: body, auth: auth, wait: $1) }
        }
        guard let relay, !secret.isEmpty, mode != "home" else { return try await near() }
        func far() async throws -> JSON {
            guard let live, Live.mode != "home" else { return try await self.far(relay, method, path, body, await Tunnel.ready(relay)) }
            let line = await Tunnel.of(relay)
            return try await live.through(page, wait: line == nil ? 0 : Live.road) { known, wait in
                do {
                    return try await self.far(relay, method, Live.path(path, known: known, wait: wait), body, line, wait)
                } catch ApiError.road("net") where line != nil && !Task.isCancelled {
                    return try await self.far(relay, method, Live.path(path, known: known, wait: 0), body) // the open line broke: ask once without it before anybody sees that
                }
            }
        }
        let known = roads.way(secret)
        if mode == "only" || known?.far == true {
            if mode != "only", known?.fresh == false { Task { await self.lookNear() } }
            do {
                return try await far()
            } catch ApiError.road(let code) {
                roads.set(secret, far: nil) // look again next time
                throw ApiError.road(code)
            }
        }
        // Before a command it has to be sure who answers: a command is never sent twice.
        if known?.fresh != true, await !knock() {
            do {
                let got = try await far()
                roads.set(secret, far: true)
                return got
            } catch ApiError.server(let code, let text) {
                roads.set(secret, far: true) // the PC did answer
                throw ApiError.server(code: code, text: text)
            }
        }
        do {
            return try await near()
        } catch let e as ApiError {
            switch e {
            case .offline, .cert:
                roads.set(secret, far: nil)
                if method != "GET" { throw e }
                let got = try await far()
                roads.set(secret, far: true)
                return got
            default: throw e
            }
        }
    }

    /// Does the PC answer directly? Quick, so the way through the letter box starts soon.
    private func knock() async -> Bool {
        guard (try? await callPinned("GET", "ping", body: nil, auth: false, timeout: 2.5)) != nil else { return false }
        Roads.shared.set(secret, far: false)
        return true
    }

    /// Back home? Runs beside the calls through the letter box.
    private func lookNear() async {
        guard Roads.shared.beginLook(secret) else { return }
        if await !knock() { Roads.shared.set(secret, far: true) }
        Roads.shared.endLook(secret)
    }

    private func far(_ relay: RelayWay, _ method: String, _ path: String, _ body: JSON?, _ line: Tunnel? = nil, _ wait: Int = 0) async throws -> JSON {
        let code: Int, json: JSON
        do { (code, json) = try await relay.call(pairSecret: secret, method, path, body: body, line: line, wait: wait) } catch ApiError.road("out") { throw signedOut() }
        if code == 401 && J.b(json["signed_out"]) { throw signedOut() }
        let err = J.s(json["error"])
        if code == 429 { throw ApiError.locked }
        if code == 401 || code == 408 { throw ApiError.road("key") }
        Roads.shared.arrived(secret, far: true)
        if code >= 400 { throw ApiError.server(code: code, text: err.isEmpty ? "HTTP \(code)" : err) }
        if json["ok"] != nil && !J.b(json["ok"], true) { throw ApiError.server(code: code, text: err) }
        return json
    }

    private func near(_ method: String, _ path: String, body: JSON? = nil, auth: Bool = true, wait: Int = 0) async throws -> JSON {
        func go() async throws -> JSON { try await callPinned(method, path, body: body, auth: auth, timeout: 12 + Double(wait)) }
        do {
            return try await go()
        } catch ApiError.auth(let serverTime, let otp) {
            guard auth else { throw ApiError.auth(serverTime: serverTime, otp: otp) }
            if !corrected(serverTime, otp) { return try await shared(.auth(serverTime: serverTime, otp: otp), go) }
        }
        do {
            return try await go()
        } catch ApiError.auth(let serverTime, let otp) {
            return try await shared(.auth(serverTime: serverTime, otp: otp), go)
        }
    }

    /// Was it only the clock, or a PC without one-time codes? false = the PC really does not take this code.
    private func corrected(_ serverTime: Int?, _ otp: Bool) -> Bool {
        guard pc.own || useOtp else { return false }
        guard let serverTime, otp else { return !pc.own && ApiMemory.shared.markNoOtp(baseURL) } // PC before v1.2.2 or without encryption
        let offset = serverTime - Int(Date().timeIntervalSince1970)
        if abs(offset - ApiMemory.shared.offset(baseURL)) < 20 { return false }
        ApiMemory.shared.setOffset(baseURL, offset)
        return true
    }

    /// The PC does not know this phone's own key: an older program or older settings are back. Then the shared code may still open.
    private func shared(_ error: ApiError, _ go: () async throws -> JSON) async throws -> JSON {
        let own = pc
        // paired through the letter box it has no shared code to fall back to
        guard own.own, !(own.token.isEmpty && own.secret.isEmpty), ApiMemory.shared.doubt(own.phone) else { throw error }
        pc.phone = ""
        do {
            let got = try await go()
            learn { $0.phone = "" }
            return got
        } catch { pc = own; throw error }
    }

    private func callPinned(_ method: String, _ path: String, body: JSON?, auth: Bool, timeout: TimeInterval = 12) async throws -> JSON {
        do {
            return try await once(method, path, body: body, auth: auth, timeout: timeout).0
        } catch ApiError.cert(let seen) {
            guard !secret.isEmpty, baseURL.hasPrefix("https") else { throw ApiError.cert(seen: seen) }
            let fp = try await renewPin(seen)
            learn { $0.fp = fp }
            return try await once(method, path, body: body, auth: auth, timeout: timeout).0
        }
    }

    /// The PC has a new certificate: accept it only with a valid proof made with the pairing secret.
    private func renewPin(_ seen: String) async throws -> String {
        var last = seen
        for own in (pc.own ? [true, false] : [false]) { // an older program only knows the shared secret
            if !own && pc.secret.isEmpty { continue } // a proof made with nothing is one that everybody can make
            let json: JSON, got: String
            do { (json, got) = try await once("GET", own ? "cert?phone=\(pc.phone)" : "cert", auth: false, trustAny: true) } catch ApiError.server { continue }
            let expected = SiaCrypto.certProof(secret: own ? pc.key : pc.secret, fingerprintHex: got)
            if !got.isEmpty, J.s(json["fingerprint"]).lowercased() == got, SiaCrypto.sameText(J.s(json["proof"]).lowercased(), expected) { return got }
            if !got.isEmpty { last = got }
        }
        throw ApiError.cert(seen: last)
    }

    func once(_ method: String, _ path: String, body: JSON? = nil, auth: Bool = true, trustAny: Bool = false,
              timeout: TimeInterval = 12) async throws -> (JSON, String) {
        if Demo.handles(baseURL) { return (try Demo.shared.answer(method, path, body), "") }
        guard let url = URL(string: "\(baseURL)/api/v1/\(path)") else { throw ApiError.offline("bad address") }
        let delegate = PinDelegate(expected: pc.fp, trustAny: trustAny)
        let cfg = URLSessionConfiguration.ephemeral
        cfg.timeoutIntervalForRequest = timeout
        cfg.timeoutIntervalForResource = max(20, timeout + 8)
        cfg.waitsForConnectivity = false
        let session = URLSession(configuration: cfg, delegate: delegate, delegateQueue: nil)
        defer { session.finishTasksAndInvalidate() }
        var req = URLRequest(url: url, timeoutInterval: timeout)
        req.httpMethod = method
        req.setValue("application/json", forHTTPHeaderField: "Accept")
        if auth { req.setValue(authHeader(), forHTTPHeaderField: "Authorization") }
        if let body {
            req.httpBody = try JSONSerialization.data(withJSONObject: body)
            req.setValue("application/json", forHTTPHeaderField: "Content-Type")
        }
        let data: Data, resp: URLResponse
        do {
            (data, resp) = try await session.data(for: req)
        } catch {
            if !trustAny && !delegate.seen.isEmpty && delegate.seen != pc.fp.lowercased() { throw ApiError.cert(seen: delegate.seen) }
            throw ApiError.offline(error.localizedDescription)
        }
        let json = ((try? JSONSerialization.jsonObject(with: data)) as? JSON) ?? [:]
        let code = (resp as? HTTPURLResponse)?.statusCode ?? 0
        if code == 401 && J.b(json["signed_out"]) { throw signedOut() }
        if code == 401 { throw ApiError.auth(serverTime: json["time"].map { J.i($0) }, otp: J.b(json["otp"], true)) }
        if !trustAny { Roads.shared.arrived(secret, far: false) }
        if code == 429 { throw ApiError.locked }
        let err = J.s(json["error"])
        if code >= 400 { throw ApiError.server(code: code, text: err.isEmpty ? "HTTP \(code)" : err) }
        if json["ok"] != nil && !J.b(json["ok"], true) { throw ApiError.server(code: code, text: err) }
        return (json, delegate.seen)
    }
}
