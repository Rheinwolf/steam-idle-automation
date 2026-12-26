import Foundation

/// The total playtime with up to 20 decimals (v5.1.4): the same rules as rank_digits.py of the PC program.
/// Whole nanoseconds, because a Double carries about eleven decimals only. No clock measures ps, fs and as: they are pure show.
enum RankDigits {
    static let most = 20, plain = 3, hour = 3_600_000_000_000
    private static let units = ["ms", "µs", "ns", "ps", "fs", "as"]

    /// The start is rounded to microseconds: finer, a Double only has noise.
    static func nanoseconds(_ hours: Double, running: Int = 0, seconds: Double = 0) -> Int {
        let start = min(9e15, max(0, (hours * 3_600_000_000).rounded()))
        return Int(start) * 1000 + min(1000, max(0, running)) * Int((min(86_400, max(0, seconds)) * 1_000_000_000).rounded())
    }

    /// How many units below a second belong to so many decimals: 4 to 6 end at ms ... 19 and 20 at as.
    static func groups(_ decimals: Int) -> Int { max(0, min((decimals - 1) / 3, units.count)) }

    static func split(_ ns: Int, _ decimals: Int, show: () -> Int) -> (hours: Int, clock: String, small: String) {
        let rest = ns % hour, n = groups(decimals)
        var values = [rest / 1_000_000 % 1000, rest / 1000 % 1000, rest % 1000]
        while values.count < n { values.append(show()) }
        let small = zip(values.prefix(n), units).map { pad($0, 3) + " " + $1 }.joined(separator: " · ")
        return (ns / hour, "\(pad(rest / 60_000_000_000, 2)) min · \(pad(rest / 1_000_000_000 % 60, 2)) s", small)
    }

    /// The decimals of the hours, digit by digit and never rounded up.
    static func fraction(_ ns: Int, _ decimals: Int) -> String {
        var rest = ns % hour, out = ""
        for _ in 0..<max(0, decimals) { out += String(rest * 10 / hour); rest = rest * 10 % hour }
        return out
    }

    private static func pad(_ n: Int, _ width: Int) -> String {
        let s = String(n)
        return String(repeating: "0", count: max(0, width - s.count)) + s
    }
}

func fmtHours2(_ hours: Double, _ decimals: Int = 2) -> String { hours.formatted(.number.precision(.fractionLength(decimals))) + " h" }
