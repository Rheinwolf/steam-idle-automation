import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class LaunchTable {
    private(set) var page: LaunchPage?
    private(set) var items: [LaunchRow] = []
    /// The list that is on the screen: until the new one is there, the old lines stay.
    private(set) var shown: LaunchAsk?
    /// Counts what was started from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: LaunchAsk?
    @ObservationIgnored private var opened = false

    @discardableResult
    func load(_ model: AppModel, _ ask: LaunchAsk, offset: Int = 0) async -> LaunchPage? {
        asked = ask
        let same = shown == ask
        let answer = await model.launch(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50, opened: !opened)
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
    func follow(_ model: AppModel, _ ask: LaunchAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        var missed = 0
        let pulse = Pulse()
        while !Task.isCancelled, model.launchOn {
            let p = await pulse.next { await load(model, ask) }
            missed = p == nil ? missed + 1 : 0 // a PC that does not answer is not asked every other second for ever
            await pulse.rest(p?.running == false || missed >= 10 ? 30_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func look(_ model: AppModel) async {
        if await model.lookAtLaunch() { round += 1 }
    }
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: LaunchAsk, round: Int, on: Bool }

/// Steam's launch options, only to read (v3.5.0).
struct LaunchView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = LaunchTable()
    @State private var ask = LaunchAsk()

    private func label(_ key: String) -> String {
        let name = t("ln_show_\(key)")
        guard let p = table.page else { return name }
        return "\(name) (\((p.counts[key] ?? 0).formatted()))"
    }

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                WishPicks(keys: LaunchAsk.shows, label: label, chosen: ask.show, pick: { ask.show = $0 })
                if let p {
                    facts(p)
                    work(p)
                } else {
                    ProgressView()
                }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    LaunchLine(row: r).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, !p.running { Text(t("ln_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                note(t("ln_hint"))
                note(t("ln_phone"))
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("ln_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.launchOn)) { await table.follow(model, ask) }
    }

    private func note(_ words: String) -> some View { Text(words).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading) }

    @ViewBuilder private func facts(_ p: LaunchPage) -> some View {
        if !p.error.isEmpty, !p.running { Label(t("ln_err_\(p.error)"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
        if p.at > 0 {
            Text(t("ln_sum", p.using.formatted(), p.games.formatted())).font(.subheadline)
            if let waiting = p.counts[LaunchAsk.waiting], waiting > 0 { note(t(p.auto ? "ln_waits" : "ln_waits_hand", waiting.formatted())) }
        }
    }

    /// How old it is, or that the PC is reading.
    @ViewBuilder private func work(_ p: LaunchPage) -> some View {
        if p.running {
            HStack(spacing: 10) {
                ProgressView()
                Text(t("ln_reading")).font(.footnote).foregroundStyle(Color.soft)
            }
        } else {
            if p.at > 0 { note(t("ln_at", fmtWhen(p.at))) } else if p.error.isEmpty { note(t("ln_never")) }
            if model.can("launch_look") { Button(t("ln_look"), systemImage: "arrow.clockwise") { Task { await table.look(model) } }.siaButton(d) }
        }
    }
}

/// One plain line: the game, its launch options as they stand in Steam's file, what they will be, and what looks like a slip.
private struct LaunchLine: View {
    var row: LaunchRow

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(row.name).font(.subheadline.weight(.semibold))
                if !row.text.isEmpty { Text(row.text).font(.caption.monospaced()).textSelection(.enabled) }
                if let planned = row.planned { Text(planned.isEmpty ? t("ln_will_none") : t("ln_will", planned)).font(.caption).foregroundStyle(.tint) }
                if !row.hints.isEmpty { Text(row.hints.map { t("ln_hint_\($0)") }.joined(separator: " · ")).font(.caption).foregroundStyle(Color.soft) }
            }
            Spacer(minLength: 0)
            if row.minutes > 0 { Text(fmtHours2(Double(row.minutes) / 60, 1)).font(.subheadline).monospacedDigit() }
        }
        .multilineTextAlignment(.leading)
        .accessibilityElement(children: .combine)
    }
}
