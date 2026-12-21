import SwiftUI

/// Status colour of a module: green = running, yellow = waiting, grey = stopped.
func stateColor(running: Bool, standby: Bool) -> Color { standby ? Sia.warn : (running ? Sia.ok : Sia.muted) }

/// One glass card with a title and a status badge.
struct SectionCard<Content: View>: View {
    @Environment(\.design) private var d
    var title: String
    var icon: String
    var tag: String? = nil
    var running: Bool = false
    var standby: Bool = false
    @ViewBuilder var content: Content

    var body: some View {
        let color = tag != nil ? Sia.muted : stateColor(running: running, standby: standby)
        let label = tag ?? (standby ? t("state_standby") : (running ? t("state_live") : t("state_idle")))
        VStack(alignment: .leading, spacing: 12) {
            HStack(spacing: 10) {
                Image(systemName: icon).font(.headline).foregroundStyle(d.accent)
                    .symbolEffect(.pulse, isActive: running && !standby)
                Text(title).font(.headline)
                Spacer()
                if !label.isEmpty {
                    HStack(spacing: 6) {
                        if tag == nil { Circle().fill(color).frame(width: 7, height: 7) }
                        Text(label).font(.caption.weight(.semibold)).foregroundStyle(tag == nil ? color : .secondary)
                    }
                    .padding(.horizontal, 10).padding(.vertical, 5)
                    .siaCapsule(d, tint: tag == nil ? color : nil)
                }
            }
            content
        }
        .padding(16)
        .frame(maxWidth: .infinity, alignment: .leading)
        .siaCard(d, tint: tag == nil && running ? color : nil)
    }
}

/// Small number tiles: "Active 32 / 32".
struct KpiRow: View {
    var items: [(String, String)]
    var body: some View {
        HStack(spacing: 8) {
            ForEach(Array(items.enumerated()), id: \.offset) { _, it in
                VStack(spacing: 2) {
                    Text(it.1).font(.title3.weight(.bold).monospacedDigit()).lineLimit(1).minimumScaleFactor(0.6)
                        .contentTransition(.numericText())
                    Text(it.0).font(.caption2).foregroundStyle(.secondary).lineLimit(1).minimumScaleFactor(0.7)
                }
                .frame(maxWidth: .infinity)
                .padding(.vertical, 8)
                .background(.white.opacity(0.06), in: RoundedRectangle(cornerRadius: 12, style: .continuous))
            }
        }
    }
}

/// Progress as a ring (default) or a bar.
struct ProgressView2: View {
    @Environment(\.design) private var d
    var value: Double
    var caption: String
    var color: Color? = nil

    var body: some View {
        let v = min(1, max(0, value.isFinite ? value : 0))
        let c = color ?? d.accent
        if d.ring {
            HStack(spacing: 16) {
                ZStack {
                    Circle().stroke(.white.opacity(0.10), lineWidth: 9)
                    Circle().trim(from: 0, to: v)
                        .stroke(AngularGradient(colors: [c.opacity(0.6), c, Color(hex: 0xA77CFF)], center: .center),
                                style: StrokeStyle(lineWidth: 9, lineCap: .round))
                        .rotationEffect(.degrees(-90))
                        .animation(.spring(duration: 0.8), value: v)
                    Text("\(Int((v * 100).rounded()))%").font(.subheadline.weight(.bold).monospacedDigit())
                        .contentTransition(.numericText())
                }
                .frame(width: 64, height: 64)
                Text(caption).font(.footnote).foregroundStyle(.secondary).frame(maxWidth: .infinity, alignment: .leading)
            }
        } else {
            VStack(alignment: .leading, spacing: 6) {
                Bar(value: v, color: c)
                Text(caption).font(.footnote).foregroundStyle(.secondary)
            }
        }
    }
}

struct Bar: View {
    var value: Double
    var color: Color
    var height: CGFloat = 8
    var body: some View {
        GeometryReader { geo in
            ZStack(alignment: .leading) {
                Capsule().fill(.white.opacity(0.10))
                Capsule().fill(LinearGradient(colors: [color, Color(hex: 0xA77CFF)], startPoint: .leading, endPoint: .trailing))
                    .frame(width: max(height, geo.size.width * min(1, max(0, value))))
                    .animation(.spring(duration: 0.8), value: value)
            }
        }
        .frame(height: height)
    }
}

/// Start / stop buttons of a module.
struct StartStop: View {
    @Environment(\.design) private var d
    @Environment(AppModel.self) private var model
    var running: Bool
    var canStart: Bool
    var canStop: Bool
    var what: String
    var onStart: () -> Void
    var onStop: () -> Void
    @State private var askStop = false

    var body: some View {
        HStack(spacing: 10) {
            Button { Haptics.tap(model.prefs); onStart() } label: {
                Label(t("start"), systemImage: "play.fill").frame(maxWidth: .infinity)
            }
            .siaProminentButton(d, tint: Sia.ok)
            .disabled(running || !canStart)
            Button(role: .destructive) {
                Haptics.tap(model.prefs)
                if model.prefs.confirmStop { askStop = true } else { onStop() }
            } label: {
                Label(t("stop"), systemImage: "stop.fill").frame(maxWidth: .infinity)
            }
            .siaButton(d, tint: Sia.bad)
            .disabled(!running || !canStop)
        }
        .controlSize(.large)
        .confirmationDialog(t("ios_stop_confirm", what), isPresented: $askStop, titleVisibility: .visible) {
            Button(t("stop"), role: .destructive, action: onStop)
            Button(t("cancel"), role: .cancel) {}
        }
    }
}

func fmtH(_ h: Double) -> String { h >= 100 ? String(format: "%.0f", h) : String(format: "%.1f", h) }

func stateLabel(_ s: String) -> String {
    switch s {
    case "running": return t("st_running"); case "queued": return t("st_queued"); case "done": return t("st_done")
    case "excluded": return t("st_excluded"); case "waiting": return t("st_waiting"); case "claiming": return t("st_claiming")
    case "cooldown": return t("st_cooldown"); case "claimed": return t("st_claimed"); case "skipped": return t("st_skipped")
    default: return s
    }
}

func gameLine(_ g: Game) -> String {
    var parts: [String] = []
    if !g.state.isEmpty { parts.append(stateLabel(g.state)) }
    if let h = g.hours {
        parts.append((g.targetHours ?? 0) > 0 ? t("hours_of", fmtH(h), fmtH(g.targetHours!)) : t("hours", fmtH(h)))
    }
    if g.achTotal > 0 { parts.append(t("ach_of", g.achUnlocked, g.achTotal)) }
    if !g.detail.isEmpty { parts.append(g.detail) }
    return parts.joined(separator: " · ")
}

/// One game: cover, name, state line and a thin progress bar.
struct GameRow: View {
    @Environment(\.design) private var d
    var game: Game
    var onTap: (() -> Void)? = nil

    var body: some View {
        let running = game.state == "running"
        Button { onTap?() } label: {
            HStack(spacing: 12) {
                if d.covers {
                    AsyncImage(url: game.capsuleURL) { img in
                        img.resizable().scaledToFill()
                    } placeholder: {
                        Rectangle().fill(.white.opacity(0.08)).overlay(Image(systemName: "gamecontroller").foregroundStyle(.secondary))
                    }
                    .frame(width: 92, height: 35)
                    .clipShape(RoundedRectangle(cornerRadius: 8, style: .continuous))
                }
                VStack(alignment: .leading, spacing: 4) {
                    Text(game.name).font(.subheadline.weight(.semibold)).lineLimit(1)
                    Text(gameLine(game)).font(.caption).foregroundStyle(.secondary).lineLimit(2)
                    if game.progress > 0 { Bar(value: game.progress, color: running ? Sia.ok : d.accent, height: 4) }
                }
                Spacer(minLength: 0)
                if onTap != nil {
                    Image(systemName: running ? "stop.circle.fill" : "play.circle.fill")
                        .font(.title3).foregroundStyle(running ? Sia.bad : Sia.ok).symbolRenderingMode(.hierarchical)
                }
            }
            .padding(12)
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .disabled(onTap == nil)
        .siaCard(d, tint: running ? Sia.ok : nil, radius: max(12, d.radius - 6))
    }
}

/// The toast at the bottom (a message from the PC).
struct Toast: View {
    @Environment(\.design) private var d
    var text: String
    var body: some View {
        Text(text).font(.subheadline.weight(.medium)).multilineTextAlignment(.center)
            .padding(.horizontal, 18).padding(.vertical, 12)
            .siaCapsule(d)
            .padding(.horizontal, 24)
            .transition(.move(edge: .bottom).combined(with: .opacity))
    }
}

/// Banner when the PC cannot be reached or refuses the phone.
struct ConnBanner: View {
    @Environment(\.design) private var d
    var conn: Conn
    var body: some View {
        let key: String? = {
            switch conn {
            case .offline: return "offline_banner"; case .auth: return "err_auth"; case .locked: return "err_locked"
            case .tooNew: return "err_api"; case .cert: return "conn_cert"; default: return nil
            }
        }()
        if let key {
            Label(t(key), systemImage: conn == .offline ? "wifi.slash" : "exclamationmark.shield.fill")
                .font(.footnote.weight(.medium))
                .padding(12).frame(maxWidth: .infinity, alignment: .leading)
                .siaCard(d, tint: conn == .offline ? Sia.warn : Sia.bad, radius: 16)
                .transition(.move(edge: .top).combined(with: .opacity))
        }
    }
}
