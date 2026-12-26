import SwiftUI

/// Paper looks the same by day and by night, so this page brings its own colours. Every view on it names its colour:
/// a forced light mode would also turn the title of the navigation bar black.
private enum Desk {
    static let ink = Color(hex: 0x1F2A44), faded = Color(hex: 0x5B657D), line = Color(hex: 0xC9CCD2)
    static let paper = Color(hex: 0xF3F2EC), card = Color(hex: 0xDFE7E1)
    static let folder = Color(hex: 0x3F7277), folderDark = Color(hex: 0x2C5358)
    static let red = Color(hex: 0xC23A2E), marker = Color(hex: 0xF3D64A), night = Color(hex: 0x2F4A86), day = Color(hex: 0xD9BF42)

    static func register(_ s: ReviewSheet) -> Color {
        switch s {
        case .cover: paper
        case .card: card
        case .shift: Color(hex: 0xB9D2E6)
        case .duty: Color(hex: 0xF0C98F)
        case .medal: Color(hex: 0xE7B3A8)
        case .letter: Color(hex: 0xD6CDEA)
        case .replay: Color(hex: 0xBFE0D0)
        }
    }
}

private func typed(_ style: Font.TextStyle) -> Font { .system(style, design: .monospaced).weight(.bold) }
private func span(_ seconds: Int) -> String { fmtH(Double(seconds) / 3600) }

/// The personnel file of the PC: a folder with registers on top, one sheet per page (PC v5.1.5+).
struct ReviewView: View {
    @Environment(AppModel.self) private var model
    @State private var shown: YearReview?
    @State private var year = 0 // 0 = the PC chooses
    @State var sheet: ReviewSheet

    var body: some View {
        Group {
            if let r = shown {
                VStack(spacing: 0) {
                    Registers(review: r, sheet: $sheet)
                    TabView(selection: $sheet) {
                        ForEach(r.sheets) { s in
                            Leaf(review: r, sheet: s, here: s == sheet, waiting: year != 0 && year != r.year) { year = $0 }
                                .padding(.horizontal, 8).padding(.bottom, 10).tag(s)
                        }
                    }
                    .tabViewStyle(.page(indexDisplayMode: .never))
                }
                .background(Desk.folder, in: RoundedRectangle(cornerRadius: 22, style: .continuous))
                .clipShape(RoundedRectangle(cornerRadius: 22, style: .continuous))
                .foregroundStyle(Desk.ink)
                .frame(maxWidth: 760)
                .padding(.horizontal, 8).padding(.bottom, 8)
            } else {
                ProgressView().controlSize(.large)
            }
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .background { PageBackdrop() }
        .navigationTitle(t("rv_button"))
        .navigationBarTitleDisplayMode(.inline)
        .task(id: year) {
            while !Task.isCancelled { // Steam may take a while, and so may a PC that has just woken up
                if let r = await model.review(year) { shown = r }
                if let r = shown, !r.asking, year == 0 || r.year == year { break }
                try? await Task.sleep(for: .seconds(3))
            }
        }
        .onChange(of: shown?.sheets) { _, all in if let all, !all.contains(sheet) { sheet = .cover } }
    }
}

private struct Registers: View {
    var review: YearReview
    @Binding var sheet: ReviewSheet

    var body: some View {
        ScrollViewReader { reader in
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(alignment: .bottom, spacing: 4) {
                    ForEach(review.sheets) { s in
                        let on = s == sheet
                        Button { if review.moves { withAnimation { sheet = s } } else { sheet = s } } label: {
                            Text(s == .cover ? String(review.year) : t("rv_tab_\(s.rawValue)"))
                                .font(.subheadline.weight(on ? .bold : .medium)).lineLimit(1)
                                .padding(.horizontal, 14).frame(minHeight: on ? 46 : 40)
                                .background(Desk.register(s), in: UnevenRoundedRectangle(topLeadingRadius: 12, topTrailingRadius: 12, style: .continuous))
                                .overlay { if !on { UnevenRoundedRectangle(topLeadingRadius: 12, topTrailingRadius: 12, style: .continuous).fill(.black.opacity(0.16)).allowsHitTesting(false) } }
                                .contentShape(Rectangle())
                        }
                        .buttonStyle(.plain).id(s)
                        .accessibilityAddTraits(on ? .isSelected : [])
                    }
                }
                .padding(.horizontal, 14).padding(.top, 12)
            }
            .onChange(of: sheet, initial: true) { _, s in withAnimation { reader.scrollTo(s, anchor: .center) } }
        }
    }
}

/// One sheet of paper.
private struct Leaf: View {
    var review: YearReview, sheet: ReviewSheet, here: Bool, waiting: Bool
    var choose: (Int) -> Void

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 16) {
                if sheet != .cover { Text(t(sheet == .letter ? "rv_letter_title" : "rv_tab_\(sheet.rawValue)")).font(typed(.title2)).accessibilityAddTraits(.isHeader) }
                switch sheet {
                case .cover: Cover(review: review, waiting: waiting, choose: choose)
                case .card: TimeCard(review: review)
                case .shift: Shifts(review: review)
                case .duty: if review.top.isEmpty { Small(t("rv_note_none")) } else { Duties(top: review.top) }
                case .medal: Medals(review: review)
                case .letter: Reference(review: review, here: here)
                case .replay: ReplaySheet(review: review)
                }
            }
            .frame(maxWidth: .infinity, alignment: .leading)
            .padding(.horizontal, 20).padding(.vertical, 22)
        }
        .siaRehearsalScroll()
        .background(sheet == .card ? Desk.card : Desk.paper, in: RoundedRectangle(cornerRadius: 6))
        .clipShape(RoundedRectangle(cornerRadius: 6))
        .shadow(color: .black.opacity(0.25), radius: 4, y: 2)
    }
}

// MARK: - small things on paper

private struct Small: View {
    var text: String
    init(_ text: String) { self.text = text }
    var body: some View { Text(text).font(.subheadline).foregroundStyle(Desk.faded).fixedSize(horizontal: false, vertical: true) }
}

private struct Rule: View { var body: some View { Desk.line.frame(height: 1) } }

private struct Entry: View {
    var label: String, value: String
    var body: some View {
        VStack(alignment: .leading, spacing: 1) {
            Text(label).font(.caption).foregroundStyle(Desk.faded)
            Text(value).font(.title3.weight(.semibold)).monospacedDigit()
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .accessibilityElement(children: .combine)
    }
}

private struct Entries: View {
    var all: [(String, String)]
    var body: some View {
        LazyVGrid(columns: [GridItem(.flexible(), spacing: 16, alignment: .top), GridItem(.flexible(), alignment: .top)], alignment: .leading, spacing: 14) {
            ForEach(Array(all.enumerated()), id: \.offset) { _, e in Entry(label: t(e.0), value: e.1) }
        }
    }
}

/// Twelve bars with their numbers on top.
private struct Months: View {
    var values: [Int], color: Color, most: Color
    var label: (Int) -> String

    var body: some View {
        let names = CalendarDay.months, peak = max(1, values.max() ?? 0)
        HStack(alignment: .bottom, spacing: 3) {
            ForEach(0..<12, id: \.self) { i in
                let v = i < values.count ? values[i] : 0
                VStack(spacing: 3) {
                    if v > 0 {
                        Text(label(v)).font(.caption2).lineLimit(1).minimumScaleFactor(0.5)
                        UnevenRoundedRectangle(topLeadingRadius: 3, topTrailingRadius: 3).fill(v == peak ? most : color)
                            .frame(height: max(2, 110 * CGFloat(v) / CGFloat(peak))).padding(.horizontal, 3)
                    }
                    Rule()
                    Text(names[i]).font(.caption2).foregroundStyle(Desk.faded).lineLimit(1).minimumScaleFactor(0.5)
                }
                .frame(maxWidth: .infinity)
                .accessibilityElement(children: .combine)
            }
        }
        .frame(minHeight: 150, alignment: .bottom)
    }
}

/// The games as a list, marked with a yellow pen as far as their hours go.
private struct Duties: View {
    @Environment(\.design) private var design
    var top: [YearReview.Duty]
    var body: some View {
        ForEach(Array(top.enumerated()), id: \.offset) { i, d in
            HStack(spacing: 10) {
                Text("\(i + 1).").font(typed(.footnote)).foregroundStyle(Desk.faded).frame(minWidth: 26, alignment: .leading)
                if design.covers, d.appid > 0, !Demo.isDemo(d.appid) {
                    AsyncImage(url: URL(string: "https://cdn.cloudflare.steamstatic.com/steam/apps/\(d.appid)/header.jpg")) { $0.resizable().scaledToFill() } placeholder: { Desk.line }
                        .frame(width: 64, height: 30).clipShape(RoundedRectangle(cornerRadius: 4)).accessibilityHidden(true)
                }
                VStack(alignment: .leading, spacing: 3) {
                    HStack {
                        Text(d.name.isEmpty ? t("rv_game_n", i + 1) : d.name).font(.subheadline.weight(.semibold)).lineLimit(1)
                        Spacer(minLength: 8)
                        Text("\(span(d.seconds)) h").font(.subheadline).monospacedDigit().layoutPriority(1)
                    }
                    GeometryReader { g in
                        RoundedRectangle(cornerRadius: 2).fill(Desk.marker).frame(width: g.size.width * min(1, max(0.02, CGFloat(d.seconds) / CGFloat(max(1, top[0].seconds)))))
                    }
                    .frame(height: 6)
                }
            }
            .accessibilityElement(children: .combine)
        }
    }
}

// MARK: - the sheets

private struct Cover: View {
    var review: YearReview, waiting: Bool
    var choose: (Int) -> Void

    private var number: some View { Text(String(review.year)).font(.system(size: 50, weight: .bold, design: .monospaced)).foregroundStyle(Desk.red) }

    var body: some View {
        let since = review.since?.text ?? "–"
        HStack(alignment: .top) {
            VStack(alignment: .leading, spacing: 0) {
                Text(t("rv_file")).font(typed(.body)).accessibilityAddTraits(.isHeader)
                if review.years.count > 1 {
                    Menu {
                        Picker(t("rv_year"), selection: Binding(get: { review.year }, set: choose)) { ForEach(review.years, id: \.self) { Text(String($0)).tag($0) } }
                    } label: {
                        HStack(spacing: 6) { number; if waiting { ProgressView().tint(Desk.faded) } else { Image(systemName: "chevron.down").font(.headline).foregroundStyle(Desk.red) } }
                    }
                } else { number }
            }
            Spacer(minLength: 0)
            Portrait().frame(width: 104, height: 127).rotationEffect(.degrees(3)).padding(.top, 10).accessibilityHidden(true)
        }
        ForEach([("rv_name", t("rv_name_value")), ("rv_dept", t("rv_dept_value")), ("rv_since", since)], id: \.0) { label, value in
            VStack(alignment: .leading, spacing: 2) {
                Text(t(label)).font(.caption).foregroundStyle(Desk.faded)
                Text(value).font(typed(.body))
                Rule()
            }
            .accessibilityElement(children: .combine)
        }
        VStack(alignment: .leading, spacing: 3) {
            Text(t("rv_hours_big", span(review.seconds))).font(.figure(40)).lineLimit(1).minimumScaleFactor(0.4)
            Small(t("rv_hours_sub"))
            if review.clock > 0 { Small(t("rv_clock_sub", span(review.clock))) }
        }
        Coffee().frame(width: 84, height: 84).frame(maxWidth: .infinity, alignment: .trailing).padding(.trailing, 12).accessibilityHidden(true)
        Rule()
        Small(review.seconds == 0 ? t("rv_note_none") : t("rv_note_since", since) + (review.fromLog ? " " + t("rv_note_log") : ""))
    }
}

/// The employee: a screen with tired eyes and the moon behind it, held by a paper clip.
private struct Portrait: View {
    var body: some View {
        Canvas { ctx, size in
            let u = size.width / 128
            func box(_ x: CGFloat, _ y: CGFloat, _ w: CGFloat, _ h: CGFloat, _ color: UInt32, _ round: CGFloat = 0) {
                ctx.fill(Path(roundedRect: CGRect(x: x * u, y: y * u, width: w * u, height: h * u), cornerRadius: round * u), with: .color(Color(hex: color)))
            }
            box(0, 0, 128, 156, 0xFFFFFF, 2); box(8, 8, 112, 122, 0x26365E)
            box(84, 17, 22, 22, 0xF6E7B0, 11); box(78, 14, 20, 20, 0x26365E, 10)
            box(57, 95, 14, 14, 0x8A93A6); box(39, 107, 50, 6, 0xAAB2C2, 3)
            box(24, 43, 80, 54, 0xCFD5DF, 6); box(29, 48, 70, 44, 0x16324A, 3)
            var glow = Path()
            for x in [CGFloat(47), 81] { // half closed eyes
                glow.move(to: CGPoint(x: (x - 7) * u, y: 65 * u)); glow.addLine(to: CGPoint(x: (x + 7) * u, y: 65 * u))
                glow.move(to: CGPoint(x: (x + 6 * cos(0.35)) * u, y: (66 + 6 * sin(0.35)) * u))
                glow.addArc(center: CGPoint(x: x * u, y: 66 * u), radius: 6 * u, startAngle: .degrees(20), endAngle: .degrees(160), clockwise: false)
            }
            glow.move(to: CGPoint(x: 58 * u, y: 79 * u)); glow.addQuadCurve(to: CGPoint(x: 70 * u, y: 79 * u), control: CGPoint(x: 64 * u, y: 85 * u))
            ctx.stroke(glow, with: .color(Color(hex: 0x8FE3D0)), style: StrokeStyle(lineWidth: 3 * u, lineCap: .round))
        }
        .shadow(color: .black.opacity(0.2), radius: 3, y: 2)
        .overlay(alignment: .topLeading) {
            ZStack {
                Capsule().stroke(Color(hex: 0x9AA3B2), lineWidth: 2.4).frame(width: 11, height: 33)
                Capsule().stroke(Color(hex: 0x9AA3B2), lineWidth: 2.4).frame(width: 6, height: 23)
            }
            .offset(x: 16, y: -12)
        }
    }
}

private struct Coffee: View {
    var body: some View {
        ZStack {
            Circle().trim(from: 0.05, to: 0.91).stroke(Color(hex: 0x7A4E26, alpha: 0.24), lineWidth: 3)
            Circle().trim(from: 0.2, to: 0.9).stroke(Color(hex: 0x7A4E26, alpha: 0.14), lineWidth: 3).padding(-2.5)
            Circle().trim(from: 0.4, to: 0.95).stroke(Color(hex: 0x7A4E26, alpha: 0.1), lineWidth: 3).padding(3)
        }
        .padding(6)
    }
}

/// A hole in the card; the more hours, the bigger.
private func hole(_ ctx: GraphicsContext, _ at: CGPoint, _ ring: CGFloat, _ share: Double) {
    func circle(_ r: CGFloat) -> Path { Path(ellipseIn: CGRect(x: at.x - r, y: at.y - r, width: 2 * r, height: 2 * r)) }
    ctx.stroke(circle(ring), with: .color(Desk.ink.opacity(0.28)), lineWidth: 0.8)
    if share > 0 { ctx.fill(circle(ring * (0.38 + 0.66 * CGFloat(share.squareRoot()))), with: .color(Desk.folderDark)) }
}

/// A row per month, a hole per day.
private struct TimeCard: View {
    var review: YearReview

    var body: some View {
        let r = review, names = CalendarDay.months
        Canvas { ctx, size in
            let left: CGFloat = 38, step = (size.width - left) / 31, row = size.height / 13, ring = step * 0.4
            for d in [1, 5, 10, 15, 20, 25, 31] {
                ctx.draw(Text("\(d)").font(.system(size: 10, design: .monospaced)).foregroundColor(Desk.faded), at: CGPoint(x: left + (CGFloat(d) - 0.5) * step, y: row * 0.4))
            }
            for month in 1...12 {
                let y = row * (CGFloat(month) + 0.5)
                ctx.draw(Text(names[month - 1]).font(.system(size: 12, weight: .bold, design: .monospaced)).foregroundColor(Desk.ink), at: CGPoint(x: 0, y: y), anchor: .leading)
                for d in 1...CalendarDay.length(r.year, month) {
                    let day = CalendarDay(r.year, month, d), c = CGPoint(x: left + (CGFloat(d) - 0.5) * step, y: y)
                    if r.unknown(day) {
                        var p = Path(); p.move(to: CGPoint(x: c.x - ring / 2, y: c.y + ring / 2)); p.addLine(to: CGPoint(x: c.x + ring / 2, y: c.y - ring / 2))
                        ctx.stroke(p, with: .color(Desk.ink.opacity(0.24)), lineWidth: 1)
                    } else if let share = r.share(day) { hole(ctx, c, ring, share) }
                }
            }
        }
        .aspectRatio(1, contentMode: .fit)
        .environment(\.layoutDirection, .leftToRight)
        .accessibilityHidden(true)
        HStack(spacing: 6) {
            Text("/").font(typed(.footnote)).foregroundStyle(Desk.faded)
            Small(t("rv_card_none"))
            Spacer(minLength: 4)
            Small(t("rv_card_less"))
            ForEach([0.03, 0.25, 0.6, 1.0], id: \.self) { share in
                Canvas { ctx, size in hole(ctx, CGPoint(x: size.width / 2, y: size.height / 2), size.width * 0.4, share) }.frame(width: 12, height: 12)
            }
            Small(t("rv_card_more"))
        }
        Entries(all: [("rv_best_day", r.bestDay.map { t("rv_day_hours", span($0.count), $0.day.text) } ?? "–"), ("rv_days_worked", r.days.count.formatted())])
    }
}

/// The day as a clock with 24 hours, blue at night and yellow by day.
private struct Shifts: View {
    var review: YearReview

    var body: some View {
        let r = review, peak = Double(max(1, r.hours.max() ?? 0))
        Small(t("rv_shift_hint"))
        Canvas { ctx, size in
            let edge = size.width / 2, outer = edge * 0.86, inner = outer * 0.39, c = CGPoint(x: edge, y: size.height / 2)
            func piece(_ hour: Int, _ radius: CGFloat, _ color: Color) {
                let from = Double(hour) * 15 - 90 + 1.1
                var p = Path()
                p.addArc(center: c, radius: radius, startAngle: .degrees(from), endAngle: .degrees(from + 12.8), clockwise: false)
                p.addArc(center: c, radius: inner, startAngle: .degrees(from + 12.8), endAngle: .degrees(from), clockwise: true)
                p.closeSubpath()
                ctx.fill(p, with: .color(color))
            }
            for hour in 0..<24 {
                piece(hour, outer, Desk.ink.opacity(0.07))
                let reach = inner + (outer - inner) * CGFloat(Double(r.hours[hour]) / peak)
                if reach > inner + 0.5 { piece(hour, reach, hour < 6 || hour >= 22 ? Desk.night : Desk.day) }
                if hour % 3 == 0 {
                    let a = Double(hour * 15 - 90) * .pi / 180
                    ctx.draw(Text("\(hour)").font(.system(size: 13, weight: .bold, design: .monospaced)).foregroundColor(Desk.ink),
                             at: CGPoint(x: c.x + CGFloat(cos(a)) * edge * 0.94, y: c.y + CGFloat(sin(a)) * edge * 0.94))
                }
            }
            func disc(_ x: CGFloat, _ y: CGFloat, _ radius: CGFloat, _ color: Color) {
                ctx.fill(Path(ellipseIn: CGRect(x: x - radius, y: y - radius, width: 2 * radius, height: 2 * radius)), with: .color(color))
            }
            let moon = inner * 0.4
            disc(c.x, c.y, moon, Desk.night); disc(c.x + moon * 0.46, c.y - moon * 0.33, moon * 0.87, Desk.paper)
        }
        .aspectRatio(1, contentMode: .fit)
        .frame(maxWidth: 420).frame(maxWidth: .infinity)
        .accessibilityHidden(true)
        Entries(all: [("rv_most", r.most > 0 ? r.most.formatted() : "–"),
                      ("rv_factor", r.clock > 0 ? "× " + r.factor.formatted(.number.precision(.fractionLength(1))) : "–"),
                      ("rv_longest", r.longest > 0 ? "\(span(r.longest)) h" : "–"), ("rv_games", r.games.formatted())])
    }
}

private struct Medals: View {
    var review: YearReview

    var body: some View {
        let r = review
        HStack(spacing: 16) {
            Canvas { ctx, size in
                let u = size.width / 150, c = CGPoint(x: size.width / 2, y: size.width / 2)
                for side in [CGFloat(-1), 1] {
                    var band = Path(); band.move(to: CGPoint(x: c.x, y: c.y + 20 * u))
                    for (dx, dy) in [(CGFloat(52), CGFloat(92)), (28, 88), (12, 104)] { band.addLine(to: CGPoint(x: c.x + side * dx * u, y: c.y + dy * u)) }
                    band.closeSubpath()
                    ctx.fill(band, with: .color(Color(hex: 0xA93228)))
                }
                var rosette = Path()
                for i in 0..<48 {
                    let a = 2 * Double.pi * Double(i) / 48, s: CGFloat = (i % 2 == 1 ? 74 : 66) * u
                    let at = CGPoint(x: c.x + s * CGFloat(cos(a)), y: c.y + s * CGFloat(sin(a)))
                    if i == 0 { rosette.move(to: at) } else { rosette.addLine(to: at) }
                }
                rosette.closeSubpath()
                ctx.fill(rosette, with: .color(Desk.red))
                ctx.fill(Path(ellipseIn: CGRect(x: c.x - 54 * u, y: c.y - 54 * u, width: 108 * u, height: 108 * u)), with: .color(Desk.paper))
            }
            .frame(width: 124, height: 152)
            .overlay(alignment: .top) { Text(r.unlocked.formatted()).font(.figure(28)).lineLimit(1).minimumScaleFactor(0.4).frame(width: 78, height: 124) }
            VStack(alignment: .leading, spacing: 10) {
                Text(t("rv_unlocked")).font(.headline)
                Entry(label: t("rv_unlock_day"), value: r.unlockDay.map { t("rv_unlock_value", $0.count.formatted(), $0.day.text) } ?? "–")
                Entry(label: t("rv_unlock_games"), value: r.unlockedGames.formatted())
            }
        }
        Months(values: r.unlockMonths, color: Color(hex: 0xD98A7F), most: Desk.red) { $0.formatted() }
        Small(t("rv_unlock_read", r.unlockRead.formatted(), r.unlockTotal.formatted()))
        Entry(label: t("rv_free"), value: r.free.formatted())
    }
}

private struct Reference: View {
    var review: YearReview, here: Bool

    var body: some View {
        let r = review
        if !r.humor {
            Entries(all: [("rv_hours_sub", span(r.seconds)), ("rv_most", r.most.formatted()), ("rv_games", r.games.formatted()),
                          ("rv_unlocked", r.unlocked.formatted()), ("rv_free", r.free.formatted())])
        } else {
            ForEach(Array(r.letter(hours: span).enumerated()), id: \.offset) { _, line in Text(line).font(.body).fixedSize(horizontal: false, vertical: true) }
            HStack(alignment: .bottom, spacing: 12) {
                VStack(alignment: .leading, spacing: 4) {
                    Signature().stroke(Color(hex: 0x2B4FA8), style: StrokeStyle(lineWidth: 2.2, lineCap: .round)).frame(width: 150, height: 60).accessibilityHidden(true)
                    Rule()
                    Small(t("rv_sign"))
                }
                if !r.empty { Stamp(year: r.year + 1, moves: r.moves, here: here) }
            }
        }
    }
}

/// A signature nobody can read, as it should be.
private struct Signature: Shape {
    func path(in rect: CGRect) -> Path {
        let u = rect.width / 184
        func at(_ x: CGFloat, _ y: CGFloat) -> CGPoint { CGPoint(x: (4 + x) * u, y: (60 + y) * u) }
        var p = Path()
        p.move(to: at(0, 0))
        p.addCurve(to: at(56, -10), control1: at(24, -58), control2: at(38, 20))
        p.addCurve(to: at(92, -6), control1: at(70, -36), control2: at(72, 14))
        p.addCurve(to: at(170, -12), control1: at(106, -22), control2: at(112, 10))
        return p
    }
}

/// Comes down hard when the page is turned up, once each time.
private struct Stamp: View {
    @Environment(AppModel.self) private var model
    var year: Int, moves: Bool, here: Bool
    @State private var down = false

    var body: some View {
        let on = down || !moves
        VStack(spacing: 0) {
            Text(t("rv_stamp")).font(typed(.body)).lineLimit(1).minimumScaleFactor(0.5)
            Text(String(year)).font(typed(.footnote))
        }
        .foregroundStyle(Desk.red)
        .padding(.horizontal, 10).padding(.vertical, 6)
        .overlay { RoundedRectangle(cornerRadius: 5).stroke(Desk.red, lineWidth: 1) }
        .padding(5)
        .overlay { RoundedRectangle(cornerRadius: 8).stroke(Desk.red, lineWidth: 3) }
        .frame(maxWidth: 150)
        .rotationEffect(.degrees(-9)).scaleEffect(on ? 1 : 2.4).opacity(on ? 0.86 : 0)
        .task(id: here) {
            guard moves else { return }
            guard here else { down = false; return }
            try? await Task.sleep(for: .milliseconds(350))
            guard !Task.isCancelled else { return }
            withAnimation(.spring(duration: 0.3, bounce: 0.35)) { down = true }
            try? await Task.sleep(for: .milliseconds(130))
            if !Task.isCancelled { Haptics.tap(model.prefs) }
        }
    }
}

/// Steam's own look at the year, next to what the PC recorded.
private struct ReplaySheet: View {
    var review: YearReview

    var body: some View {
        let s = review.replay
        if let s, s.state == "ready" { numbers(s) } else {
            if review.asking { ProgressView().controlSize(.large).tint(Desk.faded) }
            Text(t("rv_rp_\(s?.state ?? "loading")")).fixedSize(horizontal: false, vertical: true)
        }
        if let page = s?.page {
            Link(destination: page) { Label(t("rv_rp_open"), systemImage: "arrow.up.forward.app").font(.headline).padding(.horizontal, 18).padding(.vertical, 12) }
                .foregroundStyle(.white).background(Desk.folder, in: Capsule())
        }
    }

    @ViewBuilder private func numbers(_ s: YearReview.Replay) -> some View {
        let r = review
        // unlock times come from Steam and count from 1 January, so they are no number of the PC
        let rows: [(String, String, String)] = [
            ("", t("rv_name_value"), "Steam"), (t("rv_rp_from"), r.since?.text ?? "–", CalendarDay(r.year, 1, 1).text), (t("rv_rp_hours"), span(r.seconds), span(s.seconds)),
            (t("rv_rp_games"), r.games.formatted(), s.games.formatted()), (t("rv_rp_ach"), "–", s.achievements?.formatted() ?? "–"),
        ]
        VStack(spacing: 7) {
            ForEach(Array(rows.enumerated()), id: \.offset) { i, row in
                HStack {
                    Small(row.0).frame(maxWidth: .infinity, alignment: .leading)
                    if r.compare { Text(row.1).frame(maxWidth: .infinity, alignment: .trailing) }
                    Text(row.2).frame(maxWidth: .infinity, alignment: .trailing)
                }
                .font(i < 2 ? .subheadline : .headline).fontWeight(i == 1 ? .regular : .bold).monospacedDigit()
                .accessibilityElement(children: .combine)
                Rule()
            }
        }
        Entries(all: [("rv_rp_streak", s.streak.formatted()), ("rv_rp_sessions", s.sessions.formatted()), ("rv_rp_new", s.fresh.formatted())])
        if !s.months.isEmpty {
            Small(t("rv_rp_months"))
            Months(values: s.months, color: Desk.folder, most: Desk.folderDark) { ($0 / 3600).formatted() }
        }
        if !s.top.isEmpty { Small(t("rv_rp_top")); Duties(top: s.top) }
        Small(t("rv_rp_note"))
    }
}
