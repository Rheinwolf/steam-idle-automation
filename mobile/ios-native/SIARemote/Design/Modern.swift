import SwiftUI

// What came with iOS 18 and iOS 27. Older iPhones simply get the behaviour from before.

private struct ZoomKey: EnvironmentKey { static let defaultValue: Namespace.ID? = nil }

extension EnvironmentValues {
    /// Links a card with the page that grows out of it.
    var zoom: Namespace.ID? {
        get { self[ZoomKey.self] }
        set { self[ZoomKey.self] = newValue }
    }
}

private struct ZoomSource: ViewModifier {
    @Environment(\.zoom) private var zoom
    var route: Route
    func body(content: Content) -> some View {
        if let zoom, #available(iOS 18.0, *) { content.matchedTransitionSource(id: route, in: zoom) } else { content }
    }
}

private struct ZoomTarget: ViewModifier {
    @Environment(\.zoom) private var zoom
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    var route: Route
    func body(content: Content) -> some View {
        if let zoom, !reduceMotion, #available(iOS 18.0, *) {
            content.navigationTransition(.zoom(sourceID: route, in: zoom))
        } else {
            content
        }
    }
}

extension View {
    func siaZoomSource(_ route: Route) -> some View { modifier(ZoomSource(route: route)) }
    func siaZoomTarget(_ route: Route) -> some View { modifier(ZoomTarget(route: route)) }

    /// iOS 27: rows outside a `List` can be swiped. Before, the long press menu does the same.
    @ViewBuilder
    func siaSwipe(_ on: Bool, label: String, icon: String, tint: Color, action: @escaping () -> Void) -> some View {
        if on, #available(iOS 27.0, *) {
            self.swipeActions(edge: .trailing, allowsFullSwipe: true) {
                Button(action: action) { Label(label, systemImage: icon) }.tint(tint)
            }
        } else {
            self
        }
    }

    @ViewBuilder
    func siaSwipeContainer() -> some View {
        if #available(iOS 27.0, *) { self.swipeActionsContainer() } else { self }
    }

    /// iOS 26: the picture continues, mirrored and blurred, under the bars.
    @ViewBuilder
    func siaExtendUnderBars() -> some View {
        if #available(iOS 26.0, *) { self.backgroundExtensionEffect() } else { self }
    }
}
