import Foundation
import Observation

/// A numbered piece of the PC's log, oldest line first (docs/REMOTE_API.md, "GET /api/v1/log?page=1").
struct LogPage: Equatable {
    var lines: [String]
    var to = 0, start = 0, end = 0
    /// Changes when the PC program starts again; "" = a PC before v4.8.6, which sends the whole log at once.
    var run = ""

    init(_ j: JSON) {
        lines = (j["lines"] as? [Any] ?? []).reversed().map { "\($0)" }
        to = J.i(j["to"]); start = J.i(j["start"]); end = J.i(j["end"]); run = J.s(j["run"])
    }
}

/// The log as a terminal (v4.8.6). It loads the real log piece by piece and lets it rush through; every status
/// line says something measured, and the percentage counts lines. Android: `mobile/lib/api/log_terminal.dart`.
@MainActor @Observable
final class Terminal {
    enum Phase { case idle, loading, live, failed }
    enum Kind { case command, ok, failed, log }
    struct Row: Identifiable, Equatable { let id: Int; let kind: Kind; let text: String }
    /// `after` nil = the newest lines.
    typealias Fetch = (_ n: Int, _ after: Int?) async throws -> LogPage

    static let keep = 2000
    private static let ticks = 30

    private(set) var rows: [Row] = []
    private(set) var phase = Phase.idle
    /// Lines on the screen and lines wanted; 0 wanted = not known yet.
    private(set) var printed = 0
    private(set) var goal = 0

    var percent: Int? { phase == .live ? 100 : (goal > 0 ? min(100, printed * 100 / goal) : nil) }
    var text: String { rows.filter { $0.kind == .log }.map(\.text).joined(separator: "\n") }

    @ObservationIgnored private var waiting: [Row] = []
    @ObservationIgnored private var pump: Task<Void, Never>?
    @ObservationIgnored private var speed = 0
    @ObservationIgnored private var visit = 0
    @ObservationIgnored private var count = 0
    @ObservationIgnored private var run = ""
    @ObservationIgnored private var next = 0
    @ObservationIgnored private var asking = false

    /// Forgets everything, also a load that is still running.
    func reset() {
        visit += 1
        pump?.cancel(); pump = nil
        rows = []; waiting = []; printed = 0; goal = 0; run = ""; next = 0; phase = .idle; asking = false
    }

    /// `speed`: lines per second, 0 = at once. `facts` is asked after the first answer, when the way is known.
    func load(lines wanted: Int, speed: Int, facts: () -> [String], reason: (Error) -> String, fetch: Fetch) async {
        reset()
        let mine = visit, clock = ContinuousClock(), begin = clock.now
        self.speed = speed; phase = .loading
        put(.command, "load last protocol")
        do {
            let head = try await fetch(1, nil)
            guard mine == visit else { return }
            let ms = Int(((clock.now - begin) / .milliseconds(1)).rounded())
            for line in facts() { put(.ok, line) }
            put(.ok, t("term_answer", "\(ms)"))
            if head.run.isEmpty {
                let all = try await fetch(wanted, nil).lines
                guard mine == visit else { return }
                goal = all.count
                put(.ok, t("term_found", "\(all.count)", "\(all.count)"))
                all.forEach { put(.log, $0) }
            } else {
                goal = min(wanted, head.end - head.start)
                put(.ok, t("term_found", "\(head.end - head.start)", "\(goal)"))
                run = head.run; next = head.end - goal
                let step = max(25, (goal + 9) / 10)
                while next < head.end {
                    let piece = try await fetch(min(step, head.end - next), next)
                    guard mine == visit else { return }
                    guard piece.run == run, piece.to > next else { break } // started again meanwhile: follow() notices
                    piece.lines.forEach { put(.log, $0) }
                    next = piece.to
                }
            }
            while let pump { await pump.value; if mine != visit { return } }
            goal = printed
            let seconds = (clock.now - begin) / .seconds(1)
            put(.ok, t("term_done", "\(printed)", String(format: "%.1f", seconds)))
            phase = .live
        } catch {
            guard mine == visit else { return }
            put(.failed, t("term_failed", reason(error)))
            phase = .failed
        }
    }

    /// Adds what is new. false = the PC program was started again, load anew.
    func follow(lines wanted: Int, fetch: Fetch) async -> Bool {
        guard phase == .live, !asking else { return true }
        asking = true
        let mine = visit
        defer { if mine == visit { asking = false } }
        guard let got = try? await fetch(run.isEmpty ? wanted : 200, run.isEmpty ? nil : next), mine == visit else { return true }
        if got.run != run { return false }
        let known = run.isEmpty ? (rows + waiting).filter { $0.kind == .log }.map(\.text) : []
        Self.news(known, got.lines).forEach { put(.log, $0) }
        next = got.to
        return true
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

    private func printOut() async {
        let mine = visit
        while mine == visit, !waiting.isEmpty {
            show(max(1, speed / Self.ticks))
            try? await Task.sleep(for: .seconds(1) / Self.ticks)
        }
        if mine == visit { pump = nil }
    }

    private func show(_ n: Int) {
        let out = waiting.prefix(n)
        waiting.removeFirst(out.count)
        rows += out
        printed += out.filter { $0.kind == .log }.count
        if rows.count > Self.keep { rows.removeFirst(rows.count - Self.keep) }
    }
}
