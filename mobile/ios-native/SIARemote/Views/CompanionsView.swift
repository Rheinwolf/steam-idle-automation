import SwiftUI

/// The programs that start and end with the games (v3.5.8). The phone keeps nothing of it.
struct CompanionsView: View {
    @Environment(AppModel.self) private var model
    @State private var page: CompanionPage?
    /// Counts what was switched from here: the page looks at once.
    @State private var round = 0

    /// What starts the question anew.
    private struct Wanted: Hashable { var round: Int, on: Bool }

    var body: some View {
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                if let p = page, p.loaded {
                    if !p.watch { warning(t("cp_no_watch")) } else if !p.auto { warning(t("cp_paused")) }
                    if p.items.isEmpty { Text(t("cp_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                    ForEach(p.items) { x in
                        program(x)
                        Divider()
                    }
                    if !p.past.isEmpty {
                        Text(t("cp_past")).font(.headline).padding(.top, 8)
                        ForEach(Array(p.past.prefix(20).enumerated()), id: \.offset) { _, x in happened(x) }
                    }
                } else {
                    ProgressView()
                }
                note(t("cp_hint"))
                note(t("cp_phone"))
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { if let got = await model.companions() { page = got } }
        .background { PageBackdrop() }
        .navigationTitle(t("cp_title"))
        .navigationBarTitleDisplayMode(.inline)
        .task(id: Wanted(round: round, on: model.companionsOn)) { await follow() }
    }

    private func follow() async {
        var missed = 0
        let pulse = Pulse()
        while !Task.isCancelled, model.companionsOn {
            let got = await pulse.next { await model.companions() }
            if Task.isCancelled { return }
            if let got { page = got }
            missed = got == nil ? missed + 1 : 0 // a PC that does not answer is not asked every other second for ever
            await pulse.rest(missed >= 10 ? 30_000 : got?.loaded == false ? 1000 : model.reach == .cloudflare ? 10_000 : 5000)
        }
    }

    private func note(_ words: String) -> some View { Text(words).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading) }

    private func warning(_ words: String) -> some View { Label(words, systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }

    /// "All games", "All games but Alpha" or "Alpha, Beta and 4 more".
    private func games(_ x: Companion) -> String {
        let names = x.games.joined(separator: ", ") + (x.more > 0 ? " " + t("cp_more", x.more.formatted()) : "")
        if x.scope == "all" { return t("cp_games_all") }
        if x.scope == "but" { return t("cp_games_but", names) }
        return names.isEmpty ? t("cp_games_none") : names
    }

    /// When it starts, for which games and what happens afterwards.
    private func plan(_ x: Companion) -> String {
        let start = t(x.after ? "cp_when_stop" : "cp_when_start") + (x.wait > 0 ? ", " + t("cp_after", x.wait.formatted()) : "")
        return ([start, games(x)] + (x.after ? [] : [t("cp_end_\(x.end)")])).joined(separator: " · ")
    }

    @ViewBuilder private func program(_ x: Companion) -> some View {
        let words = VStack(alignment: .leading, spacing: 3) {
            Text(x.name).font(.subheadline.weight(.semibold))
            Text(t(x.trouble.isEmpty ? "cp_state_\(x.state)" : "cp_what_\(x.trouble)")).font(.caption).foregroundStyle(x.trouble.isEmpty ? Color.soft : Sia.warn)
            Text(plan(x)).font(.caption).foregroundStyle(Color.soft)
        }
        .multilineTextAlignment(.leading)
        if model.can("comp_set") {
            Toggle(isOn: Binding(get: { x.on }, set: { on in
                Task {
                    _ = await model.companionSet(x.id, on: on)
                    round += 1
                }
            })) { words }
        } else {
            words.frame(maxWidth: .infinity, alignment: .leading).accessibilityElement(children: .combine)
        }
    }

    private func happened(_ x: CompanionPast) -> some View {
        VStack(alignment: .leading, spacing: 3) {
            Text(x.name + ": " + t("cp_what_\(x.what)")).font(.subheadline).foregroundStyle(Companion.bad.contains(x.what) ? Sia.warn : Color.primary)
            Text(([fmtWhen(x.at)] + (x.game.isEmpty ? [] : [x.game])).joined(separator: " · ")).font(.caption).foregroundStyle(Color.soft)
        }
        .accessibilityElement(children: .combine)
    }
}
