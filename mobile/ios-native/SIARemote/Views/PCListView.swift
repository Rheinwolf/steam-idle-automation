import SwiftUI

/// The list of paired PCs (start screen when several are paired).
struct PCListView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var pairing = false
    @State private var settings = false
    @Namespace private var ns

    var body: some View {
        NavigationStack {
            ScrollView {
                if model.shownPCs.isEmpty && model.hiddenCount == 0 {
                    empty
                } else {
                    GlassGroup {
                        VStack(spacing: d.spacing) {
                            ForEach(model.shownPCs) { pc in
                                Button { Haptics.tap(model.prefs); Task { await model.open(pc.id) } } label: { row(pc) }
                                    .buttonStyle(.plain)
                                    .siaGlassID(pc.id, in: ns, d)
                            }
                            if model.hiddenCount > 0 {
                                Button {
                                    withAnimation { model.showHidden.toggle() }
                                } label: {
                                    Label(model.showHidden ? t("hidden_hide") : t("hidden_show", model.hiddenCount),
                                          systemImage: model.showHidden ? "eye.slash" : "eye")
                                }
                                .siaButton(d)
                            }
                        }
                        .padding()
                    }
                }
            }
            .scrollContentBackground(.hidden)
            .navigationTitle(t("pcs_title"))
            .toolbar {
                ToolbarItem(placement: .topBarLeading) {
                    Button { settings = true } label: { Image(systemName: "gearshape") }
                        .accessibilityLabel(t("settings_title"))
                }
                ToolbarItem(placement: .topBarTrailing) {
                    Button { pairing = true } label: { Image(systemName: "plus") }
                        .accessibilityLabel(t("add_pc"))
                }
            }
            .sheet(isPresented: $pairing) { PairView() }
            .sheet(isPresented: $settings, onDismiss: { model.leaveOverview() }) { AppSettingsView() }
        }
    }

    private func row(_ pc: PC) -> some View {
        HStack(spacing: 14) {
            Image(systemName: "desktopcomputer").font(.title2).foregroundStyle(d.accent)
                .frame(width: 44, height: 44)
                .siaCapsule(d, tint: d.accent)
            VStack(alignment: .leading, spacing: 3) {
                HStack(spacing: 6) {
                    Text(pc.name).font(.headline)
                    if pc.encrypted { Image(systemName: "lock.fill").font(.caption).foregroundStyle(Sia.ok) }
                }
                Text("\(pc.programLabel) v\(pc.version) · \(pc.host):\(pc.port)").font(.caption).foregroundStyle(.secondary)
            }
            Spacer()
            Image(systemName: "chevron.right").foregroundStyle(.secondary)
        }
        .padding(16)
        .contentShape(Rectangle())
        .siaCard(d)
    }

    private var empty: some View {
        VStack(spacing: 22) {
            Image(systemName: "desktopcomputer.and.arrow.down")
                .font(.system(size: 64)).foregroundStyle(d.accent).symbolRenderingMode(.hierarchical)
            Text(t("pcs_empty")).multilineTextAlignment(.center).foregroundStyle(.secondary)
            Button { pairing = true } label: { Label(t("add_pc"), systemImage: "qrcode.viewfinder").padding(.horizontal, 8) }
                .siaProminentButton(d, tint: d.accent).controlSize(.large)
            Button { Task { await model.openDemo() } } label: { Label(t("ios_demo_start"), systemImage: "play.rectangle") }
                .siaButton(d)
            Text(t("ios_not_valve")).font(.caption2).multilineTextAlignment(.center).foregroundStyle(.secondary)
        }
        .padding(28)
        .siaCard(d)
        .padding()
        .padding(.top, 60)
    }
}
