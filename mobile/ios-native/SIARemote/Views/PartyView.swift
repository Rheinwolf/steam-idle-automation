import CoreTransferable
import SwiftUI
import UniformTypeIdentifiers

/// The goals that are behind, and a picture of each to share (v3.0.7).
struct PartyPage: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @Environment(\.colorScheme) private var scheme
    @Environment(\.accessibilityReduceMotion) private var still
    @State private var picked = 0.0
    @State private var form: Party.Form?
    @State private var began: Date?

    var body: some View {
        if let party = model.details?.party, let goal = party.reached.first(where: { $0.hours == picked }) ?? party.newest {
            let shape = form ?? party.form, dark = party.look == "auto" ? scheme == .dark : party.look == "dark", words = party.words(goal)
            PartyPicture(words: words, size: shape.size, dark: dark)
                .overlay { if let began { Confetti(began: began) } }
                .clipShape(RoundedRectangle(cornerRadius: d.radius, style: .continuous))
                .frame(maxHeight: 460)
                .accessibilityElement(children: .ignore).accessibilityLabel(words.spoken).accessibilityAddTraits(.isImage)
                .task {
                    model.sawParty()
                    guard party.animate, !still, began == nil else { return }
                    began = .now
                    try? await Task.sleep(for: .seconds(Confetti.length))
                    began = .distantPast
                }
            Picker("", selection: Binding(get: { shape }, set: { form = $0 })) {
                ForEach(Party.Form.allCases) { Text(t("pty_form_\($0.rawValue)")).tag($0) }
            }
            .pickerStyle(.segmented)
            let file = PartyFile(words: words, size: shape.size, dark: dark, name: "steam-\(Int(goal.hours))-h")
            ShareLink(item: file, preview: SharePreview(t("pty_title", goal.title))) {
                Label(t("pty_share"), systemImage: "square.and.arrow.up").frame(maxWidth: .infinity)
            }
            .siaButton(d, tint: d.accent).controlSize(.large)
            if party.reached.count > 1 {
                DetailCard(title: "") {
                    ForEach(party.reached) { x in
                        Button { picked = x.hours } label: {
                            HStack {
                                Text(x.line).multilineTextAlignment(.leading)
                                Spacer(minLength: 8)
                                if x == goal { Image(systemName: "checkmark").foregroundStyle(d.accent) }
                            }
                            .font(.subheadline).padding(.vertical, 6).contentShape(Rectangle())
                        }
                        .buttonStyle(.plain).accessibilityAddTraits(x == goal ? .isSelected : [])
                    }
                }
            }
            Text(t("pty_hint")).font(.footnote).foregroundStyle(.secondary).multilineTextAlignment(.center)
        } else if model.details != nil {
            Text(t("pty_none")).foregroundStyle(.secondary).multilineTextAlignment(.center).padding(24)
        } else if model.ping?.canDetails != false {
            ProgressView().padding(40)
        }
    }
}

/// Draws itself only when the person shares it.
struct PartyFile: Transferable {
    var words: PartyWords, size: CGSize, dark: Bool, name: String

    static var transferRepresentation: some TransferRepresentation {
        DataRepresentation(exportedContentType: .png) { try await $0.png() }.suggestedFileName { $0.name + ".png" }
    }

    struct Failed: Error {}
    @MainActor func png() throws -> Data {
        let page = ImageRenderer(content: PartyPicture(words: words, size: size, dark: dark).frame(width: size.width, height: size.height))
        page.scale = 1; page.isOpaque = true
        guard let data = page.uiImage?.pngData() else { throw Failed() }
        return data
    }
}

/// The picture, at any size. The same layout as in the PC program and on Android.
struct PartyPicture: View {
    var words: PartyWords, size: CGSize, dark: Bool
    static let colours: [Color] = [0x3DDC84, 0x4AA8FF, 0xFFC83D, 0xFF6B81, 0xB18CFF].map(rgb)
    static func rgb(_ v: Int) -> Color { Color(red: Double(v >> 16 & 255) / 255, green: Double(v >> 8 & 255) / 255, blue: Double(v & 255) / 255) }

    var body: some View {
        Canvas { context, room in
            let w = room.width, h = room.height, unit = min(w, h) / 100, mid = h / 2
            let ink = Self.rgb(dark ? 0xFFFFFF : 0x12161D), muted = Self.rgb(dark ? 0x9AA4B2 : 0x5D6878), line = Self.rgb(dark ? 0x3DDC84 : 0x0B7A3B)
            let ground = Gradient(colors: dark ? [Self.rgb(0x1B2029), Self.rgb(0x101319)] : [Self.rgb(0xFFFFFF), Self.rgb(0xEEF2F7)])
            context.fill(Path(CGRect(origin: .zero, size: room)), with: .linearGradient(ground, startPoint: .zero, endPoint: CGPoint(x: 0, y: h)))
            var dice = SteadyDice(state: 20_000)
            for _ in 0..<46 { // only along the upper and the lower edge, the number stays alone
                let near = pow(Double.random(in: 0...1, using: &dice), 2) * 0.17, up = Double.random(in: 0...1, using: &dice) < 0.62
                let at = CGPoint(x: Double.random(in: 0.02...0.98, using: &dice) * w, y: (up ? near : 1 - near * 0.6) * h)
                Self.flake(context, &dice, at, unit, 0.75, turn: 0)
            }
            func write(_ text: String, _ top: Double, _ high: Double, _ pixels: Double, _ color: Color, bold: Bool = false, italic: Bool = false) {
                guard !text.isEmpty else { return }
                let box = CGSize(width: w * 0.84, height: high * unit)
                var points = pixels * unit, shown = context.resolve(Text(""))
                repeat { // one centred text, made smaller until it fits; long sentences may take two lines
                    let font = Font.system(size: points, weight: bold ? .bold : .regular)
                    shown = context.resolve(Text(text).font(italic ? font.italic() : font).foregroundStyle(color))
                    let need = shown.measure(in: CGSize(width: box.width, height: .infinity))
                    if need.height <= box.height + 1, need.width <= box.width + 1, bold == false || shown.measure(in: CGSize(width: CGFloat.infinity, height: .infinity)).width <= box.width { break }
                    points *= 0.94
                } while points > unit
                let need = shown.measure(in: CGSize(width: box.width, height: .infinity))
                shown.shading = .color(color)
                context.draw(shown, in: CGRect(x: (w - need.width) / 2, y: top + (box.height - need.height) / 2, width: need.width, height: need.height))
            }
            write(words.head, mid - 31 * unit, 6, 4, muted)
            write(words.name, mid - 25 * unit, 8, 5.4, line, bold: true)
            write(words.number, mid - 17 * unit, 25, 21, ink, bold: true)
            context.fill(Path(roundedRect: CGRect(x: w / 2 - 22 * unit, y: mid + 8.6 * unit, width: 44 * unit, height: 0.8 * unit), cornerRadius: 0.4 * unit), with: .color(line))
            var top = 12.0
            if !words.days.isEmpty { write(words.days, mid + top * unit, 7, 5.2, ink); top += 7.6 }
            if !words.joke.isEmpty { write(words.joke, mid + top * unit, 9, 3.5, muted, italic: true); top += 9.6 }
            write(words.facts, mid + top * unit, 6, 3.3, muted)
            write(words.who, h - 14.5 * unit, 6, 4, ink, bold: true)
            write("Steam Idle Automation", h - 8 * unit, 4, 2.4, muted)
        }
        .aspectRatio(size.width / size.height, contentMode: .fit)
        .environment(\.layoutDirection, .leftToRight) // the drawing counts from the left; the words keep their own direction
    }

    static func flake(_ context: GraphicsContext, _ dice: inout SteadyDice, _ at: CGPoint, _ unit: Double, _ alpha: Double, turn: Double) {
        let wide = Double.random(in: 0.8...1.5, using: &dice) * unit, tilt = Double.random(in: 0..<360, using: &dice), color = colours.randomElement(using: &dice)!
        var own = context
        own.opacity = alpha
        own.translateBy(x: at.x, y: at.y); own.rotate(by: .degrees(tilt + turn))
        own.fill(Path(roundedRect: CGRect(x: -wide / 2, y: -wide / 4, width: wide, height: wide / 2), cornerRadius: wide / 8), with: .color(color))
    }
}

/// Falls once over the picture. It belongs to the page, not to the picture.
private struct Confetti: View {
    static let length = 4.2
    var began: Date
    var body: some View {
        let over = began == .distantPast
        TimelineView(.animation(paused: over)) { tick in
            Canvas { context, room in
                let now = tick.date.timeIntervalSince(began) / Self.length
                guard !over, now < 1 else { return }
                var dice = SteadyDice(state: 7)
                for _ in 0..<90 {
                    let x = Double.random(in: 0...1, using: &dice), late = Double.random(in: 0...0.35, using: &dice)
                    let fast = Double.random(in: 1.1...1.7, using: &dice), sway = Double.random(in: -0.05...0.05, using: &dice)
                    let y = (now - late) * fast * 1.15 - 0.05
                    PartyPicture.flake(context, &dice, CGPoint(x: (x + sway * y) * room.width, y: y * room.height), max(5, room.height / 90),
                                       now < 0.8 ? 1 : max(0, (1 - now) * 5), turn: now * 18_000 * sway)
                }
            }
        }
        .allowsHitTesting(false).accessibilityHidden(true)
    }
}
