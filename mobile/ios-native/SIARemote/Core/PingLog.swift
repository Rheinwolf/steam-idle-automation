import Foundation

/// One measured round trip. `ms` nil = no answer; `problem` = why the mailbox did not help.
struct PingShot: Equatable, Identifiable {
    var id = UUID()
    var ms: Double?
    var reach: Reach?
    var problem = ""
}

/// The round trips since the PC was opened (v4.6.8), oldest first. Same rules as `Pings.kt` of the Android app.
struct PingLog: Equatable {
    static let keep = 30
    private(set) var shots: [PingShot] = []
    /// How many of the last shots belong to the last press of the button.
    private(set) var run = 0

    /// What the PC measured on the last press (PC → phone → PC, v4.7.2), nil = nothing.
    var down: Double?

    mutating func begin() { run = 0; down = nil }
    mutating func add(_ s: PingShot) { shots = (shots + [s]).suffix(Self.keep); run += 1 }

    /// What the last press gave: the average, nil when the PC did not answer.
    var result: Double? {
        guard run > 0, shots.last?.ms != nil else { return nil }
        return Self.average(shots.suffix(run).compactMap(\.ms))
    }

    var times: [Double] { shots.compactMap(\.ms) }
    var best: Double? { times.min() }
    var slowest: Double? { times.max() }
    var mean: Double? { Self.average(times) }

    static func average(_ v: [Double]) -> Double? { v.isEmpty ? nil : v.reduce(0, +) / Double(v.count) }

    /// The remark under the result: text `ping_j1` (very quick) to `ping_j6` (very slow).
    static func remark(_ ms: Double) -> Int { 1 + [30, 100, 250, 600, 1500].filter { ms >= $0 }.count }
}
