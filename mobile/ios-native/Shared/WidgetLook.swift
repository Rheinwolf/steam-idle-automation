import AppIntents
import CoreGraphics
import Foundation

enum WidgetArea: String, AppEnum {
    case playtime, achievements, free, all
    static let typeDisplayRepresentation = TypeDisplayRepresentation(name: LocalizedStringResource("in_part", defaultValue: "Area"))
    static let caseDisplayRepresentations: [WidgetArea: DisplayRepresentation] = [
        .playtime: DisplayRepresentation(title: LocalizedStringResource("sec_playtime", defaultValue: "Playtime")),
        .achievements: DisplayRepresentation(title: LocalizedStringResource("sec_achievements", defaultValue: "Achievements")),
        .free: DisplayRepresentation(title: LocalizedStringResource("sec_free", defaultValue: "Free packages")),
        .all: DisplayRepresentation(title: LocalizedStringResource("wg_all", defaultValue: "Everything at a glance")),
    ]
    /// The area whose numbers are the big ones.
    var main: Part { Part(rawValue: rawValue) ?? .playtime }
}

enum WidgetScheme: String, AppEnum {
    case system, light, dark
    static let typeDisplayRepresentation = TypeDisplayRepresentation(name: LocalizedStringResource("ios_scheme", defaultValue: "Appearance"))
    static let caseDisplayRepresentations: [WidgetScheme: DisplayRepresentation] = [
        .system: DisplayRepresentation(title: LocalizedStringResource("ios_scheme_system", defaultValue: "Like the iPhone")),
        .light: DisplayRepresentation(title: LocalizedStringResource("ios_scheme_light", defaultValue: "Light")),
        .dark: DisplayRepresentation(title: LocalizedStringResource("ios_scheme_dark", defaultValue: "Dark")),
    ]
}

enum WidgetAccent: String, AppEnum {
    case app, steam, purple, green, orange, pink, teal
    static let typeDisplayRepresentation = TypeDisplayRepresentation(name: LocalizedStringResource("ios_accent", defaultValue: "Accent colour"))
    static let caseDisplayRepresentations: [WidgetAccent: DisplayRepresentation] = [
        .app: DisplayRepresentation(title: LocalizedStringResource("wi_like_app", defaultValue: "Like the app")),
        .steam: DisplayRepresentation(title: LocalizedStringResource("ios_acc_steam", defaultValue: "Steam blue")),
        .purple: DisplayRepresentation(title: LocalizedStringResource("ios_acc_purple", defaultValue: "Purple")),
        .green: DisplayRepresentation(title: LocalizedStringResource("ios_acc_green", defaultValue: "Green")),
        .orange: DisplayRepresentation(title: LocalizedStringResource("ios_acc_orange", defaultValue: "Orange")),
        .pink: DisplayRepresentation(title: LocalizedStringResource("ios_acc_pink", defaultValue: "Pink")),
        .teal: DisplayRepresentation(title: LocalizedStringResource("ios_acc_teal", defaultValue: "Teal")),
    ]
}

enum WidgetOrder: String, AppEnum {
    case soon, far, pc
    static let typeDisplayRepresentation = TypeDisplayRepresentation(name: LocalizedStringResource("wg_order", defaultValue: "Order of the games"))
    static let caseDisplayRepresentations: [WidgetOrder: DisplayRepresentation] = [
        .soon: DisplayRepresentation(title: LocalizedStringResource("wg_order_soon", defaultValue: "Nearly finished first")),
        .far: DisplayRepresentation(title: LocalizedStringResource("wg_order_far", defaultValue: "Least progress first")),
        .pc: DisplayRepresentation(title: LocalizedStringResource("wg_order_pc", defaultValue: "As on the PC")),
    ]
}

enum WidgetValue: String, AppEnum {
    case share, hours, left
    static let typeDisplayRepresentation = TypeDisplayRepresentation(name: LocalizedStringResource("wg_value", defaultValue: "Number beside each game"))
    static let caseDisplayRepresentations: [WidgetValue: DisplayRepresentation] = [
        .share: DisplayRepresentation(title: LocalizedStringResource("wg_value_share", defaultValue: "Percent")),
        .hours: DisplayRepresentation(title: LocalizedStringResource("wg_value_hours", defaultValue: "Hours and goal")),
        .left: DisplayRepresentation(title: LocalizedStringResource("wg_value_left", defaultValue: "Hours left")),
    ]
}

enum WidgetPace: String, AppEnum {
    case m15, m30, m60, m180, m360, never
    static let typeDisplayRepresentation = TypeDisplayRepresentation(name: LocalizedStringResource("wg_every", defaultValue: "Fetch new numbers"))
    static let caseDisplayRepresentations: [WidgetPace: DisplayRepresentation] = [
        .m15: "15 min", .m30: "30 min", .m60: "1 h", .m180: "3 h", .m360: "6 h",
        .never: DisplayRepresentation(title: LocalizedStringResource("wg_never", defaultValue: "Only by tapping")),
    ]
    /// 0 = never by itself.
    var minutes: Int { Int(rawValue.dropFirst()) ?? 0 }
}

enum WidgetTap: String, AppEnum {
    case page, home
    static let typeDisplayRepresentation = TypeDisplayRepresentation(name: LocalizedStringResource("wg_tap", defaultValue: "A tap opens"))
    static let caseDisplayRepresentations: [WidgetTap: DisplayRepresentation] = [
        .page: DisplayRepresentation(title: LocalizedStringResource("wg_tap_page", defaultValue: "The matching page")),
        .home: DisplayRepresentation(title: LocalizedStringResource("wg_tap_home", defaultValue: "The start page")),
    ]
}

/// How one widget looks and what it shows. Every widget on the home screen has its own.
struct WidgetLook: Equatable {
    var part = WidgetArea.playtime
    var covers = true, button = true
    var scheme = WidgetScheme.system, accent = WidgetAccent.app
    /// Size of the writing in percent.
    var size = 100
    /// At most so many games, 0 = none.
    var games = 8
    var order = WidgetOrder.soon, value = WidgetValue.share
    /// The covers fill with colour as far as the game has come.
    var fill = true
    var name = true, eta = true, time = true, refresh = true
    var tap = WidgetTap.page

    /// The games of this area in the wanted order, all of them.
    func pick(_ n: WidgetNews) -> [WidgetNews.Row] {
        let mine = part == .all || part == .free ? [] : n.rows.filter { $0.mode == part.rawValue }
        // equally far ones stay as the PC lists them
        let numbered = Array(mine.enumerated())
        switch order {
        case .soon: return numbered.sorted { ($1.element.progress, $0.offset) < ($0.element.progress, $1.offset) }.map(\.element)
        case .far: return numbered.sorted { ($0.element.progress, $0.offset) < ($1.element.progress, $1.offset) }.map(\.element)
        case .pc: return mine
        }
    }

    /// What the button of this widget does now, nil = there is none. Achievements are only ever stopped (`WidgetDesk.acts`).
    func act(_ n: WidgetNews) -> String? {
        guard button, n.may, n.time != nil else { return nil }
        switch part.main {
        case .achievements: return n.achievements.running ? "achievements_stop" : nil
        case .free: return n.free.running ? "free_stop" : (n.freeAvailable ? "free_start" : nil)
        case .playtime: return n.playtime.running ? "playtime_stop" : "playtime_start"
        }
    }

    /// Where a tap leads; `pc` because the app may have another one open.
    func link(_ pc: String?, game: Int? = nil) -> URL {
        var c = URLComponents()
        c.scheme = "steamidle"
        if let game { c.host = "game"; c.path = "/\(game)" } else { c.host = tap == .page && part != .all ? part.rawValue : "home" }
        if let pc { c.queryItems = [URLQueryItem(name: "pc", value: pc)] }
        return c.url!
    }
}

/// What fits into a widget of this size: the numbers first, then as many games as there is room for.
struct WidgetPlan: Equatable {
    static let edge: CGFloat = 14
    var wide = false, rows = 0
    var line = false, eta = false, foot = false

    /// `count`: games there are, `scale`: how much larger than usual the writing is.
    init(_ size: CGSize, _ look: WidgetLook, count: Int, scale: CGFloat) {
        let most = min(count, look.part == .all ? 2 : look.games), row = Self.row(look, scale)
        // the edges, the title, the big number with its button and the bar are always there
        var left = size.height - (2 * Self.edge + 20 * scale + 42 * scale + 14)
        func take(_ wanted: Bool) -> Bool {
            guard wanted, left >= 17 * scale else { return false }
            left -= 17 * scale
            return true
        }
        line = take(true); eta = take(look.eta); foot = take(look.time)
        if size.width >= 280, size.height < 260 || size.width > 500, most > 0 {
            wide = true
            rows = min(most, max(1, Int((size.height - 2 * Self.edge) / row)))
        } else if size.width >= 280 {
            rows = min(most, max(0, Int((left - 10) / row)))
        } // a small widget may only have one link, so games would be of no use there
    }

    static func row(_ look: WidgetLook, _ scale: CGFloat) -> CGFloat { look.covers && look.part != .all ? max(44, 34 * scale) : 34 * scale }
}
