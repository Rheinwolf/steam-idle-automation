import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class GoneTable {
    private(set) var page: GonePage?
    private(set) var items: [GoneRow] = []
    /// The list that is on the screen: until the new one is there, the old lines stay.
    private(set) var shown: GoneAsk?
    /// Counts what was started from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: GoneAsk?
    @ObservationIgnored private var opened = false

    @discardableResult
    func load(_ model: AppModel, _ ask: GoneAsk, offset: Int = 0) async -> GonePage? {
        asked = ask
        let same = shown == ask
        let answer = await model.gone(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50, opened: !opened)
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
    func follow(_ model: AppModel, _ ask: GoneAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        var missed = 0
        let pulse = Pulse()
        while !Task.isCancelled, model.goneOn {
            let p = await pulse.next { await load(model, ask) }
            missed = p == nil ? missed + 1 : 0 // a PC that does not answer is not asked every other second for ever
            await pulse.rest(p?.running == false || missed >= 10 ? 30_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func tell(_ model: AppModel, _ action: String) async {
        if await model.goneDo(action) { round += 1 }
    }
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: GoneAsk, round: Int, on: Bool }

/// Games that can no longer be bought (v3.4.7).
struct GoneView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = GoneTable()
    @State private var ask = GoneAsk()

    private func label(_ key: String) -> String {
        let name = GoneAsk.states.contains(key) ? t("go_state_\(key)") : t("go_show_\(key)")
        guard let p = table.page else { return name }
        return "\(name) (\((p.counts[key] ?? 0).formatted()))"
    }

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                WishPicks(keys: GoneAsk.shows, label: label, chosen: ask.show, pick: { ask.show = $0 })
                if let p {
                    facts(p)
                    work(p)
                } else {
                    ProgressView()
                }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    GoneLine(row: r).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, !p.running { Text(t("go_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                note(t("go_hint"))
                note(t("go_phone"))
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("go_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.goneOn)) { await table.follow(model, ask) }
    }

    private func note(_ words: String) -> some View { Text(words).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading) }

    @ViewBuilder private func facts(_ p: GonePage) -> some View {
        if !p.error.isEmpty, !p.running { Label(t("go_err_\(p.error)"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
        if p.asked > 0 {
            Text(t("go_sum", (p.counts[GoneAsk.all] ?? 0).formatted(), p.asked.formatted())).font(.subheadline)
            if p.waiting > 0 { note(t("go_waiting", p.waiting.formatted())) }
        }
    }

    /// How old it is, or how far the PC is.
    @ViewBuilder private func work(_ p: GonePage) -> some View {
        if p.running {
            HStack(spacing: 10) {
                ProgressView()
                Text(p.todo > 0 ? t("go_progress", p.done.formatted(), p.todo.formatted()) : t("go_reading")).font(.footnote).foregroundStyle(Color.soft)
            }
            if model.can("gone_stop") { Button(t("stop"), systemImage: "stop.fill") { Task { await table.tell(model, "gone_stop") } }.siaButton(d) }
        } else {
            if p.at > 0 { note(t("go_at", fmtWhen(p.at))) } else if p.error.isEmpty { note(t("go_never")) }
            if model.can("gone_look") { Button(t("go_look"), systemImage: "arrow.clockwise") { Task { await table.tell(model, "gone_look") } }.siaButton(d) }
        }
    }
}

/// One plain line: the game and what the shop says about it on the left, the hours in it on the right.
private struct GoneLine: View {
    var row: GoneRow

    /// The day it vanished; for what was gone before the first look only the day of that look is known.
    private var since: String {
        if row.since > 0 { return t("go_since") + ": " + fmtDay(row.since) }
        return row.seen > 0 ? t("go_since") + ": " + t("go_before", fmtDay(row.seen)) : ""
    }

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(row.name).font(.subheadline.weight(.semibold))
                Text(t("go_state_\(row.state)") + (row.wish ? " · ♥ " + t("go_wish") : "")).font(.caption).foregroundStyle(Color.soft)
                if !since.isEmpty { Text(since).font(.caption).foregroundStyle(Color.soft) }
            }
            Spacer(minLength: 0)
            if row.minutes > 0 { Text(fmtHours2(Double(row.minutes) / 60, 1)).font(.subheadline).monospacedDigit() }
        }
        .multilineTextAlignment(.leading)
        .accessibilityElement(children: .combine)
    }
}
