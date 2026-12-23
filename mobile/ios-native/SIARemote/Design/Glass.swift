import SwiftUI

// Liquid Glass (iOS 26) with a fallback for older iPhones: frosted glass (Material) or solid cards.
// Everything goes through these few helpers, so one switch in the settings changes the whole app.

@available(iOS 26.0, *)
private func siaGlassValue(_ d: Design, tint: Color?) -> Glass {
    var g: Glass = d.clear ? .clear : .regular
    if let tint, d.tint { g = g.tint(tint.opacity(d.clear ? 0.25 : 0.35)) }
    if d.interactive { g = g.interactive() }
    return g
}

extension View {
    /// A card: Liquid Glass on iOS 26, frosted glass or a solid card before (or when chosen).
    @ViewBuilder
    func siaCard(_ d: Design, tint: Color? = nil, radius: CGFloat? = nil) -> some View {
        let r = radius ?? d.radius
        switch d.mode {
        case .liquid:
            if #available(iOS 26.0, *) {
                self.glassEffect(siaGlassValue(d, tint: tint), in: RoundedRectangle(cornerRadius: r, style: .continuous))
            } else {
                self.siaMaterial(d, tint: tint, radius: r)
            }
        case .material:
            self.siaMaterial(d, tint: tint, radius: r)
        case .solid:
            self.background(RoundedRectangle(cornerRadius: r, style: .continuous).fill(Sia.card))
                .overlay(RoundedRectangle(cornerRadius: r, style: .continuous).strokeBorder(Sia.border.opacity(0.6), lineWidth: 1))
        }
    }

    /// A capsule (chips, badges, the toast).
    @ViewBuilder
    func siaCapsule(_ d: Design, tint: Color? = nil) -> some View {
        switch d.mode {
        case .liquid:
            if #available(iOS 26.0, *) {
                self.glassEffect(siaGlassValue(d, tint: tint), in: Capsule())
            } else {
                self.background(.ultraThinMaterial, in: Capsule()).overlay(Capsule().fill((tint ?? .clear).opacity(d.tint ? 0.22 : 0)))
            }
        case .material:
            self.background(.ultraThinMaterial, in: Capsule()).overlay(Capsule().fill((tint ?? .clear).opacity(d.tint ? 0.22 : 0)))
                .overlay(Capsule().strokeBorder(.white.opacity(0.12), lineWidth: 0.5))
        case .solid:
            self.background(Capsule().fill(tint.map { $0.opacity(0.25) } ?? Sia.card2))
        }
    }

    private func siaMaterial(_ d: Design, tint: Color?, radius r: CGFloat) -> some View {
        let shape = RoundedRectangle(cornerRadius: r, style: .continuous)
        return self
            .background(d.clear ? AnyShapeStyle(.ultraThinMaterial) : AnyShapeStyle(.regularMaterial), in: shape)
            .overlay(shape.fill(LinearGradient(colors: [(tint ?? .clear).opacity(d.tint ? 0.20 : 0), .clear],
                                               startPoint: .topLeading, endPoint: .bottomTrailing)).allowsHitTesting(false))
            .overlay(shape.strokeBorder(LinearGradient(colors: [.white.opacity(0.28), .white.opacity(0.04)],
                                                       startPoint: .top, endPoint: .bottom), lineWidth: 0.8).allowsHitTesting(false))
            .shadow(color: .black.opacity(0.25), radius: 12, y: 6)
    }

    /// Main button: `.glassProminent` on iOS 26, filled before.
    @ViewBuilder
    func siaProminentButton(_ d: Design, tint: Color) -> some View {
        if d.mode == .liquid, #available(iOS 26.0, *) {
            self.buttonStyle(.glassProminent).tint(tint)
        } else {
            self.buttonStyle(.borderedProminent).tint(tint)
        }
    }

    /// Secondary button: `.glass` on iOS 26, bordered before.
    @ViewBuilder
    func siaButton(_ d: Design, tint: Color? = nil) -> some View {
        if d.mode == .liquid, #available(iOS 26.0, *) {
            self.buttonStyle(.glass).tint(tint)
        } else {
            self.buttonStyle(.bordered).tint(tint)
        }
    }

    /// Lets glass shapes melt into each other when they come close (iOS 26 morphing).
    @ViewBuilder
    func siaGlassID(_ id: String, in ns: Namespace.ID, _ d: Design) -> some View {
        if d.mode == .liquid && d.morph, #available(iOS 26.0, *) {
            self.glassEffectID(id, in: ns)
        } else {
            self
        }
    }

    /// iOS 26: the tab bar shrinks while scrolling down (setting).
    @ViewBuilder
    func siaTabBarMinimize(_ on: Bool) -> some View {
        if on, #available(iOS 26.0, *) {
            self.tabBarMinimizeBehavior(.onScrollDown)
        } else {
            self
        }
    }

    /// iOS 26: a small status bar floating above the tabs (setting).
    @ViewBuilder
    func siaBottomAccessory<A: View>(_ on: Bool, @ViewBuilder _ content: () -> A) -> some View {
        if on, #available(iOS 26.0, *) {
            self.tabViewBottomAccessory { content() }
        } else {
            self
        }
    }
}

/// Groups glass shapes so they blend and morph together on iOS 26; a plain stack before.
struct GlassGroup<Content: View>: View {
    @Environment(\.design) private var d
    var spacing: CGFloat? = nil
    @ViewBuilder var content: Content

    var body: some View {
        if d.mode == .liquid && d.morph, #available(iOS 26.0, *) {
            GlassEffectContainer(spacing: spacing ?? d.spacing) { content }
        } else {
            content
        }
    }
}

extension View {
    /// Cards fade out under the title instead of being cut by a hard line (iOS 26 and later).
    @ViewBuilder func siaSoftTop() -> some View {
        if #available(iOS 26.0, *) { scrollEdgeEffectStyle(.soft, for: .top) } else { self }
    }
}
