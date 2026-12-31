import XCTest
@testable import SIARemote

/// Live pages (v3.7.1): the same cases as in LiveTest.kt and tests/test_remote_live.py.
final class LiveTests: XCTestCase {
    func testChangesComeTogether() throws {
        let url = try XCTUnwrap(Bundle(for: LiveTests.self).url(forResource: "live_vectors", withExtension: "json"))
        let all = try XCTUnwrap(try JSONSerialization.jsonObject(with: Data(contentsOf: url)) as? [JSON])
        XCTAssertFalse(all.isEmpty)
        for v in all {
            let got = Live.put(v["have"] as? JSON ?? [:], v["answer"] as? JSON ?? [:])
            XCTAssertEqual(NSDictionary(dictionary: got), NSDictionary(dictionary: v["want"] as? JSON ?? [:]), J.s(v["name"]))
        }
    }

    func testQuestion() {
        XCTAssertEqual(Live.path("status", known: "0", wait: 0), "status?known=0&wait=0")
        XCTAssertEqual(Live.path("games?list=free", known: "a~1.b~2", wait: 45), "games?list=free&known=a~1.b~2&wait=45")
    }

    @MainActor func testRhythm() async throws {
        var asked: [String] = []
        let pulse = Pulse(), from = Date()
        for n in 1...3 {
            await pulse.next {
                _ = try? await Live.now?.through("rhythm", wait: 15) { known, wait in
                    asked.append("\(known) \(wait)")
                    return ["rev": "a~\(n)", "part": ["a": n], "all": n == 1]
                }
            }
            XCTAssertTrue(pulse.follows)
            await pulse.rest(60_000)
        }
        XCTAssertEqual(asked, ["0 0", "a~1 15", "a~2 15"])
        XCTAssertLessThan(Date().timeIntervalSince(from), 10) // the PC sets the pace, not the clock of the page
        // a PC from before v3.7.1 says nothing about it
        let old = Pulse()
        await old.next { _ = try? await Live.now?.through("old", wait: 15) { _, _ in ["a": 1] } }
        XCTAssertFalse(old.follows)
    }

    @MainActor func testOff() async {
        let before = Live.mode
        defer { Live.mode = before }
        Live.mode = "off"
        let pulse = Pulse()
        await pulse.next { XCTAssertNil(Live.now) }
        XCTAssertFalse(pulse.follows)
        var p = AppPrefs()
        XCTAssertEqual(p.realtime, "on")
        XCTAssertTrue(p.take("app_live", "home")); XCTAssertEqual(p.realtime, "home")
    }
}
