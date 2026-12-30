import Foundation

/// Texts in the phone's language: the same tables (`mobile/shared/strings/<lang>.tsv`)
/// as the Android app, read at start. English is the fallback for a missing text.
/// Placeholders like on the PC: `%1$s`, `%2$d`; `%%` is a literal percent sign.
enum L10n {
    static let languages = ["ar", "bn", "de", "en", "es", "fr", "hi", "id", "it", "ja", "ko", "nl", "pl", "pt-BR", "ru", "th", "tr", "uk", "ur", "vi", "zh-CN", "zh-TW"]
    private(set) static var language = "en"
    private static var tables: [String: [String: String]] = [:]
    private static let lock = NSLock()

    /// Picks the language from the phone's preferred languages (or [preferred] in tests).
    static func setUp(preferred: [String] = Locale.preferredLanguages, bundle: Bundle = .main) {
        lock.lock(); defer { lock.unlock() }
        language = pick(preferred)
        tables["en"] = load("en", bundle: bundle)
        if language != "en" { tables[language] = load(language, bundle: bundle) }
    }

    static func pick(_ preferred: [String]) -> String {
        for raw in preferred {
            let parts = raw.replacingOccurrences(of: "_", with: "-").split(separator: "-").map(String.init)
            guard let lang = parts.first?.lowercased() else { continue }
            if lang == "pt" { return "pt-BR" }
            if lang == "zh" {
                let rest = parts.dropFirst().map { $0.lowercased() }
                let traditional = rest.contains("hant") || rest.contains("tw") || rest.contains("hk") || rest.contains("mo")
                return traditional ? "zh-TW" : "zh-CN"
            }
            if languages.contains(lang) { return lang }
        }
        return "en"
    }

    static func load(_ lang: String, bundle: Bundle) -> [String: String] {
        let url = bundle.url(forResource: lang, withExtension: "tsv", subdirectory: "strings")
            ?? bundle.url(forResource: lang, withExtension: "tsv")
        guard let url, let text = try? String(contentsOf: url, encoding: .utf8) else { return [:] }
        return parse(text)
    }

    static func parse(_ text: String) -> [String: String] {
        var out: [String: String] = [:]
        for line in text.split(separator: "\n", omittingEmptySubsequences: true) {
            if line.hasPrefix("#") { continue }
            guard let tab = line.firstIndex(of: "\t") else { continue }
            let key = line[..<tab].trimmingCharacters(in: .whitespaces)
            let value = line[line.index(after: tab)...].trimmingCharacters(in: .whitespacesAndNewlines)
            if !key.isEmpty { out[key] = value }
        }
        return out
    }

    static func text(_ key: String) -> String {
        lock.lock(); defer { lock.unlock() }
        return tables[language]?[key] ?? tables["en"]?[key] ?? key
    }

    /// Fills `%1$s` / `%1$d` (and the short `%s` / `%d`) with [args].
    static func format(_ text: String, _ args: [Any]) -> String {
        var out = ""
        var next = 0
        var i = text.startIndex
        while i < text.endIndex {
            let c = text[i]
            guard c == "%" else { out.append(c); i = text.index(after: i); continue }
            var j = text.index(after: i)
            var digits = ""
            while j < text.endIndex, text[j].isNumber { digits.append(text[j]); j = text.index(after: j) }
            var explicit: Int? = nil
            if !digits.isEmpty, j < text.endIndex, text[j] == "$" {
                explicit = Int(digits); j = text.index(after: j)
            } else if !digits.isEmpty {
                out.append(c); i = text.index(after: i); continue
            }
            guard j < text.endIndex else { out.append(c); i = text.index(after: i); continue }
            let kind = text[j]
            if kind == "%" && explicit == nil { out.append("%"); i = text.index(after: j); continue }
            if kind == "s" || kind == "d" {
                let idx = explicit.map { $0 - 1 } ?? { defer { next += 1 }; return next }()
                if idx >= 0 && idx < args.count { out += "\(args[idx])" } else { out += String(text[i...j]) }
                i = text.index(after: j)
                continue
            }
            out.append(c); i = text.index(after: i)
        }
        return out
    }
}

/// `t("start")`, `t("lib_titles", 1532)`.
func t(_ key: String, _ args: Any...) -> String {
    let s = L10n.text(key)
    return args.isEmpty ? L10n.format(s, []) : L10n.format(s, args)
}
