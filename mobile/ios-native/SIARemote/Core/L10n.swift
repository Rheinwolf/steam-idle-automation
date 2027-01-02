import Foundation

/// Texts in the phone's language: the same tables (`mobile/shared/strings/<lang>.tsv`)
/// as the Android app, read at start. English is the fallback for a missing text.
/// Placeholders like on the PC: `%1$s`, `%2$d`; `%%` is a literal percent sign.
enum L10n {
    static let languages = ["ar", "bg", "bn", "cs", "da", "de", "el", "en", "es", "es-419", "et", "fi", "fr", "ga", "hi", "hr", "hu", "id", "it", "ja", "ko", "lt", "lv", "ms", "nb", "nl", "pl", "pt-BR", "pt-PT", "ro", "ru", "sk", "sl", "sv", "th", "tr", "uk", "ur", "vi", "zh-CN", "zh-TW"]
    /// Where Portuguese is the one of Portugal.
    private static let portugal: Set = ["AO", "CH", "CV", "FR", "GQ", "GW", "LU", "MO", "MZ", "PT", "ST", "TL"]
    /// Where Spanish is the one of Latin America.
    private static let latin: Set = ["419", "AR", "BO", "BR", "BZ", "CL", "CO", "CR", "CU", "DO", "EC", "GT", "HN", "MX", "NI", "PA", "PE", "PR", "PY", "SV", "US", "UY", "VE"]
    /// Dialects (v3.6.9) by code: the language each belongs to, which fills its gaps, and its name in itself. The iPhone does not know
    /// them and never suggests one: they have a list of their own in the settings.
    private(set) static var dialects: [(code: String, of: String, name: String)] = []
    private(set) static var language = "en"
    /// What a dialect belongs to, else the language itself: for numbers, dates and the speech recognition.
    static var known: String { parent(language) }
    static func parent(_ lang: String) -> String { dialects.first { $0.code == lang }?.of ?? lang }
    /// The dialect that was picked in the settings, "" = the language of the phone. The widgets hear of it through `WidgetShare`.
    static var dialect: String {
        get { UserDefaults.standard.string(forKey: "dialect") ?? "" }
        set { UserDefaults.standard.set(newValue, forKey: "dialect"); setUp() }
    }
    private static var tables: [String: [String: String]] = [:]
    private static let lock = NSLock()

    /// Picks the language from the phone's preferred languages (or [preferred] in tests).
    static func setUp(preferred: [String] = Locale.preferredLanguages, dialect: String? = nil, bundle: Bundle = .main) {
        let wish = dialect ?? Self.dialect
        lock.lock(); defer { lock.unlock() }
        dialects = loadDialects(bundle)
        language = dialects.contains { $0.code == wish } ? wish : pick(preferred)
        for lang in Set(["en", parent(language), language]) { tables[lang] = load(lang, bundle: bundle) }
    }

    private static func loadDialects(_ bundle: Bundle) -> [(code: String, of: String, name: String)] {
        let url = bundle.url(forResource: "dialects", withExtension: "txt", subdirectory: "strings") ?? bundle.url(forResource: "dialects", withExtension: "txt")
        guard let url, let text = try? String(contentsOf: url, encoding: .utf8) else { return [] }
        return text.split(separator: "\n").compactMap { line in
            let part = line.split(separator: "\t").map(String.init)
            return part.count == 3 ? (part[0], part[1], part[2]) : nil
        }
    }

    static func pick(_ preferred: [String]) -> String {
        for raw in preferred {
            let parts = raw.replacingOccurrences(of: "_", with: "-").split(separator: "-").map(String.init)
            guard let lang = parts.first?.lowercased() else { continue }
            if lang == "pt" { return parts.dropFirst().contains { portugal.contains($0.uppercased()) } ? "pt-PT" : "pt-BR" }
            if lang == "es" { return parts.dropFirst().contains { latin.contains($0.uppercased()) } ? "es-419" : "es" }
            if lang == "zh" {
                let rest = parts.dropFirst().map { $0.lowercased() }
                let traditional = rest.contains("hant") || rest.contains("tw") || rest.contains("hk") || rest.contains("mo")
                return traditional ? "zh-TW" : "zh-CN"
            }
            if languages.contains(lang) { return lang }
            if parent(lang) != lang { return parent(lang) }    // a phone in a dialect gets the language it belongs to, not English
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
        return tables[language]?[key] ?? tables[parent(language)]?[key] ?? tables["en"]?[key] ?? key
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
