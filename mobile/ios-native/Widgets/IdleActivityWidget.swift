import ActivityKit
import AppIntents
import SwiftUI
import WidgetKit

struct IdleActivityWidget: Widget {
    var body: some WidgetConfiguration {
        ActivityConfiguration(for: IdleActivity.self) { context in
            LockCard(state: context.state, accent: Sia.accent(context.attributes.accent), old: context.isStale)
                .activityBackgroundTint(Sia.bg.opacity(0.72))
                .activitySystemActionForegroundColor(.white)
                .widgetURL(URL(string: "steamidle://playtime"))
        } dynamicIsland: { context in
            let g = context.state.glance
            let accent = Sia.accent(context.attributes.accent)
            return DynamicIsland {
                DynamicIslandExpandedRegion(.leading) {
                    VStack(alignment: .leading, spacing: 0) {
                        Text("\(Int((g.progress * 100).rounded())) %").font(.figure(26)).contentTransition(.numericText())
                        Text(g.pc).font(.caption2).foregroundStyle(.secondary).lineLimit(1)
                    }
                    .padding(.leading, 6)
                }
                DynamicIslandExpandedRegion(.trailing) {
                    if context.state.button && g.running { StopButton().padding(.trailing, 4) } else {
                        Text(g.eta).font(.subheadline.weight(.semibold)).foregroundStyle(.secondary).padding(.trailing, 6)
                    }
                }
                DynamicIslandExpandedRegion(.bottom) {
                    NextGame(glance: g, accent: accent, clock: context.state.clock && !context.isStale).padding(.horizontal, 6)
                }
            } compactLeading: {
                Ring(value: g.progress, color: accent, icon: icon(g))
            } compactTrailing: {
                Text("\(Int((g.progress * 100).rounded())) %").font(.caption2.weight(.bold)).monospacedDigit().foregroundStyle(accent)
            } minimal: {
                Ring(value: g.progress, color: accent, icon: icon(g))
            }
            .keylineTint(accent)
            .widgetURL(URL(string: "steamidle://playtime"))
        }
    }

    private func icon(_ g: Glance) -> String {
        g.playtime ? "play.fill" : (g.achievements ? "trophy.fill" : (g.free ? "gift.fill" : "checkmark"))
    }
}

private struct Ring: View {
    var value: Double
    var color: Color
    var icon: String
    var body: some View {
        ZStack {
            Circle().stroke(color.opacity(0.25), lineWidth: 3)
            Circle().trim(from: 0, to: max(0.02, value)).stroke(color, style: StrokeStyle(lineWidth: 3, lineCap: .round)).rotationEffect(.degrees(-90))
            Image(systemName: icon).font(.system(size: 9, weight: .bold))
        }
        .frame(width: 22, height: 22)
    }
}

private struct StopButton: View {
    var body: some View {
        Button(intent: StopEverything()) { Image(systemName: "stop.fill").font(.body.weight(.bold)).frame(width: 22, height: 22) }
            .buttonBorderShape(.circle)
            .tint(Sia.bad)
            .accessibilityLabel(t("lv_stop"))
    }
}

/// The game that reaches its goal next. The clock runs on by itself, even while the phone sleeps.
private struct NextGame: View {
    var glance: Glance
    var accent: Color
    var clock: Bool
    var body: some View {
        if let game = glance.next {
            VStack(alignment: .leading, spacing: 5) {
                HStack {
                    Text(game.name).font(.subheadline.weight(.semibold)).lineLimit(1)
                    Spacer(minLength: 8)
                    if clock, let until = game.until, until > .now {
                        Text(timerInterval: .now...until, countsDown: true).font(.subheadline.weight(.semibold)).monospacedDigit()
                            .multilineTextAlignment(.trailing).frame(maxWidth: 90, alignment: .trailing)
                    } else {
                        Text("\(Int(game.progress * 100)) %").font(.subheadline).monospacedDigit().foregroundStyle(.secondary)
                    }
                }
                if clock, let from = game.from, let until = game.until, until > from {
                    ProgressView(timerInterval: from...until, countsDown: false) { EmptyView() } currentValueLabel: { EmptyView() }.tint(accent)
                } else {
                    ProgressView(value: game.progress).tint(accent)
                }
            }
        } else {
            Text(glance.running ? GlanceLine.parts(glance) : t("lv_nothing")).font(.subheadline).foregroundStyle(.secondary)
        }
    }
}

enum GlanceLine {
    static func parts(_ g: Glance) -> String {
        [(g.playtime, Part.playtime), (g.achievements, .achievements), (g.free, .free)].filter(\.0).map(\.1.label).joined(separator: " · ")
    }
}

private struct LockCard: View {
    var state: IdleActivity.ContentState
    var accent: Color
    var old: Bool

    var body: some View {
        let g = state.glance
        VStack(alignment: .leading, spacing: 12) {
            HStack(alignment: .center, spacing: 12) {
                VStack(alignment: .leading, spacing: 1) {
                    Text(g.running ? GlanceLine.parts(g) : t("lv_nothing")).font(.caption.weight(.semibold)).foregroundStyle(Sia.muted).lineLimit(1)
                    HStack(alignment: .firstTextBaseline, spacing: 8) {
                        Text("\(Int((g.progress * 100).rounded())) %").font(.figure(32)).foregroundStyle(Sia.text).contentTransition(.numericText())
                        Text(g.eta).font(.subheadline.weight(.semibold)).foregroundStyle(Sia.muted).lineLimit(1)
                    }
                    if old { Text(t("lv_old", g.time.formatted(date: .omitted, time: .shortened))).font(.caption2).foregroundStyle(Sia.warn) }
                }
                Spacer(minLength: 0)
                if SharedBox.folder != nil { HStack(spacing: 5) { ForEach(g.games.prefix(3)) { TinyCover(appid: $0.appid, name: $0.name, progress: $0.progress, width: 30) } } }
                if state.button && g.running { StopButton() }
            }
            if !g.games.isEmpty { NextGame(glance: g, accent: accent, clock: state.clock && !old).foregroundStyle(Sia.text) }
        }
        .padding(16)
    }
}
