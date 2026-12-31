import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class ModTable {
    private(set) var page: ModPage?
    private(set) var items: [ModRow] = []
    /// The list that is on the screen: until the new one is there, the old lines stay.
    private(set) var shown: ModAsk?
    /// Counts what was started from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: ModAsk?
    @ObservationIgnored private var opened = false

    @discardableResult
    func load(_ model: AppModel, _ ask: ModAsk, offset: Int = 0) async -> ModPage? {
        asked = ask
        let same = shown == ask
        let answer = await model.mods(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50, opened: !opened)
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
    func follow(_ model: AppModel, _ ask: ModAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        var missed = 0
        let pulse = Pulse()
        while !Task.isCancelled, model.modsOn {
            let p = await pulse.next { await load(model, ask) }
            missed = p == nil ? missed + 1 : 0 // a PC that does not answer is not asked every other second for ever
            await pulse.rest(p?.running == false || missed >= 10 ? 30_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func tell(_ model: AppModel, _ action: String, item: String = "") async {
        if await model.modsDo(action, item: item) { round += 1 }
    }
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: ModAsk, round: Int, on: Bool }

/// The mods from the Steam Workshop: which ones have an update, which ones have vanished, and whether the PC has a copy (v3.5.9).
struct ModsView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = ModTable()
    @State private var ask = ModAsk()
    /// The mod with its buttons.
    @State private var chosen = ""

    private func label(_ key: String) -> String {
        let name = t(key == ModAsk.open ? "cf_show_open" : "mo_show_\(key)")
        guard let p = table.page else { return name }
        return "\(name) (\((p.counts[key] ?? 0).formatted()))"
    }

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                WishPicks(keys: ModAsk.shows, label: label, chosen: ask.show, pick: { ask.show = $0 })
                if let p {
                    facts(p)
                    work(p)
                } else {
                    ProgressView()
                }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    line(r, busy: p?.running != false).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, !p.running { Text(t(empty(p))).font(.subheadline).foregroundStyle(Color.soft) }
                note(t("mo_hint"))
                note(t("mo_phone"))
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("mo_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.modsOn)) { await table.follow(model, ask) }
    }

    private func note(_ words: String) -> some View { Text(words).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading) }

    /// Nothing in this list, or no mods at all.
    private func empty(_ p: ModPage) -> String { p.at > 0 && p.mods == 0 && p.counts[ModAsk.left] == 0 ? "mo_none" : "go_empty" }

    /// A tap shows the buttons of the mod, so that nothing is copied by accident.
    @ViewBuilder private func line(_ r: ModRow, busy: Bool) -> some View {
        let may = model.can("mods_save") && r.here, page = model.openId == Demo.id ? nil : r.url
        VStack(alignment: .leading, spacing: 8) {
            Button { chosen = chosen == r.item ? "" : r.item } label: { ModLine(row: r) }.buttonStyle(.plain).allowsHitTesting(may || page != nil)
            if chosen == r.item {
                if may, !busy { Button(t("mo_this"), systemImage: "square.and.arrow.down") { chosen = ""; Task { await table.tell(model, "mods_save", item: r.item) } }.siaButton(d) }
                if let page { Link(destination: page) { Label(t("mo_web"), systemImage: "safari") }.siaButton(d) }
            }
        }
    }

    @ViewBuilder private func facts(_ p: ModPage) -> some View {
        if !p.error.isEmpty, !p.running { Label(t(ModPage.errorKey(p.error)), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
        if p.mods > 0 { Text(t("mo_sum", p.mods.formatted(), p.games.formatted(), p.size, p.gone.formatted(), p.copied.formatted())).font(.subheadline) }
    }

    /// How old it is, or how far the PC is.
    @ViewBuilder private func work(_ p: ModPage) -> some View {
        if p.running {
            HStack(spacing: 10) {
                ProgressView()
                Text(p.copying && p.todo > 0 ? t("mo_progress", p.done.formatted(), p.todo.formatted(), p.mod) : t("go_reading")).font(.footnote).foregroundStyle(Color.soft)
            }
            if model.can("mods_stop") { Button(t("stop"), systemImage: "stop.fill") { Task { await table.tell(model, "mods_stop") } }.siaButton(d) }
        } else {
            if p.at > 0 { note(t("go_at", fmtWhen(p.at))) } else if p.error.isEmpty { note(t("go_never")) }
            if model.can("mods_look") { Button(t("go_look"), systemImage: "arrow.clockwise") { Task { await table.tell(model, "mods_look") } }.siaButton(d) }
            if model.can("mods_save"), p.mods > 0 { Button(t("mo_now"), systemImage: "square.and.arrow.down") { Task { await table.tell(model, "mods_save") } }.siaButton(d) }
        }
    }
}

/// One plain line: the mod with its game, its state and its copy on the left, the size on the right.
private struct ModLine: View {
    var row: ModRow

    private var state: String { t(row.stateKey) + (row.moved > 0 ? " · " + fmtWhen(row.moved) : "") }

    private var copy: String {
        if row.copied <= 0 || row.copy == "none" { return t("cf_none") }
        return row.copy == "good" ? fmtWhen(row.copied) : t("cf_new", fmtWhen(row.copied))
    }

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(row.name).font(.subheadline.weight(.semibold))
                Text(row.game).font(.caption).foregroundStyle(Color.soft)
                Text(state).font(.caption).foregroundStyle(row.state == ModAsk.gone ? Sia.bad : Color.soft)
                if row.since { Text(t("mo_show_since")).font(.caption).foregroundStyle(Color.soft) }
                Text(t("cf_copy") + ": " + copy).font(.caption).foregroundStyle(Color.soft)
            }
            Spacer(minLength: 0)
            Text(row.size).font(.subheadline).monospacedDigit()
        }
        .multilineTextAlignment(.leading)
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}
