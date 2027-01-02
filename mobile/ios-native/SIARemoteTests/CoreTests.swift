import ActivityKit
import CoreImage
import CryptoKit
import UIKit
import XCTest
@testable import SIARemote

/// The same rules as the PC program and the Android app, checked with the shared test values
/// (tests/fixtures/shared/otp_vectors.json) and the cases of the Android tests.
final class CoreTests: XCTestCase {
    private func vectors() throws -> [String: Any] {
        let url = try XCTUnwrap(Bundle(for: CoreTests.self).url(forResource: "otp_vectors", withExtension: "json"))
        return try XCTUnwrap(JSONSerialization.jsonObject(with: Data(contentsOf: url)) as? [String: Any])
    }

    func testOtpSharedVectors() throws {
        let v = try vectors()
        let secret = try XCTUnwrap(v["secret"] as? String)
        for c in try XCTUnwrap(v["codes"] as? [[String: Any]]) {
            XCTAssertEqual(SiaCrypto.otpCode(secret: secret, at: Int64(J.i(c["time"]))), J.s(c["code"]))
        }
        XCTAssertEqual(SiaCrypto.pcId(secret: secret), J.s(v["pc_id"]))
    }

    func testOtpRfc6238Sha256() throws {
        let rfc = try XCTUnwrap(try vectors()["rfc6238_sha256"] as? [String: Any])
        let key = J.s(rfc["key"])
        for c in try XCTUnwrap(rfc["codes"] as? [[String: Any]]) {
            XCTAssertEqual(SiaCrypto.otpCode(secret: key, at: Int64(J.i(c["time"]))), J.s(c["code"]))
        }
    }

    func testCertProofIsHmacOfLowercaseFingerprint() {
        let a = SiaCrypto.certProof(secret: "s3cret", fingerprintHex: "ABCDEF")
        XCTAssertEqual(a, SiaCrypto.certProof(secret: "s3cret", fingerprintHex: "abcdef"))
        XCTAssertEqual(a.count, 64)
        XCTAssertNotEqual(a, SiaCrypto.certProof(secret: "other", fingerprintHex: "abcdef"))
    }

    func testParsePairingLink() throws {
        let fp = Data(repeating: 0xAB, count: 32).base64EncodedString()
            .replacingOccurrences(of: "+", with: "-").replacingOccurrences(of: "/", with: "_").replacingOccurrences(of: "=", with: "")
        let t = try XCTUnwrap(Pairing.parse("https://192.168.1.5:8765/?t=k7qm-3xrp&fp=\(fp)&s=abc%2Fdef"))
        XCTAssertEqual(t.host, "192.168.1.5")
        XCTAssertEqual(t.port, 8765)
        XCTAssertEqual(t.token, "K7QM3XRP")
        XCTAssertEqual(t.https, true)
        XCTAssertEqual(t.fp, String(repeating: "ab", count: 32))
        XCTAssertEqual(t.secret, "abc/def")
        XCTAssertTrue(Pairing.isPlausibleCode(t.token))
    }

    func testParseInvitation() throws {
        let a = String(repeating: "A", count: 43), i = String(repeating: "E", count: 43)
        let t = try XCTUnwrap(Pairing.parse(" https://sia.example.workers.dev/#a=\(a)&i=\(i) "))
        XCTAssertEqual(t.invite, RelayWay(url: "https://sia.example.workers.dev", access: a, key: i))
        XCTAssertNil(Pairing.parse("https://192.168.1.5:8765/?t=K7QM3XRP")?.invite)
        for bad in ["http://sia.example/#a=\(a)&i=\(i)", "https://me@sia.example/#a=\(a)&i=\(i)", "https://sia.example/#a=\(a)&i=short", "https://sia.example/#i=\(i)"] {
            XCTAssertNil(Pairing.parse(bad), bad)
        }
    }

    func testInvitationOfAnAdminPhone() throws {
        let link = "https://sia.example.workers.dev/#a=\(String(repeating: "A", count: 43))&i=\(String(repeating: "E", count: 43))"
        let f = Fleet(["phones": [JSON](), "invite": ["why": "", "link": link, "role": "read", "until": 5, "left": 2, "minutes": 30, "count": 2] as JSON])
        let i = try XCTUnwrap(f.invite)
        XCTAssertEqual([i.role, "\(i.until)", "\(i.left)", "\(i.minutes)", "\(i.count)"], ["read", "5", "2", "30", "2"])
        XCTAssertTrue(i.waiting)
        XCTAssertFalse(Invitation(["link": link, "left": 0]).waiting)
        XCTAssertNil(Fleet([:]).invite) // a PC before v2.8.8
        // the picture says what the other phone has to read
        let picture = CIImage(cgImage: try XCTUnwrap(QRCodeView.picture(link))).transformed(by: CGAffineTransform(scaleX: 8, y: 8), highQualityDownsample: false)
        let framed = picture.composited(over: CIImage(color: .white).cropped(to: picture.extent.insetBy(dx: -40, dy: -40)))
        let reader = CIDetector(ofType: CIDetectorTypeQRCode, context: nil, options: nil)
        XCTAssertEqual((reader?.features(in: framed).first as? CIQRCodeFeature)?.messageString, link)
    }

    @MainActor func testWhyPairingFailed() throws {
        let home = PairTarget(host: "192.168.1.5", port: 1, token: "X"), tail = PairTarget(host: "100.64.0.1", port: 1, token: "X")
        let key = String(repeating: "A", count: 43)
        let road = PairTarget(host: "sia.example", port: 1, token: "", invite: RelayWay(url: "https://sia.example", access: key, key: key))
        for (error, target, vpn, text) in [(.offline(""), home, true, "err_vpn"), (.offline(""), home, false, "err_offline"), (.offline(""), tail, true, "err_offline"),
                                           (.road("gone"), road, true, "err_invite"), (.server(code: 410, text: "x"), road, false, "err_invite"),
                                           (.road("offline"), road, false, "road_offline"), (.road("net"), road, false, "err_offline")] as [(ApiError, PairTarget, Bool, String)] {
            XCTAssertEqual(AppModel.pairProblem(error, target, vpn: vpn), t(text), "\(error)")
        }
        XCTAssertEqual(AppModel.pairProblem(.server(code: 409, text: "full"), road, vpn: false), "full")
    }

    func testParseTypedAddress() throws {
        let t = try XCTUnwrap(Pairing.parse("gaming-pc", code: "K7QM 3XRP"))
        XCTAssertEqual(t.port, Pairing.defaultPort)
        XCTAssertNil(t.https)
        XCTAssertNil(Pairing.parse("gaming-pc"))
        XCTAssertNil(Pairing.parse("ftp://x/?t=ABCDEFGH"))
        XCTAssertEqual(Pairing.prettyFingerprint("abcdef0123456789", groups: 2), "ABCD EF01")
    }

    func testSteamLogin() {
        let good = "https://s.team/q/1/12345678901234567890"
        let p = LoginInfo(["login": "running", "state": "code", "url": good, "device": "PC", "new": 1])
        XCTAssertEqual(p.url?.absoluteString, good)
        XCTAssertTrue(p.busy)
        for bad in ["http://s.team/q/1/2", "https://s.team.evil.example/q/1/2", "https://s.team/q/1/2\n", "https://s.team/q/1/2?x=1", "steam://q/1/2", ""] {
            XCTAssertNil(LoginInfo(["url": bad]).url, bad)
        }
        XCTAssertEqual(LoginInfo([:]), LoginInfo())
        XCTAssertFalse(LoginInfo(["state": "failed"]).busy)
        XCTAssertEqual(Status(["free": ["login": "needed"]]).free.login, "needed")
        XCTAssertEqual(Status([:]).free.login, "")
        // v3.7.3: the code is on the PC's screen; a sign-in that cannot renew itself says when it ends
        XCTAssertFalse(p.screen)
        XCTAssertTrue(LoginInfo(["screen": true]).screen)
        let now = Date(timeIntervalSince1970: 1_000_000)
        func hours(_ login: String, _ ends: Int) -> Int { Status(["free": ["login": login, "login_ends": ends]]).free.endsIn(now) }
        XCTAssertEqual([hours("ok", 1_010_800), hours("ok", 1_000_060), hours("ok", 999_000), hours("ok", 0), hours("needed", 1_010_800)], [3, 1, 0, 0, 0])
    }

    // v2.1.6: the same sealed letters as in the PC program and the Android app
    func testRelayLetters() throws {
        let url = try XCTUnwrap(Bundle(for: CoreTests.self).url(forResource: "relay_vectors", withExtension: "json"))
        let v = try XCTUnwrap(JSONSerialization.jsonObject(with: Data(contentsOf: url)) as? JSON)
        func raw(_ name: String) -> Data {
            let hex = Array(J.s(v[name]).utf8)
            return Data(stride(from: 0, to: hex.count, by: 2).compactMap { UInt8(String(decoding: hex[$0..<$0 + 2], as: UTF8.self), radix: 16) })
        }
        let keys = try XCTUnwrap(Letter.keys(J.s(v["key"]), pairSecret: J.s(v["pair_secret"])))
        XCTAssertEqual(keys.up.withUnsafeBytes { Data($0) }, raw("up"))
        XCTAssertEqual(keys.down.withUnsafeBytes { Data($0) }, raw("down"))
        let ask = raw("ask_letter"), answer = raw("answer_letter")
        XCTAssertEqual(try XCTUnwrap(Letter.open(keys.up, ask, bound: Letter.ask)) as NSDictionary, v["ask"] as? NSDictionary)
        XCTAssertEqual(try XCTUnwrap(Letter.open(keys.down, answer, bound: Letter.replyTo(ask))) as NSDictionary, v["answer"] as? NSDictionary)
        let ours = try Letter.seal(keys.up, ["v": 1, "p": "/api/v1/ping"], bound: Letter.ask)
        XCTAssertEqual(J.s(Letter.open(keys.up, ours, bound: Letter.ask)?["p"]), "/api/v1/ping")
        XCTAssertNil(Letter.open(keys.down, ours, bound: Letter.ask))
        XCTAssertNil(Letter.open(keys.down, answer, bound: Letter.replyTo(ours)))
        XCTAssertNil(Letter.open(keys.up, ask.prefix(20), bound: Letter.ask))
        XCTAssertNil(Letter.keys(J.s(v["key"]), pairSecret: ""))
    }

    func testRelayWay() throws {
        let key = String(repeating: "A", count: 43)
        let answer: JSON = ["enabled": true, "url": "https://a.b.workers.dev", "access": key, "key": key]
        let way = try XCTUnwrap(RelayWay(answer))
        for (name, bad) in [("enabled", false), ("url", "http://a.b.workers.dev"), ("url", "https://a/b"), ("url", ""), ("key", "x")] as [(String, Any)] {
            XCTAssertNil(RelayWay(answer.merging([name: bad]) { $1 }), "\(name) \(bad)")
        }
        var pc = PC(id: "a", host: "h", port: 1, token: "t")
        pc.relay = way
        XCTAssertEqual(try JSONDecoder().decode(PC.self, from: JSONEncoder().encode(pc)), pc)
        XCTAssertTrue(Ping(["capabilities": ["relay"]]).canRelay)
        var p = AppPrefs(); p.road = "only"; p.resetDesign()
        XCTAssertEqual(try JSONDecoder().decode(AppPrefs.self, from: JSONEncoder().encode(p)).road, "only")
        XCTAssertEqual(try JSONDecoder().decode(AppPrefs.self, from: Data(#"{"road":"x"}"#.utf8)).road, "auto")
        XCTAssertEqual([401, 404, 409, 429, 503, 504, 502, 410].map(RelayWay.problem), ["gone", "gone", "key", "limit", "offline", "silent", "net", "out"])
    }

    func testEveryPhoneHasItsOwnKey() throws {
        var pc = PC(id: "a", host: "h", port: 1, token: "CODE")
        pc.secret = "shared"; pc.key = SiaCrypto.newKey()
        XCTAssertTrue(Letter.validKey(pc.key))
        XCTAssertNotEqual(pc.key, SiaCrypto.newKey())
        XCTAssertEqual(pc.sign, "shared")
        XCTAssertTrue(API(pc: pc).authHeader(now: 59).hasPrefix("SIA-OTP "))
        pc.phone = "abcdefghijkm"
        XCTAssertEqual(pc.sign, pc.key)
        XCTAssertEqual(API(pc: pc).authHeader(now: 59), "SIA-PHONE abcdefghijkm \(SiaCrypto.otpCode(secret: pc.key, at: 59))")
        pc.gone = true; pc.road = "r"
        XCTAssertFalse(pc.watched)
        XCTAssertEqual(try JSONDecoder().decode(PC.self, from: JSONEncoder().encode(pc)), pc)
    }

    // v2.9.9
    func testTheDemoAndTheRealPCsStayApart() {
        var real = PC(id: "a", host: "h", port: 1, token: "CODE"), demo = Demo.pc()
        XCTAssertEqual(Store.inView([real, demo], demo: true).map(\.id), [Demo.id])
        XCTAssertEqual(Store.inView([real, demo], demo: false).map(\.id), ["a"])
        XCTAssertEqual(Store.inView([demo], demo: false).map(\.id), [Demo.id]) // nothing else is there
        // hours in the demo are no outage of the real PC
        let now = Date(timeIntervalSince1970: 100_000)
        real.lastOkMs = 5; demo.lastOkMs = 5
        Store.afresh(&real, now); Store.afresh(&demo, now)
        XCTAssertEqual([real.lastOkMs, demo.lastOkMs], [100_000_000, 5])
        real.lastOkMs = 5; real.offlineAlerted = true
        Store.afresh(&real, now)
        XCTAssertEqual(real.lastOkMs, 5)
    }

    func testRightsOfThisPhone() {
        XCTAssertNil(Status([:]).me) // an older PC says nothing, then everything stays visible
        let reader = Me(["id": "x", "role": "read"]), hand = Me(["role": "control", "login": false]), admin = Me(["role": "admin", "road": "r"])
        XCTAssertFalse(reader.may("playtime_start"))
        XCTAssertEqual([hand.may("playtime_start"), hand.may("steam_login_start"), hand.admin, admin.may("steam_login_start"), admin.admin], [true, false, false, true, true])
        XCTAssertEqual([reader.road, admin.road], ["-", "r"])
        XCTAssertEqual(Paired(["name": "iPhone", "model": "iPhone", "os": "iOS 26.1", "app": "2.5.7"]).facts, "iOS 26.1 · v2.5.7")
    }

    func testPhonesOfTheDemo() async throws {
        let api = API(pc: Demo.pc()), before = try await api.phones()
        XCTAssertEqual(before.phones.count, 3)
        XCTAssertNil(before.shared)
        let status = try await api.status()
        XCTAssertEqual(status.me?.admin, true)
        try await api.manage("rename", "tablet", ["name": "Fridge"])
        try await api.manage("role", "tablet", ["role": "control"])
        let row = try await api.phones().phones.first { $0.id == "tablet" }
        XCTAssertEqual([row?.name, row?.role], ["Fridge", "control"])
        do { try await api.manage("remove", "me"); XCTFail("the demo keeps this phone") } catch ApiError.server(let code, _) { XCTAssertEqual(code, 400) }
    }

    func testSaleOfTheInventory() async throws {
        XCTAssertNil(Status([:]).sale) // an older PC, or no sale
        XCTAssertNil(Status(["sale": NSNull()]).sale)
        var s = Sale(["done": 3, "total": 340, "why": "pause", "next": 7, "left": 3367, "open": NSNull(), "pause": 10.0] as JSON)
        XCTAssertEqual(s.line, [t("sp_state", "3", "340"), t("sp_next", "0:07"), t("sp_left", fmtSpan(3367))].joined(separator: " · "))
        XCTAssertNil(s.open)
        XCTAssertEqual([s.faster, s.slower], [5, 15])
        s.pause = 2; XCTAssertEqual([s.faster, s.slower], [nil, 5])
        s.pause = 3600; XCTAssertEqual([s.faster, s.slower], [600, nil])
        s.why = "full"; s.open = 20; s.limit = 15; XCTAssertTrue(s.line.contains(t("sp_full", "20", "15")))
        s.held = true; XCTAssertTrue(s.line.contains(t("sp_held")))

        let api = API(pc: Demo.pc())
        func sale() async throws -> Sale? { try await api.status().sale }
        _ = try await api.action("sale_hold")
        var now = try await sale(); XCTAssertEqual(now?.held, true)
        _ = try await api.action("sale_go_on"); _ = try await api.action("sale_pace", ["seconds": 30])
        now = try await sale(); XCTAssertEqual(now?.held, false); XCTAssertEqual(now?.pause, 30)
        for (name, body) in [("sale_pace", ["seconds": 1]), ("sale_start", [:])] as [(String, JSON)] {
            do { _ = try await api.action(name, body); XCTFail(name) } catch ApiError.server(let code, _) { XCTAssertEqual(code, 400) }
        }
        _ = try await api.action("sale_stop")
        now = try await sale(); XCTAssertNil(now)
    }

    func testSelfDestruct() async throws {
        XCTAssertNil(Status([:]).boom) // an older PC
        XCTAssertEqual(Status([:]).startFilter(.playtime), "all")
        let s = Status(["lists": ["playtime": "open", "free": "waiting", "achievements": "unheard of"] as JSON])
        XCTAssertEqual(GameList.allCases.map { s.startFilter($0) }, ["open", "all", "waiting"])
        let at = ContinuousClock.now, key = Armed(["token": "k", "seconds": 5, "count": 900], at: at)
        XCTAssertEqual(key.seconds, 120) // whatever the PC says, never shorter
        XCTAssertEqual([0.0, 119.5, 120, 400].map { key.left(at + .seconds($0)) }, [120, 1, 0, 0])
        XCTAssertEqual([720.0, 721].map { key.over(at + .seconds($0)) }, [false, true])
        let b = Boom(["phase": "running", "count": 900, "running": 417, "before": ["crashed": true, "seconds": 47, "peak": 417, "last": "Hades"] as JSON])
        XCTAssertTrue(b.on)
        XCTAssertTrue(b.phone) // a PC before v3.0.2 lets every phone that may control it
        XCTAssertFalse(Boom(["phone": false]).phone)
        XCTAssertEqual(key.warning, t("boom_warning", 900.formatted()))
        XCTAssertEqual(Armed(["count": 41, "what": "real", "real": 41]).warning, t("boom_warning_real", "41"))
        XCTAssertEqual(Armed(["count": 900, "what": "both", "real": 41]).warning, t("boom_warning_both", 900.formatted(), "41"))
        XCTAssertTrue(b.before?.facts.contains("47 s") == true)
        XCTAssertEqual([120, 9, 3599, 7205].map(fmtTimer), ["2:00", "0:09", "59:59", "2:00:05"])

        let api = API(pc: Demo.pc()), mine = try await api.arm()
        XCTAssertGreaterThan(mine.count, 0)
        do { try await api.action("boom_start", ["token": mine.token]); XCTFail("nobody skips the timer") } catch ApiError.server(let code, _) { XCTAssertEqual(code, 409) }
        try await api.action("boom_cancel", ["token": mine.token])
        let status = try await api.status()
        XCTAssertEqual(status.boom?.on, false)
    }

    func testPushInfoAndCapability() {
        XCTAssertFalse(Ping([:]).canPush)
        XCTAssertTrue(Ping(["capabilities": ["status", "push"]]).canPush)
        let p = PushInfo(["enabled": true, "topic": "sia-a", "server": PushInfo.defaultServer, "state": "ok", "error": "", "new": 1])
        XCTAssertTrue(p.enabled)
        XCTAssertEqual(p.topic, "sia-a")
        XCTAssertEqual(PushInfo([:]), PushInfo())
    }

    func testFormatPlaceholders() {
        XCTAssertEqual(L10n.format("%1$s of %2$d", ["a", 3]), "a of 3")
        XCTAssertEqual(L10n.format("%2$s-%1$s", ["a", "b"]), "b-a")
        XCTAssertEqual(L10n.format("%s %d %%", ["x", 5]), "x 5 %")
        XCTAssertEqual(L10n.pick(["zh-Hant-TW"]), "zh-TW")
        XCTAssertEqual(["pt", "pt-BR", "pt-PT", "pt-AO"].map { L10n.pick([$0]) }, ["pt-BR", "pt-BR", "pt-PT", "pt-PT"])
        XCTAssertEqual(["es", "es-ES", "es-DE", "es-MX", "es-419", "es-Latn-AR"].map { L10n.pick([$0]) }, ["es", "es", "es", "es-419", "es-419", "es-419"])
        XCTAssertEqual(L10n.pick(["xx", "de-DE"]), "de")
    }

    func testEveryLanguageHasTheNewTexts() {
        for lang in L10n.languages {
            let table = L10n.load(lang, bundle: .main)
            XCTAssertFalse(table.isEmpty, lang)
            XCTAssertNotNil(table["ios_look"], "\(lang): ios_look")
        }
    }

    /// v3.6.9: only who picks a dialect gets one, and what it lacks is said in the language it belongs to.
    func testDialects() throws {
        defer { L10n.setUp(preferred: ["en"], dialect: "") }
        L10n.setUp(preferred: ["bar-DE", "gsw-CH", "nds", "de"], dialect: "")
        XCTAssertEqual(L10n.language, "de")
        XCTAssertEqual(L10n.dialects.map(\.code), ["bar", "nds", "gsw"])
        for d in L10n.dialects {
            XCTAssertFalse(L10n.languages.contains(d.code))
            L10n.setUp(preferred: ["\(d.code)-CH", "fr"], dialect: "")
            XCTAssertEqual(L10n.language, "de")     // v3.7.0: the language it belongs to, not the next one
            L10n.setUp(preferred: ["fr"], dialect: d.code)
            XCTAssertEqual(L10n.language, d.code); XCTAssertEqual(L10n.known, "de"); XCTAssertEqual(d.of, "de")
            XCTAssertNotEqual(t("dialects_hint"), L10n.load("de", bundle: .main)["dialects_hint"])
            XCTAssertEqual(Voice.spoken(AppPrefs(), phone: "fr-FR"), "de-DE")
            XCTAssertEqual(Voice.spoken(AppPrefs(), phone: "de-AT"), "de-AT")
        }
        L10n.setUp(preferred: ["fr"], dialect: "klingon")
        XCTAssertEqual(L10n.language, "fr")
    }

    func testStatusParsingIsLenient() {
        let s = Status(["host": "PC", "playtime": ["running": true, "slots": "32", "progress": 0.5],
                        "active": [["appid": 440, "name": "TF2", "hours": 1.5, "unknown": [1]]]])
        XCTAssertEqual(s.host, "PC")
        XCTAssertTrue(s.playtime.running)
        XCTAssertEqual(s.playtime.slots, 32)
        XCTAssertEqual(s.active.first?.hours, 1.5)
        XCTAssertEqual(s.free.available, true)
    }

    /// v3.7.2: the time for the games of now, and the one with everything Free Packages still brings.
    func testBothTimesOfTheLibrary() async throws {
        let old = Status(["playtime": ["eta": "12 h", "progress": 0.5] as JSON]).playtime      // a PC before v3.7.2
        XCTAssertEqual(old.eta, "12 h"); XCTAssertEqual(old.etaAll, ""); XCTAssertEqual(old.coming, 0)
        let api = API(pc: Demo.pc())
        try await api.action("free_stop")
        var p = try await api.status().playtime
        XCTAssertEqual(p.etaAll, "")                            // Free Packages is off: nothing is to come
        try await api.action("free_start")
        p = try await api.status().playtime
        XCTAssertTrue(p.etaAll.hasPrefix("~")); XCTAssertNotEqual(p.etaAll, "~" + p.eta)
        XCTAssertGreaterThan(p.coming, 0); XCTAssertGreaterThan(p.progressAll, 0); XCTAssertLessThan(p.progressAll, p.progress)
        try await api.action("free_stop")
    }

    func testFlutterPairingsDecode() throws {
        let json = #"[{"id":"a1","host":"10.0.0.2","port":8765,"token":"K7QM3XRP","name":"PC","fp":"ab","secret":"s","lastSeq":5,"offlineMinutes":5}]"#
        let list = try JSONDecoder().decode([PC].self, from: Data(json.utf8))
        XCTAssertEqual(list.first?.offlineMinutes, 15)
        XCTAssertEqual(list.first?.baseURL, "https://10.0.0.2:8765")
        XCTAssertTrue(list.first?.notify ?? false)
    }

    func testBesideTheVersionStandsTheSystemOfThePC() throws {
        let name = t("app_desktop")
        XCTAssertNotEqual(name, "app_desktop")
        var pc = PC(id: "x", host: "h", port: 1, token: "T")
        XCTAssertEqual(pc.programLabel, "")
        pc.app = "python"
        XCTAssertEqual(pc.programLabel, name)
        let s = Status(["app": "Desktop app (Windows 11)", "os": "Windows 11"])
        pc.app = s.app; pc.os = s.os
        XCTAssertEqual(try JSONDecoder().decode(PC.self, from: JSONEncoder().encode(pc)).programLabel, "\(name) (Windows 11)")
    }

    func testTitlesOfTheChangeLog() {
        let desktop = t("app_desktop"), phone = t("app_phone")
        XCTAssertEqual(ChangeLog.title("shared", "2.4.1"), "✨ \(desktop) + \(phone)")
        XCTAssertEqual(ChangeLog.title("shared", "2.2.8"), "")
        XCTAssertEqual([ChangeLog.title("python", "2.4.1"), ChangeLog.title("mobile", "2.4.1")], ["🖥️ \(desktop)", "📱 \(phone)"])
    }

    func testPrefsDefaultsAndStartScreen() throws {
        let p = try JSONDecoder().decode(AppPrefs.self, from: Data(#"{"start":"last","hidden":["b"],"lastOpen":"a","cornerRadius":99}"#.utf8))
        XCTAssertEqual(p.cornerRadius, 32)
        XCTAssertEqual(p.look, "auto")
        XCTAssertEqual(p.startPC(["a", "b"]), "a")
        XCTAssertEqual(AppPrefs().startPC(["a"]), "a")
        XCTAssertNil(AppPrefs().startPC(["a", "b"]))
        var q = p; q.look = "solid"; q.resetDesign()
        XCTAssertEqual(q.look, "auto"); XCTAssertEqual(q.start, "last")
    }

    func testWithoutTheOverviewThereIsAlwaysAPC() throws {
        var p = AppPrefs()
        p.setOverview(false, ["a", "b"], open: "b")
        XCTAssertEqual(p.start, "b")
        XCTAssertEqual(p.startPC(["a", "b"]), "b")
        XCTAssertEqual(p.startPC(["a"]), "a") // the main PC was removed
        XCTAssertNil(p.startPC([]))
        p.lastOpen = "a"
        XCTAssertEqual(p.startPC(["a", "b"]), "b")
        p.start = "last"
        XCTAssertEqual(p.startPC(["a", "b"]), "a")
        p.setOverview(false, ["a", "b"], open: "b")
        XCTAssertEqual(p.start, "last")
        p.resetDesign()
        XCTAssertFalse(p.overview)
        XCTAssertEqual(try JSONDecoder().decode(AppPrefs.self, from: JSONEncoder().encode(p)), p)
        XCTAssertTrue(try JSONDecoder().decode(AppPrefs.self, from: Data("{}".utf8)).overview)
    }

    func testReach() throws {
        // the same cases as in the Android app
        let cases: [(String, Reach)] = [
            ("192.168.1.20", .home), ("10.0.0.2", .home), ("172.31.0.1", .home), ("172.32.0.1", .direct), ("100.101.102.103", .tailscale),
            ("100.128.0.1", .direct), ("8.8.8.8", .direct), ("gaming-pc", .home), ("PC.local", .home), ("pc.tail1234.ts.net", .tailscale),
            ("pc.example.com", .direct), ("fd7a:115c:a1e0::1", .tailscale), ("[fe80::1]", .home), ("2a02::1", .direct),
        ]
        for (host, way) in cases {
            XCTAssertEqual(Reach.of(host, far: false), way, host)
            XCTAssertEqual(Reach.of(host, far: true), .cloudflare)
        }
    }

    func testOfflineAlarm() {
        L10n.setUp(preferred: ["en"])
        var pc = PC(id: "x", host: "h", port: 1, token: "t")
        pc.lastOkMs = 1_000; pc.offlineMinutes = 30
        let (quiet, n0) = Background.offlineStep(pc, reachable: false, nowMs: 1_000 + 10 * 60_000)
        XCTAssertNil(n0); XCTAssertFalse(quiet.offlineAlerted)
        let (alerted, n1) = Background.offlineStep(pc, reachable: false, nowMs: 1_000 + 31 * 60_000)
        XCTAssertNotNil(n1); XCTAssertTrue(alerted.offlineAlerted)
        let (back, n2) = Background.offlineStep(alerted, reachable: true, nowMs: 5_000_000)
        XCTAssertNotNil(n2); XCTAssertFalse(back.offlineAlerted)
    }

    func testEventTextsFollowTheSwitches() {
        L10n.setUp(preferred: ["en"])
        let e = RemoteEvent(["seq": 3, "kind": "playtime_started"])
        XCTAssertNil(Background.text(e))
        var p = AppPrefs(); p.notifyStarted = true
        XCTAssertNotNil(Background.text(e, prefs: p))
        XCTAssertNotNil(Background.text(RemoteEvent(["kind": "game_finished", "name": "TF2"])))
        XCTAssertEqual(Background.text(RemoteEvent(["kind": "notice", "text": "Winter Sale"])), "Winter Sale")
        XCTAssertNil(Background.text(RemoteEvent(["kind": "notice"])))
    }

    // v2.3.7: what the letter box and Apple get to see for a push
    func testPushWordsFollowTheSwitches() {
        L10n.setUp(preferred: ["en"])
        var p = AppPrefs()
        XCTAssertEqual(ApplePush.words(p)["playtime_stopped"], "Playtime stopped with work left")
        XCTAssertEqual(ApplePush.words(p)["game_finished"], "PC activity") // the name of the game stays at home
        XCTAssertNil(ApplePush.words(p)["free_started"])
        p.notifyStopped = false; p.notifyStarted = true
        XCTAssertNil(ApplePush.words(p)["playtime_stopped"])
        XCTAssertNotNil(ApplePush.words(p)["free_started"])
        XCTAssertTrue(ApplePush.words(p).keys.allSatisfy { $0.range(of: "^[a-z_]{1,40}$", options: .regularExpression) != nil })
    }

    // v2.0.6: the demo answers every request of the app, without a network
    func testDemoAnswersEveryPage() async throws {
        let api = API(pc: Demo.pc())
        let ping = try await api.ping()
        XCTAssertTrue(ping.canDetails); XCTAssertFalse(ping.canPush)
        let status = try await api.status()
        XCTAssertTrue(status.playtime.running)
        XCTAssertEqual(status.active.count, status.playtime.active)
        for list in GameList.allCases {
            let page = try await api.games(list, filter: "all", query: "", offset: 0)
            XCTAssertEqual(page.items.count, page.total); XCTAssertGreaterThan(page.total, 5)
            for g in page.items { XCTAssertTrue(Demo.isDemo(g.appid)); XCTAssertNil(g.headerURL); XCTAssertNil(g.capsuleURL) }
            let past = try await api.games(list, filter: "all", query: "potato", offset: 99)
            XCTAssertEqual(past.total, 1); XCTAssertTrue(past.items.isEmpty)
        }
        let details = try await api.details()
        XCTAssertEqual(details.stats?.buckets.reduce(0) { $0 + $1.count }, details.stats?.games)
        XCTAssertEqual(details.rank?.steps.count, 3)
        let cost = try XCTUnwrap(details.cost)          // v3.0.9
        XCTAssertEqual(cost.periods.map(\.id), PowerCost.keys); XCTAssertEqual(cost.first?.id, "month"); XCTAssertNil(cost.extraWatts); XCTAssertTrue(cost.typical)
        XCTAssertNil(Details(["cost": NSNull()]).cost); XCTAssertNil(Details([:]).cost)
        XCTAssertEqual(PowerCost(["main": "week", "periods": ["all": ["cost": 2.5] as JSON] as JSON]).first?.cost, 2.5)
        let first = try XCTUnwrap(status.active.first)
        let game = try await api.game(first.appid)
        XCTAssertNotNil(game.playRun); XCTAssertNotNil(game.price); XCTAssertEqual(game.rivals.map(\.cases.count), [3, 3])
        let ach = try await api.achievements(first.appid)
        XCTAssertEqual(ach.items.filter { $0.unlocked == true }.count, first.achUnlocked)
        let events = try await api.events(since: 0)
        XCTAssertTrue(events.events.isEmpty)
        _ = try await api.logPage()
    }

    func testPlayersToCatchUpWith() {
        let cases: [JSON] = [["case": "still", "kind": "reached", "days": 669.5], ["case": "nonstop", "kind": "keeps", "days": NSNull()],
                             ["case": "backwards", "kind": "passed"], ["case": "same", "kind": "someday"]]      // the last two: a newer PC
        let g = GameDetails(["chase": ["pace": 24.0, "players": [["name": "Place 1", "hours": 17268.0, "cases": cases] as JSON]] as JSON])
        XCTAssertEqual(g.pace, 24)
        XCTAssertEqual(g.rivals, [.init(name: "Place 1", hours: 17268, cases: [.init(id: "still", kind: "reached", days: 669.5), .init(id: "nonstop", kind: "keeps")])])
        XCTAssertTrue(GameDetails(["chase": NSNull()]).rivals.isEmpty)
        XCTAssertTrue(GameDetails([:]).rivals.isEmpty)       // an older PC
    }

    /// v3.0.4: every open trading card in one sweep.
    func testTradingCards() async throws {
        let c = TradingCards(["on": true, "ready": true, "hold": true, "loaded": true, "count": 3, "drops": 6, "minutes": 95, "arrived": 1,
                              "games": [["appid": 1, "name": "A", "drops": 2, "state": "waiting", "warm": NSNull(), "next": NSNull()], ["appid": 2, "name": "B", "drops": 1, "state": "running", "next": 12],
                                        ["appid": 3, "name": "C", "drops": 3, "state": "warming", "warm": 40, "next": NSNull()]] as [JSON],
                              "came": [["at": 5, "appid": 2, "name": "B", "card": "Bee", "left": 1]] as [JSON]])
        XCTAssertEqual(c.now?.name, "B"); XCTAssertEqual(c.now?.next, 12); XCTAssertEqual(c.games[2].warm, 40); XCTAssertNil(c.games[0].next); XCTAssertEqual(c.came.first?.card, "Bee")
        XCTAssertEqual(cardLine(c), "B: " + t("cards_state_next", fmtHM(12)))
        XCTAssertNil(Details(["stats": NSNull()]).cards) // a PC before v3.0.4
        // v3.3.1: the card watch says when it looked and why it waits
        XCTAssertNil(c.watch)
        let wait = TradingCards(["watch": ["on": true, "at": 100, "next": 200, "games": 1, "drops": 2, "why": "few", "min": 5, "which": "new"] as JSON]).watch
        XCTAssertEqual(wait.map(watchLines)?.dropFirst().joined(separator: "|"), t("cards_sum", 1.formatted(), 2.formatted()) + "|" + t("cw_why_few", 5.formatted()))
        XCTAssertEqual(watchLines(.init(["on": false])), [t("cw_off")]); XCTAssertEqual(watchLines(.init(["on": true])), [t("cw_soon")])
        XCTAssertEqual(watchLines(.init(["on": true, "at": 100, "which": "new"])).last, t("cw_none_new"))
        let api = API(pc: Demo.pc()), ping = try await api.ping()
        XCTAssertTrue(ping.can("cards_start"))
        let before = try await api.details().cards
        XCTAssertEqual(before?.on, false); XCTAssertEqual(before?.games.reduce(0) { $0 + $1.drops }, before?.drops)
        try await api.action("cards_start")
        let during = try await api.details().cards, status = try await api.status()
        XCTAssertEqual(during?.now?.state, "running"); XCTAssertEqual(status.playtime.paused, "cards"); XCTAssertEqual(status.playtime.active, 0)
        try await api.action("cards_stop")
        let after = try await api.status()
        XCTAssertEqual(after.playtime.paused, "")
    }

    /// v3.2.0: games that lost their 100 %.
    /// Hidden games (v3.2.2) leave the lists, but they go on running and there is a way back.
    func testHideAndShowAgain() async throws {
        let api = API(pc: Demo.pc()), id = 900_000_012 // the last one, so that no other test misses it
        let ping = try await api.ping(), before = try await api.games(.playtime, filter: "all", query: "", offset: 0)
        XCTAssertTrue(ping.capabilities.contains("action:game_hide"))
        _ = try await api.action("game_hide", ["appid": id])
        let hidden = try await api.hidden(), left = try await api.games(.playtime, filter: "all", query: "", offset: 0), status = try await api.status(), game = try await api.game(id)
        XCTAssertEqual(hidden.map(\.appid), [id]); XCTAssertEqual(left.total, before.total - 1); XCTAssertEqual(status.hidden, 1); XCTAssertEqual(game.hidden, true)
        XCTAssertFalse(status.active.contains { $0.appid == id })
        _ = try await api.action("game_unhide", ["all": true])
        let after = try await api.hidden(), shown = try await api.game(id)
        XCTAssertTrue(after.isEmpty); XCTAssertEqual(shown.hidden, false)
        XCTAssertNil(GameDetails(["appid": 1]).hidden) // an older PC: no button
        XCTAssertEqual(Route(url: URL(string: "steamidle://hidden")!), .hidden)
    }

    func testGamesThatLostTheir100Percent() async throws {
        let at = 1_798_000_000
        func game(_ id: Int, _ kind: String, _ more: JSON = [:]) -> JSON {
            ["appid": id, "name": "G\(id)", "kind": kind, "before": 10, "total": 14, "unlocked": 10, "at": at].merging(more) { $1 }
        }
        let p = PerfectGames(["on": true, "perfect": 146, "open": 3, "good": at, "again": "wait", "wait_days": 7,
                              "games": [game(1, "new"), game(2, "gone", ["muted": true]), game(3, "old"), game(4, "new", ["back": at]), game(5, "new", ["free": at])]])
        let say = p.games.map { lostState(p, $0) }
        XCTAssertEqual(say, [t("pf_state_wait", fmtDay(at + 7 * 86_400)), t("pf_state_wait", fmtDay(at + 7 * 86_400)) + " · " + t("pf_muted"), t("pf_state_hand"), t("pf_state_back", fmtDay(at)), t("pf_state_free")])
        XCTAssertEqual(p.games.prefix(3).map(lostWhat), [t("pf_what_new") + " (+4)", t("pf_what_gone"), t("pf_what_old")])
        XCTAssertEqual(p.games.filter(\.waits).map(\.id), [1, 2, 3])
        XCTAssertEqual(perfectLine(p), t("pf_sum", "146", "3"))
        XCTAssertNil(Details(["stats": NSNull()]).perfect) // a PC before v3.2.0
        XCTAssertEqual(Route(url: Route.perfect.url), .perfect)
        let api = API(pc: Demo.pc())
        let beforePage = try await api.details()
        let before = try XCTUnwrap(beforePage.perfect)
        XCTAssertEqual(before.count, 1); XCTAssertEqual(before.open, 3); XCTAssertEqual(before.games.filter(\.waits).count, 3)
        do { try await api.action("perfect_again"); XCTFail("must ask first") } catch ApiError.server(let code, _) { XCTAssertEqual(code, 400) }
        try await api.action("perfect_again", ["appid": before.games[0].id, "confirm": true])
        try await api.action("perfect_mute", ["appid": before.games[1].id, "value": true])
        let afterPage = try await api.details()
        let after = try XCTUnwrap(afterPage.perfect)
        XCTAssertEqual(after.games.filter(\.waits).count, 2); XCTAssertTrue(after.games[1].muted)
        try await api.action("perfect_again", ["confirm": true])
        let donePage = try await api.details()
        let done = try XCTUnwrap(donePage.perfect)
        XCTAssertEqual(done.games.filter(\.waits).count, 0)
    }

    /// v3.2.9: hidden from the Steam friends while something idles.
    func testHiddenFromTheFriends() async throws {
        func say(_ j: JSON) -> String { Invisible(j).text }
        XCTAssertEqual(say(["on": true, "phase": "idle"]), t("iv_st_idle"))
        XCTAssertEqual(say(["on": true, "phase": "idle", "skip": true]), t("iv_st_skip"))
        XCTAssertEqual(say(["on": true, "phase": "hiding", "status": "invisible"]), t("iv_st_busy"))
        XCTAssertEqual(say(["on": true, "phase": "hidden", "status": "offline", "sure": true]), t("iv_st_hidden", t("iv_s_offline")))
        XCTAssertEqual(say(["on": true, "phase": "hidden", "status": "invisible"]), t("iv_st_hidden", t("iv_s_invisible")) + " " + t("iv_unsure"))
        XCTAssertEqual(say(["on": true, "phase": "back", "status": "invisible", "left": 42]), t("iv_st_hidden", t("iv_s_invisible")) + " " + t("iv_st_back", "42"))
        XCTAssertEqual(say(["on": true, "phase": "failed", "why": "something new"]), t("iv_why_open"))
        XCTAssertEqual(say(["on": true, "phase": "failed", "why": "stuck", "status": "trade"]), t("iv_why_stuck", t("iv_s_online")))
        XCTAssertNil(Details(["invisible": ["on": false, "phase": "idle"] as JSON]).invisible)
        XCTAssertNil(Details([:]).invisible) // a PC before v3.2.9
        let api = API(pc: Demo.pc())
        let first = try await api.details()
        XCTAssertEqual(first.invisible?.hidden, true)
        try await api.action("inv_show")
        let second = try await api.details()
        XCTAssertEqual(second.invisible?.hidden, false); XCTAssertEqual(second.invisible?.skip, true)
        try await api.action("inv_hide")
        let third = try await api.details()
        XCTAssertEqual(third.invisible?.hidden, true)
        try await api.action("inv_show")
        try await api.action("stop_all")
        let last = try await api.details()
        XCTAssertEqual(last.invisible?.skip, false)
    }

    func testDemoObeysAndAsksBeforeUnlocking() async throws {
        let api = API(pc: Demo.pc())
        do { try await api.action("achievements_start"); XCTFail("must ask first") } catch ApiError.server(let code, _) { XCTAssertEqual(code, 400) }
        try await api.action("playtime_stop")
        var s = try await api.status()
        XCTAssertFalse(s.playtime.running); XCTAssertTrue(s.active.isEmpty)
        try await api.action("playtime_start")
        try await api.action("set_playtime_slots", ["value": 2])
        s = try await api.status()
        XCTAssertEqual(s.active.count, 2)
        try await api.action("set_playtime_slots", ["value": 4])
    }

    // MARK: - voice commands (v3.1.1)

    private func heard(_ kind: String, sure: Bool = true, _ more: JSON = [:]) -> Heard { Heard(["heard": "x", "kind": kind, "sure": sure].merging(more) { $1 }) }

    func testTheDemoKnowsItsExamplesInEveryLanguage() async throws {
        defer { L10n.setUp(preferred: ["en"]) }
        let api = API(pc: Demo.pc())
        for (lang, _) in Voice.languages {
            L10n.setUp(preferred: [lang])
            XCTAssertEqual(L10n.language, lang)
            let hints = try await api.voiceHints()
            XCTAssertEqual(hints.count, 12)
            var kinds: [String] = []
            for text in Voice.examples(hints) {
                let got = try await api.voice(text, lang)
                XCTAssertTrue(got.sure, "\(lang) \(text)")
                XCTAssertEqual(got.text, text)
                kinds.append(got.kind)
            }
            XCTAssertEqual(kinds, ["game_start", "game_stop", "stop_all", "start", "slots", "open", "status"], lang)
        }
        XCTAssertEqual(Set(Voice.languages.map(\.app)), Set(L10n.languages))
    }

    func testVoiceOrders() async throws {
        L10n.setUp(preferred: ["de"]); defer { L10n.setUp(preferred: ["en"]) }
        let s = try await API(pc: Demo.pc()).status()
        let games: JSON = ["games": [["appid": 7, "name": "Hades", "state": ""], ["appid": 8, "name": "Hades II", "state": "running"], ["appid": 9, "name": "Hade", "state": "excluded"]]]
        let start = heard("game_start", games), order = try XCTUnwrap(start.order(s))
        XCTAssertEqual(order.title, "Hades starten"); XCTAssertEqual(order.action, "game_toggle"); XCTAssertEqual(order.note, "")
        XCTAssertEqual(J.i(order.extra["appid"]), 7); XCTAssertEqual(J.s(order.extra["want"]), "start")
        XCTAssertEqual(start.others.map(\.note), [t("vo_running"), t("vo_excluded")])
        XCTAssertEqual(heard("game_stop", games).order(s)?.note, t("vo_idle"))
        XCTAssertEqual(heard("slots", ["value": 12]).order(s)?.title, "Spiele gleichzeitig: 12")
        XCTAssertEqual(heard("open", games).order(s)?.action, "")
        for kind in ["status", "unknown", "something_new", ""] { XCTAssertNil(heard(kind).order(s)) }
        // only a tap runs what the PC doubts and what cannot be undone
        let stop = heard("stop_all"), doubt = heard("stop_all", sure: false), unlock = heard("start", ["part": "achievements"])
        func wait(_ ask: String, _ h: Heard) throws -> Int? { var p = AppPrefs(); p.voiceAsk = ask; return Voice.wait(p, h, try XCTUnwrap(h.order(s))) }
        XCTAssertEqual(try Voice.asks.map { try wait($0, stop) }, [nil, 3, 0])
        for ask in Voice.asks { XCTAssertNil(try wait(ask, doubt)); XCTAssertNil(try wait(ask, unlock)) }
        XCTAssertTrue(J.b(unlock.order(s)?.extra["confirm"]))
        XCTAssertEqual(AppPrefs().voiceAsk, "always")
    }

    func testVoiceLanguagesAndSettings() throws {
        L10n.setUp(preferred: ["de"]); defer { L10n.setUp(preferred: ["en"]) }
        var p = AppPrefs()
        XCTAssertEqual(Voice.spoken(p, phone: "de-AT"), "de-AT"); XCTAssertEqual(Voice.spoken(p, phone: "en-US"), "de-DE")
        p.voiceLang = "zh-TW"; p.voiceAsk = "soon"; p.voiceButton = false; p.voiceAuto = false; p.voiceLocal = true
        XCTAssertEqual(Voice.spoken(p, phone: "zh-Hans-CN"), "zh-TW")
        XCTAssertEqual(p.shared["voice_lang"], "zh-tw")
        XCTAssertEqual(try JSONDecoder().decode(AppPrefs.self, from: JSONEncoder().encode(p)), p)
        var q = AppPrefs()
        for (name, text) in p.shared { XCTAssertTrue(q.take(name, text), name) }
        XCTAssertEqual(q, p)
        // who shared everything before v3.1.1 also shares this topic, who chose does not
        func old(_ topics: Set<String>) throws -> Set<String> {
            var before = AppPrefs(); before.chatSyncMore = topics
            var j = try JSONSerialization.jsonObject(with: JSONEncoder().encode(before)) as? JSON ?? [:]
            j["chatSyncKnown"] = nil
            return try JSONDecoder().decode(AppPrefs.self, from: JSONSerialization.data(withJSONObject: j)).chatSyncMore
        }
        let all = Set(AppPrefs.topics)
        XCTAssertEqual(try old(all.subtracting(["voice"])), all)
        XCTAssertFalse(try old(all.subtracting(["voice", "log"])).contains("voice"))
        XCTAssertEqual(Route(url: URL(string: "steamidle://voice")!), .voice)
    }

    func testOnlyTheDemoAddressIsTheDemo() {
        XCTAssertTrue(Demo.handles(Demo.pc().baseURL))
        XCTAssertFalse(Demo.handles("https://192.168.1.5:8765"))
        XCTAssertFalse(Demo.handles("http://demo.invalid.example.com:1"))
        XCTAssertFalse(Demo.isDemo(440))
    }

    func testAppSaysWhoseProductItIs() {
        for lang in L10n.languages {
            L10n.setUp(preferred: [lang])
            XCTAssertTrue(t("ios_not_valve").contains("Valve"), lang)
            XCTAssertLessThanOrEqual(t("ios_app_name").count, 30, lang)  // Apple's limit for names
        }
        L10n.setUp(preferred: ["en"])
    }

    // MARK: - v2.4.9

    func testHoursCountOnBetweenTwoAnswers() {
        let d = Details(["rank": ["total_hours": 16756.86, "running": 32, "reached": 10000, "steps": [["hours": 20000]],
                                  "paid": ["total_hours": 8398.5, "running": 0],
                                  "known": ["total_hours": 12000.5, "running": 3, "left_out": 40], "ladder": ["at": 1, "hours": 12185.92]] as JSON])
        let rank = d.rank!
        XCTAssertEqual(rank.live(since: d.read, now: d.read.addingTimeInterval(90)), 16757.66, accuracy: 0.001)
        XCTAssertEqual(rank.live(since: d.read, now: d.read.addingTimeInterval(-5)), 16756.86)
        XCTAssertEqual(rank.live(since: d.read, now: d.read.addingTimeInterval(86400)), 16756.86 + 32.0 / 6, accuracy: 0.001)
        XCTAssertEqual(rank.share(at: 15000), 0.5)
        XCTAssertEqual(d.paidRank?.live(since: d.read, now: d.read.addingTimeInterval(90)), 8398.5)
        XCTAssertEqual(d.knownRank?.total, 12000.5)
        XCTAssertEqual(d.learning, 40)
        XCTAssertEqual(d.ladderHours, 12185.92)
        XCTAssertEqual(d.places, LadderPlaces()) // a PC before v2.9.2
        XCTAssertEqual(rank.decimals, 2) // an older PC says nothing about them
        XCTAssertEqual([5, 0, 99, -1].map { RankInfo(["decimals": $0]).decimals }, [5, 0, 20, 0])
        L10n.setUp(preferred: ["en"])
        XCTAssertTrue(fmtHours2(0.123456, 5).contains("12346"))
        XCTAssertNil(Details(["rank": ["total_hours": 5] as JSON]).paidRank)     // an older PC
        XCTAssertNil(Details(["rank": ["total_hours": 5] as JSON]).knownRank)
    }

    /// v2.9.2: the own places and the next ones, also below the named players.
    func testPlacesOnTheLadder() {
        let own: [JSON] = [["area": "country", "place": 8685, "gain": 132, "since": 1798000000], ["area": "world", "place": 202410, "gain": NSNull(), "since": 0]]
        let next: [JSON] = [["place": 8650, "ahead": 35, "hours": 28.5, "days": 0.04], ["place": 8600, "ahead": 85, "days": NSNull()]]
        let p = Details(["rank": ["ladder": ["area": "country", "measured": 5, "ranks": own, "next": next] as JSON] as JSON]).places
        XCTAssertEqual(p.own.map(\.place), [8685, 202410])
        XCTAssertEqual(p.own.map(\.gain), [132, nil])
        XCTAssertEqual(p.next.map(\.id), [8650, 8600])
        XCTAssertEqual(p.next.map(\.days), [0.04, nil])
        XCTAssertEqual([p.area, String(p.measured)], ["country", "5"])
    }

    /// v3.0.0: country, region and world are all there, to switch without a question.
    func testPlacesOfEveryArea() {
        let near: JSON = ["measured": 5, "next": [["place": 8650] as JSON]], far: JSON = ["measured": 7, "next": [["place": 199000] as JSON]]
        let p = Details(["rank": ["ladder": ["area": "country", "measured": 5, "next": [["place": 8650] as JSON], "areas": ["country": near, "world": far] as JSON] as JSON] as JSON]).places
        XCTAssertEqual([p.of("").area, p.of("world").area, p.of("region").area], ["country", "world", "country"])
        XCTAssertEqual(p.of("world").next.map(\.id), [199000])
        XCTAssertEqual(p.of("world").measured, 7)
    }

    /// v3.0.0: Steam Ladder can be asked again from the phone, with the limit below.
    func testAskingTheLadder() throws {
        let known: JSON = ["at": 1798000000, "hours": 13160.62]
        let button: JSON = ["busy": false, "error": "", "wait": 12, "fresh_at": 1798014460, "requests": 14, "most": 1000]
        let d = Details(["rank": ["ladder": known, "ladder_ask": button] as JSON])
        XCTAssertEqual(d.ladderAt, 1798000000)
        let ask = try XCTUnwrap(d.ladderAsk)
        XCTAssertEqual([ask.wait, ask.freshAt, ask.requests, ask.most], [12, 1798014460, 14, 1000])
        let read = Date(timeIntervalSince1970: 1798000000)
        XCTAssertFalse(ask.free(since: read, now: read.addingTimeInterval(11)))
        XCTAssertTrue(ask.free(since: read, now: read.addingTimeInterval(12)))
        XCTAssertTrue(ask.rereads)
        XCTAssertEqual(Details(["rank": ["ladder_ask": ["rereads": false] as JSON] as JSON]).ladderAsk?.rereads, false)     // v4.0.7: a patron
        XCTAssertNil(Details(["rank": ["ladder": known] as JSON]).ladderAsk)     // an older PC, or switched off there
    }

    /// v4.0.7: the whole ranking of Steam Ladder.
    func testWholeRanking() {
        XCTAssertEqual(LadderList().query(offset: 0, limit: 50), "offset=0&limit=50")
        XCTAssertEqual(LadderList(area: "world", words: " a b ").query(offset: 50, limit: 9), "area=world&q=a%20b&offset=50&limit=9")
        let first: JSON = ["place": 1, "id": "76561190000000000", "name": "A", "hours": 180000.0, "gap": 170000.0, "speed": 25.5]
        let second: JSON = ["place": 2, "id": "../x", "name": "B", "me": true, "speed": NSNull()]
        let p = LadderPage(["at": 5, "area": "world", "areas": ["world", "moon", "country"], "names": 1000, "missing": 49620.0, "total": 2, "items": [first, second]] as JSON)
        XCTAssertEqual(p.areas, ["country", "world"]); XCTAssertEqual(p.missing, 49620)
        XCTAssertEqual(p.items.map { $0.profile?.absoluteString }, ["https://steamcommunity.com/profiles/76561190000000000", nil])
        XCTAssertEqual(p.items.map(\.speed), [25.5, nil]); XCTAssertEqual(p.items.map(\.me), [false, true])
        XCTAssertEqual(Route(url: Route.ladder.url), .ladder)
    }

    /// v2.7.6: up to 20 decimals, split into units, the same as on the PC.
    func testZeroAndOneAreNumbers() throws {
        let j = try XCTUnwrap(JSONSerialization.jsonObject(with: Data(#"{"zero":0,"one":1,"yes":true,"no":false}"#.utf8)) as? JSON)
        XCTAssertEqual([J.i(j["zero"], 9), J.i(j["one"], 9), J.i(j["yes"], 9), J.i(j["no"], 9)], [0, 1, 9, 9])
        XCTAssertEqual([J.d(j["zero"], 9), J.d(j["one"], 9), J.d(j["yes"], 9)], [0, 1, 9])
        XCTAssertEqual([J.dn(j["zero"]), J.dn(j["one"]), J.dn(j["yes"])], [0, 1, nil])
        XCTAssertEqual([J.b(j["yes"]), J.b(j["no"], true)], [true, false])
    }

    func testDigitsOfTheTotal() throws {
        let url = try XCTUnwrap(Bundle(for: CoreTests.self).url(forResource: "rank_digits", withExtension: "json"))
        let v = try XCTUnwrap(JSONSerialization.jsonObject(with: Data(contentsOf: url)) as? JSON)
        for c in J.ml(v["cases"]) {
            let ns = RankDigits.nanoseconds(J.d(c["hours"]), running: J.i(c["running"]), seconds: J.d(c["seconds"]))
            let s = RankDigits.split(ns, J.i(c["decimals"])) { J.i(v["made_up"]) }
            XCTAssertEqual(ns, J.i(c["ns"]))
            XCTAssertEqual([String(s.hours), s.clock, s.small], [String(J.i(c["whole"])), J.s(c["clock"]), J.s(c["small"])])
            XCTAssertEqual(RankDigits.fraction(ns, J.i(c["decimals"])), J.s(c["fraction"]))
        }
        L10n.setUp(preferred: ["en"])
        let rank = RankInfo(["total_hours": 234.5, "decimals": 20, "split": true, "rate": 10])
        XCTAssertEqual(rank.exact(since: .now).big, "234 h · 30 min · 00 s")
        XCTAssertEqual(rank.exact(since: .now).fine, "000 ms · 000 µs · 000 ns · 000 ps · 000 fs · 000 as")
        XCTAssertEqual(rank.beat, 1)        // nothing runs, nothing to hurry for
        XCTAssertEqual(RankInfo(["running": 3, "decimals": 4, "split": true, "rate": 10]).beat, 0.1)
        XCTAssertEqual(RankInfo(["total_hours": 5, "decimals": 5]).exact(since: .now).fine, "")     // PC v2.7.3
    }

    // MARK: - messenger (v2.5.8)

    @MainActor func testNotesOfTheMessenger() {
        L10n.setUp(preferred: ["en"])
        var s = ChatState(now: 1)
        s.me = "me"
        let card = ChatCard(s: "", k: "", t: 1, g: "")
        s.people = ["a": ChatPerson(name: "Pixel", kind: "phone", card: card)]
        let secret = ChatMsg(id: "1", from: "a", t: 1, text: "00000000", secret: true), open = ChatMsg(id: "2", from: "a", t: 2, text: "Cow saved")
        s.chats = ["a": ChatTalk(msgs: [secret, open])]
        func words(_ note: String, _ news: [ChatMsg]) -> String { ChatNote.of(s, news.map { NewMsg(chat: "a", msg: $0) }, note).map { "\($0.chat)|\($0.title)|\($0.text)" }.joined() }
        XCTAssertEqual(words("off", [open]), "")
        XCTAssertFalse(words("some", [open]).contains("Pixel"))
        XCTAssertTrue(words("name", [open]).contains("Pixel")); XCTAssertFalse(words("name", [open]).contains("Cow"))
        XCTAssertTrue(words("full", [open]).contains("Cow saved")); XCTAssertFalse(words("full", [secret]).contains("00000000"))
        var p = AppPrefs()
        XCTAssertEqual(ApplePush.words(p)["chat"], t("ch_note_one"))
        p.chatNote = "off"
        XCTAssertNil(ApplePush.words(p)["chat"])
        p.resetDesign()
        XCTAssertEqual(p.chatNote, "off") // nobody expects the look of the app to change this
    }

    @MainActor func testChatsLieSealedOnThePhone() async throws {
        let folder = FileManager.default.temporaryDirectory.appending(path: UUID().uuidString), key = SymmetricKey(size: .bits256)
        defer { try? FileManager.default.removeItem(at: folder) }
        let safe = ChatVault(folder: folder) { key }, first = try safe.chat("ab12")
        _ = try await first.sync(ChatLine(api: API(pc: Demo.pc())))
        withExtendedLifetime(safe) { XCTAssertTrue(first.write("pc", "00000000")) } // without its vault a chat is not saved
        let raw = try Data(contentsOf: folder.appending(path: "ab12"))
        XCTAssertNil(raw.range(of: Data("00000000".utf8))); XCTAssertNil(raw.range(of: Data("seed".utf8)))
        XCTAssertEqual(try ChatVault(folder: folder) { key }.chat("ab12").state, first.state)
        XCTAssertNotEqual(try ChatVault(folder: folder) { SymmetricKey(size: .bits256) }.chat("ab12").state.seed, first.state.seed)
        XCTAssertThrowsError(try ChatVault(folder: folder) { throw ChatVault.Shut() }.chat("ab12"))
        let vault = ChatVault(folder: folder) { key }, old = try vault.chat("ab12")
        vault.forget("ab12"); old.wipe()
        XCTAssertFalse(FileManager.default.fileExists(atPath: folder.appending(path: "ab12").path))
    }

    @MainActor func testTheDemoChatsWithoutAKey() throws {
        let folder = FileManager.default.temporaryDirectory.appending(path: UUID().uuidString)
        let safe = ChatVault(folder: folder) { throw ChatVault.Shut() }
        XCTAssertTrue(try safe.chat(Demo.id) === safe.chat(Demo.id))
        XCTAssertThrowsError(try safe.chat("ab12"))
        XCTAssertFalse(FileManager.default.fileExists(atPath: folder.path))
    }

    @MainActor func testTheDemoWritesBack() async throws {
        let line = ChatLine(api: API(pc: Demo.pc())), chat = ChatClient()
        _ = try await chat.sync(line)
        XCTAssertEqual(chat.state.people.filter { $0.value.canGet }.count, chat.state.people.count)
        XCTAssertTrue(chat.write("pc", "00000000", secret: true, burn: 60))
        _ = try await chat.sync(line)
        let news = try await chat.sync(line)
        XCTAssertEqual(news.map(\.chat), ["pc"]); XCTAssertEqual(news.first?.msg.secret, true); XCTAssertEqual(news.first?.msg.burn, 60)
        XCTAssertEqual(chat.state.chats["pc"]?.msgs.first?.read, ["pc"])
    }

    // MARK: - v2.0.5

    func testRoutes() {
        for route in [Route.chats, .widget, .talk(id: "pc"), .talk(id: "g:0123456789abcdef")] { XCTAssertEqual(Route(url: route.url), route) }
        XCTAssertEqual(Route(url: URL(string: "steamidle://game/440")!), .game(appid: 440, name: ""))
        XCTAssertEqual(Route(url: URL(string: "steamidle://rank")!), .rank)
        XCTAssertNil(Route(url: URL(string: "steamidle://game/none")!))
        XCTAssertNil(Route(url: URL(string: "https://game/440")!))
        XCTAssertEqual(Route.playtime.url.absoluteString, "steamidle://playtime")
        XCTAssertEqual(Background.route(RemoteEvent(["kind": "game_finished", "appid": 440])), "steamidle://game/440")
        XCTAssertEqual(Background.route(RemoteEvent(["kind": "free_claimed"])), "steamidle://free")
        XCTAssertEqual(Background.route(RemoteEvent(["kind": "notice"])), "")
    }

    func testOneMessageInsteadOfMany() {
        func e(_ seq: Int, _ kind: String, _ more: JSON = [:]) -> RemoteEvent { RemoteEvent(more.merging(["seq": seq, "kind": kind]) { a, _ in a }) }
        let many = e(1, "free_claimed", ["count": 29, "names": ["A", "B"]])
        XCTAssertEqual(Background.text(many), t("n_free_many", 29) + "\nA, B …")
        XCTAssertEqual(Background.text(e(1, "free_claimed", ["count": 1])), t("n_free_claimed", 1)) // an older PC
        let games = e(1, "game_finished", ["appid": 5, "name": "A, B", "count": 2, "names": ["A", "B"]])
        XCTAssertEqual(Background.text(games), t("n_games_many", 2) + "\nA, B")
        XCTAssertEqual(Background.route(games), "steamidle://playtime")
        let got = Background.together([many, e(2, "game_finished", ["name": "C"]), e(3, "notice", ["text": "x"]), e(4, "free_claimed", ["count": 1]),
                                       e(5, "game_finished", ["name": "D"]), e(6, "notice", ["text": "y"])])
        XCTAssertEqual(got.map(\.seq), [3, 4, 5, 6])
        XCTAssertEqual([got[1].count, got[2].count], [30, 2])
        XCTAssertEqual(got[2].names, ["C", "D"])
        XCTAssertTrue(AppPrefs().notifyNews)
        XCTAssertEqual(Background.text(e(1, "notice", ["text": "x", "test": true])), "x")
        XCTAssertEqual(PushInfo(["when": ["way": "daily", "hour": 7]]).whenTo?.hour, 7)
        XCTAssertNil(PushInfo([:]).whenTo)
    }

    /// v4.0.2: what a version brings in one line, the same in the Android app.
    func testGistOfAVersion() throws {
        let url = try XCTUnwrap(Bundle(for: CoreTests.self).url(forResource: "changelog", withExtension: "json"))
        let fx = try XCTUnwrap(JSONSerialization.jsonObject(with: Data(contentsOf: url)) as? JSON)
        let cases = try XCTUnwrap(fx["gist"] as? [[String]])
        XCTAssertFalse(cases.isEmpty)
        for c in cases { XCTAssertEqual(ChangeLog.gist(c[0]), c[1]) }
    }

    func testNewVersions() throws {
        let logs = ["shared": "# Log\n\n## [4.0.1] – 2027-01-02\n\n### Neu – Kartenmenü\n- a\n\n## [4.0.0] – 2027-01-02\n\n### Neu – Knoten\n- a\n",
                    "mobile": "## [3.9.4] – 2027-01-01\n\n### Behoben – Handy\n- a\n"]
        let one = VersionNote(["4.0.1"], logs: logs)
        XCTAssertEqual([one.title, one.text], [t("upd_new", "4.0.1"), "Kartenmenü"])
        XCTAssertEqual(VersionNote(["4.0.9"], logs: logs).text, t("vn_tap"))
        XCTAssertEqual(VersionNote(["3.9.4"], logs: logs).text, "Handy")
        let three = VersionNote(["4.0.2", "4.0.1", "4.0.0"], logs: logs)
        XCTAssertEqual([three.title, three.text], [t("vn_many", 3, "4.0.2"), "v4.0.1: Kartenmenü\nv4.0.0: Knoten"])
        XCTAssertEqual(VersionNote(["4.0.2", "4.0.1"], logs: [:]).text, t("vn_tap"))
        let box = try XCTUnwrap(UserDefaults(suiteName: "versions-\(UUID().uuidString)"))
        XCTAssertEqual(VersionNote.untold(["4.0.2", "4.0.10", "4.0.2", "x", "4.0"], in: box), ["4.0.10", "4.0.2"])
        XCTAssertEqual(VersionNote.untold(["4.0.10", "4.0.1"], in: box), [])
        XCTAssertTrue(AppPrefs().notifyVersion)
        XCTAssertEqual(Background.text(RemoteEvent(["kind": "version", "names": ["4.0.1"]])), nil)
        let at = try XCTUnwrap(PushInfo(["when": ["way": "calm", "ver_way": "daily", "ver_hours": 3, "ver_hour": 7]]).whenTo)
        XCTAssertEqual(at.versions, "daily"); XCTAssertEqual([at.versionHours, at.versionHour], [3, 7])
        XCTAssertEqual(PushInfo(["when": ["way": "calm"]]).whenTo?.versions, "") // an older PC
    }

    func testGlanceCountsDownToTheNextGoal() {
        let now = Date(timeIntervalSince1970: 1_000_000)
        func game(_ id: Int, _ hours: Double, _ goal: Double) -> JSON {
            ["appid": id, "name": "G\(id)", "mode": "playtime", "hours": hours, "target_hours": goal, "progress": hours / goal]
        }
        var status = Status(["playtime": ["running": true, "progress": 0.5], "active": [game(1, 1, 10), game(2, 8, 10), game(3, 12, 10)]])
        let g = Glance(status, pc: "PC", now: now)
        XCTAssertEqual(g.next?.appid, 2)
        XCTAssertEqual(g.next?.until, now.addingTimeInterval(2 * 3600))
        XCTAssertEqual(g.next?.from, now.addingTimeInterval(-8 * 3600))
        XCTAssertNil(g.games.first { $0.appid == 3 }?.until) // already past its goal
        status.playtime.paused = "own_play"
        XCTAssertNil(Glance(status, pc: "PC", now: now).next?.until) // the clock must not run while the PC waits
        XCTAssertFalse(g.differs(from: Glance(Status(["playtime": ["running": true, "progress": 0.5], "active": [game(2, 8.001, 10), game(1, 1, 10), game(3, 12, 10)]]), pc: "PC", now: now + 9)))
        XCTAssertTrue(g.differs(from: Glance()))
    }

    @MainActor func testLiveActivityFollowsTheSwitches() {
        var g = Glance(); g.free = true
        var p = AppPrefs()
        XCTAssertFalse(LiveKeeper.wanted(g, p))
        p.liveFree = true
        XCTAssertTrue(LiveKeeper.wanted(g, p))
        p.liveActivity = false
        XCTAssertFalse(LiveKeeper.wanted(g, p))
    }

    // MARK: - v3.9.9: one Live Activity per PC

    @MainActor func testOnePCHasOneCard() {
        func card(_ id: String, _ pc: String = "a", live: Bool = true, seen: Double = 0) -> LiveKeeper.Card {
            .init(id: id, pc: pc, live: live, seen: Date(timeIntervalSince1970: seen), busy: true)
        }
        var t = LiveKeeper.tidy([card("old", live: false, seen: 1), card("new", seen: 2)], pc: "a") // the picture of January 1st
        XCTAssertEqual(t.keep, "new"); XCTAssertEqual(t.drop, ["old"]); XCTAssertEqual(t.old, [])
        t = LiveKeeper.tidy([card("x", seen: 5), card("y", seen: 9), card("z", seen: 1)], pc: "a") // the freshest one stays
        XCTAssertEqual(t.keep, "y"); XCTAssertEqual(t.drop, ["x", "z"])
        t = LiveKeeper.tidy([card("old", live: false)], pc: "a") // better an old card than none, until the new one is there
        XCTAssertNil(t.keep); XCTAssertEqual(t.drop, []); XCTAssertEqual(t.old, ["old"])
        t = LiveKeeper.tidy([card("b1", "b"), card("b2", "b", live: false), card("mine")], pc: "a") // another PC was open before
        XCTAssertEqual(t.keep, "mine"); XCTAssertEqual(t.drop, ["b1", "b2"])
        t = LiveKeeper.tidy([], pc: "a")
        XCTAssertNil(t.keep); XCTAssertEqual(t.drop + t.old, [])
    }

    /// With the real lock screen of the simulator: what iOS ended stays there, and the keeper has to clear it away.
    @MainActor func testAnEndedCardMakesRoomForTheNewOne() async throws {
        try XCTSkipUnless(ActivityAuthorizationInfo().areActivitiesEnabled, "Live Activities are off here")
        typealias Live = Activity<IdleActivity>
        func there() -> [Live] { Live.activities.filter { $0.activityState != .dismissed } }
        func settle(_ count: Int) async throws { for _ in 0..<50 where there().count != count { try await Task.sleep(for: .milliseconds(100)) } }
        func clear() async throws { for a in Live.activities { await a.end(nil, dismissalPolicy: .immediate) }; try await settle(0) }
        try await clear()
        LiveKeeper.reset()
        let pc = PC(id: "one", host: "h", port: 1, token: "t"), prefs = AppPrefs()
        let busy = Status(["playtime": ["running": true, "progress": 0.82]]), idle = Status(["playtime": ["running": false, "progress": 0.9]])

        await LiveKeeper.news(pc, busy, prefs: prefs)
        try await settle(1)
        let first = try XCTUnwrap(there().first)
        await first.end(nil, dismissalPolicy: .default) // what iOS does after eight hours
        for _ in 0..<50 where first.activityState != .ended { try await Task.sleep(for: .milliseconds(100)) }
        XCTAssertEqual(first.activityState, .ended)
        XCTAssertEqual(there().map(\.id), [first.id], "it still stands on the lock screen")

        LiveKeeper.reset() // the eight hours are over
        await LiveKeeper.news(pc, busy, prefs: prefs)
        try await settle(1)
        XCTAssertEqual(there().count, 1)
        XCTAssertNotEqual(there().first?.id, first.id)
        XCTAssertEqual(first.activityState, .dismissed)

        // two at once, as an earlier version could leave them
        _ = try Live.request(attributes: IdleActivity(pcId: "one", accent: prefs.accent), content: .init(state: .init(glance: Glance(busy, pc: "PC")), staleDate: nil), pushType: nil)
        try await settle(2)
        await LiveKeeper.news(pc, busy, prefs: prefs)
        try await settle(1)
        XCTAssertEqual(there().count, 1)

        // ended by iOS, and then the PC stopped as well: nothing may go on claiming that it runs
        await there().first?.end(nil, dismissalPolicy: .default)
        await LiveKeeper.news(pc, idle, prefs: prefs)
        try await settle(0)
        XCTAssertEqual(there().count, 0)
        try await clear()
        LiveKeeper.reset()
    }

    func testGroupNameFromTheProfile() {
        let plist = "<?xml version=\"1.0\"?><plist version=\"1.0\"><dict><key>Entitlements</key><dict><key>com.apple.security.application-groups</key><array><string>group.x.steamidle.AB12</string></array></dict></dict></plist>"
        XCTAssertEqual(SharedBox.groups(inProfile: Data([1, 2, 255]) + Data(plist.utf8) + Data([0, 9])), ["group.x.steamidle.AB12"])
        XCTAssertEqual(SharedBox.groups(inProfile: Data("nothing".utf8)), [])
    }

    // MARK: - v3.1.3: the widget

    private func busy(_ now: Date = Date()) -> WidgetNews {
        func game(_ id: Int, _ mode: String, _ progress: Double) -> JSON {
            ["appid": id, "name": "G\(id)", "mode": mode, "progress": progress, "hours": 26 * progress, "target_hours": 26, "ach_unlocked": 3, "ach_total": 10]
        }
        return WidgetNews(Status(["playtime": ["running": true, "progress": 0.734, "done": 11, "total": 15, "eta": "3 h", "active": 3],
                                  "achievements": ["running": true, "unlocked": 20, "total": 40], "free": ["claimed": 30, "waiting": 10],
                                  "active": [game(1, "playtime", 0.2), game(2, "playtime", 0.8), game(3, "achievements", 0.3), game(4, "playtime", 0.8)]]), now: now)
    }

    func testWidgetNewsSurviveTheDrawer() throws {
        let news = busy(Date(timeIntervalSince1970: 1_000_000))
        XCTAssertEqual(try JSONDecoder().decode(WidgetNews.self, from: JSONEncoder().encode(news)), news)
        XCTAssertEqual(news.free.total, 40); XCTAssertEqual(news.free.share, 0.75); XCTAssertTrue(news.may)
        XCTAssertFalse(WidgetNews(Status(["me": ["role": "read"] as JSON]), now: Date()).may)
        XCTAssertEqual(WidgetNews(Status(["playtime": ["standby": true]]), now: Date()).playtime.wait, "standby")
    }

    func testWidgetKeepsItsNumbersWithoutThePC() {
        let then = Date(timeIntervalSince1970: 1_000_000), now = then + 3600
        let lost = WidgetNews.without(busy(then), WidgetNews.trouble(ApiError.offline("x")), now: now)
        XCTAssertEqual(lost.trouble, WidgetNews.off); XCTAssertEqual(lost.time, then); XCTAssertEqual(lost.tried, now); XCTAssertEqual(lost.rows.count, 4)
        XCTAssertNil(WidgetNews.without(nil, "x", now: now).time)
        XCTAssertEqual(WidgetNews.trouble(ApiError.road("silent")), WidgetNews.off)
        XCTAssertEqual(WidgetNews.trouble(ApiError.road("limit")), t("road_limit"))
        XCTAssertEqual(WidgetNews.trouble(ApiError.signedOut), t("fleet_out_title"))
        XCTAssertTrue(lost.turned(busy(then)))
        XCTAssertTrue(busy(now).sameFace(busy(then))); XCTAssertFalse(busy(now).turned(busy(then)))
    }

    func testWidgetAsksOnTime() {
        let now = Date(timeIntervalSince1970: 1_000_000)
        func due(_ minutes: Double, _ every: Int, asleep: Bool = false) -> Bool { WidgetNews.due(busy(now - minutes * 60), every: every, asleep: asleep, now: now) }
        XCTAssertTrue(WidgetNews.due(nil, every: 0, asleep: true, now: now)) // the first numbers always
        XCTAssertFalse(due(10, 30)); XCTAssertTrue(due(25, 30)); XCTAssertFalse(due(25, 30, asleep: true)); XCTAssertFalse(due(9999, 0))
        XCTAssertTrue(due(-60, 30)) // the clock was turned back
        XCTAssertEqual(WidgetPace.allCases.map(\.minutes), [15, 30, 60, 180, 360, 0])
    }

    func testWidgetNeverStartsAchievements() {
        var look = WidgetLook(), news = busy()
        XCTAssertEqual(look.act(news), "playtime_stop")
        look.part = .achievements
        XCTAssertEqual(look.act(news), "achievements_stop")
        news.achievements.running = false
        XCTAssertNil(look.act(news))
        XCTAssertFalse(WidgetDesk.acts.contains("achievements_start"))
        look.part = .free; news.freeAvailable = false
        XCTAssertNil(look.act(news))
        news.freeAvailable = true
        XCTAssertEqual(look.act(news), "free_start")
        news.may = false
        XCTAssertNil(look.act(news))
    }

    func testWidgetOrdersItsGames() {
        var look = WidgetLook()
        XCTAssertEqual(look.pick(busy()).map(\.appid), [2, 4, 1])
        look.order = .far
        XCTAssertEqual(look.pick(busy()).map(\.appid), [1, 2, 4])
        look.order = .pc
        XCTAssertEqual(look.pick(busy()).map(\.appid), [1, 2, 4])
        look.part = .achievements
        let row = look.pick(busy())[0]
        XCTAssertEqual(row.appid, 3)
        XCTAssertEqual(WidgetWords.value(row, .hours), "3 / 10"); XCTAssertEqual(WidgetWords.value(row, .share), "30 %")
        look.part = .all
        XCTAssertTrue(look.pick(busy()).isEmpty)
    }

    func testWidgetPlanFitsEverySize() {
        for size in [80, 100, 140] {
            for (w, h) in [(141.0, 141.0), (170, 170), (292, 141), (364, 170), (292, 311), (364, 382), (715, 338)] {
                for count in [0, 3, 12] {
                    var look = WidgetLook(); look.size = size; look.games = 12
                    let scale = Double(size) / 100, plan = WidgetPlan(CGSize(width: w, height: h), look, count: count, scale: scale)
                    let head = 28 + 20 * scale + 42 * scale + 14 + 17 * scale * Double([plan.line, plan.eta, plan.foot].filter { $0 }.count)
                    let rows = Double(plan.rows) * WidgetPlan.row(look, scale)
                    XCTAssertLessThanOrEqual(plan.wide ? rows + 28 : head + rows, h, "\(size) \(w)x\(h) \(count)")
                    XCTAssertLessThanOrEqual(plan.rows, count)
                    if w < 200 { XCTAssertEqual(plan.rows, 0) } else if count > 0 { XCTAssertGreaterThan(plan.rows, 0) }
                }
            }
        }
        XCTAssertTrue(WidgetPlan(CGSize(width: 158, height: 158), WidgetLook(), count: 3, scale: 1).eta)
    }

    func testWidgetShareKeepsTheDemoApart() throws {
        let now = Date(timeIntervalSince1970: 1_000_000)
        var a = PC(id: "a", host: "h", port: 1, token: "T"), b = a
        b.id = "b"; a.lastSeq = 7; a.lastOkMs = 99
        var prefs = AppPrefs(); prefs.lastOpen = "b"; prefs.showCovers = false
        let share = WidgetShare(pcs: [a, b, Demo.pc()], prefs: prefs, demo: nil)
        XCTAssertEqual(try JSONDecoder().decode(WidgetShare.self, from: JSONEncoder().encode(share)), share)
        XCTAssertEqual(share.pc(nil, now)?.id, "b"); XCTAssertEqual(share.pc("a", now)?.id, "a"); XCTAssertEqual(share.pc("gone", now)?.id, "b")
        XCTAssertEqual(share.pcs[0].lastSeq, -1); XCTAssertFalse(share.covers)
        a.lastSeq = 8; a.lastOkMs = 100
        XCTAssertEqual(WidgetShare(pcs: [a, b, Demo.pc()], prefs: prefs, demo: nil), share)
        let demo = WidgetShare(pcs: [a, b, Demo.pc()], prefs: prefs, demo: now)
        XCTAssertEqual(demo.pc("a", now + 60)?.id, Demo.id)
        XCTAssertEqual(demo.pc("a", now + 3601)?.id, "a") // forgotten
        XCTAssertFalse(demo.looksLike(share))
        XCTAssertTrue(demo.looksLike(WidgetShare(pcs: [a, b, Demo.pc()], prefs: prefs, demo: now + 5)))
    }

    func testWidgetLinks() {
        var look = WidgetLook()
        XCTAssertEqual(look.link("a b").absoluteString, "steamidle://playtime?pc=a%20b")
        XCTAssertEqual(Route(url: look.link("x", game: 440)), .game(appid: 440, name: ""))
        look.part = .all
        XCTAssertEqual(look.link(nil).absoluteString, "steamidle://home")
    }

    // MARK: - v2.2.6: ping and change log

    func testPingLog() {
        var log = PingLog()
        XCTAssertNil(log.result); XCTAssertNil(log.best); XCTAssertNil(log.mean)
        log.begin(); log.add(PingShot(ms: 100)); log.add(PingShot(ms: 200))
        XCTAssertEqual(log.result, 150); XCTAssertEqual(log.best, 100); XCTAssertEqual(log.slowest, 200)
        log.begin(); log.add(PingShot(ms: nil))
        XCTAssertNil(log.result); XCTAssertEqual(log.mean, 150); XCTAssertEqual(log.run, 1)
        for _ in 0..<50 { log.add(PingShot(ms: 1)) }
        XCTAssertEqual(log.shots.count, PingLog.keep)
        XCTAssertEqual([5, 30, 99, 100, 250, 600, 1500].map { PingLog.remark($0) }, [1, 2, 2, 3, 4, 5, 6])
    }

    func testPingAnswersInTheDemoAndFailsWithoutAPC() async throws {
        let got = try await API(pc: Demo.pc()).timedPing()
        XCTAssertGreaterThanOrEqual(got.ms, 0); XCTAssertFalse(got.far)
        do {
            _ = try await API(pc: PC(id: "", host: "127.0.0.1", port: 1, token: "t")).timedPing()
            XCTFail("nobody lives there")
        } catch {}
    }

    func testOptionsOfPingAndChangeLog() throws {
        var p = AppPrefs(); p.pingCount = 5; p.pingJokes = false; p.logOthers = true; p.logTests = true
        var back = try JSONDecoder().decode(AppPrefs.self, from: JSONEncoder().encode(p))
        back.resetDesign() // the design goes back, these stay
        XCTAssertEqual(back.pingCount, 5); XCTAssertFalse(back.pingJokes); XCTAssertTrue(back.logOthers); XCTAssertTrue(back.logTests)
        let old = try JSONDecoder().decode(AppPrefs.self, from: Data("{\"pingCount\": 999}".utf8))
        XCTAssertEqual(old.pingCount, 1); XCTAssertTrue(old.pingJokes); XCTAssertFalse(old.logOthers)
    }

    // MARK: - v2.3.3: the history on the PC

    func testReadsWhatThePCWroteDown() {
        let rows: [Any] = [["t": 1_800_000_000_000, "dir": "up", "ms": 10, "way": "cloudflare", "name": "iPhone"],
                           ["t": 1_800_000_000_001, "dir": "down", "ms": 21.5, "way": "pigeon"], ["t": "x", "ms": 5], NSNull()]
        let h = PingHistory(["keep": false, "total": 3, "up": ["count": 2, "best": 10, "mean": 15.5, "slowest": 21], "down": ["count": 0], "pings": rows])
        XCTAssertFalse(h.keep); XCTAssertEqual(h.total, 3); XCTAssertEqual(h.up.mean, 15.5); XCTAssertNil(h.down.best)
        XCTAssertEqual(h.entries.map(\.ms), [10, 21.5]); XCTAssertEqual(h.entries.map(\.down), [false, true])
        XCTAssertEqual(h.entries.map(\.reach), [.cloudflare, nil]); XCTAssertEqual(h.of(down: true).count, 1)
        XCTAssertTrue(PingHistory([:]).keep); XCTAssertTrue(PingHistory([:]).entries.isEmpty)
        let now = Date(timeIntervalSince1970: 1_800_000_000)
        XCTAssertEqual(["day", "week", "all"].map { PingHistory.since($0, now: now) }, [1_799_913_600_000, 1_799_395_200_000, 0])
    }

    // MARK: - v2.7.3: what this phone is called

    func testNameOfThisPhone() throws {
        var p = AppPrefs()
        func name(_ system: String = "iPhone") -> String { PhoneName.of(p, system: system, model: "iPhone 17 Pro") }
        XCTAssertEqual(name(), "iPhone 17 Pro")
        XCTAssertEqual(name(" Tobi's\nphone "), "Tobi's phone") // with the right from Apple the system says it
        p.nameSettings = "Pocket"
        XCTAssertEqual(name(), "Pocket")
        p.nameSettings = "iPhone"
        XCTAssertEqual(name(), "iPhone 17 Pro")
        p.nameSettings = "Pocket"; p.nameFrom = "model"
        XCTAssertEqual(name(), "iPhone 17 Pro")
        p.nameMaker = true
        XCTAssertEqual(name(), "Apple iPhone 17 Pro")
        p.nameFrom = "own"
        XCTAssertEqual(name(), "Pocket") // nothing typed yet
        p.nameOwn = String(repeating: "x", count: 99)
        XCTAssertEqual(name().count, PhoneName.limit)
        p.nameOwn = "Mine"
        var back = try JSONDecoder().decode(AppPrefs.self, from: JSONEncoder().encode(p))
        back.resetDesign()
        XCTAssertEqual([back.nameFrom, back.nameOwn, back.nameSettings], ["own", "Mine", "Pocket"])
        XCTAssertTrue(back.nameMaker)
        XCTAssertEqual(try JSONDecoder().decode(AppPrefs.self, from: Data(#"{"nameFrom":"x"}"#.utf8)).nameFrom, "auto")
        XCTAssertEqual(PhoneName.models["iPhone18,1"], "iPhone 17 Pro")
        XCTAssertEqual(PhoneName.models.count, PhoneName.list.split(whereSeparator: { " \n".contains($0) }).filter { $0.contains(",") }.count)
        XCTAssertFalse(PhoneName.hardware.isEmpty)
        var pc = PC(id: "a", host: "h", port: 1, token: "t"); pc.told = "Pocket"
        XCTAssertEqual(try JSONDecoder().decode(PC.self, from: JSONEncoder().encode(pc)).told, "Pocket")
    }

    func testOptionsOfTheHistory() throws {
        var p = AppPrefs(); p.pingBoth = false; p.pingDir = "down"; p.pingPeriod = "all"; p.pingId = "abcd1234"
        var back = try JSONDecoder().decode(AppPrefs.self, from: JSONEncoder().encode(p))
        back.resetDesign()
        XCTAssertFalse(back.pingBoth); XCTAssertEqual([back.pingDir, back.pingPeriod, back.pingId], ["down", "all", "abcd1234"])
        let old = try JSONDecoder().decode(AppPrefs.self, from: Data("{\"pingDir\": \"left\", \"pingPeriod\": 5, \"pingId\": \"../x\"}".utf8))
        XCTAssertTrue(old.pingBoth); XCTAssertEqual([old.pingDir, old.pingPeriod, old.pingId], ["both", "week", ""])
    }

    func testTheDemoMeasuresInBothDirections() async throws {
        let api = API(pc: Demo.pc()), ping = try await api.ping(), before = try await api.pings()
        XCTAssertTrue(ping.canPings); XCTAssertGreaterThan(before.up.count, 10); XCTAssertGreaterThan(before.down.count, 10)
        let first = try await api.sendPings(["phone": "abcd1234", "shots": [["t": Int(Date().timeIntervalSince1970 * 1000), "ms": 12.5] as JSON], "next": true])
        let mark = try XCTUnwrap(first["mark"] as? String)
        let back = try await api.sendPings(["phone": "abcd1234", "mark": mark])
        XCTAssertGreaterThan(J.d(back["ms"]), 0); XCTAssertNil(back["mark"])
        let after = try await api.pings()
        XCTAssertEqual(after.total, before.total + 2); XCTAssertEqual(after.down.count, before.down.count + 1)
    }

    func testChangeLogReadsLikeThePCPrograms() throws {
        let url = try XCTUnwrap(Bundle(for: CoreTests.self).url(forResource: "changelog", withExtension: "json"))
        let fx = try XCTUnwrap(JSONSerialization.jsonObject(with: Data(contentsOf: url)) as? JSON)
        let files = try XCTUnwrap(fx["files"] as? [String: String]), cases = J.ml(fx["build"])
        XCTAssertFalse(cases.isEmpty)
        for c in cases {
            let want = J.ml(c["entries"]).map { e in
                LogEntry(version: J.s(e["version"]), date: J.s(e["date"]), parts: (e["parts"] as? [[String]] ?? []).map { .init(kind: $0[0], text: $0[1]) })
            }
            XCTAssertEqual(ChangeLog.build(files, upto: J.s(c["upto"]), own: J.s(c["own"]), others: J.b(c["others"], false), tests: J.b(c["tests"], false)), want)
        }
        let lines = try XCTUnwrap(fx["lines"] as? JSON), out = try XCTUnwrap(lines["out"] as? [[Any]])
        XCTAssertEqual(ChangeLog.lines(J.s(lines["text"])), out.map { l in
            ChangeLog.Line(kind: J.s(l[0]), spans: (l[1] as? [[String]] ?? []).map { .init(text: $0[0], style: $0[1]) })
        })
        let e = LogEntry(version: "1.0.1", parts: [.init(kind: "shared", text: "- vier versteckt")])
        XCTAssertTrue(ChangeLog.matches(e, "versteckt VIER")); XCTAssertFalse(ChangeLog.matches(e, "fünf"))
        XCTAssertTrue(ChangeLog.isNewer("4.10.0", "2.6.1")); XCTAssertFalse(ChangeLog.isNewer("2.2.6", "2.2.6"))
    }

    func testChangeLogIsKeptOnThePhone() async {
        final class Web { var files: [String: String] = [:]; var down = false; var asked: [(String, String)] = [] }
        let web = Web(), file = FileManager.default.temporaryDirectory.appendingPathComponent("cl-\(UUID().uuidString).json")
        defer { try? FileManager.default.removeItem(at: file) }
        web.files = ["docs/i18n/de/CHANGELOG.md": "## [1.0.2]\n\n- neu\n", "docs/CHANGELOG-Mobile.md": "## [1.0.1]\n\n- phone\n"]
        let loader = LogLoader(file: file, fetch: { url, tag in
            web.asked.append((url, tag))
            if web.down { throw URLError(.notConnectedToInternet) }
            if url.hasPrefix("https://api.github.com/") {
                return (200, "", Data("[{\"tag_name\":\"v99.0.0\",\"prerelease\":true},{\"tag_name\":\"v1.0.2\",\"prerelease\":false}]".utf8))
            }
            guard let text = web.files[url.components(separatedBy: "/main/").last ?? ""] else { return (404, "", Data()) }
            return tag == "e" ? (304, "", Data()) : (200, "e", Data(text.utf8))
        })
        var got = await loader.load("de", others: false)
        XCTAssertFalse(got.offline); XCTAssertEqual(got.cache.unfinished, ["99.0.0"])
        XCTAssertEqual(Set(got.cache.texts("de").texts.keys), ["shared", "mobile"]); XCTAssertTrue(got.cache.texts("de").english)
        XCTAssertFalse(web.asked.contains { $0.0.contains("Python") })
        var first = got.cache
        web.asked = []
        got = await loader.load("de", others: false)
        XCTAssertGreaterThanOrEqual(got.cache.looked ?? 0, first.looked ?? .infinity) // GitHub was asked again
        first.looked = got.cache.looked
        XCTAssertEqual(web.asked.first?.1, "e"); XCTAssertEqual(got.cache, first) // 304: the copy stays
        web.down = true
        got = await loader.load("de", others: false)
        XCTAssertTrue(got.offline); XCTAssertEqual(got.cache, first); XCTAssertEqual(loader.stored(), first)
    }

    /// v2.5.2: iOS lets no app from a computer replace itself, so the app points at the file.
    func testNewestVersionForTheIPhone() async throws {
        func release(_ v: String, _ rest: JSON = [:], file: String? = nil) -> JSON {
            let name = "SteamIdleAutomation-v\(v)-iOS-unsigned.ipa"
            return ["tag_name": "v\(v)", "assets": [["name": file ?? name, "browser_download_url": "https://github.com/x/y/releases/download/v\(v)/\(name)"]]].merging(rest) { $1 }
        }
        let list = [release("99.0.3", ["prerelease": true]), release("99.0.2", file: "other.ipa"), release("99.0.0"), release("99.0.1"), release("0.0.1")]
        XCTAssertEqual(PhoneRelease.newest(list, own: "2.5.2")?.version, "99.0.1")
        XCTAssertNil(PhoneRelease.newest(list, own: "99.0.1"))

        final class Web { var asked = 0 }
        let web = Web(), file = FileManager.default.temporaryDirectory.appendingPathComponent("new-\(UUID().uuidString).json")
        defer { try? FileManager.default.removeItem(at: file) }
        let data = try JSONSerialization.data(withJSONObject: list)
        let loader = LogLoader(file: file, fetch: { _, _ in web.asked += 1; return (200, "", data) })
        let now = Date()
        let first = await loader.newest(now: now), again = await loader.newest(now: now.addingTimeInterval(3600))
        XCTAssertEqual(first?.version, "99.0.1"); XCTAssertEqual(again, first); XCTAssertEqual(web.asked, 1)
        _ = await loader.newest(now: now.addingTimeInterval(7 * 3600))
        XCTAssertEqual(web.asked, 2)
    }

    func testRoutesToPingAndChangeLog() {
        XCTAssertEqual(Route(url: URL(string: "steamidle://ping")!), .ping)
        XCTAssertEqual(Route(url: Route.changelog.url), .changelog)
    }

    // MARK: - v2.4.8: the log as a terminal

    /// A PC with numbered lines; `run` "" = one before v2.4.8.
    @MainActor private final class LogPC {
        var lines = (0..<250).map { "l\($0)" }
        var run = "a"
        var asked = 0
        var patient = true
        func fetch(_ n: Int, _ after: Int?, _ wait: Int) async throws -> LogPage {
            asked += 1
            if patient { for _ in 0..<wait * 10 where after == lines.count { try await Task.sleep(for: .milliseconds(10)) } } // answers with the next line
            let end = lines.count, low = run.isEmpty ? max(0, end - n) : after.map { min(end, $0) } ?? max(0, end - n), high = min(end, low + min(n, 700))
            let sent: JSON = ["lines": Array(lines[low..<high].reversed())]
            return LogPage(run.isEmpty ? sent : sent.merging(["from": low, "to": high, "start": 0, "end": end, "run": run, "src": "file"]) { $1 })
        }
    }

    @MainActor func testTheLogRushesThroughAndStaysLive() async {
        for run in ["a", ""] {
            let pc = LogPC(), term = Terminal()
            pc.run = run
            await term.load(lines: 100, speed: 0, facts: { ["way \($0.src)"] }, reason: { _ in "" }, fetch: pc.fetch)
            XCTAssertEqual(term.phase, .live); XCTAssertEqual(term.percent, 100)
            XCTAssertEqual(term.known, (150..<250).map { "l\($0)" })
            XCTAssertEqual(term.rows.first?.kind, .command); XCTAssertEqual(term.rows.last?.kind, .ok)
            XCTAssertEqual(term.rows[1].text, run.isEmpty ? "way " : "way file")
            pc.lines += ["new", "new"]
            var got = await term.follow(wait: 0, fetch: pc.fetch)
            XCTAssertEqual(got, 2); XCTAssertEqual(term.known.suffix(3), ["l249", "new", "new"]); XCTAssertEqual(term.printed, 102)
            got = await term.follow(wait: 0, fetch: pc.fetch)
            XCTAssertEqual(got, 0); XCTAssertEqual(term.printed, 102)
            XCTAssertEqual(Set(term.rows.map(\.id)).count, term.rows.count)
            XCTAssertTrue(term.copy().hasSuffix("l249\nnew\nnew")); XCTAssertTrue(term.rows.last?.text.contains("102") == true)
        }
        let pc = LogPC(), term = Terminal()
        await term.load(lines: 100, speed: 3000, facts: { _ in [] }, reason: { _ in "" }, fetch: pc.fetch)
        XCTAssertEqual(term.printed, 100); XCTAssertEqual(pc.asked, 5) // four pieces after the first question
        pc.run = "b" // the PC program was started again
        let got = await term.follow(wait: 0, fetch: pc.fetch)
        XCTAssertNil(got)
    }

    // v2.7.4: the whole file, and every line in the moment it is written
    @MainActor func testTheWholeLogIsLoaded() async {
        let pc = LogPC(), term = Terminal(), clock = ContinuousClock()
        pc.lines = (0..<30_000).map { "l\($0)" } // the PC gives 700 lines at most per answer
        await term.load(lines: 0, speed: 0, facts: { _ in [] }, reason: { _ in "" }, fetch: pc.fetch)
        XCTAssertEqual(term.printed, 30_000); XCTAssertEqual(term.known, pc.lines)
        XCTAssertTrue(term.blocks.allSatisfy { $0.rows.count <= 50 })
        pc.lines = (0..<300).map { "l\($0)" }
        let begin = clock.now
        await term.load(lines: 0, speed: 400, facts: { _ in [] }, reason: { _ in "" }, fetch: pc.fetch)
        XCTAssertEqual(term.printed, 300); XCTAssertGreaterThan(clock.now - begin, .milliseconds(500))
        await term.load(lines: 100, speed: 0, facts: { _ in [] }, reason: { _ in "" }, fetch: pc.fetch)
        for _ in 0..<9 {
            pc.lines += (0..<300).map { "m\($0)" }
            _ = await term.follow(wait: 0, fetch: pc.fetch)
        }
        XCTAssertTrue((2000...2200).contains(term.rows.count), "\(term.rows.count)"); XCTAssertEqual(term.known.last, "m299") // old lines go
    }

    // v2.8.3: a line over mobile data, a VPN and the mailbox breaks now and then
    @MainActor func testTheLogGoesOnAfterABreak() async {
        let pc = LogPC(), term = Terminal(pauses: [0.001, 0.001, 0.001])
        pc.lines = (0..<30_000).map { "l\($0)" }
        var asked = 0, dead = Int.max, most = 0
        func bad(_ n: Int, _ after: Int?, _ wait: Int) async throws -> LogPage {
            asked += 1; most = max(most, n)
            if asked % 3 == 0 || (after ?? 0) >= dead { throw asked % 2 == 0 ? ApiError.road("net") : ApiError.server(code: 502, text: "x") }
            return try await pc.fetch(n, after, wait)
        }
        func load() async { await term.load(lines: 0, speed: 0, facts: { _ in [] }, reason: { _ in "why" }, fetch: bad) }
        await load() // every third answer is lost
        XCTAssertEqual(term.phase, .live); XCTAssertEqual(term.known, pc.lines); XCTAssertLessThanOrEqual(most, 2000)
        XCTAssertGreaterThan(term.rows.filter { $0.kind == .wait }.count, 3)
        var lost = 0
        await term.load(lines: 0, speed: 0, facts: { _ in [] }, reason: { _ in "why" }, fetch: { n, after, wait in
            if n > 700 { lost += 1; throw ApiError.road("silent") }
            return try await pc.fetch(n, after, wait)
        })
        XCTAssertEqual(term.printed, 30_000); XCTAssertTrue((1...12).contains(lost), "\(lost)") // big answers never arrive: hardly tried again
        dead = 9000; asked = 0
        await load() // away for long: it stops there …
        XCTAssertEqual(term.phase, .failed); XCTAssertTrue(term.broken); XCTAssertTrue((9000..<30_000).contains(term.printed))
        let had = term.printed
        await term.resume(reason: { _ in "why" }, fetch: bad)
        XCTAssertTrue(term.broken); XCTAssertEqual(term.printed, had)
        dead = Int.max
        await term.resume(reason: { _ in "why" }, fetch: bad) // … and goes on at the same line
        XCTAssertEqual(term.phase, .live); XCTAssertFalse(term.broken); XCTAssertEqual(term.known, pc.lines)
        let got = await term.follow(wait: 0, fetch: pc.fetch)
        XCTAssertEqual(got, 0)
    }

    @MainActor func testTheLogIsLive() async {
        let pc = LogPC(), term = Terminal()
        await term.load(lines: 20, speed: 0, facts: { _ in [] }, reason: { _ in "" }, fetch: pc.fetch)
        func pause(_ ms: Int) async { try? await Task.sleep(for: .milliseconds(ms)) }
        let task = Task { await term.live(every: 0, pause: { 0.01 }, calm: false, fetch: pc.fetch) }
        await pause(100)
        for i in 0..<3 {
            pc.lines.append("new \(i)")
            await pause(200)
            XCTAssertEqual(term.known.last, "new \(i)")
        }
        XCTAssertLessThan(pc.asked, 14) // the question lies at the PC and waits
        pc.run = "b"; pc.lines.append("x")
        let same = await task.value
        XCTAssertFalse(same)
        let old = LogPC() // a PC that does not know how to wait is not asked without a break
        old.patient = false
        await term.load(lines: 20, speed: 0, facts: { _ in [] }, reason: { _ in "" }, fetch: old.fetch)
        let before = old.asked, second = Task { await term.live(every: 0, pause: { 0.01 }, calm: false, fetch: old.fetch) }
        await pause(500)
        XCTAssertEqual(old.asked, before + 1)
        second.cancel()
        let ended = await second.value
        XCTAssertTrue(ended)
    }

    func testTheSettingsOfTheLog() throws {
        func of(_ json: String) throws -> AppPrefs { try JSONDecoder().decode(AppPrefs.self, from: Data(json.utf8)) }
        XCTAssertEqual(try [20, 340, 500, 1000, 0].map { try of("{\"logLines\":\($0)}").logLines }, [100, 500, 500, 1000, 0]) // it was a slider
        XCTAssertEqual(try of("{}").logLines, 500); XCTAssertEqual(try of(#"{"logEvery":7,"logSource":"x"}"#).logEvery, 0)
        var p = AppPrefs(); p.logLines = 0; p.logSource = "app"; p.logEvery = -1
        XCTAssertEqual(try JSONDecoder().decode(AppPrefs.self, from: JSONEncoder().encode(p)), p)
        p.resetDesign()
        XCTAssertEqual(p.logEvery, -1); XCTAssertEqual(p.logSource, "app") // not a matter of looks
    }

    @MainActor func testTheLogSaysWhyItIsMissing() async throws {
        let term = Terminal(pauses: [0.001, 0.001])
        await term.load(lines: 100, speed: 0, facts: { _ in [] }, reason: { _ in "why" }, fetch: { _, _, _ in throw ApiError.auth(serverTime: nil, otp: true) })
        XCTAssertEqual(term.rows.count, 2) // asking again would not help
        await term.load(lines: 100, speed: 0, facts: { _ in [] }, reason: { _ in "why" }, fetch: { _, _, _ in throw ApiError.offline("") })
        XCTAssertFalse(term.broken); XCTAssertEqual(term.rows.count, 3)
        XCTAssertEqual(term.phase, .failed); XCTAssertEqual(term.rows.last?.kind, .failed); XCTAssertNil(term.percent)
        XCTAssertTrue(try XCTUnwrap(term.rows.last?.text).contains("why"))
        XCTAssertEqual(Terminal.news(["a", "b", "b"], ["b", "b", "c"]), ["c"])
        XCTAssertEqual(Terminal.news(["a"], ["x", "y"]), ["x", "y"])
        let p = try JSONDecoder().decode(AppPrefs.self, from: Data(#"{"termSpeed":7,"termColor":"pink","termReplay":"always"}"#.utf8))
        XCTAssertEqual(p.termSpeed, 150); XCTAssertEqual(p.termColor, "green"); XCTAssertEqual(p.termReplay, "always"); XCTAssertTrue(p.termWrap)
    }

    // v2.7.7: the personnel file of the PC
    func testYearInReview() async throws {
        L10n.setUp(preferred: ["en"])
        let j: JSON = ["year": 2026, "years": [2026, 2025], "options": ["steam": true, "humor": true, "animate": false, "compare": false] as JSON,
                       "since": "2026-12-14", "until": "2026-12-20", "seconds": 18000, "clock": 14400, "factor": 1.25, "games": 2, "most": 2, "longest": 14400,
                       "days": ["2026-12-14": 10800, "2026-12-15": 7200, "2026-02-30": 5] as JSON, "best_day": ["day": "2026-12-14", "seconds": 10800] as JSON,
                       "hours": [3600], "top": [["appid": 0, "name": "", "seconds": 5] as JSON], "unlocked": 0, "free": 3, "unlock_day": NSNull(),
                       "replay": ["state": "loading", "page": "https://evil.example/replay/2026"] as JSON]
        let r = YearReview(j)
        XCTAssertEqual(r.since, CalendarDay(2026, 12, 14)); XCTAssertEqual(r.days.count, 2)
        XCTAssertEqual(r.share(CalendarDay(2026, 12, 14)), 1); XCTAssertEqual(r.share(CalendarDay(2026, 12, 20)), 0)
        XCTAssertNil(r.share(CalendarDay(2026, 12, 21))); XCTAssertNil(r.share(CalendarDay(2026, 12, 13)))
        XCTAssertTrue(r.unknown(CalendarDay(2026, 12, 13))); XCTAssertFalse(r.unknown(CalendarDay(2026, 12, 21)))
        XCTAssertEqual(r.hours.count, 24); XCTAssertEqual(r.unlockMonths, Array(repeating: 0, count: 12)); XCTAssertNil(r.unlockDay)
        XCTAssertTrue(r.asking); XCTAssertNil(r.replay?.page); XCTAssertFalse(r.moves); XCTAssertEqual(r.sheets.last, .replay)
        let lines = r.letter { "\($0 / 3600)" }
        XCTAssertEqual(lines.count, 6); XCTAssertEqual(lines[1], t("rv_l_hours", "5", "4"))
        let empty = YearReview([:])
        XCTAssertEqual(empty.letter { "\($0)" }, [t("rv_note_none")]); XCTAssertTrue(empty.empty); XCTAssertFalse(empty.asking); XCTAssertEqual(empty.sheets.last, .letter)
        for bad in ["", "2026-1-1", "2026-13-01", "2025-02-29", "x"] { XCTAssertNil(CalendarDay(bad), bad) }
        XCTAssertEqual(CalendarDay.length(2028, 2), 29)
        for sheet in ReviewSheet.allCases { XCTAssertEqual(Route(url: Route.review(sheet).url), .review(sheet)) }
        XCTAssertEqual(Route(url: URL(string: "steamidle://review")!), .review(.cover))
        XCTAssertEqual(Details(["review": 2026]).review, 2026); XCTAssertEqual(Details(["review": NSNull()]).review, 0)
        let demo = try await API(pc: Demo.pc()).review(0)
        XCTAssertFalse(demo.days.isEmpty); XCTAssertEqual(demo.top.count, 10); XCTAssertEqual(demo.replay?.state, "ready")
    }

    // v3.2.6: the same for the achievements
    /// v3.2.7: missing cards. Unknown is not zero, and only Steam's own page for several items is ever opened.
    func testMissingCards() {
        XCTAssertEqual(BuyList.query(words: " a&b ", offset: 50, limit: 20, key: "", opened: true), "offset=50&limit=20&q=a%26b&open=1")
        XCTAssertEqual(BuyList.query(words: "a", offset: 50, limit: 20, key: "620f", opened: false), "key=620f")
        XCTAssertEqual(BuyList.query(words: "", offset: 0, limit: 50, key: "", opened: false, goal: "set", order: "cheap"), "offset=0&limit=50&goal=set&order=cheap")
        let sets: [JSON] = [["key": "10", "appid": 10, "name": "A", "target": 5, "have": 5, "total": 10, "hours": 1.5, "need": 45, "cost": 230, "take": true], ["key": "20f", "need": NSNull(), "cost": NSNull()]]
        let p = BuyList(["job": "", "error": "boom", "suggest": ["sets": 1, "pieces": NSNull(), "cost": NSNull()] as JSON, "items": sets])
        XCTAssertEqual(p.error, "unknown"); XCTAssertEqual(p.currency, "EUR"); XCTAssertFalse(p.busy); XCTAssertEqual(p.suggest.sets, 1); XCTAssertNil(p.suggest.pieces); XCTAssertNil(p.suggest.cents)
        XCTAssertEqual(p.items.map(\.need), [45, nil]); XCTAssertEqual(p.items.map(\.cents), [230, nil]); XCTAssertNil(p.items[1].hours); XCTAssertNil(p.set)
        let none = BuyList([:]); XCTAssertTrue(none.items.isEmpty && none.cards.isEmpty && none.error.isEmpty && none.library)
        let good = BuyBasket.steam + "appid=753&items%5B%5D=10-A&qty%5B%5D=5"
        let sheets: [JSON] = [["url": good, "pieces": 5, "cost": 50, "keys": ["10", "20"]], ["url": "https://evil.example/?x=" + BuyBasket.steam, "pieces": 9, "cost": 9, "keys": ["30"]], ["url": good, "pieces": 2, "cost": 7, "keys": ["20"]]]
        let b = BuyBasket(["ready": true, "currency": "USD", "pages": sheets])
        XCTAssertEqual(b.pages.map(\.url.absoluteString), [good, good]); XCTAssertEqual([b.pieces, b.cents, b.sets], [7, 57, 2]); XCTAssertEqual(b.currency, "USD")
        XCTAssertEqual((0..<3).map(b.through), [["10"], ["20"], []]) // 20 goes on over the second page
        XCTAssertEqual(BuyBasket(["ready": false, "missing": ["10", "20f"]]).missing, ["10", "20f"])
        XCTAssertEqual(Route(url: Route.buy.url), .buy); XCTAssertEqual(Route(url: Route.buySet(key: "620f", name: "Portal 2").url), .buySet(key: "620f", name: ""))
    }

    /// v3.9.8: the PC reads the prices of every set by itself; an older one says nothing about it.
    func testRoundOfAllPrices() {
        let far: JSON = ["state": "wait", "why": "limit", "done": 120, "total": 507, "failed": 3, "left": 300, "until": 99], sets: [JSON] = [["key": "10", "cost": 5, "at": 7, "failed": true]]
        let p = BuyList(["round": far, "items": sets])
        XCTAssertEqual([p.round.done, p.round.total, p.round.failed, p.round.left, p.round.until, p.round.open], [120, 507, 3, 300, 99, 384]); XCTAssertEqual(p.round.why, "limit")
        XCTAssertTrue(p.round.alive); XCTAssertEqual(p.items[0].at, 7); XCTAssertTrue(p.items[0].failed)
        let old = BuyList([:]); XCTAssertEqual(old.round.state, ""); XCTAssertFalse(old.round.alive); XCTAssertEqual(old.round.open, 0)
        for s in ["off", "never", "held", "rest", "done"] { let some: JSON = ["state": s]; XCTAssertFalse(BuyList(["round": some]).round.alive, s) }
    }

    /// v3.3.2: a tick may only go when the whole list says that its set is gone.
    func testTicksOfCompleteSets() {
        func list(_ more: JSON = [:]) -> BuyList {
            let sets: [JSON] = [["key": "10"], ["key": "20f"]]
            return BuyList((["at": 5, "rows": 2, "items": sets] as JSON).merging(more) { _, new in new })
        }
        let p = list(); XCTAssertEqual(p.whole(words: "", seen: p.items), ["10", "20f"]); XCTAssertEqual(p.whole(words: " ", seen: p.items), ["10", "20f"])
        XCTAssertNil(p.whole(words: "a", seen: p.items)); XCTAssertNil(p.whole(words: "", seen: Array(p.items.prefix(1))))
        for more: JSON in [["job": "load"], ["error": "offline"], ["at": 0], ["rows": 3]] { let q = list(more); XCTAssertNil(q.whole(words: "", seen: q.items)) }
        XCTAssertEqual(BuyList(["at": 5]).whole(words: "", seen: []), [])
    }

    func testMissingCardsOfTheDemo() async throws {
        let api = API(pc: Demo.pc()), ping = try await api.ping(), p = try await api.buy()
        XCTAssertTrue(ping.canBuy); XCTAssertEqual(p.sets, p.items.count); XCTAssertEqual(p.suggest.sets, p.items.filter(\.take).count)
        let found = p.items.first { $0.level == 0 && $0.have == 5 && $0.total == 10 }
        let row = try XCTUnwrap(found)
        XCTAssertEqual(row.need, 5) // v4.0.1: only what the next badge lacks
        let all = try await api.buy(goal: "level"), whole = all.items.first { $0.key == row.key }
        XCTAssertEqual(whole?.need, 5 * 5 + 5 * 4); XCTAssertEqual([row.xp, whole?.xp], [100, 500]) // five of the missing ones, four of the others
        let one = try await api.buy(key: row.key)
        XCTAssertEqual(one.set, row); XCTAssertEqual(one.cards.reduce(0) { $0 + $1.need }, row.need); XCTAssertEqual(one.cards.reduce(0) { $0 + ($1.cents ?? 0) }, row.cents)
        let same = try await api.buy(words: row.name.lowercased())
        XCTAssertEqual(same.items.map(\.key), [row.key])
        let b = BuyBasket(try await api.buyDo("cart"))
        XCTAssertTrue(b.ready && b.pages.count > 1); XCTAssertEqual(b.sets, p.suggest.sets); XCTAssertEqual(b.pieces, p.suggest.pieces); XCTAssertEqual(b.cents, p.suggest.cents)
        let unpriced = p.items.first { $0.cents == nil }
        let open = try XCTUnwrap(unpriced).key, waits = BuyBasket(try await api.buyDo("cart", [open]))
        XCTAssertEqual(waits.missing, [open])
        _ = try await api.buyDo("opened", [row.key])
        let after = try await api.buy(key: row.key)
        XCTAssertEqual(after.set?.take, false)
        XCTAssertEqual(p.round.state, "run"); XCTAssertEqual([p.round.done, p.round.total], [p.sets - 1, p.sets]) // v3.9.8
        _ = try await api.buyDo("stop")
        let rests = try await api.buy()
        XCTAssertEqual(rests.round.state, "rest")
        _ = try await api.buyDo("round")
        let again = try await api.buy()
        XCTAssertEqual(again.round.state, "run")
    }

    /// v4.0.1: what the list is for, what it brings, and the way to the next Steam level. An older PC says nothing of it.
    func testWhatMissingCardsBring() {
        let gain: JSON = ["sets": 3, "xp": 300, "cost": 60, "open": 1, "short": 2, "made": 1, "made_xp": 100, "cards": 4, "games": 2, "full": 1, "full_xp": 100]
        let steam: JSON = ["level": 57, "xp": 17340, "next": 58, "left": 1460, "badges": 15, "cost": NSNull(), "reaches": 58], sets: [JSON] = [["key": "10", "xp": 100]]
        let p = BuyList(["goal": "set", "order": "cheap", "items": sets, "gain": gain, "steam": steam])
        XCTAssertEqual([p.goal, p.order], ["set", "cheap"]); XCTAssertEqual(p.items[0].xp, 100)
        XCTAssertEqual(p.gain, BuyGain(gain)); XCTAssertEqual([p.gain?.cents, p.gain?.madeXp, p.gain?.fullXp], [60, 100, 100])
        XCTAssertEqual(p.steam, BuySteam(steam)); XCTAssertNil(p.steam?.cents); XCTAssertEqual([p.steam?.next, p.steam?.left, p.steam?.reaches], [58, 1460, 58])
        let old = BuyList([:]); XCTAssertEqual(old.goal, ""); XCTAssertNil(old.gain); XCTAssertNil(old.steam)
    }

    /// v4.0.1: the goal, the order, the XP of all sets and the way to the next Steam level.
    func testSetsToFinishInTheDemo() async throws {
        let api = API(pc: Demo.pc()), p = try await api.buy()
        XCTAssertEqual([p.goal, p.order], ["set", "fewest"])
        let needs = p.items.map { $0.need ?? 0 }
        XCTAssertEqual(needs, needs.sorted())
        let cheap = try await api.buy(order: "cheap"), prices = cheap.items.map { $0.cents ?? .max }
        XCTAssertEqual(prices, prices.sorted()); XCTAssertEqual(Set(cheap.items.map(\.key)), Set(p.items.map(\.key)))
        let g = try XCTUnwrap(p.gain), s = try XCTUnwrap(p.steam)
        XCTAssertEqual([g.sets, g.xp, g.cents], [p.items.count, p.items.reduce(0) { $0 + $1.xp }, p.items.reduce(0) { $0 + ($1.cents ?? 0) }])
        XCTAssertEqual([s.level, s.next, s.left, s.badges, s.reaches], [58, 59, 300, 3, 59]); XCTAssertNotNil(s.cents)
        let more = try await api.buy(goal: "level"), b = BuyBasket(try await api.buyDo("cart", goal: "level"))
        XCTAssertGreaterThan(more.gain?.xp ?? 0, g.xp); XCTAssertGreaterThan(more.steam?.reaches ?? 0, s.reaches); XCTAssertEqual(b.pieces, more.suggest.pieces)
    }

    func testFriendsAndTheirAchievements() {
        XCTAssertEqual(AchAsk().query(offset: 0, limit: 50, opened: true), "offset=0&limit=50&open=1")
        XCTAssertEqual(AchAsk(view: "together", by: "average", played: true, with: "7", show: "behind", words: " a&b ").query(offset: 50, limit: 50, opened: false),
                       "view=together&by=average&played=1&with=7&show=behind&q=a%26b&offset=50&limit=50")
        XCTAssertEqual(AchAsk(view: AchAsk.game, appid: 620, has: "theirs").query(offset: 0, limit: 50, opened: false, again: true),
                       "view=game&appid=620&has=theirs&lang=\(L10n.language.replacingOccurrences(of: "-", with: "%2D"))&offset=0&limit=50&again=1")
        let rows: [JSON] = [["id": "76561190000000001", "name": "A", "state": "ok", "place": 1, "unlocked": 90, "perfect": 2, "average": 41.5, "ahead": -3.5], ["id": "x/../y", "name": "B", "state": "odd"]]
        let p = AchPage(["view": "friends", "by": "odd", "reading": ["error": "boom"] as JSON, "total": 2, "me": NSNull(), "items": rows])
        XCTAssertEqual(p.by, "unlocked"); XCTAssertEqual(p.reading.error, "unknown"); XCTAssertNil(p.me); XCTAssertEqual(p.people.map(\.state), ["ok", "error"])
        XCTAssertEqual(p.people.map(\.profile), [URL(string: "https://steamcommunity.com/profiles/76561190000000001"), nil])
        XCTAssertEqual(["unlocked", "perfect", "average"].map { p.people[0].value($0) }, [90, 2, 41.5]); XCTAssertEqual(p.people[0].ahead, -3.5)
        let feats: [JSON] = [["name": "X", "percent": -1, "mine": -1, "theirs": 0], ["name": "Y", "percent": 4.5, "mine": 9]], owners: [JSON] = [["id": "1", "name": "A", "unlocked": 3]]
        let g = AchPage(["view": "game", "error": "odd", "friends": owners, "items": feats])
        XCTAssertEqual(g.error, "unknown"); XCTAssertEqual(g.owners.map(\.unlocked), [3])
        XCTAssertEqual(g.lines.map(\.mine), [nil, 9]); XCTAssertEqual(g.lines.map(\.theirs), [0, nil]); XCTAssertEqual(g.lines.map(\.percent), [nil, 4.5])
        let none = AchPage([:]); XCTAssertTrue(none.people.isEmpty && none.games.isEmpty && none.lines.isEmpty && !none.loading && none.error.isEmpty)
        XCTAssertEqual(Route(url: Route.feats.url), .feats); XCTAssertEqual(Route.friendFeats(p.people[0]).url, Route.feats.url)
        XCTAssertEqual(Route(url: Route.gameFeats(appid: 620, name: "Portal 2", with: "7").url), .gameFeats(appid: 620, name: "", with: ""))
        XCTAssertFalse(Me(["id": "a", "role": "admin", "friends": true]).friendAch)
    }

    // v3.3.0: what the games have cost
    func testWhatWasPaid() {
        XCTAssertEqual(PaidAsk(show: PaidAsk.refund, words: " a&b ").query(offset: 50, limit: 9), "show=refund&q=a%26b&offset=50&limit=9")
        let p = PaidPage(["at": 5, "error": "boom", "spent": 1234, "per_hour": -1, "years": [["year": 2026, "cents": 1234]] as [JSON], "total": 1, "items": [["name": "X", "per_hour": 0.5, "guess": true]] as [JSON]])
        XCTAssertEqual(p.error, "net"); XCTAssertNil(p.perHour); XCTAssertEqual(p.currency, "EUR"); XCTAssertEqual(p.years, [PaidPage.Year(year: 2026, cents: 1234)])
        XCTAssertEqual(p.items.first?.perHour, 0.5); XCTAssertEqual(p.items.first?.guess, true); XCTAssertEqual(p.items.first?.known, true)
        XCTAssertTrue(PaidPage([:]).items.isEmpty); XCTAssertEqual(Route(url: Route.paid.url), .paid); XCTAssertFalse(Me(["id": "a", "role": "admin"]).paid)
    }

    func testWhatWasPaidInTheDemo() async throws {
        let api = API(pc: Demo.pc()), me = try await api.status().me, ping = try await api.ping()
        XCTAssertEqual(me?.paid, true); XCTAssertTrue(ping.canPaid && ping.can("paid_look"))
        let p = try await api.paid(PaidAsk())
        XCTAssertEqual(p.total, p.items.count); XCTAssertEqual(p.items.map(\.at), p.items.map(\.at).sorted(by: >)); XCTAssertFalse(p.running)
        XCTAssertEqual(p.spent, p.items.filter { !$0.back }.reduce(0) { $0 + $1.cents }); XCTAssertEqual(p.spent, p.years.reduce(0) { $0 + $1.cents })
        let back = try await api.paid(PaidAsk(show: PaidAsk.refund)); XCTAssertEqual(back.total, p.refundable); XCTAssertTrue(back.total > 0 && back.items.allSatisfy { $0.until > 0 })
        let odd = try await api.paid(PaidAsk(show: PaidAsk.unknown)); XCTAssertEqual(odd.total, p.unknown)
        let two = try await api.paid(PaidAsk(), offset: 2, limit: 1); XCTAssertEqual(two.items.map(\.name), [p.items[2].name])
        let duck = try await api.paid(PaidAsk(words: "rubber")); XCTAssertEqual(duck.items.map(\.back), [true])
        try await api.action("paid_look"); let busy = try await api.paid(PaidAsk()); XCTAssertTrue(busy.running)
    }

    // v3.3.7: does Steam still answer as expected?
    func testTheSteamCheck() {
        let rows: [JSON] = [["id": "a", "group": "public", "name": "A", "state": "ok", "slow": true], ["id": "b", "group": "new", "state": "changed", "why": "w"], ["id": "c", "group": "public", "state": "odd"], ["id": "d", "group": "public", "state": "nokey"]]
        let p = CheckPage(["at": 9, "good": 1, "changed": 1, "trouble": 1, "skipped": 1, "report": "x", "groups": ["public": "Open"] as JSON, "items": rows])
        XCTAssertEqual(p.groups.map(\.title), ["Open", "new"]); XCTAssertEqual(p.groups.map { $0.rows.map(\.id) }, [["a", "c", "d"], ["b"]])
        XCTAssertEqual(p.items.map { $0.fine ? "fine" : $0.changed ? "changed" : $0.skipped ? "skipped" : "trouble" }, ["fine", "trouble", "skipped", "changed"])
        let none = CheckPage([:]); XCTAssertTrue(none.at == 0 && !none.running && none.items.isEmpty); XCTAssertFalse(Me(["id": "a", "role": "admin"]).check)
        XCTAssertEqual(Route(url: Route.steamcheck.url), .steamcheck)
    }

    func testTheSteamCheckOfTheDemo() async throws {
        let api = API(pc: Demo.pc()), me = try await api.status().me, ping = try await api.ping()
        XCTAssertEqual(me?.check, true); XCTAssertTrue(ping.canCheck && ["look", "stop"].allSatisfy { ping.can("check_" + $0) })
        let p = CheckPage(try Demo().answer("GET", "steamcheck", nil))
        XCTAssertEqual([p.good, p.changed, p.trouble, p.skipped], [6, 1, 1, 0]); XCTAssertEqual(p.items.count, 8); XCTAssertEqual(p.groups.count, 3); XCTAssertFalse(p.running)
        XCTAssertTrue(p.items.allSatisfy { $0.fine != !$0.why.isEmpty }); XCTAssertTrue(p.report.contains("[market]"))
        try await api.action("check_look"); let look = try await api.steamCheck(); XCTAssertTrue(look.running)
        try await api.action("check_stop"); let idle = try await api.steamCheck(); XCTAssertFalse(idle.running)
    }

    // v3.3.5: the Steam level and the way to the next one
    func testTheLevel() {
        let row: JSON = ["key": "7", "appid": 7, "name": "X", "level": 2, "more": 2, "cost": 120, "pieces": 9, "current": true]
        let p = LevelPage(["at": 9, "level": 58, "xp": 20100, "into": 300, "span": 600, "error": "boom", "trouble": "odd", "job": "prices", "goal": 60, "need": 9, "steps": 2, "cost": 120, "total": 1, "items": [row] as [JSON]])
        XCTAssertEqual(p.error, "net"); XCTAssertEqual(p.trouble, "unknown"); XCTAssertEqual(p.left, 300); XCTAssertTrue(p.busy && !p.login); XCTAssertEqual(p.currency, "EUR")
        XCTAssertEqual(p.items.first?.id, "7"); XCTAssertEqual(p.items.first?.more, 2); XCTAssertEqual(p.items.first?.cents, 120)
        let none = LevelPage([:]); XCTAssertTrue(none.at == 0 && !none.busy && none.items.isEmpty); XCTAssertEqual(none.error, ""); XCTAssertFalse(Me(["id": "a", "role": "admin"]).level)
        XCTAssertEqual([57, 60].map(LevelPage.nextTen), [60, 70]); XCTAssertEqual([58, 60, 80].map { LevelPage.kind($0, 57) }, LevelPage.goals); XCTAssertEqual(LevelPage.kind(60, 59), LevelPage.next)
        XCTAssertEqual([" 80 ", "0", "5001", "x"].map(LevelPage.typed), [80, nil, nil, nil]); XCTAssertEqual(Route(url: Route.level.url), .level)
        // v3.7.5: why the list is short or empty. An older PC does not say
        let why = LevelPage(["trouble": "changed", "out": ["sale": 2, "drops": 12, "foil": 0, "news": 4] as JSON]); XCTAssertEqual(why.trouble, "changed")
        XCTAssertEqual(why.out, [LevelReason(why: "drops", count: 12), LevelReason(why: "sale", count: 2)]); XCTAssertNil(p.out)
        XCTAssertEqual(LevelPage.query(goal: 60, offset: 50, limit: 9, opened: true), "goal=60&open=1&offset=50&limit=9"); XCTAssertEqual(LevelPage.query(goal: 0, offset: 0, limit: 50, opened: false), "offset=0&limit=50")
    }

    func testTheLevelOfTheDemo() async throws {
        let api = API(pc: Demo.pc()), me = try await api.status().me, ping = try await api.ping()
        XCTAssertEqual(me?.level, true); XCTAssertTrue(ping.canLevel && ["look", "prices", "stop"].allSatisfy { ping.can("level_" + $0) })
        let own = Demo() // the shared one may have an opened set from another test
        func page(_ goal: Int, limit: Int = 50) throws -> LevelPage { LevelPage(try own.answer("GET", "level?goal=\(goal)&offset=0&limit=\(limit)", nil)) }
        let near = try page(59), far = try page(60)
        XCTAssertEqual(near.need, 3); XCTAssertEqual(near.steps, 3); XCTAssertEqual(near.reaches, 59); XCTAssertEqual(far.need, 9); XCTAssertEqual(far.steps, 9); XCTAssertTrue(far.cents > near.cents * 3)
        for p in [near, far] { XCTAssertEqual(p.items.reduce(0) { $0 + $1.more }, p.steps); XCTAssertEqual(p.items.reduce(0) { $0 + $1.cents }, p.cents) }
        let done = try page(5); XCTAssertEqual(done.need, 0); XCTAssertEqual(far.unpriced, 1)
        let one = try page(60, limit: 1); XCTAssertEqual(one.total, far.total); XCTAssertEqual(one.items.count, 1)
        try await api.action("level_look"); let look = try await api.level(); XCTAssertTrue(look.running)
        try await api.action("level_prices"); let read = try await api.level(); XCTAssertTrue(read.reading)
        try await api.action("level_stop"); let idle = try await api.level(); XCTAssertFalse(idle.reading)
    }

    // v3.4.0: room on full drives; an unknown reason keeps a game, and what is unknown is not zero
    func testRoomOnTheDrives() {
        XCTAssertEqual(RoomAsk(show: RoomAsk.could, drive: "D:", words: " a b ").query(offset: 50, limit: 9), "show=could&q=a%20b&offset=50&limit=9&drive=D%3A")
        XCTAssertEqual(RoomAsk().query(offset: 0, limit: 5), "show=picks&offset=0&limit=5")
        let drives: [JSON] = [["name": "D:", "total": 900, "free": 50, "low": true, "goal": 200, "need": 150, "left": 10, "picks": 1, "gain": 100]]
        let items: [JSON] = [["appid": 7, "name": "X", "size": 5_000_000_000, "drive": "D:", "played": 9, "minutes": 60, "pick": true, "keep": "", "backup": 0], ["appid": 8, "keep": "something new"]]
        let p = RoomPage(["on": true, "loaded": true, "error": "boom", "counts": ["picks": 1, "could": 2, "all": 3] as JSON, "drives": drives, "total": 2, "items": items])
        XCTAssertEqual(p.error, "failed"); XCTAssertTrue(p.on && !p.busy); XCTAssertEqual(RoomAsk.shows.map { p.counts[$0] }, [1, 2, 3]); XCTAssertEqual(p.drives[0].short, 40)
        XCTAssertEqual(p.items[0].size, 5_000_000_000); XCTAssertEqual(p.items[0].backup, 0); XCTAssertEqual(p.items[1].minutes, -1); XCTAssertEqual(p.items[1].backup, -1); XCTAssertTrue(p.items[1].never && !p.items[0].never)
        XCTAssertTrue(RoomPage([:]).busy); XCTAssertFalse(RoomPage(["error": "nosteam"]).busy); XCTAssertFalse(RoomPage(["error": "stopped"]).busy); XCTAssertEqual(RoomPage(["error": "stopped"]).error, "stopped"); XCTAssertFalse(Me(["id": "a", "role": "admin"]).room)
        XCTAssertEqual(Route(url: Route.room.url), .room)
    }

    func testTheDrivesOfTheDemo() throws {
        let own = Demo()
        func page(_ ask: RoomAsk = RoomAsk()) throws -> RoomPage { RoomPage(try own.answer("GET", "room?" + ask.query(offset: 0, limit: 50), nil)) }
        let p = try page(), full = try XCTUnwrap(p.drives.first { $0.low })
        XCTAssertFalse(p.busy); XCTAssertEqual(p.items.count, full.picks); XCTAssertEqual(p.items.reduce(0) { $0 + $1.size }, full.gain); XCTAssertEqual(full.short, 0)
        for show in RoomAsk.shows { XCTAssertEqual(try page(RoomAsk(show: show)).total, p.counts[show]) }
        XCTAssertEqual(try page(RoomAsk(show: RoomAsk.all, words: "PIXEL")).items.map(\.name), ["Pixel Attic"])
        XCTAssertEqual(try p.drives.reduce(0) { $0 + (try page(RoomAsk(show: RoomAsk.all, drive: $1.name)).total) }, p.counts[RoomAsk.all])
        let first = p.items[0].appid
        _ = try own.answer("POST", "action", ["action": "room_keep", "appid": first, "on": true])
        let less = try page()
        XCTAssertFalse(less.items.contains { $0.appid == first }); XCTAssertGreaterThan(less.items.count, 1) // the next one goes instead
        _ = try own.answer("POST", "action", ["action": "room_keep", "appid": first, "on": false]); XCTAssertEqual(try page().items, p.items)
        XCTAssertThrowsError(try own.answer("POST", "action", ["action": "room_keep", "appid": 5, "on": true]))
        _ = try own.answer("POST", "action", ["action": "room_look"]); XCTAssertTrue(try page().busy)
    }

    // v3.4.3: the trophy cabinet; a game without numbers is not one with a rarest achievement of 0 %
    func testTheTrophyCabinet() {
        XCTAssertEqual(TrophyAsk(show: TrophyAsk.news, own: false, game: 7, words: " a b ").query(offset: 50, limit: 9, opened: true), "show=news&q=a%20b&offset=50&limit=9&own=0&game=7&open=1")
        XCTAssertEqual(TrophyAsk().query(offset: 0, limit: 50), "show=rarest&offset=0&limit=50")
        let items: [JSON] = [["id": "7/0/1", "appid": 7, "name": "A · X", "title": "A", "game": "X", "percent": 0.4, "at": 9], ["id": "7/0/2", "appid": 7, "title": "A", "game": "X"], ["appid": 7, "name": "X", "unlocked": 4, "of": 9, "points": 1200, "rare": 2]]
        let steps: [JSON] = [["to": 1, "n": 1], ["to": 5, "n": 3]]
        let p = TrophyPage(["at": 5, "running": true, "done": 3, "todo": 9, "error": "limit", "own": true, "unlocked": 4, "left_out": 2, "steps": steps, "counts": ["rarest": 4, "games": 2, "news": 1] as JSON, "total": 3, "items": items])
        XCTAssertTrue(p.running && p.own); XCTAssertEqual(p.error, "limit"); XCTAssertEqual([p.done, p.todo, p.leftOut], [3, 9, 2]); XCTAssertEqual(TrophyAsk.shows.map { p.counts[$0] }, [4, 2, 1])
        XCTAssertEqual(p.steps, [TrophyStep(to: 1, n: 1), TrophyStep(to: 5, n: 3)]); XCTAssertEqual(p.items[0].percent, 0.4); XCTAssertEqual(p.items[2].game, "X"); XCTAssertEqual(p.items[2].rarest, -1); XCTAssertEqual(Set(p.items.map(\.id)).count, 3)
        XCTAssertEqual(TrophyPage([:]).error, ""); XCTAssertEqual(TrophyPage(["error": "new one"]).error, "net"); XCTAssertFalse(Me(["id": "a", "role": "admin"]).trophies)
        XCTAssertEqual(Route(url: Route.trophies.url), .trophies)
    }

    func testTheTrophiesOfTheDemo() throws {
        let own = Demo()
        func page(_ ask: TrophyAsk = TrophyAsk()) throws -> TrophyPage { TrophyPage(try own.answer("GET", "trophies?" + ask.query(offset: 0, limit: 200), nil)) }
        for show in TrophyAsk.shows {
            let p = try page(TrophyAsk(show: show))
            XCTAssertEqual(p.total, p.counts[show]); XCTAssertEqual(Set(p.items.map(\.id)).count, p.total)
        }
        let all = try page(), games = try page(TrophyAsk(show: TrophyAsk.games)).items
        XCTAssertEqual(all.items.map(\.percent), all.items.map(\.percent).sorted()); XCTAssertEqual(all.steps.reduce(0) { $0 + $1.n }, all.unlocked); XCTAssertGreaterThan(all.steps[0].n, 0)
        XCTAssertEqual(games.reduce(0) { $0 + $1.unlocked }, all.unlocked); XCTAssertEqual(try page(TrophyAsk(game: games[0].appid)).total, games[0].unlocked)
        let alone = try page(TrophyAsk(own: true)); XCTAssertTrue(alone.own && alone.leftOut > 0 && alone.unlocked < all.unlocked)
        XCTAssertEqual(Set(try page(TrophyAsk(words: "GOAT")).items.map(\.game)), ["Goat Accountant"])
        _ = try own.answer("POST", "action", ["action": "trophy_look"]); XCTAssertTrue(try page().running)
        _ = try own.answer("POST", "action", ["action": "trophy_stop"]); XCTAssertFalse(try page().running)
    }

    // v3.4.6: Steam's downloads; what Steam has not said is not zero, and a state from a newer PC only waits
    func testTheDownloads() {
        let open: [JSON] = [["appid": 7, "name": "X", "state": "held", "need": 10, "have": 4, "share": 40, "install": true], ["appid": 8, "name": "Y", "state": "dreaming", "planned": 5]]
        let p = LoadPage(["on": true, "loaded": true, "unit": "bits", "way": true, "until": 99, "allow": NSNull(), "hours": [2, 6], "limit": 1_000_000, "open": open, "sums": ["games": 2, "need": 10, "have": 4, "speed": 3, "seconds": 2] as JSON,
                          "all": ["games": 1, "size": 9, "name": "Z", "big": 9] as JSON, "total": 1, "items": [["appid": 9, "name": "Z", "at": 5, "size": 9, "secs": 3, "speed": 3] as JSON]])
        XCTAssertEqual(p.open.map(\.state), [LoadItem.held, LoadItem.waiting]); XCTAssertEqual(p.open.map(\.share), [40, -1]); XCTAssertTrue(p.open[0].install); XCTAssertEqual(p.open[1].planned, 5)
        XCTAssertEqual(p.hours, [2, 6]); XCTAssertFalse(p.allow); XCTAssertTrue(p.bits && p.way && p.waits); XCTAssertEqual([p.need, p.have, p.speed, p.seconds, p.allSize, p.bigSize, p.items[0].secs], [10, 4, 3, 2, 9, 9, 3])
        let none = LoadPage(["on": true, "hours": NSNull()])
        XCTAssertEqual(none.seconds, -1); XCTAssertEqual(none.hours, []); XCTAssertFalse(none.waits)
        XCTAssertEqual([p, none, LoadPage([:]), LoadPage(["on": true, "error": "odd"]), LoadPage(["on": true, "loaded": true, "open": [["state": "paused"] as JSON]])].map(\.soon), [5, 2, 30, 30, 30])
        XCTAssertEqual(LoadPage(["error": "odd"]).error, "failed"); XCTAssertEqual(LoadPage(["error": "nosteam"]).error, "nosteam")
        XCTAssertEqual(speedText(12_500_000, bits: true), "100 Mbit/s"); XCTAssertTrue(speedText(5 << 20, bits: false).hasSuffix("MB/s")); XCTAssertFalse(Me(["id": "a", "role": "admin"]).downloads)
        XCTAssertEqual(Route(url: Route.downloads.url), .downloads)
    }

    func testTheDownloadsOfTheDemo() throws {
        let own = Demo()
        func page(_ words: String = "") throws -> LoadPage { LoadPage(try own.answer("GET", "downloads?" + WishAsk(words: words).query(offset: 0, limit: 200), nil)) }
        func paused() throws -> String { J.s((try own.answer("GET", "status", nil)["playtime"] as? JSON)?["paused"]) }
        let p = try page()
        XCTAssertEqual(p.open.map(\.state), [LoadItem.held, LoadItem.held, LoadItem.paused]); XCTAssertEqual(p.need, p.open.reduce(0) { $0 + $1.need }); XCTAssertEqual(p.allGames, p.total); XCTAssertTrue(p.waits); XCTAssertEqual(p.seconds, -1)
        XCTAssertThrowsError(try own.answer("POST", "action", ["action": "down_way", "on": "yes"])); XCTAssertEqual(try paused(), "")
        _ = try own.answer("POST", "action", ["action": "down_way", "on": true])
        let q = try page()
        XCTAssertTrue(q.way); XCTAssertGreaterThan(q.speed, 0); XCTAssertEqual(q.open.map(\.state), [LoadItem.running, LoadItem.waiting, LoadItem.paused]); XCTAssertEqual(try paused(), "downloads")
        _ = try own.answer("POST", "action", ["action": "down_way", "on": false]); XCTAssertFalse(try page().way); XCTAssertEqual(try paused(), "")
        XCTAssertEqual(try page("GOAT").items.map(\.name), ["Goat Accountant"]); _ = try own.answer("POST", "action", ["action": "down_look"])
    }

    // v3.4.9: the DLCs of the own games; a line is a DLC or a game, and prices are finished texts
    func testWhichDlcsAreMissing() {
        XCTAssertEqual(AddonAsk(show: AddonAsk.sale, words: " a b ", game: 7).query(offset: 50, limit: 9, opened: true), "show=sale&q=a%20b&offset=50&limit=9&game=7&open=1"); XCTAssertFalse(AddonAsk(show: AddonAsk.games, game: 7).query(offset: 0, limit: 9).contains("game="))
        let items: [JSON] = [["appid": 7, "name": "G: X", "title": "X", "game": "G", "state": "paid", "price": "2.50 €", "full": "5.00 €", "cut": 50, "ends": 9], ["appid": 7, "name": "H: X", "title": "X", "game": "H", "state": "evaporated"], ["appid": 1, "name": "G", "have": 1, "all": 3, "left": 2, "percent": 33, "price": "6.50 €"]]
        let p = AddonPage(["at": 5, "running": true, "done": 3, "todo": 9, "error": "changed", "asked": 80, "known": false, "left": 2, "cost": "6.50 €", "full": "9.00 €", "counts": ["all": 3, "sale": 1, "free": 1, "news": 0, "games": 2] as JSON, "total": 3, "items": items])
        XCTAssertTrue(p.running); XCTAssertFalse(p.known); XCTAssertEqual(p.error, "changed"); XCTAssertEqual([p.done, p.todo, p.asked, p.left], [3, 9, 80, 2]); XCTAssertEqual(AddonAsk.shows.map { p.counts[$0] }, [3, 1, 1, 0, 2]); XCTAssertEqual([p.cost, p.full], ["6.50 €", "9.00 €"])
        XCTAssertEqual(p.items.map(\.name), ["X", "X", "G"]); XCTAssertEqual(p.items.map(\.state), ["paid", "off", "off"]); XCTAssertEqual(p.items.map(\.isGame), [false, false, true]); XCTAssertEqual(Set(p.items.map(\.id)).count, 3); XCTAssertEqual(p.items[2].percent, 33)
        XCTAssertEqual(AddonPage([:]).error, ""); XCTAssertTrue(AddonPage([:]).known); XCTAssertEqual(AddonPage(["error": "new one"]).error, "net"); XCTAssertFalse(Me(["id": "a", "role": "admin"]).addons)
        XCTAssertEqual(Route(url: Route.addons.url), .addons)
    }

    func testWhichDlcsAreMissingInTheDemo() throws {
        let own = Demo()
        func page(_ ask: AddonAsk = AddonAsk()) throws -> AddonPage { AddonPage(try own.answer("GET", "addons?" + ask.query(offset: 0, limit: 200), nil)) }
        for show in AddonAsk.shows {
            let p = try page(AddonAsk(show: show))
            XCTAssertEqual(p.total, p.counts[show]); XCTAssertEqual(p.items.count, p.total); XCTAssertTrue(p.items.allSatisfy { $0.isGame == (show == AddonAsk.games) })
        }
        let all = try page(), games = try page(AddonAsk(show: AddonAsk.games)).items, sale = try page(AddonAsk(show: AddonAsk.sale)).items
        XCTAssertTrue(sale.allSatisfy { $0.cut > 0 && !$0.full.isEmpty && $0.ends > 0 }); XCTAssertEqual(all.left, games.filter { $0.left > 0 }.count); XCTAssertEqual(all.items.filter { $0.state != "soon" }.count, games.reduce(0) { $0 + $1.left })
        XCTAssertTrue(games.allSatisfy { $0.have + $0.left == $0.all && $0.percent == 100 * $0.have / $0.all })
        for g in games { XCTAssertTrue(try page(AddonAsk(game: g.appid)).items.allSatisfy { $0.game == g.name }) }
        XCTAssertEqual(try page(AddonAsk(words: "LEAVES")).items.map(\.name), ["Leaves on the Line"])
        _ = try own.answer("POST", "action", ["action": "addon_look"]); XCTAssertTrue(try page().running)
        _ = try own.answer("POST", "action", ["action": "addon_stop"]); XCTAssertFalse(try page().running)
    }

    // v3.5.3: the savegames in the Steam Cloud; no whole copy is not an old copy, and what a newer PC adds does no harm
    func testTheSteamCloud() {
        XCTAssertEqual(CloudAsk(show: CloudAsk.open, words: " a b ").query(offset: 50, limit: 9, opened: true), "show=open&q=a%20b&offset=50&limit=9&open=1")
        let items: [JSON] = [["appid": 7, "name": "X", "files": 4, "size": "5 MB", "copied": 90, "fresh": true, "installed": true], ["appid": 8, "copied": 90], ["appid": 9, "gone": true]]
        let p = CloudPage(["at": 5, "running": true, "copying": true, "done": 3, "todo": 9, "game": "X", "error": "page", "games": 80, "files": 2000, "size": "1 GB", "copied": 2, "counts": ["all": 80, "open": 78, "absent": 60, "gone": 1] as JSON, "total": 3, "items": items])
        XCTAssertTrue(p.running && p.copying); XCTAssertEqual([p.done, p.todo, p.games, p.files, p.copied, p.total], [3, 9, 80, 2000, 2, 3]); XCTAssertEqual(CloudAsk.shows.map { p.counts[$0] }, [80, 78, 60, 1])
        XCTAssertEqual(p.items.map(\.fresh), [true, false, false]); XCTAssertEqual(p.items.map(\.copied), [90, 90, 0]); XCTAssertEqual(p.items.map(\.gone), [false, false, true])
        XCTAssertEqual(["login", "other", "net", "limit", "page", "full"].map(CloudPage.errorKey), ["pay_err_login", "pay_err_other", "go_err_net", "go_err_limit", "cf_err_page", "cf_err_failed"])
        XCTAssertEqual(CloudPage([:]).error, ""); XCTAssertEqual(CloudPage(["error": "new one"]).error, "failed"); XCTAssertFalse(Me(["id": "a", "role": "admin"]).cloud)
        XCTAssertEqual(Route(url: Route.cloud.url), .cloud)
    }

    func testTheSteamCloudInTheDemo() throws {
        let own = Demo()
        func page(_ ask: CloudAsk = CloudAsk()) throws -> CloudPage { CloudPage(try own.answer("GET", "cloud?" + ask.query(offset: 0, limit: 200), nil)) }
        for show in CloudAsk.shows {
            let p = try page(CloudAsk(show: show))
            XCTAssertEqual(p.total, p.counts[show]); XCTAssertEqual(p.items.count, p.total); XCTAssertTrue(p.total > 0 && p.items.allSatisfy { $0.gone == (show == CloudAsk.gone) })
        }
        let all = try page()
        XCTAssertEqual(all.games, all.total); XCTAssertEqual(all.files, all.items.reduce(0) { $0 + $1.files }); XCTAssertEqual(all.copied, all.items.filter(\.fresh).count); XCTAssertEqual(all.counts[CloudAsk.open], all.games - all.copied)
        XCTAssertEqual(try page(CloudAsk(words: "GOAT")).items.map(\.name), ["Goat Accountant"]); XCTAssertFalse(all.running)
        _ = try own.answer("POST", "action", ["action": "cloud_save", "appid": all.items[0].appid])
        XCTAssertTrue(try page().copying); Thread.sleep(forTimeInterval: Demo.cloudPace + 0.1); XCTAssertEqual(try page().copied, all.copied + 1); XCTAssertFalse(try page().running)
        _ = try own.answer("POST", "action", ["action": "cloud_save"]); XCTAssertTrue(try page().copying)
        _ = try own.answer("POST", "action", ["action": "cloud_stop"]); XCTAssertFalse(try page().running); XCTAssertEqual(try page().copied, all.copied + 1)
        _ = try own.answer("POST", "action", ["action": "cloud_look"]); XCTAssertTrue(try page().running)
    }

    // v3.5.0: Steam's launch options; "nothing waits" is not "will be removed", and what a newer PC adds does no harm
    func testTheLaunchOptions() {
        XCTAssertEqual(LaunchAsk(show: LaunchAsk.odd, words: " a b ").query(offset: 50, limit: 9, opened: true), "show=odd&q=a%20b&offset=50&limit=9&open=1")
        let items: [JSON] = [["appid": 7, "name": "X", "text": "-novid", "planned": NSNull(), "minutes": 90, "hints": ["glitter", "twice"]], ["appid": 8, "text": "-a", "planned": ""], ["appid": 9, "planned": "-b"]]
        let p = LaunchPage(["at": 5, "running": true, "auto": false, "error": "running", "games": 80, "using": 2, "counts": ["set": 3, "planned": 2, "odd": 1] as JSON, "total": 3, "items": items])
        XCTAssertTrue(p.running && !p.auto); XCTAssertEqual(p.error, "running"); XCTAssertEqual([p.games, p.using, p.total], [80, 2, 3]); XCTAssertEqual(LaunchAsk.shows.map { p.counts[$0] }, [3, 2, 1])
        XCTAssertEqual(p.items.map(\.planned), [nil, "", "-b"]); XCTAssertEqual(p.items[0].hints, ["twice"]); XCTAssertEqual(p.items[2].text, "")
        XCTAssertEqual(LaunchPage([:]).error, ""); XCTAssertTrue(LaunchPage([:]).auto); XCTAssertEqual(LaunchPage(["error": "new one"]).error, "nofile"); XCTAssertFalse(Me(["id": "a", "role": "admin"]).launch)
        XCTAssertEqual(Route(url: Route.launch.url), .launch)
    }

    func testTheLaunchOptionsInTheDemo() throws {
        let own = Demo()
        func page(_ ask: LaunchAsk = LaunchAsk()) throws -> LaunchPage { LaunchPage(try own.answer("GET", "launch?" + ask.query(offset: 0, limit: 200), nil)) }
        for show in LaunchAsk.shows {
            let p = try page(LaunchAsk(show: show))
            XCTAssertEqual(p.total, p.counts[show]); XCTAssertEqual(p.items.count, p.total); XCTAssertGreaterThan(p.total, 0)
        }
        let all = try page()
        XCTAssertEqual(all.using, all.items.filter { !$0.text.isEmpty }.count); XCTAssertGreaterThan(all.games, all.total); XCTAssertTrue(all.items.contains { $0.planned == "" } && all.items.contains { $0.planned == nil })
        XCTAssertEqual(try page(LaunchAsk(words: "GOAT")).items.map(\.name), ["Goat Accountant"]); XCTAssertFalse(all.running)
        _ = try own.answer("POST", "action", ["action": "launch_look"]); XCTAssertTrue(try page().running)
    }

    // v3.5.8: programs that start with the games; what a newer PC calls differently does no harm
    func testProgramsForTheGames() {
        let items: [JSON] = [["id": "a", "name": "OBS", "on": false, "state": "failed", "trouble": "missing", "scope": "only", "games": ["X", ""], "more": 4, "when": "stop", "wait": 30, "end": "force"],
                             ["id": "b", "name": "Y", "state": "dancing", "trouble": "moon", "scope": "some", "more": -2, "wait": -5, "end": "explode"], ["name": "nobody"]]
        let past: [JSON] = [["at": 5, "name": "OBS", "game": "X", "what": "started"], ["at": 6, "name": "OBS", "what": "sung"]]
        let p = CompanionPage(["loaded": true, "auto": false, "watch": false, "items": items, "past": past])
        XCTAssertTrue(p.loaded); XCTAssertFalse(p.auto || p.watch); XCTAssertEqual(p.items.count, 2); XCTAssertEqual(p.past.map(\.what), ["started"])
        let a = p.items[0], b = p.items[1]
        XCTAssertFalse(a.on); XCTAssertEqual([a.state, a.trouble, a.scope, a.end], ["failed", "missing", "only", "force"]); XCTAssertEqual(a.games, ["X"]); XCTAssertEqual(a.more, 4); XCTAssertTrue(a.after); XCTAssertEqual(a.wait, 30)
        XCTAssertEqual(b, Companion("b", "Y", "ready", "all"))
        XCTAssertEqual(Companion.bad, ["stays", "missing", "denied", "admin", "args", "broken"])
        let none = CompanionPage([:]); XCTAssertFalse(none.loaded); XCTAssertTrue(none.auto && none.watch && none.items.isEmpty); XCTAssertFalse(Me(["id": "a", "role": "admin"]).companions)
        XCTAssertEqual(Route(url: Route.companions.url), .companions)
    }

    func testProgramsForTheGamesInTheDemo() throws {
        let own = Demo()
        func page() throws -> CompanionPage { CompanionPage(try own.answer("GET", "companions", nil)) }
        func one(_ id: String) throws -> Companion? { try page().items.first { $0.id == id } }
        let all = try page()
        XCTAssertEqual(all.items.count, 5); XCTAssertTrue(all.loaded && all.auto && all.watch && !all.past.isEmpty); XCTAssertEqual(Set(all.items.map(\.state)), ["running", "failed", "off", "ready"])
        XCTAssertEqual(all.items.map(\.name), all.items.map(\.name).sorted()); XCTAssertTrue(all.items.allSatisfy { ($0.scope == "all") == $0.games.isEmpty })
        _ = try own.answer("POST", "action", ["action": "comp_set", "id": "d4d4d4", "on": true] as JSON); XCTAssertEqual(try one("d4d4d4")?.state, "ready")
        _ = try own.answer("POST", "action", ["action": "comp_set", "id": "a1a1a1", "on": false] as JSON); XCTAssertEqual(try one("a1a1a1")?.on, false); XCTAssertEqual(try one("a1a1a1")?.state, "running")
    }

    // v3.5.9: the mods from the Workshop; "not to be found right now" is not "vanished", and what a newer PC adds does no harm
    func testTheWorkshopMods() {
        XCTAssertEqual(ModAsk(show: ModAsk.waits, words: " a b ").query(offset: 50, limit: 9, opened: true), "show=waits&q=a%20b&offset=50&limit=9&open=1")
        let first: JSON = ["item": "7", "name": "X", "game": "G", "state": "gone", "sure": true, "gone_at": 90, "changed": 10, "size": "5 MB", "here": true, "copy": "good", "copied": 90]
        let items: [JSON] = [first, ["item": "8", "state": "gone", "copy": "odd"], ["item": "9", "state": "gone", "sure": true], ["item": "1x", "state": "new one", "since": true, "changed": 11]]
        let counts: JSON = ["all": 82, "gone": 2, "waits": 3, "fresh": 4, "since": 5, "open": 10, "left": 1]
        let p = ModPage(["at": 5, "running": true, "copying": true, "done": 3, "todo": 9, "mod": "X", "error": "doubt", "mods": 80, "games": 4, "size": "1 GB", "gone": 2, "copied": 70, "counts": counts, "total": 4, "items": items])
        XCTAssertTrue(p.running && p.copying); XCTAssertEqual([p.done, p.todo, p.mods, p.games, p.gone, p.copied, p.total], [3, 9, 80, 4, 2, 70, 4]); XCTAssertEqual(ModAsk.shows.map { p.counts[$0] }, [82, 2, 3, 4, 5, 10, 1])
        XCTAssertEqual(p.items.map(\.stateKey), ["mo_state_gone", "mo_state_unsure", "mo_state_lost", "mo_state_unknown"]); XCTAssertEqual(p.items.map(\.moved), [90, 0, 0, 11]); XCTAssertEqual(p.items.map(\.copy), ["good", "none", "none", "none"])
        XCTAssertEqual(p.items[0].url?.absoluteString, "https://steamcommunity.com/sharedfiles/filedetails/?id=7"); XCTAssertNil(p.items[3].url)
        XCTAssertEqual(["net", "limit", "page", "doubt", "nosteam", "inside"].map(ModPage.errorKey), ["go_err_net", "go_err_limit", "mo_err_page", "mo_err_doubt", "mo_err_nosteam", "mo_err_failed"])
        XCTAssertEqual(ModPage([:]).error, ""); XCTAssertEqual(ModPage(["error": "new one"]).error, "failed"); XCTAssertFalse(Me(["id": "a", "role": "admin"]).mods)
        XCTAssertEqual(Route(url: Route.mods.url), .mods)
    }

    func testTheWorkshopModsInTheDemo() throws {
        let own = Demo()
        func page(_ ask: ModAsk = ModAsk()) throws -> ModPage { ModPage(try own.answer("GET", "mods?" + ask.query(offset: 0, limit: 200), nil)) }
        for show in ModAsk.shows {
            let p = try page(ModAsk(show: show))
            XCTAssertEqual(p.total, p.counts[show], show); XCTAssertEqual(p.items.count, p.total); XCTAssertTrue(p.total > 0, show)
        }
        let all = try page()
        XCTAssertEqual(all.mods, all.items.filter(\.here).count); XCTAssertEqual(all.gone, all.counts[ModAsk.gone]); XCTAssertEqual(all.counts[ModAsk.open], all.mods - all.copied); XCTAssertEqual(Set(all.items.map(\.copy)), ["none", "old", "good"])
        XCTAssertEqual(try page(ModAsk(words: "GOAT acc")).items.map(\.name), ["Goats, but Louder", "Dark Mode for Ledgers"]); XCTAssertFalse(all.running)
        let one = all.items.first { $0.copy == "none" }?.item ?? ""
        _ = try own.answer("POST", "action", ["action": "mods_save", "item": one])
        XCTAssertTrue(try page().copying); XCTAssertEqual(try page().todo, 1); Thread.sleep(forTimeInterval: Demo.modsPace + 0.1); XCTAssertEqual(try page().copied, all.copied + 1); XCTAssertFalse(try page().running)
        _ = try own.answer("POST", "action", ["action": "mods_save"]); XCTAssertTrue(try page().copying)
        _ = try own.answer("POST", "action", ["action": "mods_stop"]); XCTAssertFalse(try page().running); XCTAssertEqual(try page().copied, all.copied + 1)
        _ = try own.answer("POST", "action", ["action": "mods_look"]); XCTAssertTrue(try page().running)
    }

    // v3.5.6: games from other shops; a match without the edition stays a guess, and what a newer PC says does no harm
    func testGamesFromOtherShops() {
        XCTAssertEqual(OtherAsk(show: OtherAsk.twice, words: " a b ").query(offset: 50, limit: 9, opened: true), "show=twice&q=a%20b&offset=50&limit=9&open=1")
        let items: [JSON] = [["name": "X", "shops": ["GOG", "Epic Games"], "here": true, "minutes": 90, "appid": 7, "sure": false], ["name": "Y", "wish": 9, "minutes": -4], ["name": "Z", "shops": [String]()]]
        let launchers: [JSON] = [["name": "GOG Galaxy", "state": "ok", "games": 3], ["name": "New", "state": "haunted"]]
        let p = OtherPage(["at": 5, "running": true, "error": "failed", "launchers": launchers, "counts": ["all": 3, "steam": 1, "wish": 1, "only": 2, "twice": 1, "here": 1] as JSON, "total": 3, "items": items])
        XCTAssertTrue(p.running && p.failed); XCTAssertEqual(p.launchers.map(\.state), ["ok", "broken"]); XCTAssertEqual(OtherAsk.shows.map { p.counts[$0] }, [3, 1, 1, 2, 1, 1])
        XCTAssertEqual(p.items[0].shops, ["GOG", "Epic Games"]); XCTAssertTrue(p.items[0].here); XCTAssertFalse(p.items[0].sure); XCTAssertTrue(p.items[1].sure); XCTAssertEqual(p.items.map(\.minutes), [90, 0, 0]); XCTAssertEqual(p.items.map(\.wish), [0, 9, 0])
        let none = OtherPage([:]); XCTAssertEqual(none.at, 0); XCTAssertFalse(none.running || none.failed); XCTAssertTrue(none.items.isEmpty); XCTAssertFalse(Me(["id": "a", "role": "admin"]).shops)
        XCTAssertEqual(Route(url: Route.shops.url), .shops)
    }

    func testGamesFromOtherShopsInTheDemo() throws {
        let own = Demo()
        func page(_ ask: OtherAsk = OtherAsk()) throws -> OtherPage { OtherPage(try own.answer("GET", "shops?" + ask.query(offset: 0, limit: 200), nil)) }
        func tell(_ action: String, _ appid: Int = 0) throws { _ = try own.answer("POST", "action", ["action": action, "appid": appid]) }
        for show in OtherAsk.shows {
            let p = try page(OtherAsk(show: show))
            XCTAssertEqual(p.total, p.counts[show]); XCTAssertGreaterThan(p.total, 0)
        }
        let all = try page(), names = all.items.map { $0.name.lowercased() }
        XCTAssertEqual(all.total, (all.counts[OtherAsk.steam] ?? 0) + (all.counts[OtherAsk.only] ?? 0)); XCTAssertTrue(all.items.contains { !$0.sure }); XCTAssertEqual(names, names.sorted()); XCTAssertEqual(Set(all.launchers.map(\.state)), ["ok", "missing"])
        XCTAssertEqual(try page(OtherAsk(words: "OLD GOAT")).items.map(\.name), ["Good Old Goat"])
        let twice = try page(OtherAsk(show: OtherAsk.steam)).items.first?.appid ?? 0
        XCTAssertGreaterThan(twice, 0); try tell("game_hide", twice); XCTAssertFalse(try page().items.contains { $0.appid == twice })
        try tell("shops_look"); XCTAssertTrue(try page().running); try tell("shops_stop"); XCTAssertFalse(try page().running)
    }

    // v3.5.5: the own notes; only what was changed travels, and a rating of 83 stays 83 although it is shown as four stars
    func testTheOwnNotes() {
        XCTAssertEqual(JotterAsk(show: JotterAsk.all, words: " a b ").query(offset: 50, limit: 9), "show=all&q=a%20b&offset=50&limit=9")
        XCTAssertEqual([0, 1, 10, 50, 83, 100].map { Rating.text($0, "stars") }, ["", "½", "½", "★★½", "★★★★", "★★★★★"]); XCTAssertEqual([Rating.text(4, "ten"), Rating.text(85, "ten"), Rating.text(83, "hundred")], ["1/10", "9/10", "83/100"])
        for scale in Rating.scales { for n in 0...Rating.most(scale) { XCTAssertEqual(Rating.step(Rating.points(n, scale), scale), n) } }
        let items: [JSON] = [["appid": 7, "name": "X", "text": " \n first \nsecond", "rating": 83, "pin": true, "at": 5, "minutes": 90, "here": true, "state": "done", "hand": true], ["appid": 8, "rating": 900, "state": "odd", "here": false]]
        let p = JotterPage(["loaded": true, "scale": "ten", "average": 70, "max": 1500, "counts": ["noted": 2, "all": 9] as JSON, "total": 2, "items": items])
        XCTAssertTrue(p.loaded); XCTAssertEqual(p.scale, "ten"); XCTAssertEqual([p.average, p.max, p.total], [70, 1500, 2]); XCTAssertEqual(JotterAsk.shows.map { p.counts[$0] }, [2, 0, 0, 0, 9])
        XCTAssertEqual(p.items[0].line, "first"); XCTAssertEqual(JotterRow(p.items[0].json), p.items[0]); XCTAssertEqual(p.items[1].rating, 100); XCTAssertEqual(p.items[1].state, ""); XCTAssertFalse(p.items[1].here)
        var r = p.items[0]; r.text = "a"
        XCTAssertTrue(r.changes(text: "a\n", rating: 83, pin: true, state: "done").isEmpty)
        let c = r.changes(text: "a", rating: 83, pin: false, state: nil)
        XCTAssertEqual(Set(c.keys), ["pin", "appid", "seen"]); XCTAssertEqual(J.i(c["seen"]), 5); XCTAssertFalse(J.b(c["pin"], true)); XCTAssertEqual(r.changes(text: "a", rating: 83, pin: true, state: "")["state"] as? String, "")
        r.hand = false
        XCTAssertTrue(r.changes(text: "a", rating: 83, pin: true, state: "").isEmpty); XCTAssertEqual(r.changes(text: "a", rating: 83, pin: true, state: "done")["state"] as? String, "done")
        let none = JotterPage([:]); XCTAssertFalse(none.loaded); XCTAssertEqual(none.max, 2000); XCTAssertEqual(none.scale, "stars"); XCTAssertFalse(Me(["id": "a", "role": "admin"]).jotter)
        XCTAssertEqual(Route(url: Route.jotter.url), .jotter)
    }

    func testTheNotesInTheDemo() throws {
        let own = Demo()
        func page(_ ask: JotterAsk = JotterAsk()) throws -> JotterPage { JotterPage(try own.answer("GET", "jotter?" + ask.query(offset: 0, limit: 200), nil)) }
        func set(_ changes: JSON) throws { var body = changes; body["action"] = "jot_set"; _ = try own.answer("POST", "action", body) }
        for show in JotterAsk.shows { let p = try page(JotterAsk(show: show)); XCTAssertEqual(p.total, p.counts[show]) }
        let all = try page(JotterAsk(show: JotterAsk.all))
        XCTAssertEqual(all.items.first?.pin, true); XCTAssertGreaterThan(all.average, 0); XCTAssertTrue(all.items.allSatisfy { !$0.state.isEmpty }); XCTAssertGreaterThan(all.counts[JotterAsk.noted] ?? 0, 0)
        let r = try XCTUnwrap(all.items.first(where: \.isEmpty))
        try set(r.changes(text: "Hello", rating: 70, pin: false, state: "dropped"))
        let found = try page(JotterAsk(show: JotterAsk.all, words: "hello")).items
        XCTAssertEqual(found.count, 1)
        let now = try XCTUnwrap(found.first)
        XCTAssertEqual(now.appid, r.appid); XCTAssertEqual(now.rating, 70); XCTAssertEqual(now.state, "dropped"); XCTAssertTrue(now.hand)
        try set(now.changes(text: "", rating: 0, pin: false, state: ""))
        let back = try page(JotterAsk(show: JotterAsk.all)).items.first { $0.appid == r.appid }
        XCTAssertEqual(back?.isEmpty, true); XCTAssertEqual(back?.state, r.state)
        XCTAssertThrowsError(try set(["appid": 1, "text": "x"]))
    }

    // v3.5.2: how many people are playing; nobody, not counted and not known yet are three different things
    func testHowManyArePlaying() {
        XCTAssertEqual(PlayersAsk(show: PlayersAsk.news, words: " a b ").query(offset: 50, limit: 9, opened: true), "show=news&q=a%20b&offset=50&limit=9&open=1")
        let items: [JSON] = [["appid": 7, "name": "X", "state": "crowd", "mood": "wake", "n": 300, "usual": 100, "peak": 900, "peak_at": 4, "at": 5, "minutes": 90], ["appid": 8, "state": "empty", "n": 0, "usual": 0], ["appid": 9, "state": "dancing", "mood": "odd"],
                             ["appid": 7, "state": "wake", "n": 87, "usual": 640, "at": 3]]
        let p = PlayersPage(["at": 5, "running": true, "done": 3, "todo": 9, "error": "changed", "players": 3_000_000_000, "waiting": 2, "counts": ["all": 3, "crowd": 1, "empty": 1, "unknown": 1, "wake": 1, "news": 4] as JSON, "total": 4, "items": items])
        XCTAssertTrue(p.running); XCTAssertEqual(p.error, "changed"); XCTAssertEqual([p.done, p.todo, p.players, p.waiting], [3, 9, 3_000_000_000, 2]); XCTAssertEqual(PlayersAsk.shows.map { p.counts[$0] }, [3, 1, 0, 0, 0, 1, 1, 1, 0, 4])
        XCTAssertEqual(p.items.map(\.state), ["crowd", "empty", "unknown", "wake"]); XCTAssertEqual(p.items.map(\.change), [200, nil, nil, -86]); XCTAssertEqual(p.items.map(\.n), [300, 0, -1, 87]); XCTAssertEqual(p.items[2].mood, ""); XCTAssertEqual(Set(p.items.map(\.id)).count, 4)
        XCTAssertEqual(PlayersPage([:]).error, ""); XCTAssertEqual(PlayersPage(["error": "new one"]).error, "net"); XCTAssertFalse(Me(["id": "a", "role": "admin"]).players)
        XCTAssertEqual(Route(url: Route.players.url), .players)
    }

    func testHowManyArePlayingInTheDemo() throws {
        let own = Demo()
        func page(_ ask: PlayersAsk = PlayersAsk()) throws -> PlayersPage { PlayersPage(try own.answer("GET", "players?" + ask.query(offset: 0, limit: 200), nil)) }
        for show in PlayersAsk.shows {
            let p = try page(PlayersAsk(show: show))
            XCTAssertEqual(p.total, p.counts[show]); XCTAssertEqual(p.items.count, p.total); XCTAssertGreaterThan(p.total, 0)
        }
        let all = try page()
        XCTAssertEqual(all.total, PlayersAsk.states.reduce(0) { $0 + (all.counts[$1] ?? 0) }); XCTAssertEqual(all.players, all.items.reduce(0) { $0 + max(0, $1.n) }); XCTAssertEqual(all.items.map(\.n), all.items.map(\.n).sorted(by: >))
        XCTAssertTrue(try page(PlayersAsk(show: PlayersAsk.news)).items.allSatisfy { $0.news && $0.at > 0 }); XCTAssertEqual(try page(PlayersAsk(words: "GOAT")).items.map(\.name), ["Goat Accountant"])
        _ = try own.answer("POST", "action", ["action": "players_look"]); XCTAssertTrue(try page().running)
        _ = try own.answer("POST", "action", ["action": "players_stop"]); XCTAssertFalse(try page().running)
    }

    // v3.6.7: what several friends can play together; an empty group is not the same as the group of the PC
    func testTheGameNight() {
        XCTAssertEqual(NightAsk().query(offset: 0, limit: 50), "offset=0&limit=50"); XCTAssertEqual(NightAsk(with: []).query(offset: 0, limit: 5), "with=none&offset=0&limit=5")
        XCTAssertEqual(NightAsk(with: ["1", "2"], kind: "coop", show: "buy", played: "new", sort: "price", words: " a b ").query(offset: 50, limit: 9, opened: true, roll: true, text: true),
                       "with=1%2C2&kind=coop&show=buy&played=new&sort=price&q=a%20b&offset=50&limit=9&open=1&roll=1&text=1")
        let people: [JSON] = [["id": "1", "name": "A", "state": "ok", "chosen": true], ["id": "2", "name": "B", "state": "private", "chosen": true], ["id": "3", "name": "C", "state": "ok"]]
        let items: [JSON] = [["appid": 7, "name": "X", "state": "buy", "missing": ["", "A"], "minutes": 90, "reviews": 88, "price": "9,99€", "cut": 20], ["appid": 8, "state": "dancing"]]
        let p = NightPage(["kind": "coop", "show": "odd", "people": people, "groups": [["name": "Sofa", "ids": ["2", "1"]] as JSON], "most": 5, "left": 3, "counts": ["all": 1, "buy": 2] as JSON,
                           "reading": ["running": true, "step": "store", "done": 2, "total": 9, "error": "new one"] as JSON, "drawn": items[0], "text": "T", "total": 2, "items": items])
        XCTAssertEqual([p.kind, p.show, p.played, p.sort], ["coop", "any", "any", "played"]); XCTAssertEqual(p.chosen.map(\.unknown), [false, true]); XCTAssertEqual(p.group, "Sofa"); XCTAssertEqual([p.most, p.left, p.done, p.todo], [5, 3, 2, 9])
        XCTAssertTrue(p.running); XCTAssertEqual(p.error, "unknown"); XCTAssertEqual(NightAsk.states.map { p.counts[$0] }, [1, 0, 2]); XCTAssertEqual(p.items.map(\.state), ["buy", "all"]); XCTAssertEqual(p.items[0].missing, ["", "A"]); XCTAssertEqual(p.items[1].reviews, -1)
        XCTAssertEqual(p.drawn, p.items[0]); XCTAssertEqual(NightPage([:]).group, ""); XCTAssertNil(NightPage(["drawn": NSNull()]).drawn); XCTAssertEqual(NightPage([:]).error, ""); XCTAssertFalse(Me(["id": "a", "role": "admin"]).night)
        XCTAssertEqual(Route(url: Route.night.url), .night)
    }

    func testTheGameNightInTheDemo() throws {
        let own = Demo()
        func page(_ ask: NightAsk = NightAsk(), roll: Bool = false, text: Bool = false) throws -> NightPage { NightPage(try own.answer("GET", "night?" + ask.query(offset: 0, limit: 200, roll: roll, text: text), nil)) }
        func tell(_ action: String, _ more: JSON = [:]) throws { _ = try own.answer("POST", "action", more.merging(["action": action]) { $1 }) }
        for show in NightAsk.states {
            let p = try page(NightAsk(show: show))
            XCTAssertEqual(p.total, p.counts[show]); XCTAssertGreaterThan(p.total, 0); XCTAssertTrue(p.items.allSatisfy { $0.state == show })
        }
        let all = try page()
        XCTAssertEqual(all.chosen.map(\.id), ["toast", "gertrude"]); XCTAssertEqual(all.total, all.items.count); XCTAssertEqual(all.items.map(\.minutes), all.items.map(\.minutes).sorted(by: >))
        for g in all.items where g.state == "buy" { XCTAssertEqual(g.missing.count, 1); XCTAssertFalse(g.price.isEmpty) }
        XCTAssertTrue(all.items.contains { $0.missing.contains("") })
        XCTAssertEqual(try page(NightAsk(with: [])).total, 0); XCTAssertTrue(try page(NightAsk(with: ["ghost"])).items.isEmpty); XCTAssertEqual(try page(NightAsk(with: ["toast", "ghost"])).chosen.filter(\.unknown).count, 1)
        let drawn = try page(roll: true).drawn
        XCTAssertTrue(all.items.contains { $0.appid == drawn?.appid }); XCTAssertTrue(try page(text: true).text.contains("Captain Toast"))
        XCTAssertThrowsError(try tell("night_save", ["name": "", "with": "toast"]))
        try tell("night_save", ["name": "Friday", "with": "toast,owl"])
        XCTAssertEqual(try page(NightAsk(with: ["owl", "toast"])).group, "Friday")
        try tell("night_forget", ["name": "Friday"])
        XCTAssertEqual(try page(NightAsk(with: ["owl", "toast"])).group, "")
        try tell("night_load"); XCTAssertTrue(try page().running)
        try tell("night_stop"); XCTAssertFalse(try page().running)
    }

    // v3.4.7: games that can no longer be bought; a day nobody knows stays unknown
    func testWhatIsNoLongerForSale() {
        XCTAssertEqual(GoneAsk(show: GoneAsk.news, words: " a b ").query(offset: 50, limit: 9, opened: true), "show=news&q=a%20b&offset=50&limit=9&open=1")
        let items: [JSON] = [["appid": 7, "name": "X", "state": "page", "since": 0, "seen": 5, "minutes": 90, "wish": true], ["appid": 7, "name": "X", "state": "back", "since": 9], ["appid": 8, "state": "evaporated"]]
        let p = GonePage(["at": 5, "running": true, "done": 3, "todo": 9, "error": "changed", "asked": 80, "waiting": 2, "counts": ["all": 3, "unsold": 1, "page": 1, "region": 1, "news": 4] as JSON, "total": 3, "items": items])
        XCTAssertTrue(p.running); XCTAssertEqual(p.error, "changed"); XCTAssertEqual([p.done, p.todo, p.asked, p.waiting], [3, 9, 80, 2]); XCTAssertEqual(GoneAsk.shows.map { p.counts[$0] }, [3, 1, 1, 1, 4])
        XCTAssertEqual(p.items.map(\.state), ["page", "back", "unsold"]); XCTAssertTrue(p.items[0].wish); XCTAssertEqual(p.items[0].since, 0); XCTAssertEqual(Set(p.items.map(\.id)).count, 3)
        XCTAssertEqual(GonePage([:]).error, ""); XCTAssertEqual(GonePage(["error": "new one"]).error, "net"); XCTAssertFalse(Me(["id": "a", "role": "admin"]).gone)
        XCTAssertEqual(Route(url: Route.gone.url), .gone)
    }

    func testWhatIsNoLongerForSaleInTheDemo() throws {
        let own = Demo()
        func page(_ ask: GoneAsk = GoneAsk()) throws -> GonePage { GonePage(try own.answer("GET", "gone?" + ask.query(offset: 0, limit: 200), nil)) }
        for show in GoneAsk.shows {
            let p = try page(GoneAsk(show: show))
            XCTAssertEqual(p.total, p.counts[show]); XCTAssertEqual(p.items.count, p.total)
        }
        let all = try page(), news = try page(GoneAsk(show: GoneAsk.news)).items
        XCTAssertEqual(all.total, GoneAsk.states.reduce(0) { $0 + (all.counts[$1] ?? 0) }); XCTAssertTrue(all.items.contains { $0.since == 0 && $0.seen > 0 } && all.items.contains(where: \.wish)); XCTAssertFalse(all.items.contains { $0.state == GoneAsk.back })
        XCTAssertTrue(news.contains { $0.state == GoneAsk.back } && news.allSatisfy { $0.since > 0 }); XCTAssertEqual(try page(GoneAsk(words: "PINBALL")).items.map(\.name), ["Cancelled Pinball"])
        _ = try own.answer("POST", "action", ["action": "gone_look"]); XCTAssertTrue(try page().running)
        _ = try own.answer("POST", "action", ["action": "gone_stop"]); XCTAssertFalse(try page().running)
    }

    // v3.4.4: the pile of shame; what the PC does not know is not zero, and a state from a newer PC still waits
    func testThePileOfShame() {
        XCTAssertEqual(PileAsk(show: PileAsk.stalled, words: " a b ").query(offset: 50, limit: 9), "show=stalled&q=a%20b&offset=50&limit=9")
        let items: [JSON] = [["appid": 7, "name": "X", "state": "going", "own": 60, "need": 660, "left": 600, "share": 9, "last": 5], ["appid": 8, "state": "resting", "hand": true], ["appid": 9, "state": "done", "left": 0]]
        let p = PilePage(["loaded": true, "counts": ["next": 2, "new": 1, "all": 9] as JSON, "share": 25, "order": "old", "pile": ["games": 2, "left": 600, "unknown": 1, "pace": 300, "until": 1_209_600] as JSON,
                          "trend": ["since": "2026-12-01", "games": -3] as JSON, "total": 3, "items": items])
        XCTAssertEqual(["next", "new", "all", "full"].map { p.counts[$0] }, [2, 1, 9, 0]); XCTAssertEqual([p.games, p.left, p.unknown, p.pace, p.until, p.more], [2, 600, 1, 300, 1_209_600, -3])
        XCTAssertEqual(p.since, "2026-12-01"); XCTAssertEqual(p.order, "old"); XCTAssertFalse(p.busy)
        XCTAssertEqual(p.items.map(\.open), [true, true, false]); XCTAssertEqual(p.items[1].left, -1); XCTAssertTrue(p.items[1].hand)
        let none = PilePage(["trend": NSNull()])
        XCTAssertTrue(none.busy); XCTAssertEqual(none.until, -1); XCTAssertEqual(none.since, ""); XCTAssertEqual(none.order, "near"); XCTAssertFalse(PilePage(["failed": true]).busy); XCTAssertFalse(Me(["id": "a", "role": "admin"]).pile)
        XCTAssertEqual(Route(url: Route.pile.url), .pile)
    }

    func testThePileOfTheDemo() throws {
        let own = Demo()
        func page(_ ask: PileAsk = PileAsk()) throws -> PilePage { PilePage(try own.answer("GET", "pile?" + ask.query(offset: 0, limit: 200), nil)) }
        for show in PileAsk.shows {
            let p = try page(PileAsk(show: show))
            XCTAssertEqual(p.total, p.counts[show]); XCTAssertTrue(p.items.allSatisfy { show == PileAsk.all || (show == PileAsk.next ? $0.open : $0.state == show) })
        }
        let p = try page(), first = p.items[0].appid
        XCTAssertEqual(p.games, p.total); XCTAssertEqual(p.left, p.items.reduce(0) { $0 + max(0, $1.left) }); XCTAssertEqual(p.items.map(\.share), p.items.map(\.share).sorted(by: >)); XCTAssertGreaterThan(p.unknown, 0); XCTAssertGreaterThan(p.until, 0)
        _ = try own.answer("POST", "action", ["action": "pile_mark", "appid": first, "state": "dropped"])
        XCTAssertEqual(try page(PileAsk(show: "dropped")).items.map(\.hand), [true]); XCTAssertEqual(try page().games, p.games - 1)
        _ = try own.answer("POST", "action", ["action": "pile_mark", "appid": first, "state": ""]); XCTAssertEqual(try page().items, p.items)
        XCTAssertThrowsError(try own.answer("POST", "action", ["action": "pile_mark", "appid": 5, "state": "done"])); XCTAssertThrowsError(try own.answer("POST", "action", ["action": "pile_mark", "appid": first, "state": "going"]))
        XCTAssertEqual(try page(PileAsk(show: PileAsk.all, words: "GOAT")).items.map { $0.name + " " + $0.state }, ["Goat Accountant done"]) // its note says that it is finished
        _ = try own.answer("POST", "action", ["action": "pile_look"]); XCTAssertTrue(try page().busy)
    }

    // v3.4.1: the play diary; what the PC does not know is not zero
    func testThePlayDiary() {
        XCTAssertEqual(DiaryAsk(show: DiaryAsk.days, period: DiaryAsk.year, words: " a b ").query(offset: 50, limit: 9), "show=days&q=a%20b&offset=50&limit=9&period=year")
        let items: [JSON] = [["appid": 7, "name": "X", "seconds": 7200, "own": 0], ["day": "2026-12-29", "name": "X, Y", "seconds": 60]], playing: [JSON] = [["appid": 7, "name": "X", "start": 9]]
        let p = DiaryPage(["on": true, "watch": false, "loaded": true, "since": 5, "playing": playing, "sum": ["seconds": 7200, "days": 1, "longest": 3600, "before": 0] as JSON,
                           "counts": ["games": 1, "days": 2, "sessions": 3, "library": 4] as JSON, "library": ["total": 600, "idled": 90] as JSON, "total": 2, "items": items])
        XCTAssertTrue(p.on && !p.watch && !p.busy); XCTAssertEqual(DiaryAsk.shows.map { p.counts[$0] }, [1, 2, 3, 4]); XCTAssertEqual(p.before, 0); XCTAssertEqual(p.playing[0].start, 9); XCTAssertEqual(p.libraryIdled, 90)
        XCTAssertEqual(p.items[0].own, 0); XCTAssertEqual(p.items[1].own, -1); XCTAssertNotEqual(p.items[0].id, p.items[1].id); XCTAssertEqual(p.items[0].noon, 0)
        XCTAssertEqual(Calendar.current.component(.day, from: Date(timeIntervalSince1970: TimeInterval(p.items[1].noon))), 29)
        XCTAssertTrue(DiaryPage([:]).busy); XCTAssertEqual(DiaryPage([:]).before, -1); XCTAssertFalse(DiaryPage(["failed": true]).busy); XCTAssertFalse(Me(["id": "a", "role": "admin"]).diary)
        XCTAssertEqual(Route(url: Route.diary.url), .diary)
    }

    func testTheDiaryOfTheDemo() throws {
        let own = Demo()
        func page(_ ask: DiaryAsk = DiaryAsk()) throws -> DiaryPage { DiaryPage(try own.answer("GET", "diary?" + ask.query(offset: 0, limit: 200), nil)) }
        for period in DiaryAsk.periods {
            for show in DiaryAsk.shows {
                let p = try page(DiaryAsk(show: show, period: period))
                XCTAssertEqual(p.total, p.counts[show]); XCTAssertEqual(Set(p.items.map(\.id)).count, p.total)
                if show != DiaryAsk.library { XCTAssertEqual(p.items.reduce(0) { $0 + $1.seconds }, p.seconds) }
            }
        }
        XCTAssertGreaterThan(try page().before, 0); XCTAssertEqual(try page(DiaryAsk(period: DiaryAsk.year)).before, -1)
        let library = try page(DiaryAsk(show: DiaryAsk.library))
        XCTAssertEqual(library.items.reduce(0) { $0 + $1.own }, library.libraryTotal - library.libraryIdled)
        XCTAssertEqual(try page(DiaryAsk(show: DiaryAsk.library, words: "GOAT")).items.map(\.name), ["Goat Accountant"])
        _ = try own.answer("POST", "action", ["action": "diary_look"]); XCTAssertTrue(try page().busy)
    }

    // v3.3.8: the screenshots of the PC; the number of a game that is not from Steam does not fit into an Int
    func testTheScreenshots() {
        XCTAssertEqual(ShotAsk(show: ShotAsk.open, words: " a&b ").query(offset: 50, limit: 9), "show=open&q=a%26b&offset=50&limit=9")
        let row: JSON = ["game": "13900000000000000001", "name": "X", "last": 9, "n": 4, "saved": 3, "kept": 1, "size": 2048]
        let p = ShotPage(["on": true, "loaded": true, "pics": true, "error": "boom", "last": ["at": 5, "done": 1, "bad": 2] as JSON, "total": 1, "items": [row] as [JSON]])
        XCTAssertEqual(p.error, "failed"); XCTAssertTrue(p.on && p.pics && !p.busy); XCTAssertEqual(p.last.bad, 2); XCTAssertEqual(p.items.first?.game, "13900000000000000001"); XCTAssertEqual(p.items.first?.kept, 1)
        XCTAssertTrue(ShotPage([:]).busy); XCTAssertFalse(ShotPage(["error": "nosteam"]).busy); XCTAssertFalse(Me(["id": "a", "role": "admin"]).shots)
        let shots: [JSON] = [["at": 9, "size": 5, "saved": true, "pic": "AAAA"], ["at": 8], ["at": 7, "pic": "not base64!"]]
        let a = ShotAlbum(["pics": true, "total": 3, "items": shots])
        XCTAssertEqual(a.items.map { $0.pic?.count ?? 0 }, [3, 0, 0]); XCTAssertEqual(a.items.map(\.saved), [true, false, false])
        for route in [Route.shots, .shotsOf(game: "13900000000000000001", name: "")] { XCTAssertEqual(Route(url: route.url), route) }
        for bad in ["", "1&x=2", "-1", "a", "123456789012345678901", "1\n"] { XCTAssertFalse(ShotAsk.valid(bad)) }
    }

    func testTheScreenshotsOfTheDemo() async throws {
        let api = API(pc: Demo.pc()), me = try await api.status().me, ping = try await api.ping()
        XCTAssertEqual(me?.shots, true); XCTAssertTrue(ping.canShots && ping.can("shots_save"))
        let own = Demo() // the shared one may have copied everything in another test
        func page(_ ask: ShotAsk = ShotAsk()) throws -> ShotPage { ShotPage(try own.answer("GET", "shots?" + ask.query(offset: 0, limit: 50), nil)) }
        func album(_ game: String, _ offset: Int) throws -> ShotAlbum { ShotAlbum(try own.answer("GET", "shots?game=\(game)&offset=\(offset)", nil)) }
        let p = try page()
        XCTAssertEqual(p.games, p.items.count); XCTAssertTrue(p.pics && !p.busy); XCTAssertEqual(p.items.map(\.last), p.items.map(\.last).sorted(by: >))
        XCTAssertEqual(p.shots, p.items.reduce(0) { $0 + $1.count }); XCTAssertEqual(p.saved, p.items.reduce(0) { $0 + $1.saved })
        for (show, n) in [(ShotAsk.open, p.open), (ShotAsk.saved, p.copied)] { let part = try page(ShotAsk(show: show)); XCTAssertEqual(part.total, n); XCTAssertTrue(n > 0 && n < p.games) }
        let found = try page(ShotAsk(words: "PIXEL")); XCTAssertEqual(found.items.map(\.name), ["Pixel Attic"])
        let big = try XCTUnwrap(p.items.first), first = try album(big.game, 0), rest = try album(big.game, first.items.count)
        XCTAssertEqual(first.items.count, 12); XCTAssertEqual(first.total, big.count); XCTAssertEqual(Set((first.items + rest.items).map(\.at)).count, big.count)
        for s in first.items { XCTAssertEqual(smallPicture(s.pic)?.size.width, 200) }
        XCTAssertNil(smallPicture(nil)); XCTAssertNil(smallPicture(Data([1, 2, 3])))
        _ = try own.answer("POST", "action", ["action": "shots_save"]); let more = try page()
        XCTAssertTrue(more.running); XCTAssertEqual(more.open, 0); XCTAssertEqual(more.saved, more.shots); XCTAssertEqual(more.last.done, p.shots - p.saved)
    }

    // v3.3.4: the savegame backups of the PC
    func testTheSavegames() {
        XCTAssertEqual(SaveAsk(show: SaveAsk.auto, words: " a&b ").query(offset: 50, limit: 9), "show=auto&q=a%26b&offset=50&limit=9")
        let copies: [JSON] = [["at": 9, "tag": "auto", "files": 2, "size": 2000], ["at": 4, "tag": "before-restore"], ["at": 3, "tag": "new kind"]]
        let row: JSON = ["appid": 7, "name": "X", "last": 9, "n": 60, "auto": 1, "size": 2048, "copies": copies]
        let p = SavePage(["on": true, "loaded": true, "error": "boom", "last": ["at": 5, "same": 3, "bad": 2] as JSON, "total": 1, "items": [row] as [JSON]])
        XCTAssertEqual(p.error, "failed"); XCTAssertTrue(p.on && p.watch && !p.busy); XCTAssertEqual(p.last.same, 3); XCTAssertEqual(p.last.bad, 2)
        XCTAssertEqual(p.items.first?.copies.map(\.tag), ["sv_tag_auto", "sv_tag_before", "sv_tag_manual"]); XCTAssertEqual(p.items.first?.count, 60)
        XCTAssertTrue(SavePage([:]).busy); XCTAssertFalse(SavePage(["error": "nosteam"]).busy); XCTAssertFalse(Me(["id": "a", "role": "admin"]).saves)
        XCTAssertEqual([-5, 1024].map(sizeText), ["0 B", "1 KB"]); XCTAssertTrue(["1.5 MB", "1,5 MB"].contains(sizeText(1_572_864))); XCTAssertEqual(Route(url: Route.saves.url), .saves)
    }

    func testTheSavegamesOfTheDemo() async throws {
        let api = API(pc: Demo.pc()), me = try await api.status().me, ping = try await api.ping()
        XCTAssertEqual(me?.saves, true); XCTAssertTrue(ping.canSaves && ping.can("saves_all") && ping.can("saves_one"))
        let p = try await api.saves(SaveAsk())
        XCTAssertEqual(p.games, p.items.count); XCTAssertFalse(p.busy); XCTAssertEqual(p.items.map(\.last), p.items.map(\.last).sorted(by: >))
        for (show, n) in [(SaveAsk.auto, p.auto), (SaveAsk.hand, p.hand)] { let part = try await api.saves(SaveAsk(show: show)); XCTAssertEqual(part.total, n); XCTAssertTrue(n > 0 && n < p.games) }
        let old = try XCTUnwrap(p.items.last)
        try await api.action("saves_one", ["appid": old.appid]); let more = try await api.saves(SaveAsk())
        XCTAssertTrue(more.running); XCTAssertEqual(more.items.first?.appid, old.appid); XCTAssertEqual(more.items.first?.count, old.count + 1)
        do { try await api.action("saves_all"); XCTFail("two at once") } catch is ApiError {}
        let found = try await api.saves(SaveAsk(words: old.name.uppercased())); XCTAssertEqual(found.items.map(\.appid), [old.appid])
    }

    // v3.3.3: the wishlist and what a game may cost
    func testTheWishlist() {
        XCTAssertEqual(WishAsk(show: WishAsk.fits, words: " a&b ").query(offset: 50, limit: 9), "show=fits&q=a%26b&offset=50&limit=9")
        let row: JSON = ["appid": 7, "name": "X", "price": 499, "text": "4,99€", "currency": "EUR", "lowest": 399, "low_kind": "ever", "why": "wish", "most": 500, "most_in": "EUR", "wish_low": true]
        let p = WishPage(["at": 5, "error": "boom", "games": 3, "fits": 1, "total": 1, "items": [row] as [JSON]])
        XCTAssertEqual(p.error, "net"); XCTAssertEqual(p.currency, "EUR"); XCTAssertEqual(p.games, 3)
        XCTAssertEqual(p.items.first?.wish, Wish(most: 500, currency: "EUR", cut: 0, low: true)); XCTAssertEqual(p.items.first?.lowEver, true)
        let body = Wish(most: 500, low: true).body(7); XCTAssertEqual(J.i(body["most"]), 500); XCTAssertTrue(J.b(body["low"])); XCTAssertTrue(Wish().isEmpty)
        XCTAssertEqual(["9,99", " 9.99 ", "10", ",5", "", "9,5", "10000"].map(Wish.cents), [999, 999, 1000, 50, 0, 950, 1_000_000])
        XCTAssertTrue(["x", ".", "-1", "1,234", "1.2.3", "10000,01"].allSatisfy { Wish.cents($0) == nil })
        XCTAssertEqual(["", "50", "101", "-1", "x"].map(Wish.percent), [0, 50, nil, nil, nil])
        XCTAssertTrue(WishPage([:]).items.isEmpty); XCTAssertEqual(Route(url: Route.wishes.url), .wishes); XCTAssertFalse(Me(["id": "a", "role": "admin"]).wishes)
    }

    func testTheWishlistOfTheDemo() async throws {
        let api = API(pc: Demo.pc()), me = try await api.status().me, ping = try await api.ping()
        XCTAssertEqual(me?.wishes, true); XCTAssertTrue(ping.canWishes && ping.can("wish_look") && ping.can("wish_set"))
        let p = try await api.wishes(WishAsk())
        XCTAssertEqual(p.total, p.items.count); XCTAssertEqual(p.games, p.total); XCTAssertFalse(p.running)
        for (show, n) in [(WishAsk.sale, p.sale), (WishAsk.fits, p.fits), (WishAsk.own, p.own)] { let part = try await api.wishes(WishAsk(show: show)); XCTAssertEqual(part.total, n); XCTAssertGreaterThan(n, 0) }
        let dear = try XCTUnwrap(p.items.first { $0.why.isEmpty && $0.wish.isEmpty && $0.cut == 0 })
        try await api.action("wish_set", Wish(most: dear.price).body(dear.appid)); let more = try await api.wishes(WishAsk()); XCTAssertEqual(more.fits, p.fits + 1)
        let found = try await api.wishes(WishAsk(words: dear.name.uppercased())); XCTAssertEqual(found.items.map(\.why), ["wish"])
        try await api.action("wish_set", Wish().body(dear.appid)); let again = try await api.wishes(WishAsk()); XCTAssertEqual(again.own, p.own)
        try await api.action("wish_look"); let busy = try await api.wishes(WishAsk()); XCTAssertTrue(busy.running)
    }

    func testAchievementsOfTheDemo() async throws {
        let api = API(pc: Demo.pc()), me = try await api.status().me, ping = try await api.ping()
        XCTAssertEqual(me?.friendAch, true); XCTAssertTrue(ping.canFriendAch && ping.can("friend_ach_load"))
        for by in ["unlocked", "perfect", "average"] {
            let p = try await api.friendAch(AchAsk(by: by)), counted = p.people.filter { $0.place > 0 }.map { $0.value(by) }
            XCTAssertEqual(p.by, by); XCTAssertEqual(p.counted, counted.count); XCTAssertEqual(counted, counted.sorted(by: >)); XCTAssertEqual(p.me?.me, true)
        }
        let games = try await api.friendAch(AchAsk(view: FriendAsk.games, played: true))
        XCTAssertFalse(games.games.isEmpty); XCTAssertTrue(games.games.allSatisfy { (1...$0.all).contains($0.mine) && (1...$0.all).contains($0.bestCount) && !$0.bestId.isEmpty })
        var one = AchAsk(view: FriendAsk.together, with: "toast")
        let all = try await api.friendAch(one)
        XCTAssertEqual(all.friend?.state, "ok"); XCTAssertEqual(all.common, all.games.count)
        one.show = "ahead"; let more = try await api.friendAch(one); XCTAssertEqual(more.total, all.more)
        let hidden = try await api.friendAch(AchAsk(view: FriendAsk.together, with: "ghost")); XCTAssertEqual(hidden.friend?.state, "private")
        var ask = AchAsk(view: AchAsk.game, appid: all.games.first?.appid ?? 0)
        let g = try await api.friendAch(ask)
        XCTAssertEqual(g.theirs, g.owners.map(\.unlocked).max()); XCTAssertEqual(g.all, g.lines.count); XCTAssertEqual(g.both, g.lines.filter { $0.mine != nil && $0.theirs != nil }.count)
        XCTAssertTrue(g.lines.filter(\.secret).allSatisfy { $0.text.isEmpty && $0.mine == nil })
        var sum = 0
        for has in ["theirs", "mine", "both", "nobody"] { ask.has = has; sum += try await api.friendAch(ask).total }
        XCTAssertEqual(sum, g.all)
        try await api.action("friend_ach_load"); let busy = try await api.friendAch(AchAsk()); XCTAssertTrue(busy.reading.running)
        try await api.action("friend_ach_stop"); let still = try await api.friendAch(AchAsk()); XCTAssertFalse(still.reading.running)
    }

    // v3.2.1: what the page asks for, and what a PC may send
    func testFriendsAndTheirHours() {
        XCTAssertEqual(FriendAsk().query(offset: 0, limit: 50, opened: true), "offset=0&limit=50&open=1")
        XCTAssertEqual(FriendAsk(view: "together", by: "recent", played: false, with: "7", show: "ahead", words: " a&b ").query(offset: 50, limit: 50, opened: false),
                       "view=together&by=recent&played=0&with=7&show=ahead&q=a%26b&offset=50&limit=50")
        let rows: [JSON] = [["id": "76561190000000001", "name": "A", "state": "ok", "place": 1, "minutes": 90, "ahead": -30], ["id": "x/../y", "name": "B", "state": "odd"]]
        let p = FriendPage(["view": "friends", "reading": ["error": "boom", "at": 5, "open": 1, "closed": 1] as JSON, "total": 2, "me": NSNull(), "items": rows])
        XCTAssertEqual(p.reading.error, "unknown"); XCTAssertNil(p.me); XCTAssertNil(p.friend); XCTAssertEqual(p.people.map(\.state), ["ok", "error"])
        XCTAssertEqual(p.people.map(\.profile), [URL(string: "https://steamcommunity.com/profiles/76561190000000001"), nil])
        let none = FriendPage([:]); XCTAssertTrue(none.people.isEmpty && none.games.isEmpty && !none.reading.running)
        func ids(_ old: [Int], _ got: [Int], _ at: Int, _ total: Int = 99) -> [Int] {
            func games(_ all: [Int]) -> [FriendGame] { all.map { FriendGame(["appid": $0]) } }
            return joined(games(old), games(got), offset: at, total: total).map(\.appid)
        }
        XCTAssertEqual(ids([1, 2], [3, 4], 2), [1, 2, 3, 4]); XCTAssertEqual(ids([1, 2, 3], [2, 1], 0), [2, 1, 3])
        XCTAssertEqual(ids([1, 2], [2, 3], 2), [1, 2, 3]); XCTAssertEqual(ids([1, 2, 3], [5], 0, 1), [5])
        XCTAssertEqual(Route(url: Route.friends.url), .friends); XCTAssertEqual(Route.friend(p.people[0]).url, Route.friends.url)
        XCTAssertFalse(Me(["id": "a", "role": "admin"]).friends)
    }

    func testFriendsOfTheDemo() async throws {
        let api = API(pc: Demo.pc()), me = try await api.status().me, ping = try await api.ping()
        XCTAssertEqual(me?.friends, true); XCTAssertTrue(ping.canFriends && ping.can("friends_load"))
        let p = try await api.friends(FriendAsk())
        XCTAssertEqual([p.total, p.people.count, p.counted], [6, 6, 4]); XCTAssertEqual(p.people.map(\.place), [1, 2, 3, 4, 0, 0])
        XCTAssertGreaterThan(p.above?.ahead ?? 0, 0); XCTAssertLessThan(p.below?.ahead ?? 0, 0); XCTAssertNil(p.people[0].profile)
        let games = try await api.friends(FriendAsk(view: FriendAsk.games, by: "recent", played: true))
        XCTAssertFalse(games.games.isEmpty); XCTAssertTrue(games.games.allSatisfy { $0.mine > 0 && $0.bestMinutes > 0 && (1...$0.owners).contains($0.place) })
        var one = FriendAsk(view: FriendAsk.together, with: "toast")
        let all = try await api.friends(one)
        XCTAssertEqual(all.friend?.state, "ok"); XCTAssertEqual(all.common, all.games.count)
        one.show = "ahead"; let more = try await api.friends(one); XCTAssertEqual(more.total, all.more)
        one.show = "all"; one.words = " goat "; let goat = try await api.friends(one); XCTAssertEqual(goat.games.map(\.name), ["Goat Accountant"])
        let hidden = try await api.friends(FriendAsk(view: FriendAsk.together, with: "ghost")), nobody = try await api.friends(FriendAsk(view: FriendAsk.together, with: "x"))
        XCTAssertEqual(hidden.friend?.state, "private"); XCTAssertNil(nobody.friend)
        try await api.action("friends_load"); let busy = try await api.friends(FriendAsk()); XCTAssertTrue(busy.reading.running)
        try await api.action("friends_stop"); let still = try await api.friends(FriendAsk()); XCTAssertFalse(still.reading.running)
    }

    // v3.2.4: the news of the own games
    @MainActor func testNewsOfTheGames() async throws {
        let api = API(pc: Demo.pc()), can = try await api.ping()
        XCTAssertTrue(can.canNews)
        let all = try await api.news(NewsAsk(), offset: 0, limit: 40)
        XCTAssertEqual(all.total, all.items.count); XCTAssertEqual(all.line, ""); XCTAssertTrue(zip(all.items, all.items.dropFirst()).allSatisfy { $0.date >= $1.date })
        let patches = try await api.news(NewsAsk(view: "patch"), offset: 0, limit: 40)
        XCTAssertTrue(patches.items.allSatisfy { $0.kind == "patch" })
        let two = try await api.news(NewsAsk(), offset: 0, limit: 2), rest = try await api.news(NewsAsk(), offset: 1, limit: 40)
        XCTAssertEqual(rest.after(two).items, all.items) // the pieces overlap, nothing comes twice
        // v3.2.8: while the PC reads, the first piece comes again; what was loaded behind it stays, also when a new post moved everything
        var moved = two, older = all, short = two
        moved.items = Array(all.items.prefix(3)); older.items = Array(all.items.dropFirst()); short.total = 3
        XCTAssertEqual(two.again(all, NewsAsk()).items, all.items); XCTAssertEqual(moved.again(older, NewsAsk()).items, all.items)
        XCTAssertEqual(short.again(all, NewsAsk()).items, Array(all.items.prefix(3))); XCTAssertEqual(two.again(nil, NewsAsk()).items, two.items)
        let first = try XCTUnwrap(all.items.first), text = try await api.newsPost(first.appid, first.id)
        XCTAssertEqual(text.post.title, first.title); XCTAssertTrue(text.blocks.contains { $0.kind == "li" }); XCTAssertTrue(text.opens)
        try await api.markNews("unread", ["appid": first.appid, "id": first.id]) // the demo is the same one for every test
        let before = try await api.news(NewsAsk(), offset: 0, limit: 40)
        try await api.markNews("read", ["appid": first.appid, "id": first.id])
        let left = try await api.news(NewsAsk(unread: true), offset: 0, limit: 40)
        XCTAssertEqual(left.unread, before.unread - 1); XCTAssertEqual(left.total, left.unread)
        var marked = before
        marked.mark(first.id, true); marked.mark(first.id, true)
        XCTAssertEqual(marked.unread, left.unread)
        let other = try XCTUnwrap(all.items.first { !$0.star })
        try await api.markNews("star", ["appid": other.appid, "on": true])
        let own = try await api.news(NewsAsk(appid: other.appid), offset: 0, limit: 40)
        XCTAssertTrue(own.star); XCTAssertTrue(own.items.allSatisfy { $0.appid == other.appid && $0.star })
        do { _ = try await api.newsPost(1, "demo99"); XCTFail("no error") } catch ApiError.server(let code, _) { XCTAssertEqual(code, 404) }
        XCTAssertEqual(NewsPage(["running": true, "done": 4, "all": 9]).line, t("nw_reading", "5", "9"))
        XCTAssertEqual(NewsPage(["error": "net", "games": 9, "read": 3]).line, t("nw_err_net")); XCTAssertEqual(NewsPage(["games": 9, "read": 3]).line, t("nw_progress", "3", "9"))
        XCTAssertNil(NewsPost(["url": "javascript:alert(1)"]).url)
        XCTAssertEqual(Route(url: Route.news(appid: 620, name: "x").url), .news(appid: 620, name: "")); XCTAssertEqual(Route(url: URL(string: "steamidle://news")!), .news(appid: 0, name: ""))
    }

    // v3.0.7: the party at a goal
    @MainActor func testPartyAtAGoal() async throws {
        XCTAssertNil(Details([:]).party); XCTAssertNil(Details(["party": NSNull()]).party); XCTAssertNil(Details(["party": ["reached": [JSON]()] as JSON]).party)
        let now = Int(Date().timeIntervalSince1970)
        let rows: [JSON] = [["hours": 20000, "name": "", "at": now - 60, "games": 902, "view": "all"], ["hours": 15000, "at": now - 86_400 * 20], ["hours": 25000, "name": "Bob", "at": 0]]
        let j: JSON = ["party": ["reached": rows, "animate": false, "picture": ["form": "story", "name": "Me", "games": false] as JSON] as JSON]
        let details = Details(j), p = try XCTUnwrap(details.party), last = try XCTUnwrap(p.newest)
        XCTAssertEqual(last.hours, 20000); XCTAssertEqual(p.form, .story); XCTAssertFalse(p.animate); XCTAssertTrue(p.humor && p.date && p.days); XCTAssertFalse(p.games)
        XCTAssertEqual(last.days, t("pty_days", 833.3.formatted(.number.precision(.fractionLength(1)))))
        XCTAssertEqual(Reached(["hours": 24]).days, t("pty_day"))
        let words = p.words(last)
        XCTAssertEqual(words.who, "Me"); XCTAssertFalse(words.facts.contains("902")); XCTAssertTrue(words.spoken.contains(last.number))
        XCTAssertEqual(p.reached[2].line, t("pty_line_old", p.reached[2].title))
        XCTAssertNil(p.fresh(seen: 0, now: Date().addingTimeInterval(15 * 86_400)))
        // on the first page until the picture was looked at
        let model = AppModel()
        model.openId = "a"; model.details = details
        XCTAssertEqual(model.freshGoal, last)
        model.sawParty()
        XCTAssertNil(model.freshGoal)
        let kept = try JSONDecoder().decode(AppPrefs.self, from: JSONEncoder().encode(model.prefs))
        XCTAssertEqual(kept.partySeen, ["a": now - 60])
        for form in Party.Form.allCases {
            let image = try XCTUnwrap(UIImage(data: PartyFile(words: words, size: form.size, dark: true, name: "x").png()))
            XCTAssertEqual(image.size, form.size)
        }
        XCTAssertEqual(Route(url: Route.party.url), .party)
        let demo = try await API(pc: Demo.pc()).details()
        XCTAssertNotNil(demo.party)
    }

    // v2.5.1: the report about an outage lies over the app exactly once
    @MainActor func testReportAboutAnOutage() throws {
        XCTAssertNil(Status([:]).net) // an older PC
        let j: JSON = ["net": ["state": "online", "board": true, "report": ["id": 7, "start": 1000, "end": 1821, "seconds": 821, "state": "done",
            "verdict": "good", "title": "net_good", "sub": "net_good_sub", "lines": [["ok", "net_li_games", 32], ["ok", "net_li_time_ok", 0], ["bad"]] as [[Any]]] as JSON] as JSON]
        let net = try XCTUnwrap(Status(j).net), r = try XCTUnwrap(net.report)
        XCTAssertTrue(r.done); XCTAssertEqual(r.lines, [NetLine(mark: "ok", key: "net_li_games", count: 32), NetLine(mark: "ok", key: "net_li_time_ok", count: 0)])
        XCTAssertEqual(net.card(now: 1900), t("net_good"))
        XCTAssertNil(net.card(now: 1821 + 86_400)) // after a day the first page is quiet again
        let model = AppModel()
        model.openId = "a"; model.status = Status(j)
        XCTAssertEqual(model.board?.id, 7)
        model.prefs.netSeen = ["a": 7]
        XCTAssertNil(model.board)
        model.showBoard(r)
        XCTAssertEqual(model.board?.id, 7) // by hand it opens again
        let p = try JSONDecoder().decode(AppPrefs.self, from: JSONEncoder().encode(model.prefs))
        XCTAssertEqual(p.netSeen, ["a": 7])
        // v2.8.5: marked as read, so it is gone; a new outage is not
        model.pcs = [PC(id: "a", host: "192.168.1.5", port: 1, token: "", name: "PC")]
        model.markRead(r)
        XCTAssertNil(model.board); XCTAssertTrue(model.isRead(r)); XCTAssertEqual(model.prefs.netRead, ["a": 7])
        XCTAssertNil(net.card(now: 1900, read: true))
        var design = model.prefs; design.netIpShare = false; design.resetDesign()
        XCTAssertEqual(design.netRead, ["a": 7]); XCTAssertFalse(design.netIpShare); XCTAssertTrue(design.netIpAsk)
    }

    // v2.8.5: the same rules as in `own_addresses.py` and `Addresses.kt`
    func testAddressesOfThisPhone() async throws {
        for (name, kind) in [("en0", "wifi"), ("en2", "lan"), ("pdp_ip0", "mobile"), ("utun4", "vpn"), ("ipsec0", "vpn"), ("bridge100", "other")] {
            XCTAssertEqual(Addresses.kind(name, "10.2.0.2"), kind, name)
        }
        XCTAssertEqual(Addresses.kind("utun3", "100.70.1.2"), "tailscale"); XCTAssertEqual(Addresses.kind("pdp_ip0", "100.70.1.2"), "mobile")
        let found = [("10.2.0.2", "vpn", "utun4"), ("2a01::1", "mobile", "pdp_ip1"), ("2a01::2", "mobile", "pdp_ip1"), ("192.0.0.4", "mobile", "pdp_ip1"), ("2a01::9", "mobile", "pdp_ip0"),
                     ("2a01::8", "vpn", "ipsec1"), ("192.168.1.7", "wifi", "en0"), ("2a02::1", "wifi", "en0"), ("192.0.0.2", "other", "x")].map { Address(ip: $0.0, kind: $0.1, net: $0.2) }
        XCTAssertEqual(Addresses.tidy(found).map(\.ip), ["192.168.1.7", "2a01::1", "10.2.0.2", "192.0.0.2"])
        XCTAssertEqual(["127.0.0.1", "::1", "fe80::1", "169.254.3.4", "", "10.0.0.1", "2a01::1"].map(Addresses.useful), [false, false, false, false, false, true, true])
        XCTAssertEqual(Addresses.read("fl=1\nip=185.1.2.3\nts=1\nloc=CH\n"), PublicAddress(ip: "185.1.2.3", country: "CH"))
        XCTAssertEqual(Addresses.read("ip=2a01::5\nloc=XX")?.country, ""); XCTAssertNil(Addresses.read("<html>ip=1")); XCTAssertNil(Addresses.read("ip=<b>"))
        L10n.setUp(preferred: ["de"])
        XCTAssertEqual(PublicAddress(ip: "1.1.1.1", country: "CH").countryName, "Schweiz")
        L10n.setUp(preferred: ["en"])
        XCTAssertEqual(J.ml(Addresses.letter([found[0]], nil)["addresses"]).map { J.s($0["kind"]) }, ["vpn"])
        let book = try await API(pc: Demo.pc()).net(limit: 2)
        XCTAssertEqual(book.outages.map(\.verdict), ["unsure", ""]); XCTAssertEqual(book.total, 6); XCTAssertEqual(book.addresses.map(\.kind), ["lan"]); XCTAssertNotNil(book.seen)
        XCTAssertEqual(Route(url: Route.internet.url), .internet)
    }

    // v2.8.5: a doubt about the next call must not turn "Cloudflare" into "home network"
    func testWayOfTheLastAnswer() throws {
        let roads = Roads.shared, before = roads.mode
        defer { roads.mode = before; roads.forgetAnswers() }
        roads.mode = "auto"; roads.forgetAnswers()
        var pc = PC(id: "w", host: "192.168.1.5", port: 1, token: "", name: "PC")
        XCTAssertEqual(roads.last(pc), false) // no letter box: there is only the direct way
        pc.secret = "way-test"; pc.relay = RelayWay(url: "https://box.example", access: "a", key: "k")
        XCTAssertNil(roads.last(pc)) // nothing arrived yet: say nothing instead of guessing
        roads.arrived(pc.sign, far: true); roads.set(pc.sign, far: true)
        roads.set(pc.sign, far: nil) // another call failed
        XCTAssertNil(roads.way(pc.sign)); XCTAssertEqual(roads.last(pc), true)
        roads.arrived(pc.sign, far: false)
        XCTAssertEqual(roads.last(pc), false)
        roads.mode = "only"; XCTAssertEqual(roads.last(pc), true)
        roads.mode = "home"; XCTAssertEqual(roads.last(pc), false)
    }

    // v2.8.6: the tripwire says which game, how much is missing and what helps
    func testTripwireCases() throws {
        var w = Tripwire(["state": "bad", "checked": 5, "games": 32])      // a PC before v2.8.6
        XCTAssertTrue(w.alarm); XCTAssertTrue(w.cases.isEmpty && w.actions.isEmpty && !w.auto)
        let text = #"""
        {"state": "bad", "missing": 211, "wait_minutes": 136, "auto": {"restart": true, "catch_up": true}, "unknown": ["Tool"], "actions": ["tripwire_fix"],
         "cases": [{"appid": 1492610, "name": "Moonshot", "running": false, "app": 1566, "steam": 1355, "missing": 211, "stopped": 100, "why": "outage",
                    "outage": [90, 200], "tries": 0, "can_fix": true, "next": "auto"},
                   {"appid": 2, "name": "B", "running": true, "outage": null, "tries": 2, "can_fix": true, "next": "gave_up"}],
         "fixed": [{"appid": 3, "name": "C", "minutes": 40, "at": 7, "restart": true, "ok": true}]}
        """#
        w = Tripwire(try XCTUnwrap(JSONSerialization.jsonObject(with: Data(text.utf8)) as? JSON))
        XCTAssertEqual(w.cases.map(\.help), ["tw_help_ended", "tw_help_gave_up"])
        XCTAssertEqual([w.cases[0].from, w.cases[0].to, w.cases[1].from], [90, 200, 0])
        XCTAssertTrue(w.auto && w.fixed[0].ok); XCTAssertEqual(w.unknown, ["Tool"])
        L10n.setUp(preferred: ["de"])
        XCTAssertTrue(tripwireText(w).hasPrefix("Bei Steam fehlen 3"))
        L10n.setUp(preferred: ["en"])
    }

    // v2.9.8: the PC describes its settings, the phone draws them and sends back what fits
    func testSettingsOfTheProgram() throws {
        let text = #"""
        {"key": "run", "title": "Playtime", "hint": "", "change": true, "rest": true, "sections": [
          {"title": "", "hint": "", "advanced": false, "items": [
            {"key": "a", "kind": "number", "name": "Slots", "hint": "", "lock": "", "on": true, "value": 1, "default": 30, "default_text": "30", "low": 1, "high": 32, "step": 1, "digits": 0},
            {"key": "b", "kind": "switch", "name": "Pause", "hint": "", "lock": "", "on": true, "value": true, "default": true, "default_text": "On"},
            {"key": "c", "kind": "choice", "name": "Order", "hint": "", "lock": "", "on": true, "value": 0, "default": "x", "default_text": "X", "choices": [{"v": 0, "text": "None"}, {"v": "x", "text": "X"}]},
            {"kind": "note", "text": "Mind the gap", "warn": true}]},
          {"title": "More", "hint": "", "advanced": true, "items": [
            {"key": "d", "kind": "multi", "name": "Days", "hint": "", "lock": "", "on": true, "value": [1, 2], "default": [], "default_text": "–", "choices": [{"v": 1, "text": "Mo"}, {"v": 2, "text": "Tu"}, {"v": 3, "text": "We"}]},
            {"key": "e", "kind": "secret", "name": "Key", "hint": "", "lock": "pc", "on": true, "set": true},
            {"key": "f", "kind": "number", "name": "Price", "hint": "", "lock": "", "on": false, "value": 0.5, "default": 1.0, "default_text": "1", "low": 0, "high": 10, "digits": 2},
            {"key": "net:net_check", "kind": "action", "name": "Check now", "lock": ""},
            {"kind": "pc", "name": "Only on the PC", "text": "Sign in · Export"}]}]}
        """#
        L10n.setUp(preferred: ["en"])
        let page = OptionPage(try XCTUnwrap(JSONSerialization.jsonObject(with: Data(text.utf8)) as? JSON))
        XCTAssertTrue(page.change && page.more); XCTAssertEqual(page.parts.map(\.advanced), [false, true])
        let all = page.parts.flatMap(\.options)
        let slots = all[0], pause = all[1], order = all[2], days = all[4], price = all[6]
        XCTAssertEqual(slots.value, .number(1)); XCTAssertFalse(slots.recommended)
        XCTAssertEqual([" 7 ", "٣", "33", "1.000", "", "x"].map(slots.read), [.number(7), .number(3), nil, nil, nil, nil]) // 1.000 is a thousand for some and one for others
        XCTAssertEqual(["0,25", "0.25", "-1"].map(price.read), [.number(0.25), .number(0.25), nil])
        XCTAssertEqual(pause.value, .flag(true)); XCTAssertTrue(pause.recommended)
        XCTAssertEqual(order.words(order.value), "None")
        XCTAssertEqual(all[3].name, "Mind the gap"); XCTAssertTrue(all[3].warn); XCTAssertFalse(all[3].open)
        XCTAssertEqual(days.words(days.value), "Mo, Tu")
        XCTAssertFalse(all[5].open || price.open); XCTAssertEqual(all[5].words(all[5].value), "Stored")
        XCTAssertTrue(all[7].button && !all[7].open); XCTAssertEqual([all[8].name, all[8].hint], ["Only on the PC", "Sign in · Export"]) // v3.1.5
        let back = String(decoding: try JSONSerialization.data(withJSONObject: ["n": OptionValue.number(7).json, "b": OptionValue.flag(true).json, "m": days.value.json], options: .sortedKeys), as: UTF8.self)
        XCTAssertEqual(back, #"{"b":true,"m":[1,2],"n":7}"#)

        XCTAssertFalse(slots.save); XCTAssertTrue(PcOption(["key": "touch_minutes", "kind": "number", "save": true]).save) // v3.1.6
        XCTAssertEqual([slots.with(nil).value, slots.with(.number(4)).value], [.number(1), .number(4)])
        // changed again while the first change was on its way: only that one still waits, besides what the PC calls open
        XCTAssertEqual(AppModel.still(["a": .number(3), "b": .flag(true), "c": .number(1)], sent: ["a": .number(2), "b": .flag(true), "c": .number(1)], open: ["c"]),
                       ["a": .number(3), "c": .number(1)])

        // v3.1.7: the buttons of a block stand in one row, each of them carries what it would make of the blocks
        let sent: [JSON] = [["key": "plan.a.b1.games", "kind": "choice"], ["key": "plan.a.blocks", "kind": "action", "step": "down", "value": "b2,b1", "save": true],
                     ["key": "plan.a.blocks", "kind": "action", "step": "drop", "value": "b2", "save": true], ["key": "x", "kind": "number", "step": 1]]
        let steps = sent.map { PcOption($0) }
        XCTAssertEqual(OptionPage.rows(steps).map(\.count), [1, 2, 1]); XCTAssertEqual(Set(steps.map(\.id)).count, 4); XCTAssertEqual(steps[1].value, .text("b2,b1")); XCTAssertEqual(steps[3].step, "")
        let new: [String: OptionValue] = ["plan_active": .text("new:mix"), "plan.p2.blocks": .text("b2,b1"), "excluded": .text("7")]
        XCTAssertEqual(AppModel.waiting(new, "plan_active", .text("new:random")), ["plan_active": .text("new:random"), "excluded": .text("7")]) // the new plan before never came to be
        XCTAssertEqual(AppModel.waiting(new, "plan.p2.b1.hours", .number(3)).count, 4)

        var hits = OptionHits(["found": [["key": "run", "title": "Playtime", "items": [["key": "a", "kind": "number", "name": "Slots", "value": 5]]]], "more": false])
        hits.take(page)
        XCTAssertEqual(hits.groups[0].options.map(\.value), [.number(1)])
        XCTAssertEqual(OptionMenu(["change": false, "hidden": 3, "areas": [["title": "Idle", "groups": [["key": "run", "title": "Playtime"]]]]]).areas[0].pages.map(\.key), ["run"])
    }

    /// v3.3.9: a page that says "trying again" does so, until an answer came or the page is closed.
    @MainActor func testAPageTriesAgain() async {
        var asked = 0
        await AppModel.untilAnswered(first: 0.01, most: 0.02) { asked += 1; return asked < 4 }
        XCTAssertEqual(asked, 4)

        asked = 0
        await AppModel.untilAnswered(first: 0.01) { asked += 1; return false } // answered, or a "no" that stays one
        XCTAssertEqual(asked, 1)

        asked = 0
        let page = Task { @MainActor in await AppModel.untilAnswered(first: 60) { asked += 1; return true } }
        while asked == 0 { await Task.yield() }
        page.cancel() // the page is closed: nobody asks behind its back
        await page.value
        XCTAssertEqual(asked, 1)
    }
}
