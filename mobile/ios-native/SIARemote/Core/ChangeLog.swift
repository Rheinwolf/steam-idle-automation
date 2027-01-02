import Foundation

/// One version. `parts`: which program and its Markdown text.
struct LogEntry: Equatable, Identifiable {
    struct Part: Equatable { var kind: String; var text: String }
    var version: String
    var date = ""
    var parts: [Part] = []
    var id: String { version }
}

/// The change log inside the app (v2.2.6), in the language of the phone. The texts lie translated in the
/// repository; they are read from there and kept on this phone. Same rules as `changelog.py` and `ChangeLog.kt`,
/// checked against the same `tests/fixtures/shared/changelog.json`.
enum ChangeLog {
    static let shared = "shared", own = "mobile"
    static let kinds = ["shared", "python", "flutter", "mobile"]
    private static let files = ["shared": "CHANGELOG.md", "python": "CHANGELOG-Python.md",
                                "flutter": "CHANGELOG-Flutter.md", "mobile": "CHANGELOG-Mobile.md"]

    /// Who a part concerns, "" = says nothing. Same rules as `title` in `src/steam_idle/changelog.py`.
    static func title(_ kind: String, _ version: String) -> String {
        let desktop = t("app_desktop"), phone = t("app_phone")
        switch kind {
        case "python": return "🖥️ \(desktop)"
        case "flutter": return "🎯 \(desktop) (Flutter)"
        case "mobile": return "📱 \(phone)"
        default: return isNewer(version, "2.2.8") ? "✨ \(desktop) + \(phone)" : ""
        }
    }

    static func path(_ kind: String, _ language: String) -> String {
        let file = files[kind] ?? "CHANGELOG.md"
        return language == "en" ? (kind == shared ? "" : "docs/") + file : "docs/i18n/\(language)/\(file)"
    }

    // MARK: - versions

    static func numbers(_ version: String) -> [Int] { version.split(separator: ".").map { Int($0) ?? 0 } }
    static func isNewer(_ a: String, _ b: String) -> Bool { numbers(b).lexicographicallyPrecedes(numbers(a)) }

    // MARK: - read

    /// `version -> (date, text)` of one change log.
    static func parse(_ text: String) -> [String: (date: String, text: String)] {
        var out: [String: (date: String, text: String)] = [:]
        var version = "", date = "", lines: [Substring] = []
        func close() {
            guard !version.isEmpty, out[version] == nil else { return }
            out[version] = (date, lines.joined(separator: "\n").trimmingCharacters(in: .whitespacesAndNewlines))
        }
        for line in text.split(separator: "\n", omittingEmptySubsequences: false) {
            guard line.hasPrefix("## ["), let head = line.wholeMatch(of: #/## \[(\d{1,9}\.\d{1,9}\.\d{1,9})\](.*)/#) else { lines.append(line); continue }
            close()
            version = String(head.1)
            date = head.2.firstMatch(of: #/\d{4}-\d{2}-\d{2}/#).map { String($0.0) } ?? ""
            lines = []
        }
        close()
        return out
    }

    /// Without the sentence that only points to the shared log and, unless wanted, without the test lines.
    static func tidy(_ text: String, tests: Bool) -> String {
        text.split(separator: "\n", omittingEmptySubsequences: false).filter { line in
            let pointer = line.contains("CHANGELOG.md)") && !(line.first.map { "-# ".contains($0) } ?? false)
            return !pointer && (tests || !line.hasPrefix("- **") || line.prefixMatch(of: #/- \*\*[^*]{1,30}\*\*\s*[:：]?\s*\+\d/#) == nil)
        }
        .joined(separator: "\n").trimmingCharacters(in: .whitespacesAndNewlines)
        .replacing(#/\[([^\]]+)\]\(([^)\s]+)\)/#) { $0.2.hasPrefix("https://") ? String($0.0) : String($0.1) }
    }

    /// All versions up to `upto` (nil = all), newest first. A version that only changed another program stays, without text.
    static func build(_ texts: [String: String], upto: String? = nil, own: String = own, others: Bool = false, tests: Bool = false) -> [LogEntry] {
        let logs = kinds.map { ($0, parse(texts[$0] ?? "")) }
        let shown = [shared, own] + (others ? kinds.filter { $0 != shared && $0 != own } : [])
        let versions = Set(logs.flatMap { $0.1.keys }).filter { v in upto.map { !isNewer(v, $0) } ?? true }
        return versions.sorted(by: isNewer).map { v in
            LogEntry(version: v, date: logs.lazy.compactMap { $0.1[v]?.date }.first { !$0.isEmpty } ?? "",
                     parts: shown.compactMap { kind in
                         let text = tidy(logs.first { $0.0 == kind }?.1[v]?.text ?? "", tests: tests)
                         return text.isEmpty ? nil : LogEntry.Part(kind: kind, text: text)
                     })
        }
    }

    /// Every word of the search is somewhere in this version.
    static func matches(_ e: LogEntry, _ words: String) -> Bool {
        let text = ([e.version, e.date] + e.parts.map(\.text)).joined(separator: " ").lowercased()
        return words.lowercased().split(whereSeparator: \.isWhitespace).allSatisfy { text.contains($0) }
    }

    /// What a version brings, in one line: its headings without the "Added –" in front, else the first thing that stands there.
    static func gist(_ text: String) -> String {
        func plain(_ line: Line) -> String { line.spans.map(\.text).joined().trimmingCharacters(in: .whitespaces) }
        let all = lines(tidy(text, tests: false))
        let heads = all.filter { $0.kind == "h3" }.compactMap { line -> String? in
            let head = plain(line)
            guard let dash = head.range(of: " – ") else { return nil }
            let rest = head[dash.upperBound...].trimmingCharacters(in: .whitespaces)
            return rest.isEmpty ? nil : rest
        }
        let one = heads.isEmpty ? all.first { $0.kind == "li" || $0.kind == "p" }.map(plain) ?? "" : heads.joined(separator: " · ")
        return one.count <= 160 ? one : one.prefix(159).trimmingCharacters(in: .whitespaces) + "…"
    }

    // MARK: - show

    struct Span: Equatable { var text: String; var style: String }
    struct Line: Equatable { var kind: String; var spans: [Span] }

    /// Markdown as lines: `h2`…`h4` heading, `li` item, `p` text; styles of the pieces: "", `b`, `code`, `i`.
    static func lines(_ text: String) -> [Line] {
        text.split(separator: "\n").compactMap { raw in
            let line = String(raw).replacing(#/\[([^\]]+)\]\(([^)\s]+)\)/#) { String($0.1) }
            guard !line.allSatisfy(\.isWhitespace) else { return nil }
            var kind = "p", body = line.trimmingCharacters(in: .whitespaces)
            if let head = body.wholeMatch(of: #/(#{1,6}) +(.*)/#), line.hasPrefix("#") {
                kind = "h\(min(4, max(2, head.1.count)))"; body = String(head.2)
            } else if let item = body.wholeMatch(of: #/[-*] +(.*)/#) {
                kind = "li"; body = String(item.1)
            }
            var spans: [Span] = [], pos = body.startIndex
            for m in body.matches(of: #/\*\*(.+?)\*\*|`([^`]+)`|\*([^*\s][^*]*)\*/#) {
                if m.range.lowerBound > pos { spans.append(Span(text: String(body[pos..<m.range.lowerBound]), style: "")) }
                if let b = m.1 { spans.append(Span(text: String(b), style: "b")) }
                else if let c = m.2 { spans.append(Span(text: String(c), style: "code")) }
                else if let i = m.3 { spans.append(Span(text: String(i), style: "i")) }
                pos = m.range.upperBound
            }
            if pos < body.endIndex { spans.append(Span(text: String(body[pos...]), style: "")) }
            return Line(kind: kind, spans: spans)
        }
    }
}

/// A newer version with a file for the iPhone (v2.5.2). iOS does not let an app that came from a computer replace itself,
/// so the app only says so and leads to the file.
struct PhoneRelease: Codable, Equatable {
    var version: String
    var url: URL

    /// Only a finished release counts, and only one that has the file already: it is added some time after the others.
    static func newest(_ releases: [JSON], own: String) -> PhoneRelease? {
        releases.compactMap { r -> PhoneRelease? in
            let version = J.s(r["tag_name"]).replacing(#/^v/#, with: "")
            guard version.wholeMatch(of: #/\d{1,9}\.\d{1,9}\.\d{1,9}/#) != nil, ChangeLog.isNewer(version, own),
                  !J.b(r["prerelease"], false), !J.b(r["draft"], false),
                  let file = J.ml(r["assets"]).first(where: { J.s($0["name"]) == "SteamIdleAutomation-v\(version)-iOS-unsigned.ipa" }),
                  let url = URL(string: J.s(file["browser_download_url"])), url.scheme == "https", url.host == "github.com" else { return nil }
            return PhoneRelease(version: version, url: url)
        }
        .max { ChangeLog.isNewer($1.version, $0.version) }
    }

    /// TestFlight and AltStore bring updates themselves; only an app signed with one's own Apple ID carries this file.
    static var byHand: Bool {
        #if targetEnvironment(simulator)
        true
        #else
        Bundle.main.url(forResource: "embedded", withExtension: "mobileprovision") != nil
        #endif
    }
}

/// What lies on this phone: the files by path, their ETags and which versions are not finished yet.
struct LogCache: Codable, Equatable {
    var files: [String: String] = [:]
    var tags: [String: String] = [:]
    var unfinished: [String] = []
    var newest: PhoneRelease?
    /// When GitHub was asked for the releases, in seconds since 1970.
    var looked: Double?

    /// The texts to show in `language`, English where there is no translation.
    func texts(_ language: String) -> (texts: [String: String], english: Bool) {
        var out: [String: String] = [:], english = false
        for kind in ChangeLog.kinds {
            if let t = files[ChangeLog.path(kind, language)], !t.isEmpty { out[kind] = t }
            else if let t = files[ChangeLog.path(kind, "en")], !t.isEmpty { out[kind] = t; english = true }
        }
        return (out, english)
    }
}

/// Fetches the change log from GitHub. Nothing about the user or the PC is sent along.
struct LogLoader {
    typealias Answer = (code: Int, tag: String, body: Data)
    var file: URL? = try? FileManager.default.url(for: .applicationSupportDirectory, in: .userDomainMask, appropriateFor: nil, create: true)
        .appendingPathComponent("changelog.json")
    var fetch: (_ url: String, _ tag: String) async throws -> Answer = LogLoader.web

    private static let repo = "Rheinwolf/steam-idle-automation"
    private static let maxBytes = 4 << 20

    func stored() -> LogCache {
        file.flatMap { try? Data(contentsOf: $0) }.flatMap { try? JSONDecoder().decode(LogCache.self, from: $0) } ?? LogCache()
    }

    /// The newest texts. `offline`: at least one file could not be fetched; what was there stays.
    func load(_ language: String, others: Bool) async -> (cache: LogCache, offline: Bool) {
        var cache = stored(), offline = false
        for kind in ChangeLog.kinds where others || kind == ChangeLog.shared || kind == ChangeLog.own {
            var paths = [ChangeLog.path(kind, language), ChangeLog.path(kind, "en")]
            if paths[0] == paths[1] { paths.removeLast() }
            for path in paths {
                do {
                    let got = try await fetch("https://raw.githubusercontent.com/\(Self.repo)/main/\(path)", cache.files[path] == nil ? "" : cache.tags[path] ?? "")
                    if got.code == 200, got.body.count <= Self.maxBytes, let text = String(data: got.body, encoding: .utf8) {
                        cache.files[path] = text; cache.tags[path] = got.tag
                    } else if got.code == 404 {
                        cache.files[path] = nil; cache.tags[path] = nil
                        continue // no translation: the English one
                    } else if got.code != 304 { offline = true }
                } catch { offline = true }
                break
            }
        }
        // A "pre-release" on GitHub is still being built. Without an answer the marks stay as they were.
        if !offline { await releases(&cache) }
        keep(cache)
        return (cache, offline)
    }

    /// The newest version for this phone; asks GitHub at most every six hours.
    func newest(now: Date = Date()) async -> PhoneRelease? {
        var cache = stored()
        if now.timeIntervalSince1970 - (cache.looked ?? 0) > 6 * 3600 {
            await releases(&cache, now: now)
            keep(cache)
        }
        return cache.newest.flatMap { ChangeLog.isNewer($0.version, AppInfo.version) ? $0 : nil }
    }

    private func keep(_ cache: LogCache) {
        if let file, let data = try? JSONEncoder().encode(cache) { try? data.write(to: file, options: .atomic) }
    }

    private func releases(_ cache: inout LogCache, now: Date = Date()) async {
        guard let got = try? await fetch("https://api.github.com/repos/\(Self.repo)/releases?per_page=20", ""), got.code == 200,
              let list = (try? JSONSerialization.jsonObject(with: got.body)) as? [JSON] else { return }
        cache.unfinished = list.filter { J.b($0["prerelease"], false) }.map { J.s($0["tag_name"]).replacing(#/^v/#, with: "") }
        cache.newest = PhoneRelease.newest(list, own: AppInfo.version)
        cache.looked = now.timeIntervalSince1970
    }

    private static func web(_ url: String, _ tag: String) async throws -> Answer {
        guard let target = URL(string: url) else { throw URLError(.badURL) }
        let cfg = URLSessionConfiguration.ephemeral
        cfg.timeoutIntervalForRequest = 12
        cfg.timeoutIntervalForResource = 30
        let session = URLSession(configuration: cfg)
        defer { session.finishTasksAndInvalidate() }
        var req = URLRequest(url: target)
        if !tag.isEmpty { req.setValue(tag, forHTTPHeaderField: "If-None-Match") }
        let (data, resp) = try await session.data(for: req)
        let http = resp as? HTTPURLResponse
        return (http?.statusCode ?? 0, http?.value(forHTTPHeaderField: "ETag") ?? "", data)
    }
}
