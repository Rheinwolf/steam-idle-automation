import Foundation

/// A game the PC thinks of; `state`: `running`, `done`, `excluded` or nothing.
struct VoiceGame: Equatable {
    var appid: Int, name: String, state: String
    init(_ j: JSON) { appid = J.i(j["appid"]); name = J.s(j["name"]); state = J.s(j["state"]) }
}

/// Something that can be done with a tap: a command for the PC (`action`) or the page of a `game` (no action).
struct VoiceOrder {
    var title: String, action: String, extra: JSON = [:], game: VoiceGame? = nil, note = ""
    /// Unlocking cannot be undone, so it never runs without a tap on its own button.
    var careful: Bool { action == "achievements_start" }
}

/// What the PC understood (v3.1.1): the phone shows it before anything happens. The same rules as in `core/Voice.kt`.
struct Heard {
    var text = "", kind = ""
    /// The PC has no doubt what is meant.
    var sure = false
    private var games: [VoiceGame] = [], part = "", value = 0

    init(_ j: JSON) {
        text = J.s(j["heard"]); kind = J.s(j["kind"]); sure = J.b(j["sure"])
        games = ((j["games"] as? [JSON]) ?? []).map(VoiceGame.init); part = J.s(j["part"]); value = J.i(j["value"])
    }

    /// What would happen; nil: nothing, because it was a question or not understood. Needs the `status` to say that something already runs.
    func order(_ status: Status?) -> VoiceOrder? {
        switch kind {
        case "game_start", "game_stop", "open": return games.first.map { with($0, kind) }
        case "start", "stop":
            let on = kind == "start"
            let running = part == "playtime" ? status?.playtime.running : part == "achievements" ? status?.achievements.running : status?.free.running
            return VoiceOrder(title: t(on ? "in_start_sum" : "in_stop_sum", t("sec_\(part)")), action: "\(part)_\(kind)",
                              extra: on && part == "achievements" ? ["confirm": true] : [:], note: running == on ? t(on ? "vo_running" : "vo_idle") : "")
        case "stop_all": return VoiceOrder(title: t("in_stop_all"), action: "stop_all")
        case "slots": return VoiceOrder(title: t("vo_slots", value), action: "set_playtime_slots", extra: ["value": value])
        case "reload": return VoiceOrder(title: t("reload_library"), action: "library_reload")
        default: return nil
        }
    }

    /// Other games it could have been. A game may also be called like a command.
    var others: [VoiceOrder] {
        switch kind {
        case "game_start", "game_stop", "open": return games.dropFirst().map { with($0, kind) }
        case "start": return games.map { with($0, "game_start") }
        case "stop", "stop_all": return games.map { with($0, "game_stop") }
        default: return []
        }
    }

    private func with(_ g: VoiceGame, _ kind: String) -> VoiceOrder {
        if kind == "open" { return VoiceOrder(title: t("vo_open", g.name), action: "", game: g) }
        let on = kind == "game_start"
        var note = ""
        if on { note = g.state == "running" ? t("vo_running") : g.state == "excluded" ? t("vo_excluded") : "" } else if g.state != "running" { note = t("vo_idle") }
        return VoiceOrder(title: t(on ? "in_start_sum" : "in_stop_sum", g.name), action: "game_toggle",
                          extra: ["appid": g.appid, "want": on ? "start" : "stop"], game: g, note: note)
    }
}

enum Voice {
    /// The languages of the app and how the speech recognition calls them.
    static let languages: [(app: String, speech: String)] = [
        ("en", "en-US"), ("de", "de-DE"), ("fr", "fr-FR"), ("es", "es-ES"), ("it", "it-IT"), ("pt-BR", "pt-BR"), ("nl", "nl-NL"), ("pl", "pl-PL"), ("ru", "ru-RU"),
        ("uk", "uk-UA"), ("tr", "tr-TR"), ("ja", "ja-JP"), ("zh-CN", "zh-CN"), ("zh-TW", "zh-TW"), ("ko", "ko-KR"), ("ar", "ar-SA"), ("hi", "hi-IN"),
        ("id", "id-ID"), ("vi", "vi-VN"), ("th", "th-TH"), ("bn", "bn-BD"), ("ur", "ur-PK"), ("es-419", "es-MX"), ("pt-PT", "pt-PT"), ("ms", "ms-MY"), ("cs", "cs-CZ"), ("hu", "hu-HU"), ("ro", "ro-RO"), ("sv", "sv-SE"), ("el", "el-GR"), ("bg", "bg-BG"), ("da", "da-DK"), ("fi", "fi-FI"), ("nb", "nb-NO"), ("hr", "hr-HR"), ("sk", "sk-SK"), ("lt", "lt-LT"), ("sl", "sl-SI"), ("lv", "lv-LV"), ("et", "et-EE"), ("ga", "ga-IE"),
    ]
    /// When a command runs: `always` after a tap, `soon` by itself after `wait` seconds, `unsure` at once unless the PC has doubts.
    static let asks = ["always", "soon", "unsure"]
    static let seconds = 3

    static func language(_ p: AppPrefs) -> String { languages.contains { $0.app == p.voiceLang } ? p.voiceLang : L10n.language }
    /// With the country of the phone, if it speaks this language: `de-AT` stays Austrian.
    static func spoken(_ p: AppPrefs, phone: String = Locale.preferredLanguages.first ?? "") -> String {
        let lang = L10n.parent(language(p)), parts = phone.split(separator: "-")
        if parts.count == 2, parts[1].count == 2, parts[0] == lang || lang == "es-419" && L10n.pick([phone]) == lang { return phone }
        return languages.first { $0.app == lang }?.speech ?? "en-US"
    }
    static func name(_ lang: String) -> String {
        let l = Locale(identifier: lang)
        return (l.localizedString(forIdentifier: lang) ?? lang).capitalized(with: l)
    }

    /// Whether the order runs by itself, and after how many seconds; nil: only with a tap.
    static func wait(_ p: AppPrefs, _ heard: Heard, _ order: VoiceOrder) -> Int? {
        guard heard.sure, !order.careful, order.note.isEmpty else { return nil }
        return p.voiceAsk == "soon" ? seconds : p.voiceAsk == "unsure" ? 0 : nil
    }

    /// How far the PC is, in one sentence.
    static func sentence(_ name: String, _ s: Status) -> String {
        let pt = s.playtime
        var parts = [t("lv_sentence", name, Int((pt.progress * 100).rounded(.down)), pt.done, pt.total)]
        if pt.running, !pt.eta.isEmpty, pt.eta != "–" { parts.append(t("lv_left", pt.eta)) }
        if !pt.running && !s.achievements.running && !s.free.running { parts.append(t("lv_nothing")) }
        return parts.joined(separator: " ")
    }

    /// Sentences to begin with, with games of this PC: the first one runs, if any does.
    static func examples(_ games: [String]) -> [String] {
        var all = [t("vo_ex_all"), t("vo_ex_part"), t("vo_ex_slots")]
        if let game = games.first, let other = games.last { all = [t("vo_ex_start", other), t("vo_ex_stop", game)] + all + [t("vo_ex_open", game)] }
        return all + [t("vo_ex_status")]
    }
}
