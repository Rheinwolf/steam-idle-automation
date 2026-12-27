import AppIntents
import SwiftUI
import WidgetKit

@main
struct SIAWidgets: WidgetBundle {
    init() { L10n.setUp() }

    var body: some Widget {
        ProgressWidget()
        IdleActivityWidget()
        if #available(iOS 18.0, *) {
            PlaytimeControl()
            FreeControl()
            StopControl()
        }
    }
}

// MARK: - home screen and lock screen

/// A paired PC, to choose from.
struct WidgetPC: AppEntity {
    static let typeDisplayRepresentation = TypeDisplayRepresentation(name: LocalizedStringResource("wg_pc", defaultValue: "PC"))
    static let defaultQuery = WidgetPCs()
    var id: String
    var name: String
    var displayRepresentation: DisplayRepresentation { DisplayRepresentation(title: "\(name)") }
}

struct WidgetPCs: EntityQuery {
    private var all: [WidgetPC] { (WidgetDesk.share()?.pcs ?? []).filter { $0.id != Demo.id }.map { WidgetPC(id: $0.id, name: $0.name) } }
    func entities(for identifiers: [String]) async throws -> [WidgetPC] { all.filter { identifiers.contains($0.id) } }
    func suggestedEntities() async throws -> [WidgetPC] { all }
}

struct WidgetChoice: WidgetConfigurationIntent {
    static let title = LocalizedStringResource("w_choice", defaultValue: "What to show")

    /// Nothing chosen = the main PC.
    @Parameter(title: LocalizedStringResource("wg_pc", defaultValue: "PC")) var pc: WidgetPC?
    @Parameter(title: LocalizedStringResource("in_part", defaultValue: "Area"), default: .playtime) var part: WidgetArea
    @Parameter(title: LocalizedStringResource("w_covers", defaultValue: "Show covers"), default: true) var covers: Bool
    @Parameter(title: LocalizedStringResource("wg_button", defaultValue: "Button to start and stop"), default: true) var button: Bool
    @Parameter(title: LocalizedStringResource("ios_advanced", defaultValue: "Advanced"), default: false) var more: Bool

    @Parameter(title: LocalizedStringResource("ios_scheme", defaultValue: "Appearance"), default: .system) var scheme: WidgetScheme
    @Parameter(title: LocalizedStringResource("ios_accent", defaultValue: "Accent colour"), default: .app) var accent: WidgetAccent
    @Parameter(title: LocalizedStringResource("wg_size", defaultValue: "Text size"), default: 100, controlStyle: .stepper, inclusiveRange: (80, 140)) var size: Int
    @Parameter(title: LocalizedStringResource("wg_games", defaultValue: "Number of games at most"), default: 8, controlStyle: .stepper, inclusiveRange: (0, 12)) var games: Int
    @Parameter(title: LocalizedStringResource("wg_order", defaultValue: "Order of the games"), default: .soon) var order: WidgetOrder
    @Parameter(title: LocalizedStringResource("wg_value", defaultValue: "Number beside each game"), default: .share) var value: WidgetValue
    @Parameter(title: LocalizedStringResource("wg_fill", defaultValue: "Covers fill with progress"), default: true) var fill: Bool
    @Parameter(title: LocalizedStringResource("wg_name", defaultValue: "Name of the PC"), default: true) var name: Bool
    @Parameter(title: LocalizedStringResource("k_eta", defaultValue: "Remaining"), default: true) var eta: Bool
    @Parameter(title: LocalizedStringResource("wg_time", defaultValue: "Time of the numbers"), default: true) var time: Bool
    @Parameter(title: LocalizedStringResource("wg_refresh", defaultValue: "Button to refresh"), default: true) var refresh: Bool
    @Parameter(title: LocalizedStringResource("wg_every", defaultValue: "Fetch new numbers"), default: .m30) var every: WidgetPace
    @Parameter(title: LocalizedStringResource("wi_spare", defaultValue: "Pause in Low Power Mode"), default: true) var spare: Bool
    @Parameter(title: LocalizedStringResource("wg_tap", defaultValue: "A tap opens"), default: .page) var tap: WidgetTap

    static var parameterSummary: some ParameterSummary {
        When(\.$more, .equalTo, true) {
            Summary {
                \.$pc
                \.$part
                \.$covers
                \.$button
                \.$more
                \.$scheme
                \.$accent
                \.$size
                \.$games
                \.$order
                \.$value
                \.$fill
                \.$name
                \.$eta
                \.$time
                \.$refresh
                \.$every
                \.$spare
                \.$tap
            }
        } otherwise: {
            Summary {
                \.$pc
                \.$part
                \.$covers
                \.$button
                \.$more
            }
        }
    }

    var look: WidgetLook {
        var l = WidgetLook()
        l.part = part; l.covers = covers; l.button = button; l.scheme = scheme; l.accent = accent; l.size = min(140, max(80, size)); l.games = min(12, max(0, games))
        l.order = order; l.value = value; l.fill = fill; l.name = name; l.eta = eta; l.time = time; l.refresh = refresh; l.tap = tap
        return l
    }
}

struct Moment: TimelineEntry {
    var date = Date()
    var scene: WidgetScene
}

/// Asks the PC itself, every so often; the app hands on what it hears meanwhile.
struct Source: AppIntentTimelineProvider {
    func placeholder(in context: Context) -> Moment { Moment(scene: .sample(WidgetLook(), context.displaySize)) }

    func snapshot(for choice: WidgetChoice, in context: Context) async -> Moment {
        let share = WidgetDesk.share(), pc = share?.pc(choice.pc?.id), news = pc.flatMap { WidgetDesk.news($0.id) }
        // the gallery shows what it could look like; it must be quick
        if context.isPreview, news?.time == nil { return Moment(scene: .sample(choice.look, context.displaySize)) }
        return Moment(scene: WidgetScene(look: choice.look, pc: pc, news: news, share: share, size: context.displaySize))
    }

    func timeline(for choice: WidgetChoice, in context: Context) async -> Timeline<Moment> {
        let look = choice.look, share = WidgetDesk.share(), every = choice.every.minutes
        var news: WidgetNews?
        let pc = share?.pc(choice.pc?.id)
        if let share {
            WidgetDesk.greet()
            Roads.shared.mode = share.road
            if let pc { news = await WidgetDesk.look(pc, every: every, asleep: choice.spare && ProcessInfo.processInfo.isLowPowerModeEnabled) }
            if let news, share.covers, look.covers { await Covers.fetch(look.pick(news).prefix(look.games).map(\.appid)) }
        }
        let scene = WidgetScene(look: look, pc: pc, news: news, share: share, size: context.displaySize)
        // the first numbers are still missing: soon again, whatever the user chose
        let wait = scene.state == .numbers || scene.state == .loading ? (every > 0 ? every : (news?.time == nil ? 60 : 0)) : 60
        let next = max(Date().addingTimeInterval(300), (news?.tried ?? Date()).addingTimeInterval(Double(wait) * 60))
        return Timeline(entries: [Moment(scene: scene)], policy: wait > 0 ? .after(next) : .never)
    }
}

struct ProgressWidget: Widget {
    var body: some WidgetConfiguration {
        AppIntentConfiguration(kind: WidgetDesk.kind, intent: WidgetChoice.self, provider: Source()) { ProgressWidgetView(scene: $0.scene) }
            .configurationDisplayName(Text(LocalizedStringResource("w_title", defaultValue: "Progress")))
            .description(Text(LocalizedStringResource("w_text", defaultValue: "How far your PC is and which games are running.")))
            .supportedFamilies([.systemSmall, .systemMedium, .systemLarge, .systemExtraLarge, .accessoryCircular, .accessoryRectangular, .accessoryInline])
            .contentMarginsDisabled()
    }
}

struct ProgressWidgetView: View {
    @Environment(\.widgetFamily) private var family
    @Environment(\.colorScheme) private var phone
    var scene: WidgetScene

    var body: some View {
        content
            .widgetURL(scene.state == .closed ? URL(string: "steamidle://widget") : scene.look.link(scene.pcId))
            .containerBackground(for: .widget) {
                LinearGradient(colors: WidgetInk(scene.look, accent: scene.accent, dark: WidgetFace.dark(scene.look, phone)).ground, startPoint: .topLeading, endPoint: .bottomTrailing)
            }
    }

    @ViewBuilder private var content: some View {
        switch family {
        case .accessoryCircular, .accessoryInline, .accessoryRectangular:
            if scene.state == .numbers, scene.news.time != nil { lock(WidgetWords(scene.news, scene.look.part.main)) } else { lockNote }
        default: WidgetFace(scene: scene)
        }
    }

    // MARK: - lock screen

    private var part: Part { scene.look.part.main }
    private var icon: String { switch part { case .playtime: return "clock.fill"; case .achievements: return "trophy.fill"; case .free: return "gift.fill" } }

    @ViewBuilder private func lock(_ n: WidgetWords) -> some View {
        switch family {
        case .accessoryCircular:
            Gauge(value: n.module.share) { Image(systemName: icon) } currentValueLabel: { Text("\(Int((n.module.share * 100).rounded()))") }
                .gaugeStyle(.accessoryCircular).widgetAccentable()
        case .accessoryInline:
            Label("\(n.big) · \(n.line)", systemImage: icon)
        default:
            VStack(alignment: .leading, spacing: 3) {
                Label(part.label, systemImage: icon).font(.caption.weight(.semibold)).widgetAccentable()
                HStack(alignment: .firstTextBaseline) {
                    Text(n.big).font(.figure(20)).lineLimit(1).layoutPriority(1)
                    if scene.look.eta, n.module.running, !n.module.eta.isEmpty { Spacer(minLength: 4); Text(n.module.eta).font(.caption2).lineLimit(1).minimumScaleFactor(0.7) }
                }
                ProgressView(value: n.module.share)
            }
        }
    }

    @ViewBuilder private var lockNote: some View {
        if family == .accessoryCircular { Image(systemName: "questionmark.app").font(.title2).accessibilityLabel(WidgetWords.why(scene)) }
        else { Text(WidgetWords.why(scene)).font(.caption2).minimumScaleFactor(0.7) }
    }
}

// MARK: - Control Center, lock screen buttons and the Action Button

@available(iOS 18.0, *)
struct SwitchState: ControlValueProvider {
    var part: Part
    var previewValue: Bool { true }
    func currentValue() async throws -> Bool {
        guard let g = SharedBox.load() else { return false }
        WidgetDesk.greet()
        return part == .playtime ? g.playtime : g.free
    }
}

@available(iOS 18.0, *)
struct PlaytimeControl: ControlWidget {
    var body: some ControlWidgetConfiguration {
        StaticControlConfiguration(kind: "control.playtime", provider: SwitchState(part: .playtime)) { on in
            ControlWidgetToggle(LocalizedStringResource("sec_playtime", defaultValue: "Playtime"), isOn: on, action: SwitchPlaytime()) { on in
                Label(on ? t("state_live") : t("state_idle"), systemImage: on ? "clock.fill" : "clock")
            }
            .tint(Sia.ok)
        }
        .displayName(LocalizedStringResource("sec_playtime", defaultValue: "Playtime"))
    }
}

@available(iOS 18.0, *)
struct FreeControl: ControlWidget {
    var body: some ControlWidgetConfiguration {
        StaticControlConfiguration(kind: "control.free", provider: SwitchState(part: .free)) { on in
            ControlWidgetToggle(LocalizedStringResource("sec_free", defaultValue: "Free packages"), isOn: on, action: SwitchFree()) { on in
                Label(on ? t("state_live") : t("state_idle"), systemImage: on ? "gift.fill" : "gift")
            }
            .tint(Sia.ok)
        }
        .displayName(LocalizedStringResource("sec_free", defaultValue: "Free packages"))
    }
}

@available(iOS 18.0, *)
struct StopControl: ControlWidget {
    var body: some ControlWidgetConfiguration {
        StaticControlConfiguration(kind: "control.stop") {
            ControlWidgetButton(action: StopEverything()) {
                Label(t("in_stop_all"), systemImage: "stop.fill")
            }
        }
        .displayName(LocalizedStringResource("in_stop_all", defaultValue: "Stop everything"))
    }
}
