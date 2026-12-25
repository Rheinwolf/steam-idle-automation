import SwiftUI

/// The log of the PC in a small terminal window: loading rushes through, afterwards it stays live.
struct LogView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    /// Off while the user reads older lines.
    @State private var follow = true

    private var term: Terminal { model.terminal }
    private var ink: TermInk { TermInk(model.prefs.termColor, accent: d.accent) }
    private var font: Font { .system(size: model.prefs.logFontSize, design: .monospaced) }

    var body: some View {
        VStack(spacing: 0) {
            header
            screen
            footer
        }
        .background(Color(hex: 0x05080B).opacity(0.94))
        .clipShape(RoundedRectangle(cornerRadius: d.radius))
        .overlay { RoundedRectangle(cornerRadius: d.radius).strokeBorder(ink.main.opacity(0.35)) }
        .padding(.horizontal, 12).padding(.vertical, 8)
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .environment(\.colorScheme, .dark) // a terminal stays black
    }

    private var header: some View {
        HStack(spacing: 7) {
            ForEach([Sia.bad, Sia.warn, Sia.ok], id: \.self) { Circle().fill($0).frame(width: 11, height: 11) }
            Text("sia@\(model.current?.name ?? "pc")").font(.system(.footnote, design: .monospaced)).lineLimit(1)
                .foregroundStyle(ink.dim).frame(maxWidth: .infinity)
            button(t("term_copy"), "doc.on.doc") { UIPasteboard.general.string = term.text; Haptics.success(model.prefs) }
                .disabled(term.printed == 0)
            button(t(follow ? "term_pause" : "term_resume"), follow ? "pause.fill" : "arrow.down.to.line") { follow.toggle() }
            button(t("term_reload"), "arrow.clockwise") { follow = true; Task { await model.reloadLog() } }
                .disabled(term.phase == .loading)
        }
        .padding(.horizontal, 14).padding(.vertical, 4)
        .background(.white.opacity(0.06))
    }

    private func button(_ label: String, _ icon: String, _ act: @escaping () -> Void) -> some View {
        Button(action: act) { Image(systemName: icon).frame(width: 34, height: 38).contentShape(Rectangle()) }
            .buttonStyle(.plain).foregroundStyle(ink.main).accessibilityLabel(label)
    }

    private var screen: some View {
        ScrollViewReader { proxy in
            ScrollView(model.prefs.termWrap ? .vertical : [.vertical, .horizontal]) {
                LazyVStack(alignment: .leading, spacing: 2) {
                    ForEach(term.rows) { row in
                        line(row)
                            .fixedSize(horizontal: !model.prefs.termWrap, vertical: true)
                            .textSelection(.enabled)
                    }
                    Cursor(color: ink.main, blink: !reduceMotion).id("end")
                }
                .font(font)
                .padding(12)
                .frame(maxWidth: .infinity, alignment: .leading)
            }
            .defaultScrollAnchor(.bottomLeading)
            .siaFollow($follow)
            .onChange(of: term.rows.last?.id) { if follow { proxy.scrollTo("end", anchor: .bottomLeading) } }
            .onChange(of: follow) { if follow { proxy.scrollTo("end", anchor: .bottomLeading) } }
        }
        .environment(\.layoutDirection, .leftToRight)
    }

    private func line(_ row: Terminal.Row) -> Text {
        switch row.kind {
        case .command: return Text("$ ").foregroundStyle(ink.dim) + Text(row.text).bold().foregroundStyle(ink.main)
        case .ok: return Text("[ ok ] ").foregroundStyle(ink.dim) + Text(row.text).foregroundStyle(ink.main)
        case .failed: return Text("[fail] ").bold().foregroundStyle(Sia.bad) + Text(row.text).foregroundStyle(Sia.bad)
        case .log:
            let up = row.text.uppercased()
            let color = up.contains("ERROR") || up.contains("FEHLER") ? Sia.bad : (up.contains("WARN") ? Sia.warn : ink.main)
            guard let gap = row.text.range(of: "  "), row.text.distance(from: row.text.startIndex, to: gap.lowerBound) == 8 else {
                return Text(row.text).foregroundStyle(color)
            }
            return Text(row.text[..<gap.upperBound]).foregroundStyle(ink.dim) + Text(row.text[gap.upperBound...]).foregroundStyle(color)
        }
    }

    private var footer: some View {
        HStack(spacing: 8) {
            switch term.phase {
            case .live:
                Circle().fill(model.conn == .online ? Sia.ok : Sia.bad).frame(width: 7, height: 7)
                Text(model.conn == .online ? t("term_live") : t("offline_banner")).lineLimit(1)
                Spacer()
                Text("\(term.printed)")
            case .failed:
                Button(t("term_reload")) { Task { await model.reloadLog() } }.buttonStyle(.plain).bold()
                Spacer()
            default:
                GeometryReader { g in
                    ZStack(alignment: .leading) {
                        Rectangle().fill(ink.main.opacity(0.15))
                        Rectangle().fill(ink.main).frame(width: g.size.width * CGFloat(term.percent ?? 0) / 100)
                    }
                }
                .frame(height: 9)
                Text(term.percent.map { "\($0) %" } ?? "…").bold()
                if term.goal > 0 { Text("\(term.printed)/\(term.goal)").foregroundStyle(ink.dim) }
            }
        }
        .font(.system(.footnote, design: .monospaced)).monospacedDigit()
        .foregroundStyle(ink.main)
        .padding(.horizontal, 14).padding(.vertical, 9)
        .background(.white.opacity(0.06))
    }
}

/// The colours of the terminal: `green` · `amber` · `white` · `app`.
struct TermInk {
    let main: Color
    var dim: Color { main.opacity(0.6) }
    init(_ name: String, accent: Color) {
        switch name {
        case "amber": main = Color(hex: 0xFFB000)
        case "white": main = Sia.text
        case "app": main = accent
        default: main = Color(hex: 0x3DF56B)
        }
    }
}

private struct Cursor: View {
    var color: Color
    var blink: Bool
    var body: some View {
        TimelineView(.periodic(from: .now, by: 0.5)) { ctx in
            let on = Int(ctx.date.timeIntervalSinceReferenceDate * 2) % 2 == 0
            Text("$ ▌").foregroundStyle(color).opacity(on || !blink ? 1 : 0.35)
        }
        .accessibilityHidden(true)
    }
}

private extension View {
    /// Touching the lines stops following; letting go at the end starts it again. Before iOS 18 only the button does.
    @ViewBuilder func siaFollow(_ follow: Binding<Bool>) -> some View {
        if #available(iOS 18.0, *) {
            defaultScrollAnchor(.topLeading, for: .alignment) // the first lines begin at the top
            .onScrollPhaseChange { _, phase, ctx in
                let g = ctx.geometry
                if phase == .interacting { follow.wrappedValue = false }
                if phase == .idle, g.contentOffset.y + g.containerSize.height >= g.contentSize.height + g.contentInsets.bottom - 40 {
                    follow.wrappedValue = true
                }
            }
        } else {
            self
        }
    }
}
