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
            LogMenu(ink: ink.main) { follow = true; Task { await model.reloadLog() } }
            button(t("term_copy"), "doc.on.doc") { UIPasteboard.general.string = term.copy(); Haptics.success(model.prefs) }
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
                LazyVStack(alignment: .leading, spacing: 3) {
                    ForEach(term.blocks) { block in
                        LogBlock(block: block, color: model.prefs.termColor, accent: d.accent).equatable()
                            .fixedSize(horizontal: !model.prefs.termWrap, vertical: true)
                    }
                    Cursor(color: ink.main, blink: !reduceMotion).id("end")
                }
                .font(font)
                .padding(12)
                .frame(maxWidth: .infinity, alignment: .leading)
            }
            .defaultScrollAnchor(.bottomLeading)
            .siaFollow($follow)
            .onChange(of: term.lastId) { if follow { proxy.scrollTo("end", anchor: .bottomLeading) } }
            .onChange(of: follow) { if follow { proxy.scrollTo("end", anchor: .bottomLeading) } }
        }
        .environment(\.layoutDirection, .leftToRight)
    }

    private var footer: some View {
        HStack(spacing: 8) {
            switch term.phase {
            case .live:
                Circle().fill(model.conn == .online ? Sia.ok : Sia.bad).frame(width: 7, height: 7)
                Text(model.conn != .online ? t("offline_banner") : model.prefs.logEvery == 0 ? t("term_live") : LogMenu.pace(model.prefs.logEvery)).lineLimit(1)
                Spacer()
                Text("\(term.printed)")
            case .failed:
                Button(t(term.broken ? "term_go_on" : "term_reload")) { Task { if term.broken { await model.resumeLog() } else { await model.reloadLog() } } }.buttonStyle(.plain).bold()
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

/// What to load, right where one sees it: how many lines, from where and how the new ones come.
struct LogMenu: View {
    @Environment(AppModel.self) private var model
    var ink: Color
    var reload: () -> Void

    var body: some View {
        Menu {
            part(t("ios_log_lines"), \.logLines, Self.lines, load: true)
            part(t("term_new"), \.logEvery, Self.paces, load: false)
            part(t("term_source"), \.logSource, Self.sources, load: true)
        } label: {
            HStack(spacing: 2) {
                Text(model.prefs.logLines == 0 ? t("term_all") : "\(model.prefs.logLines)").font(.system(.footnote, design: .monospaced)).bold()
                Image(systemName: "chevron.down").font(.caption2)
            }
            .fixedSize().frame(height: 38).padding(.horizontal, 4).contentShape(Rectangle())
        }
        .buttonStyle(.plain).foregroundStyle(ink).tint(ink)
        .accessibilityLabel(t("ios_log_lines")).accessibilityValue(model.prefs.logLines == 0 ? t("term_all") : "\(model.prefs.logLines)")
    }

    private func part<V: Hashable>(_ title: String, _ key: WritableKeyPath<AppPrefs, V>, _ all: [(V, String)], load: Bool) -> some View {
        let now = Binding<V>(get: { model.prefs[keyPath: key] }, set: { new in
            guard new != model.prefs[keyPath: key] else { return }
            var p = model.prefs; p[keyPath: key] = new; model.setPrefs(p)
            if load { reload() }
        })
        let best = AppPrefs.recommended[keyPath: key]
        return Picker(title, selection: now) {
            ForEach(all, id: \.0) { Text($0.0 == best ? "\($0.1) \(t("ios_recommended"))" : $0.1).tag($0.0) }
        }
        .pickerStyle(.menu)
    }

    static var lines: [(Int, String)] { AppPrefs.logChoices.map { ($0, $0 == 0 ? t("term_all_long") : "\($0)") } }
    static var paces: [(Int, String)] { AppPrefs.logPaces.map { ($0, pace($0)) } }
    static var sources: [(String, String)] { [("file", t("term_src_file")), ("app", t("term_src_app"))] }
    static func pace(_ every: Int) -> String { every == 0 ? t("term_now") : every < 0 ? t("term_by_hand") : t("term_every_s", "\(every)") }
}

/// Fifty lines as one text. It is drawn again only when lines come to it.
private struct LogBlock: View, Equatable {
    let block: Terminal.Block
    let color: String
    let accent: Color

    nonisolated static func == (a: LogBlock, b: LogBlock) -> Bool { a.block == b.block && a.color == b.color && a.accent == b.accent }

    var body: some View {
        Text(text).lineSpacing(3).textSelection(.enabled)
    }

    private var text: AttributedString {
        let ink = TermInk(color, accent: accent)
        var out = AttributedString()
        func add(_ s: some StringProtocol, _ color: Color, bold: Bool = false) {
            var part = AttributedString(String(s))
            part.foregroundColor = color
            if bold { part.inlinePresentationIntent = .stronglyEmphasized }
            out += part
        }
        for (i, row) in block.rows.enumerated() {
            if i > 0 { out += AttributedString("\n") }
            switch row.kind {
            case .command: add("$ ", ink.dim); add(row.text, ink.main, bold: true)
            case .ok: add("[ ok ] ", ink.dim); add(row.text, ink.main)
            case .wait: add("[wait] ", Sia.warn, bold: true); add(row.text, Sia.warn)
            case .failed: add("[fail] ", Sia.bad, bold: true); add(row.text, Sia.bad)
            case .log:
                let up = row.text.uppercased()
                let color = up.contains("ERROR") || up.contains("FEHLER") ? Sia.bad : (up.contains("WARN") ? Sia.warn : ink.main)
                if let gap = row.text.range(of: "  "), row.text.distance(from: row.text.startIndex, to: gap.lowerBound) == 8 {
                    add(row.text[..<gap.upperBound], ink.dim); add(row.text[gap.upperBound...], color)
                } else {
                    add(row.text, color)
                }
            }
        }
        return out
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
