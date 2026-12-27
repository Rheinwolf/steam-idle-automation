import SwiftUI

/// The widgets for the home screen (v3.1.3): what they look like with the real numbers, how one gets there, and why one may stay empty.
/// The settings themselves belong to each widget, iOS opens them there.
struct WidgetPage: View {
    @Environment(\.colorScheme) private var scheme
    @State private var share: WidgetShare?

    var body: some View {
        VStack(alignment: .leading, spacing: 14) {
            block(SharedBox.available ? "checkmark.circle.fill" : "questionmark.circle.fill", SharedBox.available ? Sia.ok : Sia.warn,
                  t(SharedBox.available ? "w_group_ok" : "w_no_group"))
            block("plus.square", .secondary, t("wi_how"))
            block("hand.tap", .secondary, t("wi_buttons"))
            block("clock", .secondary, t("wi_every_hint"))
            HStack(alignment: .top, spacing: 14) {
                face(158, 158)
                face(158, 158) { $0.part = .all; $0.scheme = .light }
            }
            face(338, 158)
            face(338, 354) { $0.value = .hours }
        }
        .frame(maxWidth: .infinity)
        .onAppear { share = WidgetShare(pcs: Store.shared.loadPCs(), prefs: Store.shared.loadPrefs(), demo: Store.shared.demoSince) }
    }

    private func block(_ icon: String, _ color: Color, _ text: String) -> some View {
        Label { Text(text).font(.subheadline).fixedSize(horizontal: false, vertical: true) } icon: { Image(systemName: icon).foregroundStyle(color) }
            .frame(maxWidth: .infinity, alignment: .leading)
    }

    private func face(_ width: CGFloat, _ height: CGFloat, _ change: (inout WidgetLook) -> Void = { _ in }) -> some View {
        var look = WidgetLook()
        change(&look)
        let size = CGSize(width: width, height: height), pc = share?.pc(nil)
        var scene = WidgetScene.sample(look, size)
        if let pc, let news = WidgetDesk.news(pc.id), news.time != nil { scene = WidgetScene(look: look, pc: pc, news: news, share: share, size: size) }
        let ink = WidgetInk(look, accent: share?.accent ?? "steam", dark: WidgetFace.dark(look, scheme))
        return WidgetFace(scene: scene, live: false)
            .frame(width: width, height: height)
            .background(LinearGradient(colors: ink.ground, startPoint: .topLeading, endPoint: .bottomTrailing), in: RoundedRectangle(cornerRadius: 24, style: .continuous))
            .clipShape(RoundedRectangle(cornerRadius: 24, style: .continuous))
            .overlay(RoundedRectangle(cornerRadius: 24, style: .continuous).strokeBorder(.primary.opacity(0.08)))
            .frame(maxWidth: width == 158 ? nil : .infinity, alignment: .leading)
    }
}
