import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class PlayersTable {
    private(set) var page: PlayersPage?
    private(set) var items: [PlayersRow] = []
    /// The list that is on the screen: until the new one is there, the old lines stay.
    private(set) var shown: PlayersAsk?
    /// Counts what was started from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: PlayersAsk?
    @ObservationIgnored private var opened = false

    @discardableResult
    func load(_ model: AppModel, _ ask: PlayersAsk, offset: Int = 0) async -> PlayersPage? {
        asked = ask
        let same = shown == ask
        let answer = await model.players(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50, opened: !opened)
        guard let got = answer else { return nil }
        opened = true
        guard asked == ask else { return nil } // something else is wanted by now
        items = joined(same ? items : [], got.items, offset: offset, total: got.total)
        shown = ask; page = got
        return got
    }

    /// The next part comes before the end is reached.
    func more(_ model: AppModel, at index: Int) async {
        guard index == items.count - 5 || index == items.count - 1, let ask = shown, ask == asked, items.count < page?.total ?? 0 else { return }
        await load(model, ask, offset: items.count)
    }

    /// Asks when the page opens or wants something else, soon again while the PC works, else every half minute.
    func follow(_ model: AppModel, _ ask: PlayersAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        var missed = 0
        let pulse = Pulse()
        while !Task.isCancelled, model.playersOn {
            let p = await pulse.next { await load(model, ask) }
            missed = p == nil ? missed + 1 : 0 // a PC that does not answer is not asked every other second for ever
            await pulse.rest(p?.running == false || missed >= 10 ? 30_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func tell(_ model: AppModel, _ action: String) async {
        if await model.playersDo(action) { round += 1 }
    }
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: PlayersAsk, round: Int, on: Bool }

/// How many people are playing the games of the library (v3.5.2).
struct PlayersView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = PlayersTable()
    @State private var ask = PlayersAsk()

    private func label(_ key: String) -> String {
        let name = key == PlayersAsk.all || key == PlayersAsk.news ? t("pn_show_\(key)") : t("pn_state_\(key)")
        guard let p = table.page else { return name }
        return "\(name) (\((p.counts[key] ?? 0).formatted()))"
    }

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                WishPicks(keys: PlayersAsk.shows, label: label, chosen: ask.show, pick: { ask.show = $0 })
                if let p {
                    facts(p)
                    work(p)
                } else {
                    ProgressView()
                }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    PlayersLine(row: r).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, !p.running { Text(t("pn_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                note(t("pn_hint"))
                note(t("pn_phone"))
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("pn_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.playersOn)) { await table.follow(model, ask) }
    }

    private func note(_ words: String) -> some View { Text(words).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading) }

    @ViewBuilder private func facts(_ p: PlayersPage) -> some View {
        if !p.error.isEmpty, !p.running { Label(t("pn_err_\(p.error)"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
        let empty = p.counts["empty"] ?? 0, alone = p.counts["alone"] ?? 0
        if let games = p.counts[PlayersAsk.all], games > 0 {
            Text(t("pn_sum", p.players.formatted(), games.formatted())).font(.subheadline)
            if empty > 0 { note(t("pn_sum_empty", empty.formatted())) }
            if alone > 0 { note(t("pn_sum_alone", alone.formatted())) }
            if p.waiting > 0 { note(t("pn_waiting", p.waiting.formatted())) }
        }
    }

    /// How old it is, or how far the PC is.
    @ViewBuilder private func work(_ p: PlayersPage) -> some View {
        if p.running {
            HStack(spacing: 10) {
                ProgressView()
                Text(p.todo > 0 ? t("pn_progress", p.done.formatted(), p.todo.formatted()) : t("pn_reading")).font(.footnote).foregroundStyle(Color.soft)
            }
            if model.can("players_stop") { Button(t("stop"), systemImage: "stop.fill") { Task { await table.tell(model, "players_stop") } }.siaButton(d) }
        } else {
            if p.at > 0 { note(t("pn_at", fmtWhen(p.at))) } else if p.error.isEmpty { note(t("pn_never")) }
            if model.can("players_look") { Button(t("pn_look"), systemImage: "arrow.clockwise") { Task { await table.tell(model, "players_look") } }.siaButton(d) }
        }
    }
}

/// One plain line: the game and how alive it is on the left, how many people are playing it on the right. In the list of what is new the time stands below.
private struct PlayersLine: View {
    var row: PlayersRow

    private var first: String {
        var parts = [t("pn_state_\(row.state)")]
        if !row.mood.isEmpty { parts.append(t("pn_state_\(row.mood)")) }
        if row.news { parts.append(fmtWhen(row.at)) } else if row.minutes > 0 { parts.append(fmtHours2(Double(row.minutes) / 60, 1)) }
        return parts.joined(separator: " · ")
    }

    /// `Usual: 1,240 (+5 %) · Highest seen: 12,345`, as far as the PC knows it.
    private var compared: String {
        var parts: [String] = []
        if row.usual >= 0 {
            let change = row.change ?? 0
            parts.append(t("pn_usual") + ": " + row.usual.formatted() + (change == 0 ? "" : " (\(change > 0 ? "+" : "−")\(abs(change).formatted()) %)"))
        }
        if row.peakAt > 0 { parts.append(t("pn_peak") + ": " + row.peak.formatted()) }
        return parts.joined(separator: " · ")
    }

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(row.name).font(.subheadline.weight(.semibold))
                Text(first).font(.caption).foregroundStyle(Color.soft)
                if !compared.isEmpty { Text(compared).font(.caption).foregroundStyle(Color.soft) }
            }
            Spacer(minLength: 0)
            Text(row.n < 0 ? "–" : row.n.formatted()).font(.subheadline).monospacedDigit()
        }
        .multilineTextAlignment(.leading)
        .accessibilityElement(children: .combine)
    }
}
