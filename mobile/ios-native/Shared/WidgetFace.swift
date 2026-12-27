import AppIntents
import SwiftUI
import WidgetKit

/// Everything one picture of a widget is made of.
struct WidgetScene {
    enum State { case numbers, closed, notYet, noPC, loading }

    var look = WidgetLook()
    var pcId: String?, pcName = "", demo = false
    var news = WidgetNews()
    var state = State.numbers
    /// Name of the app's accent colour, for `WidgetAccent.app`.
    var accent = "steam"
    var pictures = true
    var size = CGSize(width: 158, height: 158)

    init(look: WidgetLook = WidgetLook(), pc: PC? = nil, news: WidgetNews? = nil, share: WidgetShare? = nil, size: CGSize) {
        self.look = look; self.size = size
        pcId = pc?.id; pcName = pc?.name ?? ""; demo = pc?.id == Demo.id
        self.news = news ?? WidgetNews()
        accent = share?.accent ?? "steam"; pictures = share?.covers ?? true
        if share == nil { state = SharedBox.available ? .notYet : .closed } else if pc == nil { state = .noPC } else if self.news.time == nil, self.news.trouble.isEmpty { state = .loading }
    }

    static func sample(_ look: WidgetLook = WidgetLook(), _ size: CGSize) -> WidgetScene {
        var n = WidgetNews()
        n.time = Date(); n.may = true; n.freeAvailable = true
        n.playtime = .init(running: true, active: 7, done: 1100, total: 1510, share: 0.73, eta: "3 d 4 h")
        n.achievements = .init(running: true, active: 1, done: 3400, total: 5100, share: 0.67, eta: "12 d")
        n.free = .init(running: true, done: 120, total: 150, share: 0.8)
        n.rows = [("Portal 2", 0.8), ("Terraria", 0.55), ("Hades", 0.4), ("Celeste", 0.3), ("Factorio", 0.2), ("Subnautica", 0.15), ("Balatro", 0.1)].enumerated().map {
            WidgetNews.Row(appid: -$0.offset - 1, name: $0.element.0, mode: "playtime", progress: $0.element.1, hours: 26 * $0.element.1, goal: 26)
        }
        var s = WidgetScene(look: look, size: size)
        s.pcName = "PC"; s.news = n; s.state = .numbers; s.pictures = false
        return s
    }
}

/// The colours of one widget.
struct WidgetInk {
    var ground: [Color], text: Color, soft: Color, track: Color, accent: Color, bad: Color

    init(_ look: WidgetLook, accent name: String, dark: Bool) {
        let name = look.accent == .app ? name : look.accent.rawValue
        if dark {
            ground = [Sia.card2, Sia.bg]; text = Sia.text; soft = Sia.muted; track = .white.opacity(0.13); accent = Sia.accent(name); bad = Sia.bad
        } else { // the bright colours of the dark app would vanish on white
            let deep: [String: UInt32] = ["steam": 0x1779BA, "purple": 0x7444DB, "green": 0x24893F, "orange": 0xC2600A, "pink": 0xCB2F80, "teal": 0x0B8579]
            ground = [.white, Color(hex: 0xEEF3F8)]; text = Color(hex: 0x15202B); soft = Color(hex: 0x54677A); track = .black.opacity(0.1)
            accent = Color(hex: deep[name] ?? deep["steam"]!); bad = Color(hex: 0xC62828)
        }
    }
}

/// The widget itself on the home screen: small, medium, large and, on an iPad, extra large.
struct WidgetFace: View {
    var scene: WidgetScene
    /// false: only a picture, for the page in the app.
    var live = true
    @Environment(\.colorScheme) private var phone
    @ScaledMetric(relativeTo: .body) private var writing: CGFloat = 1

    private var look: WidgetLook { scene.look }
    private var news: WidgetNews { scene.news }
    private var scale: CGFloat { min(1.4, max(0.85, writing)) * CGFloat(look.size) / 100 }
    static func dark(_ look: WidgetLook, _ phone: ColorScheme) -> Bool { look.scheme == .dark || (look.scheme == .system && phone == .dark) }
    private var ink: WidgetInk { WidgetInk(look, accent: scene.accent, dark: Self.dark(look, phone)) }

    var body: some View {
        if scene.state != .numbers || news.time == nil { note } else { numbers }
    }

    // MARK: - with numbers

    private var numbers: some View {
        let games = look.pick(news), all = look.part == .all
        let plan = WidgetPlan(scene.size, look, count: all ? 2 : games.count, scale: scale)
        return Group {
            if plan.wide {
                HStack(alignment: .top, spacing: 16) {
                    head(plan).frame(width: (scene.size.width - 2 * WidgetPlan.edge - 16) * 0.46)
                    rows(games, plan).frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .center)
                }
            } else {
                VStack(spacing: 10) {
                    head(plan).frame(maxHeight: plan.rows > 0 ? nil : .infinity)
                    if plan.rows > 0 { rows(games, plan); Spacer(minLength: 0) }
                }
            }
        }
        .padding(WidgetPlan.edge)
        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)
    }

    private func words(_ text: String, _ size: CGFloat, _ color: Color, bold: Bool = false) -> some View {
        Text(text).font(.system(size: size * scale, weight: bold ? .semibold : .regular)).foregroundStyle(color).lineLimit(1).minimumScaleFactor(0.75)
    }

    private func head(_ plan: WidgetPlan) -> some View {
        let part = look.part.main, n = WidgetWords(news, part)
        let trouble = news.trouble.isEmpty ? "" : (news.trouble == WidgetNews.off ? t("wg_off") : news.trouble)
        let state = t(n.module.running ? "state_live" : "state_idle"), said = trouble.isEmpty ? n.wait : trouble
        // a small widget has no rows, so the other two areas stand below the big number there
        let other = look.part == .all && plan.rows == 0 ? [Part.achievements, .free].map { "\($0.label): \(WidgetWords(news, $0).short)" } : []
        let named = (look.name || scene.demo) && !scene.pcName.isEmpty
        return VStack(alignment: .leading, spacing: 0) {
            HStack(spacing: 6) {
                Circle().fill(trouble.isEmpty ? (n.module.running ? ink.accent : ink.soft) : ink.bad).frame(width: 7, height: 7).accessibilityHidden(true)
                words(named ? "\(part.label) · \(scene.pcName)" : part.label, 12, ink.soft, bold: true)
                    .accessibilityLabel([part.label, scene.pcName, trouble.isEmpty ? state : trouble].joined(separator: ", "))
                Spacer(minLength: 0)
                if look.refresh { button("arrow.clockwise", t("wg_now"), 12, ink.soft, "") }
            }
            .frame(height: 20 * scale)
            HStack(spacing: 6) {
                Text(n.big).font(.figure(32 * scale)).foregroundStyle(ink.text).lineLimit(1).minimumScaleFactor(0.45).contentTransition(.numericText()).widgetAccentable()
                Spacer(minLength: 0)
                if let act = look.act(news) {
                    let stop = act.hasSuffix("_stop")
                    button(stop ? "stop.fill" : "play.fill", t(stop ? "in_stop_sum" : "in_start_sum", part.label), 15, ink.accent, act)
                        .background(ink.accent.opacity(0.18), in: Circle())
                }
            }
            .frame(height: 42 * scale)
            bar(n.module.share, 6).padding(.vertical, 4)
            if plan.line {
                words(!said.isEmpty && !plan.eta ? said : other.first ?? n.line, 12, !trouble.isEmpty && !plan.eta ? ink.bad : ink.soft).frame(height: 17 * scale)
            }
            if plan.eta {
                words(!said.isEmpty ? said : other.last ?? (n.module.running && !n.eta.isEmpty ? n.eta : state), 12, trouble.isEmpty ? ink.soft : ink.bad).frame(height: 17 * scale)
            }
            if plan.foot, let time = news.time {
                Text(t("wg_as_of", WidgetWords.clock(time))).font(.system(size: 11 * scale)).foregroundStyle(ink.soft.opacity(0.85)).lineLimit(1)
                    .minimumScaleFactor(0.75).frame(height: 17 * scale)
            }
        }
        .invalidatable(live)
        .frame(maxWidth: .infinity, alignment: .leading)
    }

    private func bar(_ share: Double, _ height: CGFloat) -> some View {
        GeometryReader { g in
            ZStack(alignment: .leading) {
                Capsule().fill(ink.track)
                if share > 0 { Capsule().fill(ink.accent).frame(width: max(height, g.size.width * min(1, share))).widgetAccentable() }
            }
        }
        .frame(height: height).accessibilityHidden(true)
    }

    @ViewBuilder private func button(_ icon: String, _ label: String, _ size: CGFloat, _ color: Color, _ act: String) -> some View {
        let picture = Image(systemName: icon).font(.system(size: size * scale, weight: .bold)).foregroundStyle(color).frame(width: 32, height: 32).contentShape(Rectangle())
        if live, let pc = scene.pcId {
            Button(intent: PressWidget(pc: pc, act: act)) { picture }.buttonStyle(.plain).accessibilityLabel(label)
        } else { picture }
    }

    @ViewBuilder private func rows(_ games: [WidgetNews.Row], _ plan: WidgetPlan) -> some View {
        let high = WidgetPlan.row(look, scale)
        VStack(spacing: 0) {
            if look.part == .all {
                ForEach([Part.achievements, .free].prefix(plan.rows), id: \.self) { part in
                    let n = WidgetWords(news, part)
                    row(part.label, n.short, n.module.share, nil).frame(height: high)
                }
            } else {
                ForEach(games.prefix(plan.rows)) { game in
                    let one = row(game.name, WidgetWords.value(game, look.value), game.progress, game).frame(height: high)
                    if live, look.tap == .page { Link(destination: look.link(scene.pcId, game: game.appid)) { one } } else { one }
                }
            }
        }
        .invalidatable(live)
    }

    private func row(_ name: String, _ value: String, _ share: Double, _ game: WidgetNews.Row?) -> some View {
        HStack(spacing: 9) {
            if let game, look.covers { TinyCover(appid: game.appid, name: game.name, progress: game.progress, picture: scene.pictures, width: 25, fill: look.fill) }
            VStack(spacing: 4) {
                HStack(spacing: 6) {
                    words(name, 12.5, ink.text)
                    Spacer(minLength: 0)
                    words(value, 12, ink.soft).monospacedDigit().layoutPriority(1)
                }
                bar(share, 3)
            }
        }
        .accessibilityElement(children: .combine)
    }

    // MARK: - without

    private var note: some View {
        let small = scene.size.width < 280
        return VStack(spacing: 8) {
            Image(systemName: icon).font(.system(size: 20 * scale, weight: .semibold)).foregroundStyle(ink.accent).widgetAccentable()
            Text(text).font(.system(size: (small ? 11.5 : 13) * scale)).foregroundStyle(ink.text).multilineTextAlignment(.center).minimumScaleFactor(0.7)
            if scene.state == .numbers, look.refresh { button("arrow.clockwise", t("wg_now"), 14, ink.accent, "") }
        }
        .padding(WidgetPlan.edge)
        .frame(maxWidth: .infinity, maxHeight: .infinity)
    }

    private var icon: String {
        switch scene.state { case .closed: return "lock.fill"; case .notYet: return "arrow.up.forward.app"; case .noPC: return "desktopcomputer"; case .loading: return "hourglass"; case .numbers: return "wifi.slash" }
    }
    private var text: String { WidgetWords.why(scene) }
}

/// The numbers of one area in words.
struct WidgetWords {
    var module: WidgetNews.Module
    var big: String, line: String, eta: String, wait: String
    /// For the row under "Everything at a glance".
    var short: String

    init(_ n: WidgetNews, _ part: Part) {
        func number(_ v: Int) -> String { v.formatted() }
        let m: WidgetNews.Module
        switch part {
        case .playtime:
            m = n.playtime; big = Self.percent(m.share); line = t("d_done_of", m.done, m.total); short = big
        case .achievements:
            m = n.achievements; big = number(m.done); line = t("d_of_n", number(m.total)); short = Self.percent(m.share)
        case .free:
            m = n.free; big = number(m.done); line = "\(t("k_waiting")): \(number(max(0, m.total - m.done)))"; short = big
        }
        module = m
        eta = m.eta.isEmpty ? "" : "\(t("k_eta")): \(m.eta)"
        wait = m.running ? waitText(m.wait) ?? "" : ""
    }

    static func percent(_ share: Double) -> String { "\(Int((share * 100).rounded())) %" }
    static func hours(_ h: Double) -> String { h.formatted(.number.precision(.fractionLength(h >= 100 ? 0 : 1))) }

    static func value(_ g: WidgetNews.Row, _ how: WidgetValue) -> String {
        if g.mode == "achievements", g.total > 0, how != .share { return "\(g.unlocked) / \(g.total)" }
        guard how != .share, let has = g.hours, let goal = g.goal else { return percent(g.progress) }
        return how == .hours ? t("hours_of", hours(has), hours(goal)) : t("hours", hours(max(0, goal - has)))
    }

    /// The time, and the day once it is not today any more.
    static func clock(_ time: Date) -> String {
        Calendar.current.isDateInToday(time) ? time.formatted(date: .omitted, time: .shortened) : time.formatted(.dateTime.day().month(.abbreviated).hour().minute())
    }

    /// Why there are no numbers.
    static func why(_ s: WidgetScene) -> String {
        switch s.state {
        case .closed: return t("wi_closed")
        case .notYet: return t("w_open_once")
        case .noPC: return t("in_no_pc")
        case .loading: return t("wg_loading")
        case .numbers: return s.news.trouble == WidgetNews.off ? t("wg_off") : s.news.trouble
        }
    }
}

/// The cover that fills up with colour, small enough for a widget.
struct TinyCover: View {
    var appid: Int, name: String, progress: Double
    var picture = true
    var width: CGFloat = 56
    var fill = true

    var body: some View {
        let height = width * 1.5
        ZStack(alignment: .bottom) {
            if fill { art.grayscale(1).opacity(0.5) }
            art.mask(alignment: .bottom) { Rectangle().frame(height: fill ? height * progress : height) }
        }
        .frame(width: width, height: height)
        .clipShape(RoundedRectangle(cornerRadius: width / 6, style: .continuous))
        .accessibilityElement().accessibilityLabel(name).accessibilityValue(WidgetWords.percent(progress))
    }

    @ViewBuilder private var art: some View {
        if picture, let image = UIImage(contentsOfFile: SharedBox.picture(appid).path) {
            Image(uiImage: image).resizable().scaledToFill().frame(width: width, height: width * 1.5).clipped()
        } else {
            Rectangle().fill(Sia.accent("steam").gradient)
                .overlay(Text(name.prefix(1).uppercased()).font(.figure(width / 2.4)).foregroundStyle(.white))
                .frame(width: width, height: width * 1.5)
        }
    }
}

private extension View {
    /// Grey while a button of the widget works, until the new numbers are there.
    @ViewBuilder func invalidatable(_ on: Bool) -> some View { if on { invalidatableContent() } else { self } }
}
