import Foundation
import XCTest
@testable import SIARemote

/// The messenger without a PC: the letters against the shared fixture, the talk with a small post office of its own.
@MainActor
final class ChatTests: XCTestCase {
    // MARK: - letters

    private static func vectors() throws -> [String: Any] {
        let url = ProcessInfo.processInfo.environment["SIA_VECTORS"].map { URL(fileURLWithPath: $0) } ?? Bundle(for: ChatTests.self).url(forResource: "chat_vectors", withExtension: "json")
        return try XCTUnwrap(JSONSerialization.jsonObject(with: Data(contentsOf: XCTUnwrap(url))) as? [String: Any])
    }

    func testLettersOfThePC() throws {
        let v = try Self.vectors()
        let reader = v["reader"] as! [String: Any], writer = v["sender"] as! [String: String], raw = reader["card"] as! [String: Any]
        let s = reader["s"] as! String, k = reader["k"] as! String, me = writer["public"]!
        let card = try ChatCard(checking: raw)
        // Apple's signatures are not the same twice, so only the rest can be compared
        let own = try ChatLetters.makeCard(s, k, card.t)
        XCTAssertEqual([own.s, own.k], [card.s, card.k])
        XCTAssertNoThrow(try ChatCard(checking: own.json))
        var late = raw; late["t"] = 5
        XCTAssertThrowsError(try ChatCard(checking: late))
        XCTAssertEqual(try ChatLetters.signPublic(writer["s"]!), me)
        XCTAssertEqual(ChatLetters.number(me, card.s), v["number"] as? String)
        XCTAssertEqual(ChatLetters.number(card.s, me), v["number"] as? String)
        func open(_ letter: String) throws -> ChatContent { try ChatLetters.unseal(s, [ChatLetters.newSeed(), k], from: me, letter) }
        for c in v["letters"] as! [[String: Any]] {
            let want = try JSONDecoder().decode(ChatContent.self, from: JSONSerialization.data(withJSONObject: c["content"]!))
            XCTAssertEqual(try open(c["letter"] as! String), want)
        }
        let bad = v["bad"] as! [[String: String]]
        XCTAssertFalse(bad.isEmpty)
        for b in bad { XCTAssertThrowsError(try open(b["letter"]!), b["why"]!) }
        for junk in ["", "AQ", "!!", String(repeating: "A", count: 200)] { XCTAssertThrowsError(try open(junk)) }

        func seal(_ x: String) throws -> String { try ChatLetters.seal(writer["s"]!, to: card, ChatContent(k: "text", x: x)) }
        XCTAssertEqual(try open(seal("☢ äöü \"/\\")).x, "☢ äöü \"/\\")
        XCTAssertEqual(try seal("a").count, try seal(String(repeating: "a", count: 150)).count, "the length gives nothing away")
        XCTAssertLessThanOrEqual(try seal(String(repeating: "\"", count: ChatClient.maxText)).count, 12000)
        XCTAssertThrowsError(try ChatLetters.unseal(s, [k], from: card.s, seal("x"))) // somebody else signed it
    }

    func testCleanText() {
        XCTAssertEqual(ChatClient.clean(" a\u{0}\nb\u{7f} "), "a\nb")
        XCTAssertEqual(ChatClient.clean("☢☢☢", 8), "☢☢")
        XCTAssertEqual(ChatClient.clean("😀😀", 7), "😀")
    }

    // MARK: - talking

    /// What the PC does, as far as the phones notice.
    @MainActor private final class Office {
        var names = ["pc": "PC", "anna": "iPhone", "bert": "Galaxy"]
        var cards: [String: ChatCard] = [:], boxes: [String: [BoxLetter]] = [:]
        var refuse = "", down = false, q = 0, time = 1_800_000_000
        func of(_ me: String) -> Counter { Counter(office: self, me: me) }

        struct Counter: ChatPost {
            let office: Office, me: String
            func hello(_ card: ChatCard) async throws -> [String: Any] { office.cards[me] = try ChatCard(checking: card.json); return try await people() }
            func people() async throws -> [String: Any] {
                if office.down { throw LetterError("offline") }
                func shown(_ who: String) -> Any { office.cards[who]?.json ?? NSNull() }
                let rows: [[String: Any]] = office.names.filter { $0.key != me }.map { ["id": $0.key, "name": $0.value, "kind": "phone", "card": shown($0.key)] }
                return ["me": me, "days": 14, "write": true, "card": shown(me), "people": rows]
            }
            func send(to: String, n: String, letter: String, quiet: Bool) async throws -> String {
                if office.refuse.isEmpty { office.q += 1; office.boxes[to, default: []].append(BoxLetter(q: office.q, from: me, letter: letter)) }
                return office.refuse
            }
            func box() async throws -> [BoxLetter] { office.boxes[me] ?? [] }
            func got(_ numbers: [Int]) async throws { office.boxes[me]?.removeAll { numbers.contains($0.q) } }
        }
    }

    private let office = Office()
    private var all: [String: ChatClient] = [:]
    private var pc: ChatClient { all["pc"]! }
    private var anna: ChatClient { all["anna"]! }
    private var bert: ChatClient { all["bert"]! }
    private func client() -> ChatClient { ChatClient(clock: { [office] in office.time }) }
    private func begin() async throws { for who in office.names.keys { all[who] = client() }; try await twice() }
    private func twice() async throws { try await round(); try await round() }
    private func round() async throws { for (who, c) in all where office.names[who] != nil { _ = try await c.sync(office.of(who)) } }
    private func texts(_ c: ChatClient, _ chat: String) -> [String] { c.state.chats[chat]?.msgs.map(\.text) ?? [] }

    func testSingleChat() async throws {
        try await begin()
        XCTAssertTrue(pc.write("anna", "Kaffee?"))
        let m = pc.state.chats["anna"]!.msgs[0]
        XCTAssertTrue(pc.state.waiting(m.id))
        try await twice()
        XCTAssertFalse(pc.state.waiting(m.id))
        XCTAssertEqual(anna.state.unread, 1)
        anna.read("pc"); anna.write("pc", "Immer.")
        try await twice()
        XCTAssertEqual(anna.state.unread, 0)
        XCTAssertEqual(texts(pc, "anna"), ["Kaffee?", "Immer."])
        XCTAssertEqual(pc.state.chats["anna"]!.msgs[0].read, ["anna"])
        pc.takeBack("anna", m.id)
        try await twice()
        XCTAssertEqual(texts(anna, "pc"), ["Immer."])
        XCTAssertEqual(try JSONDecoder().decode(ChatState.self, from: JSONEncoder().encode(anna.state)), anna.state)
    }

    func testGroupChat() async throws {
        try await begin()
        XCTAssertEqual(anna.setGroup("", " ", ["bert"]), "")
        let g = anna.setGroup("", "Bunker", ["bert"])
        anna.write(g, "Codes bitte")
        try await twice()
        XCTAssertEqual(bert.state.title(g), "Bunker")
        bert.write(g, "0000")
        try await twice()
        XCTAssertEqual(texts(anna, g), ["Codes bitte", "0000"])
        XCTAssertNil(pc.state.chats[g])
        XCTAssertEqual(bert.setGroup(g, "Mein", ["pc"]), "") // only its owner changes it
        XCTAssertEqual(anna.setGroup(g, "Bunker 2", ["pc"]), g)
        try await twice()
        XCTAssertTrue(bert.state.chats[g]!.out)
        XCTAssertFalse(bert.write(g, "hallo?"))
        XCTAssertTrue(pc.write(g, "da"))
        try await twice()
        XCTAssertEqual(texts(anna, g).last, "da")
        XCTAssertEqual(texts(bert, g), ["Codes bitte", "0000"])
        anna.forget(g)
        try await twice()
        XCTAssertTrue(pc.state.chats[g]!.out)
    }

    func testTextBeforeItsGroupWaits() async throws {
        try await begin()
        let g = anna.setGroup("", "G", ["pc", "bert"])
        _ = try await anna.sync(office.of("anna"))
        let late = office.boxes.removeValue(forKey: "bert")!
        _ = try await pc.sync(office.of("pc")); pc.write(g, "zuerst da"); _ = try await pc.sync(office.of("pc"))
        let none = try await bert.sync(office.of("bert"))
        XCTAssertTrue(none.isEmpty)
        office.boxes["bert"] = late
        let some = try await bert.sync(office.of("bert"))
        XCTAssertEqual(some.map(\.msg.text), ["zuerst da"])
    }

    func testChangedKeyNeedsTheUser() async throws {
        try await begin()
        anna.write("bert", "hi"); try await twice()
        anna.check("bert")
        all["bert"] = client()
        try await twice()
        XCTAssertFalse(anna.write("bert", "nichts für Fremde"))
        bert.write("anna", "ich bin's")
        try await twice()
        XCTAssertEqual(texts(anna, "bert"), ["hi"])
        XCTAssertEqual(anna.number("bert"), bert.number("anna"))
        anna.accept("bert")
        XCTAssertFalse(anna.state.people["bert"]!.checked)
        try await twice()
        XCTAssertEqual(texts(anna, "bert"), ["hi", "ich bin's"])
    }

    func testSecretBurningAndOld() async throws {
        try await begin()
        pc.write("anna", "00000000", secret: true, burn: 10)
        try await twice()
        let m = anna.state.chats["pc"]!.msgs[0]
        anna.read("pc")
        XCTAssertFalse(anna.state.chats["pc"]!.msgs[0].open) // looking at the chat is not enough
        office.time += 60; anna.tidy()
        XCTAssertEqual(texts(anna, "pc").count, 1)
        anna.uncover("pc", m.id)
        XCTAssertEqual(anna.state.nextBurn, office.time + 10)
        office.time += 10; anna.tidy(); pc.tidy()
        XCTAssertEqual(texts(anna, "pc") + texts(pc, "anna"), [])
        anna.keepDays = 1
        pc.write("anna", "alt"); try await twice()
        office.time += 2 * ChatClient.day; anna.tidy()
        XCTAssertEqual(texts(anna, "pc"), [])
        XCTAssertEqual(anna.state.unread, 0)
    }

    func testNewNumberOfTheSamePhone() async throws {
        try await begin()
        anna.write("bert", "alt"); anna.setGroup("", "Bunker", ["bert"])
        try await twice()
        office.names["anna"] = nil; office.cards["anna"] = nil; office.names["neu"] = "iPhone" // paired once more: the PC gives out a new number
        _ = try await anna.sync(office.of("neu"))
        XCTAssertEqual(anna.state.me, "neu")
        XCTAssertEqual(anna.state.chats["bert"]?.msgs.map(\.from), ["neu"], "still an own message")
        XCTAssertEqual(anna.state.chats.filter { $0.key.hasPrefix(ChatState.group) }.map(\.value.out), [true], "the group only knows the old number")
        XCTAssertTrue(anna.write("bert", "neu"))
        _ = try await anna.sync(office.of("neu")); _ = try await bert.sync(office.of("bert"))
        XCTAssertEqual(texts(bert, "neu"), ["neu"])
    }

    func testKeysAreThrownAway() async throws {
        try await begin()
        let first = bert.state.keys[0]
        anna.write("bert", "alt"); _ = try await anna.sync(office.of("anna"))
        office.time += 8 * ChatClient.day; try await round()
        XCTAssertEqual(texts(bert, "anna"), ["alt"])
        XCTAssertTrue(first != bert.state.keys[0] && bert.state.keys.contains(first))
        office.time += 16 * ChatClient.day; try await twice()
        XCTAssertFalse(bert.state.keys.contains(first))
        anna.write("bert", "neu"); try await twice()
        XCTAssertEqual(texts(bert, "anna"), ["alt", "neu"])
    }

    func testOfflineRefusedAndSignedOut() async throws {
        try await begin()
        anna.write("pc", "später")
        office.down = true
        do { _ = try await anna.sync(office.of("anna")); XCTFail("no error") } catch {}
        XCTAssertEqual(anna.state.out.count, 1)
        office.down = false
        try await twice()
        XCTAssertEqual(texts(pc, "anna"), ["später"])
        office.refuse = "rights"
        anna.write("pc", "darf ich?")
        try await round()
        XCTAssertEqual(anna.state.chats["pc"]!.msgs.last!.to, [])
        XCTAssertTrue(anna.state.out.isEmpty)
        office.refuse = ""; office.names["bert"] = nil
        try await round()
        XCTAssertFalse(anna.write("bert", "jemand da?"))
        XCTAssertNil(anna.state.people["bert"])
    }

    // MARK: - the same settings on every device

    /// The same text for the same content, whatever the order of its keys; "to" of a letter has no order either.
    private func plain(_ x: Any?) -> String {
        if let d = x as? [String: Any] {
            return "{" + d.sorted { $0.key < $1.key }.map { "\($0):" + ($0 == "to" ? "\(($1 as? [String] ?? []).sorted())" : plain($1)) }.joined(separator: ",") + "}"
        }
        if let l = x as? [Any] { return "[" + l.map(plain).joined(separator: ",") + "]" }
        if let n = x as? NSNumber { return n.stringValue }
        return x.map { "\($0)" } ?? ""
    }

    private func view(_ s: ChatState) throws -> String {
        let c = s.circle
        let seen: [String: Any] = ["on": c.on, "since": c.since, "v": c.values.mapValues(\.text), "w": c.values.mapValues(\.at), "asks": s.asking, "wanted": c.wanted,
                                   "pals": c.pals.mapValues { [$0.part.rawValue, $0.due, $0.told, $0.groups, $0.lag ?? 0] as [Any] }, "wide": c.wide.map { $0 ? 1 : 2 } ?? 0, "more": c.offersMore, "was": c.was.map { $0 as Any } ?? NSNull()]
        return plain(try JSONSerialization.jsonObject(with: JSONSerialization.data(withJSONObject: seen)))
    }

    /// Step by step what the PC has recorded.
    func testSettingsPlayLikeThePC() throws {
        let url = ProcessInfo.processInfo.environment["SIA_PLAY"].map { URL(fileURLWithPath: $0) } ?? Bundle(for: ChatTests.self).url(forResource: "chat_sync_play", withExtension: "json")
        let v = try XCTUnwrap(JSONSerialization.jsonObject(with: Data(contentsOf: XCTUnwrap(url))) as? [String: Any])
        let seeds = v["seeds"] as! [String: String], plays = v["plays"] as! [[[String: Any]]]
        XCTAssertFalse(plays.isEmpty)
        for (n, steps) in plays.enumerated() {
            var all: [String: ChatState] = [:]
            for (me, seed) in seeds {
                var s = ChatState(now: 0)
                s.seed = seed; s.me = me
                for (who, other) in seeds where who != me { s.people[who] = ChatPerson(name: who, kind: "phone", card: ChatCard(s: try ChatLetters.signPublic(other), k: "", t: 1, g: "")) }
                all[me] = s
            }
            for (i, step) in steps.enumerated() {
                let at = step["at"] as! String, t = step["t"] as! Int, who = step["who"] as? String ?? "", act = step["do"] as! String
                var s = all[at]!
                switch act {
                case "hear": s.hearSync(step["from"] as! String, try JSONDecoder().decode(ChatContent.self, from: JSONSerialization.data(withJSONObject: step["c"]!)), now: t)
                case "own": s.own(step["set"] as! [String: String], skip: Set(step["skip"] as! [String]), groups: step["groups"] as! Bool, now: t)
                case "join": s.joinSync(who, now: t)
                case "refuse": s.refuseSync(who, now: t)
                case "start": s.startSync(now: t)
                case "trust": s.trustSync(who, now: t)
                case "seen": s.seenSync()
                case "invite": s.inviteSync(who)
                case "stop": s.stopSync(now: t)
                case "widen": s.widenSync(step["yes"] as! Bool, now: t)
                case "old": s.sync?.wide = nil
                default:
                    s.spread(now: t)
                    let sent = try s.out.map { "\($0.to) \($0.quiet) " + plain(try JSONSerialization.jsonObject(with: JSONEncoder().encode($0.content))) }
                    let want = (step["sent"] as! [[String: Any]]).map { "\($0["to"]!) \($0["quiet"] as! Bool) " + plain($0["c"]) }
                    XCTAssertEqual(sent.sorted(), want.sorted(), "\(n)/\(i)")
                    s.out = []
                }
                XCTAssertEqual(try view(s), plain(step["then"]), "\(n)/\(i) \(act)")
                all[at] = try JSONDecoder().decode(ChatState.self, from: JSONEncoder().encode(s)) // survives being closed
            }
        }
    }

    /// v3.1.5: the own PC needs no yes. What was set here is kept until somebody has read the notice, and a no counts for good.
    func testThePcNeedsNoYes() throws {
        var s = ChatState(now: 0)
        s.me = "anna"
        for who in ["pc", "bert"] { s.people[who] = ChatPerson(name: who, kind: "phone", card: ChatCard(s: who, k: "", t: 1, g: "")) }
        s.own(["keep": "90"], skip: [], groups: true, now: 5)
        let offer = ChatContent(k: "sync", t: 9, m: [:], on: true, since: 3, v: ["keep": "7"], w: ["keep": 3], g: true, to: [])
        s.hearSync("bert", offer, now: 10)
        s.trustSync("bert2", now: 10); s.trustSync(ChatState.pc, now: 10)
        XCTAssertFalse(s.circle.on)
        s.hearSync(ChatState.pc, offer, now: 10)
        s.trustSync(ChatState.pc, now: 10)
        XCTAssertTrue(s.circle.on)
        XCTAssertEqual(s.circle.wanted, ["keep": "7"]); XCTAssertEqual(s.circle.was, ["keep": "90"])
        s.seenSync(); XCTAssertNil(s.circle.was)
        s.stopSync(now: 20); s.hearSync(ChatState.pc, ChatContent(k: "sync", t: 30, on: true, since: 3), now: 30)
        s.trustSync(ChatState.pc, now: 31)
        XCTAssertFalse(s.circle.on)
    }

    private var prefs: [String: AppPrefs] = [:]
    /// A few rounds with the settings of every device, as the app does it.
    private func share(_ times: Int = 3) async throws {
        for _ in 0..<times {
            for (who, c) in all {
                var p = prefs[who] ?? AppPrefs()
                c.own(p.shared, skip: p.kept, groups: p.chatSyncWhat.contains("groups"))
                _ = try await c.sync(office.of(who))
                let wanted = c.state.circle.wanted
                for (name, text) in wanted { XCTAssertTrue(p.take(name, text), name) }
                prefs[who] = p
                c.follow(wanted.reduce(into: [:]) { $0[$1.key] = c.state.circle.values[$1.key] })
            }
        }
    }

    func testOneYesAndThenEverythingIsTheSame() async throws {
        try await begin()
        prefs["pc", default: AppPrefs()].chatNote = "off"
        try await share(); pc.startSync(); try await share()
        XCTAssertEqual(anna.state.asking, ["pc"])
        XCTAssertEqual(prefs["anna"]?.chatNote, AppPrefs().chatNote, "nothing happens before the yes")
        anna.joinSync("pc"); try await share(); bert.joinSync("pc"); try await share()
        XCTAssertEqual(Set(prefs.values.map(\.chatNote)), ["off"])
        office.time += 5
        prefs["bert"]?.chatBurn = 60
        try await share()
        XCTAssertEqual(Set(prefs.values.map(\.chatBurn)), [60])
        let g = anna.setGroup("", "Bunker", ["bert"])
        try await share()
        XCTAssertTrue(bert.state.canChange(g))
        XCTAssertEqual(bert.setGroup(g, "Bunker 2", ["anna", "pc"]), g)
        try await share()
        XCTAssertEqual(Set(all.values.map { $0.state.title(g) }), ["Bunker 2"])
        XCTAssertEqual(pc.state.chats[g]?.owner, "anna")
        office.time += 5; anna.stopSync(); try await share()
        prefs["pc"]?.chatBurn = 0; try await share()
        XCTAssertEqual(["anna", "bert"].map { prefs[$0]?.chatBurn }, [60, 0])
        XCTAssertFalse(bert.state.canChange(g))
    }

    func testEverythingElseToo() async throws {
        try await begin()
        prefs["bert", default: AppPrefs()].chatSyncMore.remove("ping")
        try await share(); pc.startSync(); try await share()
        anna.joinSync("pc"); try await share(); bert.joinSync("pc"); try await share()
        office.time += 5
        prefs["anna"]?.notifyStarted = true; prefs["anna"]?.logEvery = -1; prefs["anna"]?.pingCount = 10; prefs["anna"]?.accent = "pink"; prefs["anna"]?.nameOwn = "Anna"
        try await share()
        for who in ["pc", "bert"] {
            let p = try XCTUnwrap(prefs[who])
            XCTAssertTrue(p.notifyStarted); XCTAssertEqual(p.logEvery, -1); XCTAssertEqual(p.pingCount, who == "pc" ? 10 : 1); XCTAssertEqual(p.accent, "steam"); XCTAssertEqual(p.nameOwn, "")
        }
        bert.widenSync(false)
        office.time += 5; prefs["anna"]?.logLines = 0; prefs["anna"]?.chatBurn = 10
        try await share()
        XCTAssertEqual(prefs["bert"]?.logLines, 500); XCTAssertEqual(prefs["bert"]?.chatBurn, 10)
        bert.widenSync(true); try await share()
        XCTAssertEqual(prefs["bert"]?.logLines, 0)
    }

    /// What v2.9.5 has stored knows neither `wide` nor `lag`. Not being able to read it would mean a new number for this phone.
    func testCircleFromTheMessengerOnly() async throws {
        try await begin(); pc.startSync(); try await share(); anna.joinSync("pc"); try await share()
        var old = try XCTUnwrap(JSONSerialization.jsonObject(with: JSONEncoder().encode(anna.state)) as? [String: Any])
        var circle = try XCTUnwrap(old["sync"] as? [String: Any]), pals = try XCTUnwrap(circle["pals"] as? [String: [String: Any]])
        circle["wide"] = nil
        for who in pals.keys { pals[who]?["lag"] = nil }
        circle["pals"] = pals; old["sync"] = circle
        let s = try JSONDecoder().decode(ChatState.self, from: JSONSerialization.data(withJSONObject: old))
        XCTAssertTrue(s.circle.on); XCTAssertNil(s.circle.wide); XCTAssertTrue(s.circle.offersMore)
    }

    func testValuesOfTheSettings() throws {
        let name = "^[a-z]{1,16}(_[a-z]{1,16})?$", text = "^[a-z0-9_-]{0,16}$"
        for (n, x) in AppPrefs().shared {
            XCTAssertNotNil(n.range(of: name, options: .regularExpression), n); XCTAssertNotNil(x.range(of: text, options: .regularExpression), n)
            var q = AppPrefs()
            XCTAssertTrue(q.take(n, x), n); XCTAssertEqual(q, AppPrefs(), n)
        }
        XCTAssertEqual(Set(AppPrefs().shared.keys.filter { $0.contains("_") }.map { String($0.prefix { $0 != "_" }) }), Set(AppPrefs.topics))
        // the same names as in Prefs.kt: what the phones share has to arrive on both (v3.1.4)
        for name in ["island_on", "island_play", "island_ach", "island_free", "island_stop", "island_clock", "app_live", "app_refresh", "app_confirm", "app_rank", "shade"] { XCTAssertNotNil(AppPrefs().shared[name], name) }
        var log = AppPrefs(); log.chatSyncMore.remove("log")
        XCTAssertEqual(log.kept, ["log_lines", "log_source", "log_every", "log_replay", "log_speed"])
        XCTAssertEqual(try JSONDecoder().decode(AppPrefs.self, from: JSONEncoder().encode(log)), log)
        log.accent = "pink"; log.logLines = 0; log.notifyStarted = true; log.resetDesign()
        XCTAssertEqual(log.accent, "steam"); XCTAssertEqual(log.logLines, 0); XCTAssertTrue(log.notifyStarted); XCTAssertFalse(log.chatSyncMore.contains("log"))
        var p = AppPrefs()
        p.chatNote = "full"; p.chatReceipts = false; p.chatSecret = true; p.chatBurn = 3600; p.chatKeepDays = 90; p.chatKeyDays = 1; p.chatShade.toggle()
        XCTAssertEqual(AppPrefs().sharing(p, since: AppPrefs()).shared, p.shared)
        var mine = AppPrefs()
        mine.chatBurn = 60 // changed here while the others came in
        XCTAssertEqual(mine.sharing(p, since: AppPrefs()).chatBurn, 60)
        XCTAssertEqual(try JSONDecoder().decode(AppPrefs.self, from: Data("{}".utf8)).chatSyncWhat, Set(AppPrefs.chatShared))
        for (name, text) in [("note", "loud"), ("burn", "7"), ("burn", "060"), ("receipts", "yes"), ("shots", "1"), ("log_lines", "7"), ("road_way", "never"), ("line_live", "1")] { XCTAssertFalse(p.take(name, text), name) }
    }

    func testChatsFromBeforeTheSyncAreKept() throws {
        var old = try XCTUnwrap(JSONSerialization.jsonObject(with: JSONEncoder().encode(ChatState(now: 0))) as? [String: Any])
        old["sync"] = nil
        XCTAssertFalse(try JSONDecoder().decode(ChatState.self, from: JSONSerialization.data(withJSONObject: old)).circle.on)
    }
}
