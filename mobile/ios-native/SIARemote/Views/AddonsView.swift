import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class AddonTable {
    private(set) var page: AddonPage?
    private(set) var items: [AddonRow] = []
    /// The list that is on the screen: until the new one is there, the old lines stay.
    private(set) var shown: AddonAsk?
    /// Counts what was started from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: AddonAsk?
    @ObservationIgnored private var opened = false

    @discardableResult
    func load(_ model: AppModel, _ ask: AddonAsk, offset: Int = 0) async -> AddonPage? {
        asked = ask
        let same = shown == ask
        let answer = await model.addons(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50, opened: !opened)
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
    func follow(_ model: AppModel, _ ask: AddonAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        var missed = 0
        let pulse = Pulse()
        while !Task.isCancelled, model.addonsOn {
            let p = await pulse.next { await load(model, ask) }
            missed = p == nil ? missed + 1 : 0 // a PC that does not answer is not asked every other second for ever
            await pulse.rest(p?.running == false || missed >= 10 ? 30_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func tell(_ model: AppModel, _ action: String) async {
        if await model.addonDo(action) { round += 1 }
    }
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: AddonAsk, round: Int, on: Bool }

/// The DLCs of the own games: what is missing, on sale or new, and how complete every game is (v3.4.9).
struct AddonsView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = AddonTable()
    @State private var ask = AddonAsk()
    /// The name of the game in `ask.game`.
    @State private var game = ""
    @Environment(\.openURL) private var openURL

    private func label(_ key: String) -> String {
        let name = t("ad_show_\(key)")
        guard let p = table.page else { return name }
        return "\(name) (\((p.counts[key] ?? 0).formatted()))"
    }

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                WishPicks(keys: AddonAsk.shows, label: label, chosen: ask.show, pick: { ask.show = $0 })
                if ask.game > 0, ask.show != AddonAsk.games {
                    Button { ask.game = 0 } label: { Label(game, systemImage: "xmark.circle.fill") }.siaButton(d)
                }
                if let p {
                    facts(p)
                    work(p)
                } else {
                    ProgressView()
                }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    Button { tap(r) } label: { AddonLine(row: r, known: p?.known != false) }.buttonStyle(.plain).allowsHitTesting(r.isGame || store).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, !p.running { Text(t("go_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                note(t("ad_hint"))
                note(t("go_phone"))
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("ad_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.addonsOn)) { await table.follow(model, ask) }
    }

    /// Invented DLCs have no page in the store.
    private var store: Bool { model.current?.id != Demo.id }

    /// A game shows its DLCs, a DLC its page in the store.
    private func tap(_ r: AddonRow) {
        if r.isGame {
            game = r.name; ask = AddonAsk(game: r.appid)
        } else if store, let url = storeURL(r.appid) {
            openURL(url)
        }
    }

    private func note(_ words: String) -> some View { Text(words).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading) }

    @ViewBuilder private func facts(_ p: AddonPage) -> some View {
        if !p.error.isEmpty, !p.running { Label(t(p.error == "changed" ? "ad_err_changed" : "go_err_\(p.error)"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
        if p.asked > 0 {
            Text(t("ad_sum", (p.counts[AddonAsk.all] ?? 0).formatted(), p.left.formatted(), (p.counts[AddonAsk.sale] ?? 0).formatted())).font(.subheadline)
            if !p.cost.isEmpty { Text(p.full.isEmpty ? t("ad_sum_cost", p.cost) : t("ad_sum_save", p.cost, p.full)).font(.subheadline) }
            if !p.known { note(t("ad_unsure")) }
        }
    }

    /// How old it is, or how far the PC is.
    @ViewBuilder private func work(_ p: AddonPage) -> some View {
        if p.running {
            HStack(spacing: 10) {
                ProgressView()
                Text(p.todo > 0 ? t("ad_progress", p.done.formatted(), p.todo.formatted()) : t("go_reading")).font(.footnote).foregroundStyle(Color.soft)
            }
            if model.can("addon_stop") { Button(t("stop"), systemImage: "stop.fill") { Task { await table.tell(model, "addon_stop") } }.siaButton(d) }
        } else {
            if p.at > 0 { note(t("go_at", fmtWhen(p.at))) } else if p.error.isEmpty { note(t("go_never")) }
            if model.can("addon_look") { Button(t("go_look"), systemImage: "arrow.clockwise") { Task { await table.tell(model, "addon_look") } }.siaButton(d) }
        }
    }
}

/// One plain line: on the left the DLC and its game, or the game and how much of it is there; on the right what it costs.
private struct AddonLine: View {
    var row: AddonRow
    var known: Bool

    private var under: String {
        let parts = row.isGame
            ? [t("ad_have", known ? row.have.formatted() : "?", row.all.formatted()) + (known ? " (\(row.percent) %)" : ""), row.left > 0 ? t("ad_left") + ": " + row.left.formatted() : ""]
            : [row.game, row.cut > 0 && row.ends > 0 ? t("wp_until", fmtDay(row.ends)) : "", row.at > 0 ? fmtWhen(row.at) : ""]
        return parts.filter { !$0.isEmpty }.joined(separator: " · ")
    }

    /// Today's price, or why there is none.
    private var price: String {
        if row.isGame { return row.price }
        if row.state == "soon" || row.state == "off" { return t("ad_state_\(row.state)") }
        return row.price.isEmpty ? t("ad_state_free") : row.price
    }

    private var was: String { [row.cut > 0 ? "−\(row.cut) %" : "", row.full].filter { !$0.isEmpty }.joined(separator: " · ") }

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(row.name).font(.subheadline.weight(.semibold))
                Text(under).font(.caption).foregroundStyle(Color.soft)
            }
            Spacer(minLength: 0)
            VStack(alignment: .trailing, spacing: 3) {
                if !price.isEmpty { Text(price).font(.subheadline).monospacedDigit() }
                if !was.isEmpty { Text(was).font(.caption).foregroundStyle(Color.soft).monospacedDigit() }
            }
        }
        .multilineTextAlignment(.leading)
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}
