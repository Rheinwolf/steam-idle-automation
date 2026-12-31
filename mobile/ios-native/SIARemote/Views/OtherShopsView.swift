import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class OtherTable {
    private(set) var page: OtherPage?
    private(set) var items: [OtherRow] = []
    /// The list that is on the screen: until the new one is there, the old lines stay.
    private(set) var shown: OtherAsk?
    /// Counts what was started from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: OtherAsk?
    @ObservationIgnored private var opened = false

    @discardableResult
    func load(_ model: AppModel, _ ask: OtherAsk, offset: Int = 0) async -> OtherPage? {
        asked = ask
        let same = shown == ask
        let answer = await model.shops(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50, opened: !opened)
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
    func follow(_ model: AppModel, _ ask: OtherAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        var missed = 0
        let pulse = Pulse()
        while !Task.isCancelled, model.shopsOn {
            let p = await pulse.next { await load(model, ask) }
            missed = p == nil ? missed + 1 : 0 // a PC that does not answer is not asked every other second for ever
            await pulse.rest(p?.running == false || missed >= 10 ? 30_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func tell(_ model: AppModel, _ action: String) async {
        if await model.shopsDo(action) { round += 1 }
    }
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: OtherAsk, round: Int, on: Bool }

/// Games from other shops (v3.5.6).
struct OtherShopsView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = OtherTable()
    @State private var ask = OtherAsk()

    private func label(_ key: String) -> String {
        let name = t("os_show_\(key)")
        guard let p = table.page else { return name }
        return "\(name) (\((p.counts[key] ?? 0).formatted()))"
    }

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                WishPicks(keys: OtherAsk.shows, label: label, chosen: ask.show, pick: { ask.show = $0 })
                if let p {
                    facts(p)
                    work(p)
                } else {
                    ProgressView()
                }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    OtherLine(row: r).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, !p.running { Text(t("os_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                note(t("os_hint"))
                note(t("os_phone"))
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("os_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.shopsOn)) { await table.follow(model, ask) }
    }

    private func note(_ words: String) -> some View { Text(words).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading) }

    @ViewBuilder private func facts(_ p: OtherPage) -> some View {
        if p.failed, !p.running { Label(t("os_failed"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
        if let all = p.counts[OtherAsk.all], all > 0 {
            Text(t("os_sum", all.formatted(), (p.counts[OtherAsk.steam] ?? 0).formatted(), (p.counts[OtherAsk.wish] ?? 0).formatted())).font(.subheadline)
        }
    }

    /// How old it is and what each launcher said.
    @ViewBuilder private func work(_ p: OtherPage) -> some View {
        if p.running {
            HStack(spacing: 10) {
                ProgressView()
                Text(t("os_reading")).font(.footnote).foregroundStyle(Color.soft)
            }
            if model.can("shops_stop") { Button(t("stop"), systemImage: "stop.fill") { Task { await table.tell(model, "shops_stop") } }.siaButton(d) }
        } else {
            if p.at > 0 {
                note(([t("os_at", fmtWhen(p.at))] + p.launchers.map { $0.name + ": " + t("os_state_\($0.state)", $0.games.formatted()) }).joined(separator: "\n"))
            } else if !p.failed { note(t("os_never")) }
            if model.can("shops_look") { Button(t("os_look"), systemImage: "arrow.clockwise") { Task { await table.tell(model, "shops_look") } }.siaButton(d) }
        }
    }
}

/// One plain line: the game, its shops and the match with Steam on the left, the hours in it on the right.
private struct OtherLine: View {
    var row: OtherRow

    /// Whether Steam has it, too; a match without the edition is only a guess.
    private var match: String {
        if row.appid == 0, row.wish == 0 { return "" }
        let words = t(row.appid > 0 ? "os_library" : "os_wish")
        return "Steam: " + (row.sure ? words : t("os_maybe", words))
    }

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(row.name).font(.subheadline.weight(.semibold))
                Text(row.shops.joined(separator: ", ") + (row.here ? " · " + t("os_here") : "")).font(.caption).foregroundStyle(Color.soft)
                if !match.isEmpty { Text(match).font(.caption).foregroundStyle(Color.soft) }
            }
            Spacer(minLength: 0)
            if row.minutes > 0 { Text(fmtHours2(Double(row.minutes) / 60, 1)).font(.subheadline).monospacedDigit() }
        }
        .multilineTextAlignment(.leading)
        .accessibilityElement(children: .combine)
    }
}
