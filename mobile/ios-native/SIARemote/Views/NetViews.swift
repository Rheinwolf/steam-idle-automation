import SwiftUI

/// v4.8.9: the PC lost its internet. While that lasts, and for a day after it, the first page says so.
struct NetCard: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    var net: Net
    var text: String

    var body: some View {
        if net.state == "online", let r = net.report {
            VStack(alignment: .leading, spacing: 0) {
                Button { Haptics.tap(model.prefs); model.showBoard(r) } label: { row(r.icon, r.color, chevron: true) }.buttonStyle(.plain)
                Divider().padding(.horizontal, 14)
                ViewThatFits(in: .horizontal) {
                    HStack { more; Spacer(minLength: 16); read(r) }
                    VStack(alignment: .leading, spacing: 12) { read(r); more }
                }
                .font(.subheadline.weight(.semibold)).buttonStyle(.borderless).tint(d.accent)
                .padding(.horizontal, 14).padding(.vertical, 12)
            }
            .siaCard(d, radius: max(12, d.radius - 4))
        } else {
            row(net.state == "checking" ? "arrow.triangle.2.circlepath" : "wifi.slash", Sia.warn, chevron: false)
                .siaCard(d, tint: Sia.warn, radius: max(12, d.radius - 4))
        }
    }

    private var more: some View { NavigationLink(value: Route.internet) { Text(t("net_hist")).lineLimit(1) } }
    private func read(_ r: NetReport) -> some View {
        Button { withAnimation(.spring(duration: 0.35)) { model.markRead(r) } } label: { Label(t("net_read"), systemImage: "checkmark").lineLimit(1) }
            .accessibilityIdentifier("net-read")
    }

    private func row(_ icon: String, _ color: Color, chevron: Bool) -> some View {
        HStack(spacing: 12) {
            Image(systemName: icon).font(.title3).foregroundStyle(color).frame(width: 30)
                .symbolEffect(.pulse, isActive: !chevron)
            VStack(alignment: .leading, spacing: 2) {
                Text(t("net_title")).font(.subheadline.weight(.semibold))
                Text(text).font(.footnote).foregroundStyle(Color.soft).multilineTextAlignment(.leading)
            }
            Spacer(minLength: 0)
            if chevron { Image(systemName: "chevron.right").font(.footnote.weight(.semibold)).foregroundStyle(.tertiary) }
        }
        .padding(14).contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}

extension Net {
    /// What the first page says, nil = nothing worth a card. A finished report stays for a day or until it was read.
    func card(now: Int = Int(Date().timeIntervalSince1970), read: Bool = false) -> String? {
        if state == "offline" { return t("net_state_offline", fmtSpan(seconds)) }
        if state == "checking" { return t("net_checking") }
        if let r = report, r.done, !read, now - r.end < 86_400 { return t(r.title) }
        return nil
    }
}

extension NetReport {
    var icon: String { verdict == "good" ? "checkmark.circle.fill" : (verdict == "partly" ? "exclamationmark.triangle.fill" : "questionmark.circle.fill") }
    var color: Color { verdict == "good" ? Sia.ok : (verdict == "partly" ? Sia.warn : Sia.muted) }
}

/// The board about an outage: it lies over the app once, when the PC is back and has compared everything with Steam.
/// Its button marks it as read, swiping it away only closes it.
struct NetBoard: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @Environment(\.dismiss) private var dismiss
    var report: NetReport
    @State private var landed = false

    var body: some View {
        ScrollView {
            VStack(spacing: 20) {
                Image(systemName: report.icon).font(.system(size: 68, weight: .semibold)).foregroundStyle(report.color)
                    .symbolEffect(.bounce, value: landed).accessibilityHidden(true)
                VStack(spacing: 6) {
                    Text(t(report.title)).font(.title2.weight(.bold)).accessibilityAddTraits(.isHeader)
                    if !report.sub.isEmpty { Text(t(report.sub)).foregroundStyle(Color.soft) }
                }
                .multilineTextAlignment(.center)
                Tracks(report: report)
                VStack(alignment: .leading, spacing: 12) {
                    ForEach(Array(report.lines.enumerated()), id: \.offset) { _, line in point(line) }
                }
                .frame(maxWidth: .infinity, alignment: .leading)
            }
            .padding(24)
        }
        .safeAreaInset(edge: .bottom) {
            Button { model.markRead(report); dismiss() } label: { Text(t("net_read")).font(.headline).frame(maxWidth: .infinity).padding(.vertical, 6) }
                .siaProminentButton(d, tint: d.accent)
                .padding(.horizontal, 24).padding(.bottom, 12)
        }
        .presentationDetents([.fraction(0.8), .large])
        .presentationDragIndicator(.visible)
        .onAppear {
            landed = true
            if report.verdict == "good" { Haptics.success(model.prefs) } else { Haptics.tap(model.prefs) }
        }
    }

    private func point(_ line: NetLine) -> some View {
        let look: (String, Color) = switch line.mark {
        case "ok": ("checkmark.circle.fill", Sia.ok)
        case "missing": ("xmark.circle.fill", Sia.bad)
        case "waiting": ("clock.fill", Sia.warn)
        case "info": ("arrow.clockwise.circle.fill", d.accent)
        default: ("questionmark.circle.fill", Sia.muted)
        }
        return HStack(spacing: 12) {
            Image(systemName: look.0).foregroundStyle(look.1).font(.title3).frame(width: 28).accessibilityHidden(true)
            Text(t(line.key, line.count.formatted()))
        }
        .accessibilityElement(children: .combine)
    }
}

/// The whole story as a picture: the line of the internet has a hole, the line of the games has none.
private struct Tracks: View {
    @Environment(\.design) private var d
    @Environment(\.accessibilityReduceMotion) private var calm
    var report: NetReport
    @State private var drawn = 0.0

    var body: some View {
        VStack(spacing: 12) {
            Text(t("net_off_for", fmtSpan(report.seconds))).font(.headline)
            Group {
                track("wifi", Sia.bad) {
                    Line(from: 0, to: 0.25, drawn: drawn).stroke(Sia.ok, style: StrokeStyle(lineWidth: 6, lineCap: .round))
                    Line(from: 0.32, to: 0.68, drawn: drawn).stroke(Sia.bad, style: StrokeStyle(lineWidth: 3, lineCap: .round, dash: [1, 9]))
                    Line(from: 0.75, to: 1, drawn: drawn).stroke(Sia.ok, style: StrokeStyle(lineWidth: 6, lineCap: .round))
                }
                track("gamecontroller.fill", Sia.ok) {
                    Line(from: 0, to: 1, drawn: drawn).stroke(Sia.ok, style: StrokeStyle(lineWidth: 6, lineCap: .round))
                }
            }
            .accessibilityHidden(true)
            HStack {
                Text(clock(report.start)).frame(maxWidth: .infinity)
                Text(clock(report.end)).frame(maxWidth: .infinity)
            }
            .font(.footnote.weight(.semibold)).monospacedDigit().foregroundStyle(Color.soft).padding(.leading, 40)
        }
        .padding(16)
        .siaCard(d)
        .onAppear { if calm { drawn = 1 } else { withAnimation(.easeInOut(duration: 1.4).delay(0.3)) { drawn = 1 } } }
    }

    private func track<L: View>(_ icon: String, _ color: Color, @ViewBuilder _ lines: () -> L) -> some View {
        HStack(spacing: 12) {
            Image(systemName: icon).foregroundStyle(color).frame(width: 28)
            ZStack { lines() }.frame(height: 20)
        }
    }

    private func clock(_ unix: Int) -> String { Date(timeIntervalSince1970: TimeInterval(unix)).formatted(date: .omitted, time: .shortened) }
}

/// A piece of a level line, drawn as far as `drawn` (0 to 1) has come.
private struct Line: Shape {
    var from: Double, to: Double, drawn: Double
    var animatableData: Double { get { drawn } set { drawn = newValue } }
    func path(in rect: CGRect) -> Path {
        var p = Path()
        let end = min(to, drawn)
        guard end > from else { return p }
        p.move(to: CGPoint(x: rect.minX + rect.width * from, y: rect.midY))
        p.addLine(to: CGPoint(x: rect.minX + rect.width * end, y: rect.midY))
        return p
    }
}
