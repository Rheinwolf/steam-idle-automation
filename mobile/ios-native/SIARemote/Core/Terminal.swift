import Foundation
import Observation

/// A numbered piece of the PC's log, oldest line first (docs/REMOTE_API.md, "GET /api/v1/log?page=1").
struct LogPage: Equatable {
    var lines: [String]
    var to = 0, start = 0, end = 0
    /// Changes when the PC program starts again; "" = a PC before v4.8.6, which sends the whole log at once.
    var run = ""
    /// `file` or `app` = where the lines come from, "" = a PC before v5.1.2; `size` in bytes and `level` belong to the file.
    var src = "", size = 0, level = ""

    init(_ j: JSON) {
        lines = (j["lines"] as? [Any] ?? []).reversed().map { "\($0)" }
        to = J.i(j["to"]); start = J.i(j["start"]); end = J.i(j["end"]); run = J.s(j["run"])
        src = J.s(j["src"]); size = J.i(j["size"]); level = J.s(j["level"])
    }
}

/// The log as a terminal (v4.8.6, live since v5.1.2). It loads the real log piece by piece and lets it rush through;
/// every status line says something measured, and the percentage counts lines. Android: `Terminal.kt`.
@MainActor @Observable
final class Terminal {
    enum Phase { case idle, loading, live, failed }
    enum Kind { case command, ok, wait, failed, log }
    struct Row: Identifiable, Equatable { let id: Int; let kind: Kind; let text: String }
    /// Fifty lines that are drawn as one text: a hundred thousand lines stay fluent, because only the last block changes.
    struct Block: Identifiable, Equatable {
        let id: Int
        var rows: [Row]
        static func == (a: Block, b: Block) -> Bool { a.id == b.id && a.rows.count == b.rows.count } // it only ever grows
    }
    /// `after` nil = the newest lines. The PC may take up to `wait` seconds until there is a new one.
    typealias Fetch = (_ n: Int, _ after: Int?, _ wait: Int) async throws -> LogPage

    static let keep = 2000
    /// Lines on the screen when everything is wanted; the log of the PC is split long before.
    static let keepAll = 150_000
    /// What a PC before v5.1.2 gives at once.
    static let old = 1000
    /// Seconds the PC may wait for the next line; the direct way gives up after 12.
    static let wait = 8
    /// Seconds between two tries when the line breaks while loading; after the last one the load stops and can go on later.
    nonisolated static let pauses = [0.5, 1, 2, 4, 8, 15]
    /// Lines of the first piece. Quick answers make the pieces grow, slow or lost ones make them shrink, never below `least`.
    private static let first = 500, least = 50
    private static let tick = 0.033, show = 12, slow = 3.0, block = 50

    private(set) var blocks: [Block] = []
    private(set) var phase = Phase.idle
    /// Lines on the screen and lines wanted; 0 wanted = not known yet.
    private(set) var printed = 0
    private(set) var goal = 0

    var rows: [Row] { blocks.flatMap(\.rows) }
    var lastId: Int? { blocks.last?.rows.last?.id }
    var percent: Int? { phase == .live ? 100 : (goal > 0 ? min(100, printed * 100 / goal) : nil) }
    var known: [String] { blocks.flatMap { $0.rows.filter { $0.kind == .log }.map(\.text) } }

    @ObservationIgnored private var waiting: [Row] = []
    /// So many of `waiting` are already on the screen.
    @ObservationIgnored private var shown = 0
    @ObservationIgnored private var onScreen = 0
    @ObservationIgnored private var limit = Terminal.keep
    @ObservationIgnored private var pump: Task<Void, Never>?
    @ObservationIgnored private var speed = 0
    @ObservationIgnored private var visit = 0
    @ObservationIgnored private var count = 0
    @ObservationIgnored private var run = ""
    @ObservationIgnored private var next = 0
    /// The load ends before this line, asks for so many at once and started then.
    @ObservationIgnored private var stop = 0
    @ObservationIgnored private var step = 0
    /// After a loss the pieces stay small for a while: a size that does not get through is not tried again right away.
    @ObservationIgnored private var roof = 0
    @ObservationIgnored private var begin = ContinuousClock.now
    @ObservationIgnored private let pauses: [Double]
    /// For a PC without numbers: always the same amount, so the overlap is found.
    @ObservationIgnored private var amount = 0

    /// The line broke in the middle, and `resume` goes on at the same line.
    private(set) var broken = false

    init(pauses: [Double] = Terminal.pauses) { self.pauses = pauses }

    /// Forgets everything, also a load that is still running.
    func reset() {
        visit += 1
        pump?.cancel(); pump = nil
        blocks = []; waiting = []; shown = 0; onScreen = 0; printed = 0; goal = 0; run = ""; next = 0; stop = 0; broken = false; phase = .idle
    }

    /// `lines`: how many, 0 = everything. `speed`: lines per second, 0 = at once. `facts` is asked after the first answer, when the way is known.
    func load(lines: Int, speed: Int, facts: (LogPage) -> [String], reason: (Error) -> String, fetch: Fetch) async {
        reset()
        let mine = visit, wanted = lines > 0 ? lines : Int.max
        self.speed = speed; phase = .loading; begin = .now
        amount = min(wanted, Self.old)
        limit = lines > 0 ? max(Self.keep, 2 * lines) : Self.keepAll
        put(.command, "load last protocol")
        do {
            var asked = ContinuousClock.now
            guard let head = try await again(mine, reason, { asked = .now; return try await fetch(1, nil, 0) }) else { return }
            let ms = Int(((.now - asked) / .milliseconds(1)).rounded())
            for line in facts(head) { put(.ok, line) }
            put(.ok, t("term_answer", "\(ms)"))
            if head.run.isEmpty {
                guard let all = try await again(mine, reason, { try await fetch(self.amount, nil, 0) })?.lines else { return }
                goal = all.count
                put(.ok, t("term_found", "\(all.count)", "\(all.count)"))
                all.forEach { put(.log, $0) }
            } else {
                goal = min(wanted, head.end - head.start)
                put(.ok, t("term_found", "\(head.end - head.start)", "\(goal)"))
                run = head.run; next = head.end - goal; stop = head.end
                step = min(most, Self.first); roof = most
                try await pieces(mine, reason, fetch)
            }
            await done(mine)
        } catch { failed(mine, reason(error), error) }
    }

    /// Goes on where the line broke, if it is `broken`.
    func resume(reason: (Error) -> String, fetch: Fetch) async {
        guard broken else { return }
        let mine = visit
        phase = .loading; broken = false
        do {
            try await pieces(mine, reason, fetch)
            await done(mine)
        } catch { failed(mine, reason(error), error) }
    }

    /// Lines per question at most: ten questions for a small log, so the bar moves.
    private var most: Int { min(2000, max(25, (goal + 9) / 10)) }

    private func pieces(_ mine: Int, _ reason: (Error) -> String, _ fetch: Fetch) async throws {
        while next < stop {
            var asked = ContinuousClock.now
            guard let piece = try await again(mine, reason, { asked = .now; return try await fetch(min(self.step, self.stop - self.next), self.next, 0) }) else { return }
            guard piece.run == run, piece.to > next else { return } // started again meanwhile: follow() notices
            piece.lines.forEach { put(.log, $0) }
            next = piece.to
            let took = (.now - asked) / .seconds(1)
            if took > 5 { smaller() } else if took < 2 { roof = min(most, roof + Self.least); step = min(roof, step * 2) }
        }
    }

    private func smaller() { step = max(min(most, Self.least), step / 2); roof = step }

    /// Asks until there is an answer. nil = somebody else loads now. A line that stays away for all `pauses` is an error.
    private func again(_ mine: Int, _ reason: (Error) -> String, _ ask: () async throws -> LogPage) async throws -> LogPage? {
        var tries = 0
        while true {
            do {
                let got = try await ask()
                guard mine == visit else { return nil }
                if tries > 0 { put(.ok, t("term_back", "\(goal - (stop - next))")) }
                return got
            } catch {
                guard mine == visit else { return nil }
                guard (error as? ApiError)?.passes == true, tries < pauses.count else { throw error }
                if tries == 0 { put(.wait, t("term_gone", reason(error))) }
                smaller() // a smaller piece gets through a bad line sooner
                try? await Task.sleep(for: .seconds(pauses[tries]))
                guard mine == visit else { return nil }
                tries += 1
            }
        }
    }

    private func done(_ mine: Int) async {
        while mine == visit, let pump { await pump.value }
        guard mine == visit else { return }
        goal = printed
        put(.ok, t("term_done", "\(printed)", String(format: "%.1f", (.now - begin) / .seconds(1))))
        phase = .live
    }

    private func failed(_ mine: Int, _ why: String, _ error: Error) {
        guard mine == visit else { return }
        broken = next < stop && (error as? ApiError)?.passes == true
        put(.failed, t("term_failed", why))
        phase = .failed
    }

    /// Stays with the log: the PC answers in the moment it writes the next line. `every`: seconds between two looks, 0 = live.
    /// `pause`: the shortest time between two questions in seconds. Ends with false when the PC program was started again
    /// (load anew), with true when somebody else loads or the page is left.
    func live(every: Int, pause: () -> Double, calm: Bool, fetch: Fetch) async -> Bool {
        guard phase == .live else { return true }
        let mine = visit, clock = ContinuousClock()
        speed = calm ? 0 : 1
        while !Task.isCancelled {
            let begin = clock.now, wait = every == 0 ? Self.wait : 0
            let got = await follow(wait: wait, fetch: fetch)
            if mine != visit || Task.isCancelled { return true }
            guard let got else { return false }
            let took = (clock.now - begin) / .seconds(1)
            // nothing new, and yet the PC did not wait: an older one, or too many phones wait there already
            let asks = wait > 0 && (got > 0 || got == 0 && took >= Double(wait) / 2)
            let rest = (asks ? pause() : (every > 0 ? Double(every) : Self.slow)) - took
            try? await Task.sleep(for: .seconds(max(asks ? 0 : 0.2, rest)))
        }
        return true
    }

    /// Adds what is new and says how much, -1 = the PC did not answer, nil = the PC program was started again, load anew.
    func follow(wait: Int, fetch: Fetch) async -> Int? {
        guard phase == .live else { return 0 }
        let mine = visit
        guard let got = try? await fetch(run.isEmpty ? amount : Self.old, run.isEmpty ? nil : next, run.isEmpty ? 0 : wait) else { return -1 }
        if mine != visit || Task.isCancelled { return 0 }
        if got.run != run { return nil }
        let new = Self.news(run.isEmpty ? known + waiting[shown...].filter { $0.kind == .log }.map(\.text) : [], got.lines)
        new.forEach { put(.log, $0) }
        next = got.to
        return new.count
    }

    /// Text for the clipboard, and says in the terminal how many lines that were.
    func copy() -> String {
        let all = known
        put(.ok, t("term_copied", "\(all.count)"))
        return all.joined(separator: "\n")
    }

    /// For a PC without numbers: what `now` has after the end of `known`.
    nonisolated static func news(_ known: [String], _ now: [String]) -> [String] {
        var n = min(known.count, now.count)
        while n > 0, !known.suffix(n).elementsEqual(now.prefix(n)) { n -= 1 }
        return Array(now.dropFirst(n))
    }

    private func put(_ kind: Kind, _ text: String) {
        count += 1
        waiting.append(Row(id: count, kind: kind, text: text))
        if speed <= 0 { show(waiting.count); return }
        if pump == nil { pump = Task { await self.printOut() } }
    }

    /// Shows what waits. It goes by the clock and not by its own ticks, so a slow phone is not late.
    private func printOut() async {
        let mine = visit, clock = ContinuousClock()
        var last = clock.now - .seconds(Self.tick), owed = 0.0
        while mine == visit, shown < waiting.count {
            let now = clock.now, seconds = (now - last) / .seconds(1)
            last = now
            // loading: a huge log rushes faster, the show never takes much longer than 12 seconds;
            // live: what came at once trickles out within half a second
            owed += phase == .live ? max(1, Double(waiting.count - shown) * seconds * 2) : Double(max(speed, goal / Self.show)) * seconds
            if owed >= 1 { show(Int(owed)); owed -= owed.rounded(.down) }
            try? await Task.sleep(for: .seconds(Self.tick))
        }
        if mine == visit { pump = nil }
    }

    private func show(_ n: Int) {
        let out = waiting[shown..<min(waiting.count, shown + n)]
        shown += out.count
        for row in out {
            if let i = blocks.indices.last, blocks[i].rows.count < Self.block { blocks[i].rows.append(row) } else { blocks.append(Block(id: row.id, rows: [row])) }
            if row.kind == .log { printed += 1 }
        }
        onScreen += out.count
        if shown == waiting.count { waiting = []; shown = 0 }
        if onScreen > limit + limit / 10 {
            var gone = 0
            while onScreen - blocks[gone].rows.count >= limit { onScreen -= blocks[gone].rows.count; gone += 1 }
            blocks.removeFirst(gone)
        }
    }
}
