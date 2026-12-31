import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class TrophyTable {
    private(set) var page: TrophyPage?
    private(set) var items: [TrophyRow] = []
    /// The list that is on the screen: until the new one is there, the old lines keep their form.
    private(set) var shown: TrophyAsk?
    /// Counts what was started from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: TrophyAsk?
    @ObservationIgnored private var opened = false

    @discardableResult
    func load(_ model: AppModel, _ ask: TrophyAsk, offset: Int = 0) async -> TrophyPage? {
        asked = ask
        let same = shown == ask
        let answer = await model.trophies(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50, opened: !opened)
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
    func follow(_ model: AppModel, _ ask: TrophyAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        var missed = 0
        let pulse = Pulse()
        while !Task.isCancelled, model.trophiesOn {
            let p = await pulse.next { await load(model, ask) }
            missed = p == nil ? missed + 1 : 0 // a PC that does not answer is not asked every other second for ever
            await pulse.rest(p?.running == false || missed >= 10 ? 30_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func tell(_ model: AppModel, _ action: String) async {
        if await model.trophyDo(action) { round += 1 }
    }
}

/// Never a flat zero for something that somebody has.
private func rarity(_ v: Double) -> String { (v < 0.1 ? "< " : "") + max(0.1, v).formatted(.number.precision(.fractionLength(1))) + " %" }

/// How many there are of each rarity, worded as at the PC.
func trophySteps(_ p: TrophyPage) -> String {
    var out: [String] = []
    for (i, x) in p.steps.enumerated() {
        let name = i == 0 ? t("tr_first", "\(x.to) %") : t("tr_step", "\(p.steps[i - 1].to) %", "\(x.to) %")
        out.append(name + ": " + x.n.formatted())
    }
    return out.joined(separator: " · ")
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: TrophyAsk, round: Int, on: Bool }

/// The trophy cabinet (v3.4.3): the rarest achievements of the whole library.
struct TrophiesView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = TrophyTable()
    @State private var ask = TrophyAsk()
    @State private var gameName = ""

    private func label(_ key: String) -> String {
        let name = t("tr_show_\(key)")
        guard let p = table.page else { return name }
        return "\(name) (\((p.counts[key] ?? 0).formatted()))"
    }

    private func pick(_ show: String) {
        ask.show = show
        if show == TrophyAsk.games { ask.game = 0 } // that list has all of them
    }

    var body: some View {
        let p = table.page, list = table.shown?.show ?? ask.show
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                WishPicks(keys: TrophyAsk.shows, label: label, chosen: ask.show, pick: pick)
                if ask.game > 0 { Button(gameName, systemImage: "xmark") { ask.game = 0 }.siaButton(d) }
                if let p {
                    facts(p)
                    Toggle(isOn: Binding(get: { ask.own ?? p.own }, set: { ask.own = $0 })) { Text(t("tr_own")).font(.subheadline) }
                    note(t("tr_own_hint"))
                    work(p)
                } else {
                    ProgressView()
                }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    Button { if list == TrophyAsk.games { gameName = r.game; ask.game = r.appid; ask.show = TrophyAsk.rarest } } label: { TrophyLine(row: r, list: list) }
                        .buttonStyle(.plain).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, !p.running { Text(t("tr_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                note(t("tr_points"))
                note(t("tr_phone"))
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("tr_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.trophiesOn)) { await table.follow(model, ask) }
    }

    private func note(_ words: String) -> some View { Text(words).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading) }

    @ViewBuilder private func facts(_ p: TrophyPage) -> some View {
        if !p.error.isEmpty, !p.running { Label(t("tr_err_\(p.error)"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
        if p.unlocked > 0 {
            Text(t("tr_sum", p.unlocked.formatted(), p.points.formatted(), (p.counts[TrophyAsk.games] ?? 0).formatted(), p.perfect.formatted())).font(.subheadline)
            note(trophySteps(p))
            if p.leftOut > 0 { note(t("tr_left_out", p.leftOut.formatted())) }
        }
    }

    /// How old it is, or how far the PC is.
    @ViewBuilder private func work(_ p: TrophyPage) -> some View {
        if p.running {
            HStack(spacing: 10) {
                ProgressView()
                Text(p.todo > 0 ? t("tr_progress", p.done.formatted(), p.todo.formatted()) : t("tr_reading")).font(.footnote).foregroundStyle(Color.soft)
            }
            if model.can("trophy_stop") { Button(t("stop"), systemImage: "stop.fill") { Task { await table.tell(model, "trophy_stop") } }.siaButton(d) }
        } else {
            if p.at > 0 { note(t("tr_at", fmtWhen(p.at))) } else if p.error.isEmpty { note(t("tr_never")) }
            if model.can("trophy_look") { Button(t("tr_look"), systemImage: "arrow.clockwise") { Task { await table.tell(model, "trophy_look") } }.siaButton(d) }
        }
    }
}

/// One plain line: the achievement and its game on the left, how many players have it on the right. A game opens its own achievements.
private struct TrophyLine: View {
    var row: TrophyRow
    var list: String

    private var below: [String] {
        guard list == TrophyAsk.games else { return [row.at > 0 ? row.game + " · " + fmtDay(row.at) : row.game, row.text].filter { !$0.isEmpty } }
        var out = [row.unlocked.formatted() + "/" + row.of.formatted()]
        if row.rare > 0 { out.append(t("tr_rare") + ": " + row.rare.formatted()) }
        if row.rarest >= 0 { out.append(t("tr_rarest") + ": " + rarity(row.rarest)) }
        return [out.joined(separator: " · ")]
    }

    var body: some View {
        let game = list == TrophyAsk.games
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(game ? row.game : row.title).font(.subheadline.weight(.semibold))
                ForEach(below, id: \.self) { Text($0).font(.caption).foregroundStyle(Color.soft) }
            }
            Spacer(minLength: 0)
            VStack(alignment: .trailing, spacing: 3) {
                Text(game ? row.points.formatted() : rarity(row.percent)).font(.subheadline).monospacedDigit()
                if game { Text(t("tr_col_points")).font(.caption).foregroundStyle(Color.soft) }
            }
        }
        .multilineTextAlignment(.leading)
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}
