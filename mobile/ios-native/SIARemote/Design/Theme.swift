import SwiftUI

/// The Steam colours of the PC programs and the web remote, plus the user's accent colour.
enum Sia {
    static let bg = Color(hex: 0x0E141B)
    static let bg2 = Color(hex: 0x16202D)
    static let card = Color(hex: 0x1B2838)
    static let card2 = Color(hex: 0x22344A)
    static let border = Color(hex: 0x2A3F5A)
    static let text = Color(hex: 0xE6EDF3)
    static let muted = Color(hex: 0x8FA3B8)
    static let ok = Color(hex: 0x5CCF7A)
    static let warn = Color(hex: 0xF2B84B)
    static let bad = Color(hex: 0xFF6B6B)

    static let accents: [(String, Color)] = [
        ("steam", Color(hex: 0x66C0F4)), ("purple", Color(hex: 0xA77CFF)), ("green", Color(hex: 0x5CCF7A)),
        ("orange", Color(hex: 0xFF9F43)), ("pink", Color(hex: 0xFF6FB5)), ("teal", Color(hex: 0x2ED3C6)),
    ]

    static func accent(_ name: String) -> Color { accents.first { $0.0 == name }?.1 ?? accents[0].1 }
}

extension Color {
    init(hex: UInt32, alpha: Double = 1) {
        self.init(.sRGB, red: Double((hex >> 16) & 0xFF) / 255, green: Double((hex >> 8) & 0xFF) / 255,
                  blue: Double(hex & 0xFF) / 255, opacity: alpha)
    }
}

/// How cards and buttons are drawn, worked out once from the settings and the iOS version.
struct Design: Equatable {
    enum Mode { case liquid, material, solid }

    var mode: Mode
    var clear: Bool
    var tint: Bool
    var interactive: Bool
    var morph: Bool
    var radius: CGFloat
    var spacing: CGFloat
    var accent: Color
    var covers: Bool
    var ring: Bool

    /// True when this iPhone can draw Liquid Glass (iOS 26 or newer).
    static var liquidAvailable: Bool {
        if #available(iOS 26.0, *) { return true }
        return false
    }

    init(_ p: AppPrefs) {
        switch p.look {
        case "solid": mode = .solid
        case "material": mode = .material
        default: mode = Design.liquidAvailable ? .liquid : .material // auto + glass: frosted glass before iOS 26
        }
        clear = p.glassVariant == "clear"
        tint = p.tintByStatus
        interactive = p.interactiveGlass
        morph = p.morphing
        radius = CGFloat(p.cornerRadius)
        spacing = CGFloat(p.cardSpacing)
        accent = Sia.accent(p.accent)
        covers = p.showCovers
        ring = p.progressStyle != "bar"
    }
}

private struct DesignKey: EnvironmentKey { static let defaultValue = Design(AppPrefs()) }

extension EnvironmentValues {
    var design: Design {
        get { self[DesignKey.self] }
        set { self[DesignKey.self] = newValue }
    }
}

extension Font {
    /// The wide figures that every big number of the app uses.
    static func figure(_ size: CGFloat) -> Font { .system(size: size, weight: .heavy).width(.expanded).monospacedDigit() }
}

extension Color {
    /// The second voice on a card. A little stronger than `.secondary`, which fades on tinted glass.
    static var soft: Color { .primary.opacity(0.7) }
}

extension View {
    /// Only for the pictures of the simulator: `SIA_BOTTOM=1` starts a page at its end.
    @ViewBuilder func siaRehearsalScroll() -> some View {
        #if DEBUG
        if ProcessInfo.processInfo.environment["SIA_BOTTOM"] != nil { defaultScrollAnchor(.bottom) } else { self }
        #else
        self
        #endif
    }
}
