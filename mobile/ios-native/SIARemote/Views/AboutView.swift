import SwiftUI

/// What the app is, what the PC program really does, whose product it is (not Valve's) and the demo.
struct AboutView: View {
    @Environment(AppModel.self) private var model
    /// Closes the sheet this page is shown in, so that the demo is visible right away.
    var close: () -> Void = {}

    static let privacy = URL(string: "https://github.com/rheinwolf/steam-idle-automation/blob/main/docs/PRIVACY-iPhone.md")!
    static let source = URL(string: "https://github.com/rheinwolf/steam-idle-automation")!

    var body: some View {
        Form {
            Section {
                VStack(alignment: .leading, spacing: 6) {
                    Text(t("ios_app_name")).font(.title3.bold())
                    Text(t("app_version", AppInfo.version)).font(.caption).foregroundStyle(.secondary)
                    Text(t("ios_not_valve")).font(.footnote).foregroundStyle(.secondary)
                }
                .padding(.vertical, 4)
            }
            Section {
                Text(t("ios_what_text"))
                Label(t("ios_terms_text"), systemImage: "exclamationmark.triangle")
            } header: { Text(t("ios_what_title")) }
            Section {
                Button { close(); Task { await model.openDemo() } } label: { Label(t("ios_demo_start"), systemImage: "play.rectangle") }
            } footer: { Text(t("ios_demo_hint")) }
            Section {
                Link(destination: Self.privacy) { Label(t("ios_privacy"), systemImage: "hand.raised") }
                Link(destination: Self.source) { Label(t("ios_source"), systemImage: "chevron.left.forwardslash.chevron.right") }
            }
        }
        .navigationTitle(t("about"))
        .navigationBarTitleDisplayMode(.inline)
    }
}

/// Stays visible as long as the demo is open.
struct DemoBanner: View {
    @Environment(\.design) private var d
    var body: some View {
        Label(t("ios_demo_banner"), systemImage: "theatermasks")
            .font(.caption.weight(.semibold))
            .padding(.horizontal, 14).padding(.vertical, 6)
            .siaCapsule(d, tint: .orange)
            .accessibilityIdentifier("demo-banner")
    }
}
