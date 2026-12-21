import SwiftUI

/// What lies behind the glass: an animated aurora (default), a still gradient, the blurred
/// cover of a running game, or nothing. Glass only looks like glass with something behind it.
struct Backdrop: View {
    var style: String
    var speed: Double
    var accent: Color
    var art: URL?
    @Environment(\.colorScheme) private var scheme
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    private var base: Color { scheme == .dark ? Sia.bg : Color(hex: 0xEAF1F8) }

    var body: some View {
        ZStack {
            base
            switch style {
            case "plain":
                EmptyView()
            case "gradient":
                LinearGradient(colors: [accent.opacity(0.45), Color(hex: 0xA77CFF).opacity(0.30), base],
                               startPoint: .topLeading, endPoint: .bottomTrailing)
            case "art":
                artLayer
            default:
                aurora
            }
        }
        .ignoresSafeArea()
    }

    @ViewBuilder private var artLayer: some View {
        if let art {
            AsyncImage(url: art) { img in
                img.resizable().scaledToFill().blur(radius: 40).saturation(1.3)
                    .overlay(base.opacity(scheme == .dark ? 0.45 : 0.25))
            } placeholder: { aurora }
            .transition(.opacity)
        } else {
            aurora
        }
    }

    private var aurora: some View {
        TimelineView(.animation(minimumInterval: 1 / 30, paused: reduceMotion)) { ctx in
            let time = ctx.date.timeIntervalSinceReferenceDate * speed * 0.15
            Canvas { gc, size in
                let blobs: [(Color, Double, Double, Double)] = [
                    (accent, 0.0, 0.55, 0.9), (Color(hex: 0xA77CFF), 2.1, 0.5, 0.8),
                    (Color(hex: 0x2ED3C6), 4.2, 0.45, 0.7), (accent.opacity(0.8), 5.5, 0.4, 0.6),
                ]
                gc.addFilter(.blur(radius: min(size.width, size.height) * 0.18))
                for (color, phase, r, a) in blobs {
                    let x = size.width * (0.5 + 0.38 * sin(time + phase))
                    let y = size.height * (0.45 + 0.35 * cos(time * 0.8 + phase * 1.3))
                    let rad = min(size.width, size.height) * r
                    gc.fill(Path(ellipseIn: CGRect(x: x - rad / 2, y: y - rad / 2, width: rad, height: rad)),
                            with: .color(color.opacity(a * (scheme == .dark ? 0.55 : 0.45))))
                }
            }
        }
    }
}
