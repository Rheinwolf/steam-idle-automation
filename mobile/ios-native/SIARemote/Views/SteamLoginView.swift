import SwiftUI
import UIKit

/// v2.0.3: signs the PC in to Steam; the PC gets the login by itself.
/// v3.7.3: Steam only takes a code scanned from another screen, so the PC shows it and this app leads there.
struct SteamLoginView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var info: LoginInfo?
    @State private var mine = false
    @State private var here = false
    @State private var watching = false
    @State private var round = 0

    var body: some View {
        let login = model.status?.free.login ?? ""
        Group {
            if login.isEmpty || login == "off" {
                EmptyView()
            } else if let i = info, i.busy {
                running(i)
            } else if model.current?.fp.isEmpty == true {
                if login == "needed" { note(t("login_plain"), "lock.open.trianglebadge.exclamationmark", Sia.warn) }
            } else {
                idle(login)
            }
        }
        // also when another phone started it
        .task(id: "\(round) \(watching || login == "running")") {
            guard watching || login == "running" else { return }
            while !Task.isCancelled {
                if await !ask() { watching = false; return }
                try? await Task.sleep(for: .seconds(2))
            }
        }
    }

    @ViewBuilder private func running(_ i: LoginInfo) -> some View {
        VStack(alignment: .leading, spacing: 8) {
            Label(t("login_title"), systemImage: "key.fill").font(.subheadline.weight(.semibold))
            Text(progress(i.state)).font(.footnote).foregroundStyle(.secondary)
            if let url = i.url {
                let shown = here || !i.screen       // a PC that shows nothing leaves it to the phone
                if i.state == "code" {
                    if i.screen { Text(t("login_pc")).font(.callout) }
                    if shown {
                        QRCodeView(text: url.absoluteString, label: "login_title").frame(maxWidth: 260).frame(maxWidth: .infinity)
                        Text(t("login_here_hint")).font(.footnote).foregroundStyle(.secondary)
                    }
                }
                note(t("login_check", i.device), "desktopcomputer", Sia.warn)
                if i.screen || i.state != "code" {
                    Button { open(url) } label: {
                        Label(t("login_again"), systemImage: "qrcode.viewfinder").frame(maxWidth: .infinity)
                    }
                    .siaButton(d, tint: d.accent)
                }
                if i.state == "code", !shown {
                    Button { here = true } label: { Label(t("login_here"), systemImage: "qrcode").frame(maxWidth: .infinity) }.siaButton(d)
                }
            }
            if i.state != "finishing" {
                Button { cancel() } label: { Text(t("cancel")).frame(maxWidth: .infinity) }.siaButton(d)
            }
        }
    }

    @ViewBuilder private func idle(_ login: String) -> some View {
        let name = model.current?.name ?? ""
        let ends = model.status?.free.endsIn() ?? 0
        VStack(alignment: .leading, spacing: 8) {
            if mine, info?.state == "done" {
                note(t("login_done", name), "checkmark.circle.fill", Sia.ok)
            } else if login == "needed" || login == "none" {
                note(t(login == "needed" ? "login_needed" : "login_none", name), "person.crop.circle.badge.exclamationmark", Sia.warn)
            } else if ends > 0 {
                note(t("login_ends", name, ends.formatted()), "clock.badge.exclamationmark", Sia.warn)
            }
            if mine, let i = info, i.state == "failed", !i.text.isEmpty { note(i.text, "xmark.circle", Sia.bad) }
            if login != "running" {
                Button { start() } label: {
                    Label(t(login == "ok" ? "login_renew" : "login_open"), systemImage: "key").frame(maxWidth: .infinity)
                }
                .siaButton(d, tint: login == "ok" && ends == 0 ? nil : d.accent)
            }
        }
    }

    private func note(_ text: String, _ icon: String, _ color: Color) -> some View {
        Label(text, systemImage: icon).font(.footnote).foregroundStyle(color).frame(maxWidth: .infinity, alignment: .leading)
    }

    private func progress(_ state: String) -> String {
        switch state {
        case "code": t("login_wait")
        case "scanned": t("login_scanned")
        case "offline": t("login_offline")
        case "finishing": t("login_finishing")
        default: t("login_starting")
        }
    }

    /// One look at the PC; false once the sign-in is over.
    private func ask() async -> Bool {
        guard let got = await model.steamLogin() else { return true }
        info = got
        guard got.busy else {
            if got.state == "done" { await model.refresh() }
            return false
        }
        return true
    }

    private func start() {
        mine = true; here = false
        var first = LoginInfo()
        first.state = "starting"
        info = first
        Task {
            if await model.steamLoginAction("steam_login_start") { watching = true; round += 1 } else { info = nil }
        }
    }

    private func cancel() {
        Task {
            _ = await model.steamLoginAction("steam_login_cancel")
            _ = await ask()
        }
    }

    /// Only the Steam app may get the link: it answers with its own scanner. In Safari it would lead to nothing useful.
    private func open(_ url: URL) {
        UIApplication.shared.open(url, options: [.universalLinksOnly: true]) { ok in
            if !ok { Task { @MainActor in model.show(t("login_noapp")) } }
        }
    }
}
