import SwiftUI

/// Pictures of one game from Steam, best one first. Old and very new games lack some of them.
enum SteamArt {
    private static func url(_ appid: Int, _ file: String) -> URL? {
        appid > 0 && !Demo.isDemo(appid) ? URL(string: "https://cdn.cloudflare.steamstatic.com/steam/apps/\(appid)/\(file)") : nil
    }
    static func portrait(_ appid: Int) -> [URL] { ["library_600x900.jpg", "header.jpg"].compactMap { url(appid, $0) } }
    static func wide(_ appid: Int) -> [URL] { ["library_hero.jpg", "header.jpg"].compactMap { url(appid, $0) } }
    static func small(_ appid: Int) -> [URL] { ["capsule_184x69.jpg", "header.jpg"].compactMap { url(appid, $0) } }
}

/// Tries one picture after the other; if none exists, the initials on a colour of their own.
struct GameArt: View {
    var urls: [URL]
    var name: String
    @State private var index = 0
    @Environment(\.design) private var d

    var body: some View {
        if d.covers && index < urls.count {  // covers off = Steam is not asked at all
            AsyncImage(url: urls[index], transaction: Transaction(animation: .easeOut(duration: 0.25))) { phase in
                switch phase {
                case .success(let image): image.resizable().scaledToFill()
                case .failure: tile.onAppear { index += 1 }
                default: Rectangle().fill(.white.opacity(0.07))
                }
            }
            .id(index)
        } else {
            tile
        }
    }

    private var tile: some View {
        let hue = Double(name.unicodeScalars.reduce(0) { ($0 &* 31 &+ Int($1.value)) & 0xFFFF } % 360) / 360
        let initials = name.split(separator: " ").prefix(2).compactMap(\.first).map(String.init).joined().uppercased()
        return Rectangle()
            .fill(LinearGradient(colors: [Color(hue: hue, saturation: 0.55, brightness: 0.55), Color(hue: hue, saturation: 0.65, brightness: 0.28)],
                                 startPoint: .top, endPoint: .bottom))
            .overlay(Text(initials.isEmpty ? "?" : initials).font(.title2.weight(.heavy)).fontWidth(.expanded).foregroundStyle(.white.opacity(0.85)))
    }
}

/// The app's own mark: a cover is grey as long as nothing is done and fills up with colour,
/// from the bottom like a glass, until the game has reached its goal.
struct FillCover: View {
    var game: Game
    var width: CGFloat = 104
    var radius: CGFloat = 16
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    var body: some View {
        let level = min(1, max(0, game.progress.isFinite ? game.progress : 0))
        let height = width * 1.5
        let running = game.state == "running"
        ZStack(alignment: .bottom) {
            GameArt(urls: SteamArt.portrait(game.appid), name: game.name)
                .frame(width: width, height: height)
                .grayscale(1).brightness(-0.12).opacity(0.55)
            GameArt(urls: SteamArt.portrait(game.appid), name: game.name)
                .frame(width: width, height: height)
                .mask(alignment: .bottom) { Rectangle().frame(height: height * level) }
            if level > 0.01 && level < 0.995 {
                Rectangle().fill(running ? Sia.ok : .white.opacity(0.7))
                    .frame(height: 2)
                    .shadow(color: running ? Sia.ok : .clear, radius: 5)
                    .offset(y: -height * level)
            }
        }
        .frame(width: width, height: height)
        .clipShape(RoundedRectangle(cornerRadius: radius, style: .continuous))
        .overlay(RoundedRectangle(cornerRadius: radius, style: .continuous).strokeBorder(.white.opacity(0.16), lineWidth: 0.7))
        .animation(reduceMotion ? nil : .spring(duration: 0.9), value: level)
        .accessibilityElement()
        .accessibilityLabel(game.name)
        .accessibilityValue("\(Int(level * 100)) %")
    }
}

extension Font {
    /// The wide figures that every big number of the app uses.
    static func figure(_ size: CGFloat) -> Font { .system(size: size, weight: .heavy).width(.expanded).monospacedDigit() }
}
