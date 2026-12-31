import CoreImage.CIFilterBuiltins
import SwiftUI

/// All phones of this PC (v2.5.7). Only an admin phone gets here, and only an admin phone gets an answer.
struct FleetView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.dismiss) private var dismiss
    @State private var wish: Wish?
    @State private var renaming: Paired?
    @State private var name = ""

    /// Something about a phone that wants a yes first.
    private struct Wish: Identifiable {
        let phone: Paired, admin: Bool, text: String, button: String
        var id: String { phone.id }
    }

    var body: some View {
        NavigationStack {
            Form {
                if !model.fleetError.isEmpty {
                    Label(model.fleetError, systemImage: "exclamationmark.triangle.fill").foregroundStyle(Sia.warn).listRowBackground(RowBackground())
                }
                if let fleet = model.fleet {
                    if let invite = fleet.invite { InviteSection(invite: invite) }
                    ForEach(fleet.phones) { phone($0) }
                    if let shared = fleet.shared {
                        Section(t("fleet_shared")) {
                            Text(seen(shared)).font(.footnote).foregroundStyle(.secondary)
                            LabeledContent(t("fleet_mine"), value: t("fleet_role_\(shared.role)"))
                            Button(t("fleet_remove"), role: .destructive) {
                                wish = Wish(phone: shared, admin: false, text: t("fleet_shared_ask"), button: t("fleet_remove"))
                            }
                        }
                        .listRowBackground(RowBackground())
                    }
                    Section {} footer: { Text(t("fleet_roles")) }
                } else if model.fleetError.isEmpty {
                    ProgressView().frame(maxWidth: .infinity).listRowBackground(Color.clear)
                }
            }
            .scrollContentBackground(.hidden)
            .navigationTitle(t("fleet_title"))
            .navigationBarTitleDisplayMode(.inline)
            .toolbar { ToolbarItem(placement: .confirmationAction) { Button(t("ios_done")) { dismiss() } } }
            .alert(wish?.phone.name ?? "", isPresented: Binding(get: { wish != nil }, set: { if !$0 { wish = nil } }), presenting: wish) { w in
                Button(w.button, role: .destructive) {
                    Task { if w.admin { await model.manage("role", w.phone, ["role": "admin"]) } else { await model.manage("remove", w.phone) } }
                }
                Button(t("cancel"), role: .cancel) {}
            } message: { Text($0.text) }
            .alert(t("fleet_name"), isPresented: Binding(get: { renaming != nil }, set: { if !$0 { renaming = nil } }), presenting: renaming) { p in
                TextField(t("fleet_name"), text: $name)
                Button(t("fleet_rename")) { Task { await model.manage("rename", p, ["name": String(name.prefix(40))]) } }
                Button(t("cancel"), role: .cancel) {}
            }
        }
        .presentationBackground(.ultraThinMaterial)
        .task {
            let pulse = Pulse()
            while !Task.isCancelled { await pulse.next { await model.loadFleet() }; await pulse.rest(model.fleet?.invite?.waiting == true ? 3000 : 10_000) }
        }
        .onChange(of: model.conn) { _, now in if now == .out { dismiss() } }
    }

    private func phone(_ p: Paired) -> some View {
        Section(p.id == model.status?.me?.id ? "\(p.name) (\(t("fleet_me")))" : p.name) {
            VStack(alignment: .leading, spacing: 2) {
                Text(seen(p))
                if !p.facts.isEmpty { Text(p.facts) }
            }
            .font(.footnote).foregroundStyle(.secondary)
            Picker(t("fleet_mine"), selection: Binding(get: { p.role }, set: { role in
                if role == p.role { return }
                if role == "admin" { wish = Wish(phone: p, admin: true, text: t("fleet_admin_ask", p.name), button: t("fleet_role_admin")) }
                else { Task { await model.manage("role", p, ["role": role]) } }
            })) {
                ForEach(["read", "control", "admin"], id: \.self) { Text(t("fleet_role_\($0)")).tag($0) }
            }
            Button(t("fleet_rename")) { name = p.name; renaming = p }
            Button(t("fleet_remove"), role: .destructive) {
                wish = Wish(phone: p, admin: false, text: t("fleet_remove_ask", p.name), button: t("fleet_remove"))
            }
        }
        .listRowBackground(RowBackground())
    }

    private func seen(_ p: Paired) -> String {
        if p.seen <= 0 { return t("fleet_never") }
        let way = ["home": t("fleet_way_home"), "tailscale": "Tailscale", "cloudflare": "Cloudflare"][p.way] ?? t("fleet_way_other")
        return t("fleet_seen", Date(timeIntervalSince1970: TimeInterval(p.seen)).formatted(date: .abbreviated, time: .shortened), way)
    }
}

/// Lets another phone in, from anywhere (v2.8.8): first how, then the QR code for it.
private struct InviteSection: View {
    @Environment(AppModel.self) private var model
    let invite: Invitation
    @State private var role: String?
    @State private var minutes: Int?
    @State private var count: Int?
    @State private var busy = false

    var body: some View {
        Section(t("fleet_add")) {
            if invite.waiting {
                QRCodeView(text: invite.link).frame(maxWidth: 300).frame(maxWidth: .infinity)
                Text(t("fleet_add_left", Date(timeIntervalSince1970: TimeInterval(invite.until)).formatted(date: .omitted, time: .shortened), "\(invite.left)"))
                Text(t("fleet_add_scan")).font(.footnote).foregroundStyle(.secondary)
                LabeledContent(t("fleet_add_role"), value: t("fleet_role_\(invite.role)"))
                ShareLink(item: invite.link) { Label(t("fleet_add_send"), systemImage: "square.and.arrow.up") }
                Button(t("fleet_add_end"), role: .destructive) { run { await model.endInvite() } }.disabled(busy)
            } else {
                Text(t(invite.link.isEmpty ? "fleet_add_hint" : "fleet_add_used")).font(.footnote).foregroundStyle(.secondary)
                if invite.why.isEmpty {
                    Picker(t("fleet_add_role"), selection: Binding(get: { role ?? invite.role }, set: { role = $0 })) {
                        ForEach(["read", "control"], id: \.self) { Text(t("fleet_role_\($0)")).tag($0) }
                    }
                    numbers("fleet_add_minutes", [5, 10, 30, 60, 240, 1440], $minutes, invite.minutes)
                    numbers("fleet_add_count", [1, 2, 3, 5, 10], $count, invite.count)
                    Button { run { await model.invite(role: role ?? invite.role, minutes: minutes ?? invite.minutes, count: count ?? invite.count) } } label: {
                        Label(t("fleet_add_go"), systemImage: "qrcode")
                    }
                    .disabled(busy)
                } else {
                    Label(invite.why, systemImage: "exclamationmark.triangle.fill").foregroundStyle(Sia.warn)
                }
            }
        }
        .listRowBackground(RowBackground())
    }

    private func numbers(_ title: String, _ all: [Int], _ chosen: Binding<Int?>, _ normal: Int) -> some View {
        let now = chosen.wrappedValue ?? normal
        return Picker(t(title), selection: Binding(get: { now }, set: { chosen.wrappedValue = $0 })) {
            ForEach(Set(all + [now]).sorted(), id: \.self) { Text($0.formatted()).tag($0) }
        }
    }

    private func run(_ work: @escaping () async -> Void) {
        busy = true
        Task { await work(); busy = false }
    }
}

/// Dark on white in every theme, with the white border that cameras want.
struct QRCodeView: View {
    let text: String
    var label = "fleet_add"

    static func picture(_ text: String) -> CGImage? {
        let filter = CIFilter.qrCodeGenerator()
        filter.message = Data(text.utf8)
        filter.correctionLevel = "M"
        guard let image = filter.outputImage else { return nil }
        return CIContext().createCGImage(image, from: image.extent)
    }

    var body: some View {
        if let picture = Self.picture(text) {
            Image(decorative: picture, scale: 1).interpolation(.none).resizable().scaledToFit()
                .padding(16).background(.white, in: RoundedRectangle(cornerRadius: 20, style: .continuous))
                .accessibilityElement().accessibilityLabel(t(label))
        }
    }
}

/// Somebody signed this phone off. No alarm: it says so and offers both ways out.
struct SignedOutView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var pairing = false

    var body: some View {
        if let pc = model.current {
            ScrollView {
                VStack(spacing: 20) {
                    Image(systemName: "iphone.slash").font(.system(size: 64)).foregroundStyle(d.accent).padding(.top, 60)
                    Text(t("fleet_out_title")).font(.title2.bold())
                    Text(t("fleet_out_text", pc.name)).foregroundStyle(Color.soft)
                    Button(t("pair_title")) { pairing = true }.buttonStyle(.borderedProminent).controlSize(.large)
                    Button(t("forget_pc"), role: .destructive) { model.forget(pc.id) }
                }
                .multilineTextAlignment(.center)
                .padding(24)
                .frame(maxWidth: .infinity)
            }
            .sheet(isPresented: $pairing) { PairView() }
        }
    }
}
