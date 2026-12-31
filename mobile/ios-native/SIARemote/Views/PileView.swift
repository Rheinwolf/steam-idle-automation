import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class PileTable {
    private(set) var page: PilePage?
    private(set) var items: [PileRow] = []
    /// Counts what was started from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: PileAsk?
    @ObservationIgnored private var shown: PileAsk?

    @discardableResult
    func load(_ model: AppModel, _ ask: PileAsk, offset: Int = 0) async -> PilePage? {
        asked = ask
        let same = shown == ask
        let answer = await model.pile(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50)
        guard let got = answer, asked == ask else { return nil } // something else is wanted by now
        let all = offset > 0 ? Array(items.prefix(offset)) + got.items : Array((got.items + (same ? Array(items.dropFirst(got.items.count)) : [])).prefix(max(0, got.total)))
        var seen = Set<Int>()
        items = all.filter { seen.insert($0.appid).inserted }
        shown = ask; page = got
        return got
    }

    /// The next part comes before the end is reached.
    func more(_ model: AppModel, at index: Int) async {
        guard index == items.count - 5 || index == items.count - 1, let ask = shown, ask == asked, items.count < page?.total ?? 0 else { return }
        await load(model, ask, offset: items.count)
    }

    /// Asks when the page opens or wants something else, soon again while the PC works, else every half minute.
    func follow(_ model: AppModel, _ ask: PileAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        var missed = 0
        let pulse = Pulse()
        while !Task.isCancelled, model.pileOn {
            let p = await pulse.next { await load(model, ask) }
            missed = p == nil ? missed + 1 : 0 // a PC that does not answer is not asked every other second for ever
            await pulse.rest(p?.busy == false || missed >= 10 ? 30_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func look(_ model: AppModel) async {
        if await model.lookAtPile() { round += 1 }
    }

    func mark(_ model: AppModel, _ row: PileRow, _ state: String) async {
        if await model.markPile(row.appid, state) { round += 1 }
    }
}

private func inHours(_ minutes: Int) -> String { fmtHours2(Double(minutes) / 60, 1) }

/// The day as the PC writes it, "2026-12-29", in the words of this phone.
private func dayText(_ iso: String) -> String { DiaryRow.days.date(from: iso + " 12").map { fmtDay(Int($0.timeIntervalSince1970)) } ?? iso }

/// How high the pile is and when it is gone, worded as at the PC.
func pileText(_ p: PilePage) -> String {
    guard p.games > 0 else { return t("pl_empty") }
    var out = [t("pl_sum", p.games.formatted(), p.left > 0 ? inHours(p.left) : "?")]
    if p.unknown > 0 { out.append(t("pl_unknown", p.unknown.formatted())) }
    if p.left > 0 { out.append(p.until >= 0 ? t("pl_pace", fmtH(Double(p.pace) / 60), fmtSpan(p.until)) : t("pl_never")) }
    if !p.since.isEmpty { out.append(t("pl_trend", dayText(p.since), p.more > 0 ? "+" + p.more.formatted() : p.more == 0 ? "±0" : p.more.formatted())) }
    return out.joined(separator: " · ")
}

private func stateText(_ r: PileRow) -> String { t("pl_state_\(r.state)") + (r.hand ? " ✋" : "") }

/// When the person really played it: idling does not count.
private func lastText(_ r: PileRow) -> String {
    if r.last > 0 { return fmtDay(r.last) }
    if r.lately { return t("pl_date_lately") }
    return r.own == 0 ? t("pl_date_none") : r.idled ? t("pl_date_idled") : "?"
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: PileAsk, round: Int, on: Bool }

/// The pile of shame (v3.4.4): what waits, how long it takes and what to finish next; a phone that may control can set the state of a game.
struct PileView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = PileTable()
    @State private var ask = PileAsk()
    @State private var one: PileRow?

    private func label(_ key: String) -> String {
        let name = PileAsk.states.contains(key) ? t("pl_state_\(key)") : t("pl_show_\(key)")
        guard let p = table.page else { return name }
        return "\(name) (\((p.counts[key] ?? 0).formatted()))"
    }

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                WishPicks(keys: PileAsk.shows, label: label, chosen: ask.show) { ask.show = $0 }
                if let p { facts(p) }
                if p?.running == true {
                    HStack(spacing: 10) {
                        ProgressView()
                        Text(t("pl_reading")).font(.footnote).foregroundStyle(Color.soft)
                    }
                } else if p == nil {
                    ProgressView()
                } else if model.can("pile_look") {
                    Button(t("pl_look"), systemImage: "arrow.clockwise") { Task { await table.look(model) } }.siaButton(d)
                }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    Button { one = r } label: { PileLine(row: r) }.buttonStyle(.plain).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, p.loaded { Text(t("cl_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                Text(t("pl_phone")).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading)
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("pl_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.pileOn)) { await table.follow(model, ask) }
        .sheet(item: $one) { r in
            PileGame(row: r, may: model.can("pile_mark")) { state in Task { await table.mark(model, r, state) } }
        }
    }

    @ViewBuilder private func facts(_ p: PilePage) -> some View {
        if p.failed, !p.loaded { Label(t("pl_failed"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
        if p.loaded {
            Text(pileText(p)).font(.subheadline)
            Text(t("pl_share", p.share.formatted())).font(.subheadline)
            if p.games > 0, p.unknown == p.games { Label(t("pl_no_times"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
            if ask.show == PileAsk.next { Text(t("pl_order", t("pl_order_\(p.order)"))).font(.footnote).foregroundStyle(Color.soft) }
        }
    }
}

/// One plain line: the game and its state on the left, what is left of it and how far it is on the right.
private struct PileLine: View {
    var row: PileRow

    private var number: String { !row.open ? inHours(row.own) : row.left < 0 ? "?" : (row.guess ? "~" : "") + inHours(row.left) }

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(row.name).font(.subheadline.weight(.semibold))
                Text(stateText(row)).font(.caption).foregroundStyle(Color.soft)
            }
            Spacer(minLength: 0)
            VStack(alignment: .trailing, spacing: 3) {
                Text(number).font(.subheadline).monospacedDigit()
                if row.open, row.share >= 0 { Text("\(row.share) %").font(.caption).foregroundStyle(Color.soft).monospacedDigit() }
            }
        }
        .multilineTextAlignment(.leading)
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}

/// What is known about one game, and what the person says about it.
private struct PileGame: View {
    @Environment(\.dismiss) private var dismiss
    var row: PileRow
    var may: Bool
    var mark: (String) -> Void

    var body: some View {
        NavigationStack {
            List {
                Section {
                    LabeledContent(t("pl_own"), value: inHours(row.own))
                    if row.need > 0 { LabeledContent(t("pl_need"), value: (row.guess ? "~" : "") + inHours(row.need)) }
                    if row.open, row.left >= 0 { LabeledContent(t("pl_left"), value: inHours(row.left)) }
                    LabeledContent(t("pl_played"), value: lastText(row))
                } header: { Text(stateText(row)) }
                if may {
                    Section(t("pl_mark")) {
                        ForEach(PileAsk.marks.filter { !row.hand || $0 != row.state }, id: \.self) { state in
                            Button(t("pl_state_\(state)")) { mark(state); dismiss() }
                        }
                        if row.hand { Button(t("pl_state_auto"), systemImage: "arrow.uturn.backward") { mark(""); dismiss() } }
                    }
                }
            }
            .navigationTitle(row.name)
            .navigationBarTitleDisplayMode(.inline)
            .toolbar { ToolbarItem(placement: .cancellationAction) { Button(t("back")) { dismiss() } } }
        }
        .presentationDetents([.medium, .large])
    }
}
