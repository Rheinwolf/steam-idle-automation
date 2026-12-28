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

func fmtH(_ h: Double) -> String { h.formatted(.number.precision(.fractionLength(h >= 100 ? 0 : 1))) }

/// Hours, and minutes below one hour.
func shortTime(_ h: Double) -> String { h < 1 ? t("minutes_n", Int((h * 60).rounded())) : t("hours", fmtH(h)) }
/// Played time and goal; with a goal below one hour in minutes.
func hoursOf(_ h: Double, _ goal: Double) -> String {
    goal < 1 ? "\(shortTime(h)) / \(shortTime(goal))" : t("hours_of", fmtH(h), fmtH(goal))
}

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
        parts.append((g.targetHours ?? 0) > 0 ? hoursOf(h, g.targetHours!) : t("hours", fmtH(h)))
    }
    if g.achTotal > 0 { parts.append(t("ach_of", g.achUnlocked, g.achTotal)) }
    if !g.detail.isEmpty { parts.append(g.detail) }
    return parts.joined(separator: " · ")
}

/// One game in a list. A tap opens its page; the round button starts or stops it.
struct GameRow: View {
    @Environment(\.design) private var d
    @Environment(AppModel.self) private var model
    var game: Game
    /// Gets "start" or "stop".
    var onTap: ((String) -> Void)? = nil
    @State private var askStop = false

    private func tap() {
        if !running { onTap?("start") } else if model.prefs.confirmStop { askStop = true } else { onTap?("stop") }
    }

    private var running: Bool { game.state == "running" }

    var body: some View {
        HStack(spacing: 0) {
            NavigationLink(value: game.route) {
                HStack(spacing: 12) {
                    if d.covers {
                        GameArt(urls: SteamArt.small(game.appid), name: game.name)
                            .frame(width: 92, height: 35)
                            .clipShape(RoundedRectangle(cornerRadius: 8, style: .continuous))
                    }
                    VStack(alignment: .leading, spacing: 4) {
                        Text(game.name).font(.subheadline.weight(.semibold)).lineLimit(1)
                        Text(gameLine(game)).font(.caption).foregroundStyle(.secondary).lineLimit(2)
                        if game.progress > 0 { Bar(value: game.progress, color: running ? Sia.ok : d.accent, height: 4) }
                    }
                    Spacer(minLength: 0)
                }
                .padding(.vertical, 12).padding(.leading, 12)
                .contentShape(Rectangle())
            }
            .buttonStyle(.plain)
            .disabled(game.appid <= 0)
            if onTap != nil {
                Button { Haptics.tap(model.prefs); tap() } label: {
                    Image(systemName: running ? "stop.circle.fill" : "play.circle.fill")
                        .font(.title2).foregroundStyle(running ? Sia.bad : Sia.ok).symbolRenderingMode(.hierarchical)
                        .contentTransition(.symbolEffect(.replace))
                        .frame(width: 52, height: 52).contentShape(Rectangle())
                }
                .buttonStyle(.plain)
                .accessibilityLabel(running ? t("stop") : t("start"))
            } else {
                Image(systemName: "chevron.right").font(.footnote.weight(.semibold)).foregroundStyle(.tertiary)
                    .padding(.horizontal, 14).accessibilityHidden(true)
            }
        }
        .siaCard(d, tint: running ? Sia.ok : nil, radius: max(12, d.radius - 6))
        .contextMenu {
            if onTap != nil {
                Button { tap() } label: { Label(running ? t("stop") : t("start"), systemImage: running ? "stop.fill" : "play.fill") }
            }
            if let url = storeURL(game.appid) { Link(destination: url) { Label(t("d_store"), systemImage: "cart") } }
        }
        .siaSwipe(onTap != nil, label: running ? t("stop") : t("start"), icon: running ? "stop.fill" : "play.fill",
                  tint: running ? Sia.bad : Sia.ok) { tap() }
        .confirmationDialog(t("ios_stop_confirm", game.name), isPresented: $askStop, titleVisibility: .visible) {
            Button(t("stop"), role: .destructive) { onTap?("stop") }
            Button(t("cancel"), role: .cancel) {}
        }
    }
}

func storeURL(_ appid: Int) -> URL? { appid > 0 ? URL(string: "https://store.steampowered.com/app/\(appid)/") : nil }

func fmtMoney(_ v: Double, _ currency: String) -> String { v.formatted(.currency(code: currency.isEmpty ? "EUR" : currency)) }

/// "3 d 4 h", "2 h 10 min" in the phone's language.
func fmtSpan(_ seconds: Int) -> String {
    let f = DateComponentsFormatter()
    f.unitsStyle = .abbreviated; f.maximumUnitCount = 2
    f.allowedUnits = seconds >= 86400 ? [.day, .hour] : [.hour, .minute]
    return f.string(from: TimeInterval(max(60, seconds))) ?? "–"
}

/// Minutes as "26 h 6 min", never in days: such numbers are compared with each other.
func fmtHM(_ minutes: Int) -> String {
    let f = DateComponentsFormatter()
    f.unitsStyle = .abbreviated; f.allowedUnits = [.hour, .minute]
    return f.string(from: TimeInterval(max(0, minutes) * 60)) ?? "–"
}

/// Today only the time.
func fmtMoment(_ unix: Int) -> String {
    let at = Date(timeIntervalSince1970: TimeInterval(unix))
    return Calendar.current.isDateInToday(at) ? at.formatted(date: .omitted, time: .shortened) : fmtWhen(unix)
}

func fmtDay(_ unix: Int) -> String {
    Date(timeIntervalSince1970: TimeInterval(unix)).formatted(date: .abbreviated, time: .omitted)
}

func fmtWhen(_ unix: Int) -> String {
    Date(timeIntervalSince1970: TimeInterval(unix)).formatted(date: .abbreviated, time: .shortened)
}

/// The round button on a card: one thumb is enough, and it never opens the card by accident.
struct RunButton: View {
    @Environment(\.design) private var d
    @Environment(AppModel.self) private var model
    var running: Bool
    var enabled: Bool = true
    var what: String
    var start: () -> Void
    var stop: () -> Void
    @State private var askStop = false

    var body: some View {
        Button {
            Haptics.tap(model.prefs)
            if !running { start() } else if model.prefs.confirmStop { askStop = true } else { stop() }
        } label: {
            Image(systemName: running ? "stop.fill" : "play.fill")
                .font(.headline).contentTransition(.symbolEffect(.replace))
        }
        .buttonStyle(RoundButton(color: running ? Sia.bad : Sia.ok))
        .disabled(!enabled)
        .accessibilityLabel("\(running ? t("stop") : t("start")) \(what)")
        .confirmationDialog(t("ios_stop_confirm", what), isPresented: $askStop, titleVisibility: .visible) {
            Button(t("stop"), role: .destructive, action: stop)
            Button(t("cancel"), role: .cancel) {}
        }
    }
}

/// Solid on purpose: glass on a glass card melts into it and loses its edge.
private struct RoundButton: ButtonStyle {
    var color: Color
    @Environment(\.isEnabled) private var enabled
    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .foregroundStyle(.white)
            .frame(width: 46, height: 46)
            .background(Circle().fill(color.gradient))
            .overlay(Circle().strokeBorder(.white.opacity(0.35), lineWidth: 1))
            .contentShape(Circle())
            .scaleEffect(configuration.isPressed ? 0.9 : 1)
            .opacity(enabled ? 1 : 0.35)
            .animation(.spring(duration: 0.25), value: configuration.isPressed)
    }
}

/// A line of a detail page: what it is on the left, the value on the right.
struct FactRow: View {
    var label: String
    var value: String
    var icon: String? = nil
    var color: Color? = nil
    var body: some View {
        HStack(alignment: .firstTextBaseline, spacing: 10) {
            if let icon { Image(systemName: icon).foregroundStyle(.secondary).frame(width: 22).accessibilityHidden(true) }
            Text(label).foregroundStyle(Color.soft)
            Spacer(minLength: 12)
            Text(value).fontWeight(.semibold).monospacedDigit().multilineTextAlignment(.trailing).foregroundStyle(color ?? .primary)
        }
        .font(.subheadline)
        .padding(.vertical, 7)
        .accessibilityElement(children: .combine)
    }
}

/// A titled glass card on a detail page.
struct DetailCard<Content: View>: View {
    @Environment(\.design) private var d
    var title: String
    var trailing: String = ""
    @ViewBuilder var content: Content
    var body: some View {
        VStack(alignment: .leading, spacing: 8) {
            if !title.isEmpty {
                HStack(alignment: .firstTextBaseline) {
                    Text(title).font(.headline)
                    Spacer()
                    if !trailing.isEmpty { Text(trailing).font(.subheadline.weight(.semibold)).monospacedDigit().foregroundStyle(.secondary) }
                }
            }
            content
        }
        .padding(16)
        .frame(maxWidth: .infinity, alignment: .leading)
        .siaCard(d)
    }
}

/// "Your PC runs an older version" – shown instead of numbers that PC cannot deliver.
struct OldPCNote: View {
    @Environment(\.design) private var d
    @Environment(AppModel.self) private var model
    var body: some View {
        if let ping = model.ping, !ping.canDetails {
            Label(t("d_old_pc", ping.version), systemImage: "arrow.down.app")
                .font(.footnote).padding(14).frame(maxWidth: .infinity, alignment: .leading).siaCard(d, tint: Sia.warn, radius: 16)
        }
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
    /// Why the letter box did not help either (v2.1.6).
    var road = ""
    var body: some View {
        let key: String? = {
            switch conn {
            case .offline:
                switch road {
                case "offline", "silent": return "road_offline"
                case "key", "limit", "gone": return "road_\(road)"
                default: return "offline_banner"
                }
            case .out: return "fleet_out_title"
            case .auth: return "err_auth"; case .locked: return "err_locked"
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
