import SwiftUI
import UIKit

/// Which addresses the PC and this phone have, and when the PC's internet was gone (v2.8.5).
struct InternetPage: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var all = false
    private static let few = 5, most = 1000

    /// What makes the page ask again.
    private struct Ask: Equatable { var version: String?, all: Bool }

    var body: some View {
        let kept = model.ping?.canNet == true, book = model.netBook
        DetailCard(title: t("net_ip_phone")) {
            device(model.addresses, model.publicAddress, asked: model.prefs.netIpAsk)
        }
        .task(id: model.prefs.netIpAsk) {
            await model.lookAtAddresses()
            if model.prefs.netIpShare { await model.tellAddresses(now: true) }
        }
        DetailCard(title: [t("net_ip_pc"), book?.name ?? ""].filter { !$0.isEmpty }.joined(separator: " · ")) {
            if kept || model.ping == nil { device(book?.addresses, book?.seen, asked: book?.asks == true) } else {
                Text(t("net_old_pc")).font(.subheadline).foregroundStyle(Color.soft)
            }
        }
        .task(id: Ask(version: model.ping?.version, all: all)) { await Pulse.follow { await model.loadNet(all ? Self.most : Self.few) } }
        Text(t("net_ip_hint")).font(.footnote).foregroundStyle(Color.soft).padding(.horizontal, 16).frame(maxWidth: .infinity, alignment: .leading)
        if let book { history(book) }
        DetailCard(title: t("tab_settings")) {
            Toggle(rec(t("net_ip_ask"), AppPrefs.recommended.netIpAsk), isOn: pref(\.netIpAsk)).font(.subheadline)
            if kept {
                Toggle(rec(t("net_ip_share"), AppPrefs.recommended.netIpShare), isOn: pref(\.netIpShare)).font(.subheadline)
                    .onChange(of: model.prefs.netIpShare) { Task { await model.tellAddresses(now: true) } }
            }
        }
    }

    @ViewBuilder private func device(_ local: [Address]?, _ seen: PublicAddress?, asked: Bool) -> some View {
        if let local {
            ForEach(Array(local.enumerated()), id: \.offset) { _, a in address(t("net_ip_\(a.kind)"), a.ip, icon(a.kind)) }
            if local.isEmpty { Text(t("net_ip_none")).font(.subheadline).foregroundStyle(Color.soft) }
            if let seen { address(t("net_ip_public"), seen.ip, "globe", more: seen.countryName) }
            else if asked { FactRow(label: t("net_ip_public"), value: t("net_ip_none"), icon: "globe") }
        } else {
            ProgressView().frame(maxWidth: .infinity).padding(8)
        }
    }

    /// A tap copies it.
    private func address(_ title: String, _ ip: String, _ icon: String, more: String = "") -> some View {
        Button {
            UIPasteboard.general.string = ip
            Haptics.success(model.prefs); model.show(t("net_ip_copied"))
        } label: {
            FactRow(label: more.isEmpty ? title : "\(title) · \(more)", value: ip, icon: icon).contentShape(Rectangle())
        }
        .buttonStyle(.plain)
    }

    private func icon(_ kind: String) -> String {
        switch kind {
        case "wifi": return "wifi"
        case "lan": return "cable.connector"
        case "home": return "house.fill"
        case "mobile": return "antenna.radiowaves.left.and.right"
        case "vpn": return "lock.shield.fill"
        case "tailscale": return "network"
        default: return "point.3.connected.trianglepath.dotted"
        }
    }

    private func history(_ book: NetBook) -> some View {
        DetailCard(title: t("net_hist")) {
            if !book.keep { Text(t("net_hist_off")).font(.footnote).foregroundStyle(Sia.warn) }
            if book.total == 0 { Text(t("net_hist_none")).font(.subheadline).foregroundStyle(Color.soft) } else {
                FactRow(label: t("net_hist_count"), value: book.total.formatted(), icon: "wifi.slash")
                FactRow(label: t("net_hist_total"), value: fmtSpan(book.seconds), icon: "sum")
                FactRow(label: t("net_hist_long"), value: fmtSpan(book.longest), icon: "tortoise.fill")
                Divider().padding(.vertical, 4)
                LazyVStack(spacing: 0) {
                    ForEach(all ? book.outages : Array(book.outages.prefix(Self.few))) { o in
                        FactRow(label: fmtWhen(o.start), value: [fmtSpan(o.seconds), o.verdict.isEmpty ? "" : t("net_res_\(o.verdict)")].filter { !$0.isEmpty }.joined(separator: " · "))
                    }
                }
                if !all, book.total > Self.few {
                    Button(t("net_hist_all")) { Haptics.tap(model.prefs); all = true }.font(.subheadline.weight(.semibold)).tint(d.accent).padding(.top, 4)
                }
            }
        }
    }

    private func pref(_ key: WritableKeyPath<AppPrefs, Bool>) -> Binding<Bool> {
        Binding(get: { model.prefs[keyPath: key] }, set: { v in var p = model.prefs; p[keyPath: key] = v; model.setPrefs(p) })
    }
}
