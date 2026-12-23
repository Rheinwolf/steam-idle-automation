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

struct WidgetChoice: WidgetConfigurationIntent {
    static let title = LocalizedStringResource("w_choice", defaultValue: "What to show")
    @Parameter(title: LocalizedStringResource("in_part", defaultValue: "Area"), default: .playtime) var part: Part
    @Parameter(title: LocalizedStringResource("w_covers", defaultValue: "Show covers"), default: true) var covers: Bool
}

struct Moment: TimelineEntry {
    var date: Date
    var glance: Glance?
    var part: Part = .playtime
    var covers = true
}

struct Source: AppIntentTimelineProvider {
    func placeholder(in context: Context) -> Moment { Moment(date: .now, glance: .sample) }
    func snapshot(for choice: WidgetChoice, in context: Context) async -> Moment {
        Moment(date: .now, glance: SharedBox.load() ?? (context.isPreview ? .sample : nil), part: choice.part, covers: choice.covers)
    }
    func timeline(for choice: WidgetChoice, in context: Context) async -> Timeline<Moment> {
        // the app wakes the widget when there is news; this is only the safety net
        Timeline(entries: [Moment(date: .now, glance: SharedBox.load(), part: choice.part, covers: choice.covers)], policy: .after(.now + 1800))
    }
}

extension Glance {
    static var sample: Glance {
        var g = Glance()
        g.pc = "PC"; g.playtime = true; g.progress = 0.73; g.done = 1100; g.total = 1510; g.unlocked = 3400; g.achTotal = 5100; g.claimed = 120
        g.games = [("Portal 2", 0.8), ("Terraria", 0.55), ("Hades", 0.3), ("Celeste", 0.15)].enumerated().map { i, x in
            Item(appid: i + 1, name: x.0, progress: x.1, from: nil, until: nil)
        }
        return g
    }

    /// Big number, share and the line below it for one part.
    func headline(_ part: Part) -> (number: String, share: Double, line: String, on: Bool) {
        switch part {
        case .playtime: return ("\(Int((progress * 100).rounded())) %", progress, t("d_done_of", done, total), playtime)
        case .achievements: return (unlocked.formatted(), achTotal > 0 ? Double(unlocked) / Double(achTotal) : 0, t("d_of_n", achTotal.formatted()), achievements)
        case .free: return (claimed.formatted(), claimed + freeWaiting > 0 ? Double(claimed) / Double(claimed + freeWaiting) : 0,
                            "\(t("k_waiting")): \(freeWaiting)", free)
        }
    }
}

struct ProgressWidget: Widget {
    var body: some WidgetConfiguration {
        AppIntentConfiguration(kind: "progress", intent: WidgetChoice.self, provider: Source()) { ProgressWidgetView(moment: $0) }
            .configurationDisplayName(LocalizedStringResource("w_title", defaultValue: "Progress"))
            .description(LocalizedStringResource("w_text", defaultValue: "How far your PC is and which games are running."))
            .supportedFamilies([.systemSmall, .systemMedium, .accessoryCircular, .accessoryRectangular, .accessoryInline])
            .contentMarginsDisabled()
    }
}

struct ProgressWidgetView: View {
    @Environment(\.widgetFamily) private var family
    var moment: Moment

    var body: some View {
        content
            .widgetURL(URL(string: moment.part.route))
            .containerBackground(for: .widget) {
                LinearGradient(colors: [Sia.card2, Sia.bg], startPoint: .topLeading, endPoint: .bottomTrailing)
            }
    }

    @ViewBuilder private var content: some View {
        if let g = moment.glance {
            let h = g.headline(moment.part)
            switch family {
            case .accessoryCircular:
                Gauge(value: h.share) { Image(systemName: icon) } currentValueLabel: { Text("\(Int((h.share * 100).rounded()))") }
                    .gaugeStyle(.accessoryCircular).widgetAccentable()
            case .accessoryInline:
                Label("\(h.number) · \(h.line)", systemImage: icon)
            case .accessoryRectangular:
                VStack(alignment: .leading, spacing: 3) {
                    Label(moment.part.label, systemImage: icon).font(.caption.weight(.semibold)).widgetAccentable()
                    Text(h.number).font(.figure(20)).lineLimit(1)
                    ProgressView(value: h.share)
                }
            case .systemMedium:
                HStack(spacing: 14) {
                    numbers(g, h)
                    if moment.part == .playtime, !g.games.isEmpty {
                        HStack(spacing: 8) { ForEach(g.games.prefix(3)) { TinyCover(game: $0, picture: moment.covers) } }
                    }
                }
                .padding(16)
            default:
                numbers(g, h).padding(16)
            }
        } else {
            VStack(spacing: 8) {
                Image(systemName: "arrow.up.forward.app").font(.title2).widgetAccentable()
                Text(SharedBox.available ? t("w_open_once") : t("w_no_group")).font(.caption2).multilineTextAlignment(.center).minimumScaleFactor(0.7)
            }
            .foregroundStyle(family == .systemSmall || family == .systemMedium ? AnyShapeStyle(Sia.text) : AnyShapeStyle(.primary))
            .padding(family == .systemSmall || family == .systemMedium ? 14 : 0)
        }
    }

    private var icon: String {
        switch moment.part { case .playtime: return "clock.fill"; case .achievements: return "trophy.fill"; case .free: return "gift.fill" }
    }

    private func numbers(_ g: Glance, _ h: (number: String, share: Double, line: String, on: Bool)) -> some View {
        VStack(alignment: .leading, spacing: 6) {
            HStack(spacing: 6) {
                Circle().fill(h.on ? Sia.ok : Sia.muted).frame(width: 7, height: 7)
                Text(moment.part.label).font(.caption.weight(.semibold)).foregroundStyle(Sia.muted).lineLimit(1)
            }
            Spacer(minLength: 0)
            Text(h.number).font(.figure(34)).foregroundStyle(Sia.text).lineLimit(1).minimumScaleFactor(0.5).widgetAccentable()
            ProgressView(value: h.share).tint(h.on ? Sia.ok : Sia.accent("steam"))
            Text(h.line).font(.caption2).foregroundStyle(Sia.muted).lineLimit(1).minimumScaleFactor(0.8)
            if g.time > .distantPast { Text(g.time, style: .time).font(.caption2).foregroundStyle(Sia.muted.opacity(0.7)) }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }
}

/// The cover that fills up with colour, small enough for a widget.
struct TinyCover: View {
    var game: Glance.Item
    var picture = true
    var width: CGFloat = 56

    var body: some View {
        let height = width * 1.5
        ZStack(alignment: .bottom) {
            art.grayscale(1).opacity(0.5)
            art.mask(alignment: .bottom) { Rectangle().frame(height: height * game.progress) }
        }
        .frame(width: width, height: height)
        .clipShape(RoundedRectangle(cornerRadius: width / 6, style: .continuous))
        .accessibilityElement().accessibilityLabel(game.name).accessibilityValue("\(Int(game.progress * 100)) %")
    }

    @ViewBuilder private var art: some View {
        if picture, let file = SharedBox.picture(game.appid), let image = UIImage(contentsOfFile: file.path) {
            Image(uiImage: image).resizable().scaledToFill().frame(width: width, height: width * 1.5).clipped()
        } else {
            Rectangle().fill(Sia.accent("steam").gradient)
                .overlay(Text(game.name.prefix(1).uppercased()).font(.figure(width / 2.4)).foregroundStyle(.white))
                .frame(width: width, height: width * 1.5)
        }
    }
}

// MARK: - Control Center, lock screen buttons and the Action Button

@available(iOS 18.0, *)
struct SwitchState: ControlValueProvider {
    var part: Part
    var previewValue: Bool { true }
    func currentValue() async throws -> Bool {
        guard let g = SharedBox.load() else { return false }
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
                Label(LocalizedStringResource("in_stop_all", defaultValue: "Stop everything"), systemImage: "stop.fill")
            }
        }
        .displayName(LocalizedStringResource("in_stop_all", defaultValue: "Stop everything"))
    }
}
