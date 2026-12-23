import XCTest
@testable import SIARemote

/// The same rules as both PC programs and the Flutter app, checked with the shared test values
/// (tests/fixtures/shared/otp_vectors.json) and the cases of the Flutter tests.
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
        XCTAssertEqual(L10n.pick(["pt-PT"]), "pt-BR")
        XCTAssertEqual(L10n.pick(["xx", "de-DE"]), "de")
    }

    func testEveryLanguageHasTheNewTexts() {
        for lang in L10n.languages {
            let table = L10n.load(lang, bundle: .main)
            XCTAssertFalse(table.isEmpty, lang)
            XCTAssertNotNil(table["ios_look"], "\(lang): ios_look")
        }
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

    func testFlutterPairingsDecode() throws {
        let json = #"[{"id":"a1","host":"10.0.0.2","port":8765,"token":"K7QM3XRP","name":"PC","fp":"ab","secret":"s","lastSeq":5,"offlineMinutes":5}]"#
        let list = try JSONDecoder().decode([PC].self, from: Data(json.utf8))
        XCTAssertEqual(list.first?.offlineMinutes, 15)
        XCTAssertEqual(list.first?.baseURL, "https://10.0.0.2:8765")
        XCTAssertTrue(list.first?.notify ?? false)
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

    // MARK: - v4.4.8

    func testRoutes() {
        XCTAssertEqual(Route(url: URL(string: "steamidle://game/440")!), .game(appid: 440, name: ""))
        XCTAssertEqual(Route(url: URL(string: "steamidle://rank")!), .rank)
        XCTAssertNil(Route(url: URL(string: "steamidle://game/none")!))
        XCTAssertNil(Route(url: URL(string: "https://game/440")!))
        XCTAssertEqual(Route.playtime.url.absoluteString, "steamidle://playtime")
        XCTAssertEqual(Background.route(RemoteEvent(["kind": "game_finished", "appid": 440])), "steamidle://game/440")
        XCTAssertEqual(Background.route(RemoteEvent(["kind": "free_claimed"])), "steamidle://free")
        XCTAssertEqual(Background.route(RemoteEvent(["kind": "notice"])), "")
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

    func testGroupNameFromTheProfile() {
        let plist = "<?xml version=\"1.0\"?><plist version=\"1.0\"><dict><key>Entitlements</key><dict><key>com.apple.security.application-groups</key><array><string>group.x.steamidle.AB12</string></array></dict></dict></plist>"
        XCTAssertEqual(SharedBox.groups(inProfile: Data([1, 2, 255]) + Data(plist.utf8) + Data([0, 9])), ["group.x.steamidle.AB12"])
        XCTAssertEqual(SharedBox.groups(inProfile: Data("nothing".utf8)), [])
    }
}
