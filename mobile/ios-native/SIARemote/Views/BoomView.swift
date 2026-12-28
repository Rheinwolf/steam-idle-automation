import SwiftUI

/// v2.6.6: the self-destruct mode, everything in one red that no other card uses.
private let fire = Color(hex: 0xC40000), ember = Color(hex: 0x7F0000)
private let meadow = Color(hex: 0x1B7A35), forest = Color(hex: 0x0B4A1D) // v3.0.2: nothing can happen

func fmtGB(_ mb: Int) -> String { mb < 0 ? "–" : (Double(mb) / 1024).formatted(.number.precision(.fractionLength(1))) }
func fmtTimer(_ seconds: Int) -> String {
    let rest = String(format: "%02d", seconds % 60)
    return seconds >= 3600 ? "\(seconds / 3600):" + String(format: "%02d", seconds / 60 % 60) + ":" + rest : "\(seconds / 60):" + rest
}

extension Boom {
    var line: String {
        switch phase {
        case "clearing": return t("boom_clearing")
        case "stopping": return t("boom_stopping")
        default: return t("boom_live", running.formatted(), count.formatted(), failed.formatted(), fmtGB(freeMB))
        }
    }
}

extension Armed {
    var warning: String {
        switch what {
        case "real": return t("boom_warning_real", count.formatted())
        case "both": return t("boom_warning_both", count.formatted(), real.formatted())
        default: return t("boom_warning", count.formatted())
        }
    }
}

extension Boom.Crash {
    var facts: String {
        t("boom_crash_facts", began, seconds < 60 ? "\(seconds) s" : fmtSpan(seconds), peak.formatted(), total.formatted(), freeMB < 0 ? "–" : "\(fmtGB(freeMB)) GB", last.isEmpty ? "–" : last)
    }
}

/// While it runs: numbers and the way out. After a crash: what the PC still managed to write down.
struct BoomNews: View {
    @Environment(AppModel.self) private var model
    var boom: Boom

    var body: some View {
        if boom.on {
            card(t("boom_name"), boom.line) {
                ProgressView(value: Double(min(boom.running, boom.count)), total: Double(max(1, boom.count))).tint(.white)
                if boom.phase != "stopping", model.can("boom_stop") { white(t("boom_stop")) { Task { await model.action("boom_stop") } } }
            }
        } else if let c = boom.before, c.crashed {
            card(t(c.rebooted ? "boom_crash_pc" : "boom_crash_app"), c.facts) {
                if model.can("boom_seen") { white(t("boom_seen")) { Task { await model.action("boom_seen") } } }
            }
        }
    }

    private func card(_ title: String, _ text: String, @ViewBuilder more: () -> some View) -> some View {
        VStack(alignment: .leading, spacing: 10) {
            Label(title, systemImage: "flame.fill").font(.headline)
            Text(text).font(.subheadline)
            more()
        }
        .padding(16)
        .frame(maxWidth: .infinity, alignment: .leading)
        .foregroundStyle(.white)
        .background(fire, in: .rect(cornerRadius: 20))
    }
}

@MainActor private func white(_ text: String, enabled: Bool = true, ink: Color = ember, _ act: @escaping () -> Void) -> some View {
    Button(action: act) {
        Text(text).font(.headline).frame(maxWidth: .infinity).padding(.vertical, 14)
            .foregroundStyle(enabled ? ink : Color.white.opacity(0.6))
            .background(enabled ? Color.white : ember, in: .capsule)
    }
    .buttonStyle(.plain)
    .disabled(!enabled)
}

/// The way in, at the very end of the first page.
struct BoomDoor: View {
    @Environment(AppModel.self) private var model
    var boom: Boom

    var body: some View {
        if !boom.on, boom.ready, boom.count > 0, model.can("boom_start") {
            Button { Task { await model.arm() } } label: {
                HStack(spacing: 12) {
                    Image(systemName: "flame.fill").font(.title3).frame(width: 30)
                    VStack(alignment: .leading, spacing: 2) {
                        Text(t("boom_name")).font(.subheadline.weight(.semibold))
                        Text("\(boom.count.formatted()) × \(t("start"))").font(.footnote)
                    }
                    Spacer(minLength: 0)
                    Image(systemName: "chevron.right").font(.footnote.weight(.semibold))
                }
                .padding(14).foregroundStyle(.white)
                .background(fire, in: .rect(cornerRadius: 18)).contentShape(Rectangle())
            }
            .buttonStyle(.plain)
        }
    }
}

/// The whole screen in red. "Start" is dead until the timer is over; the PC keeps its own timer and refuses anything earlier.
struct BoomAlarm: View {
    @Environment(AppModel.self) private var model
    var armed: Armed

    var body: some View {
        TimelineView(.periodic(from: .now, by: 0.25)) { _ in page(armed.left()) }
            .background(fire.ignoresSafeArea())
            .foregroundStyle(.white)
            .task {
                while !Task.isCancelled, !armed.over() { try? await Task.sleep(for: .seconds(1)) }
                if armed.over() { model.disarm() } // the PC has forgotten this key by now
            }
    }

    private func page(_ left: Int) -> some View {
        VStack(spacing: 14) {
            ScrollView {
                VStack(spacing: 16) {
                    Image(systemName: "exclamationmark.triangle.fill").font(.system(size: 60)).accessibilityHidden(true)
                    Text(armed.warning).font(.title2.weight(.heavy)).accessibilityAddTraits(.isHeader)
                    Text(fmtTimer(left)).font(.figure(72)).contentTransition(.numericText())
                    Text(t("boom_text")).font(.headline)
                    if armed.real > 0 { Text(t("boom_real_note")).font(.headline) }
                    if armed.freeMB >= 0 { Text(t("boom_ram", fmtGB(armed.needMB), fmtGB(armed.freeMB), fmtGB(armed.totalMB))) }
                    Text(t("boom_unproven")).font(.footnote)
                }
                .multilineTextAlignment(.center)
                .frame(maxWidth: .infinity)
                .padding(.top, 24)
            }
            Text(left > 0 ? t("boom_wait", fmtTimer(left)) : t("boom_open")).font(.subheadline).multilineTextAlignment(.center)
            white(t("boom_go"), enabled: left == 0) { model.disarm(go: true) }
            Button(t("cancel")) { model.disarm() }.padding(.vertical, 6)
        }
        .padding(.horizontal, 24).padding(.bottom, 12)
    }
}

/// v3.0.2: the same screen in green, when the PC lets no phone start it. There is nothing to press but the way back.
struct BoomSpared: View {
    @Environment(\.dismiss) private var dismiss

    var body: some View {
        VStack(spacing: 14) {
            ScrollView {
                VStack(spacing: 20) {
                    ZStack {
                        Image(systemName: "desktopcomputer").font(.system(size: 120))
                        Image(systemName: "heart.fill").font(.system(size: 34)).offset(y: -20)
                    }
                    .accessibilityHidden(true)
                    Text(t("boom_safe_title")).font(.largeTitle.weight(.heavy)).accessibilityAddTraits(.isHeader)
                    Text(t("boom_safe_text")).font(.title3.weight(.semibold))
                    Text(t("boom_safe_how")).font(.footnote)
                }
                .multilineTextAlignment(.center)
                .frame(maxWidth: .infinity)
                .padding(.top, 24)
            }
            .scrollBounceBehavior(.basedOnSize)
            .defaultScrollAnchor(.center)
            white(t("boom_safe_ok"), ink: forest) { dismiss() }
        }
        .padding(.horizontal, 24).padding(.bottom, 12)
        .background(meadow.ignoresSafeArea())
        .foregroundStyle(.white)
    }
}
