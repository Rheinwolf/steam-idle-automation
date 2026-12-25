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
}
