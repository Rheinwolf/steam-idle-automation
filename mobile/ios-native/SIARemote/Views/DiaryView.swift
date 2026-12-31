import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class DiaryTable {
    private(set) var page: DiaryPage?
    private(set) var items: [DiaryRow] = []
    /// The list that is on the screen: until the new one is there, the old lines keep their form.
    private(set) var shown: DiaryAsk?
    /// Counts what was started from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: DiaryAsk?

    @discardableResult
    func load(_ model: AppModel, _ ask: DiaryAsk, offset: Int = 0) async -> DiaryPage? {
        asked = ask
        let same = shown == ask
        let answer = await model.diary(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50)
        guard let got = answer, asked == ask else { return nil } // something else is wanted by now
        let all = offset > 0 ? Array(items.prefix(offset)) + got.items : Array((got.items + (same ? Array(items.dropFirst(got.items.count)) : [])).prefix(max(0, got.total)))
        var seen = Set<String>()
        items = all.filter { seen.insert($0.id).inserted }
        shown = ask; page = got
        return got
    }

    /// The next part comes before the end is reached.
    func more(_ model: AppModel, at index: Int) async {
        guard index == items.count - 5 || index == items.count - 1, let ask = shown, ask == asked, items.count < page?.total ?? 0 else { return }
        await load(model, ask, offset: items.count)
    }

    /// Asks when the page opens or wants something else, soon again while the PC works, else every half minute.
    func follow(_ model: AppModel, _ ask: DiaryAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        var missed = 0
        let pulse = Pulse()
        while !Task.isCancelled, model.diaryOn {
            let p = await pulse.next { await load(model, ask) }
            missed = p == nil ? missed + 1 : 0 // a PC that does not answer is not asked every other second for ever
            await pulse.rest(p?.busy == false || missed >= 10 ? 30_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func look(_ model: AppModel) async {
        if await model.lookAtDiary() { round += 1 }
    }
}

private func played(_ seconds: Int) -> String { seconds < 60 ? "\(seconds) s" : fmtHM(seconds / 60) }
private func inHours(_ minutes: Int) -> String { fmtHours2(Double(minutes) / 60, 1) }

/// The numbers of one period in one line, worded as at the PC.
func diaryText(_ p: DiaryPage, _ period: String) -> String {
    guard p.seconds > 0 else { return t("dy_empty") }
    var out = [t("dy_sum", played(p.seconds))]
    if period != DiaryAsk.today { out.append(t("dy_days", p.days.formatted())) }
    out.append(t("dy_most", played(p.longest)))
    if p.before >= 0 { out.append(t("dy_before", played(p.before))) }
    return out.joined(separator: " · ")
}

/// How much of Steam's hours was idled.
private func libraryText(_ p: DiaryPage) -> String {
    let text = t("dy_library", fmtH(Double(p.libraryTotal) / 60), fmtH(Double(p.libraryIdled) / 60), fmtH(Double(p.libraryTotal - p.libraryIdled) / 60))
    return p.idleSince > 0 ? text + " " + t("dy_unknown", fmtDay(p.idleSince)) : text
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: DiaryAsk, round: Int, on: Bool }

/// The play diary (v3.4.1): what was really played, without the idling, and the real hours of the library.
struct DiaryView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = DiaryTable()
    @State private var ask = DiaryAsk()
    @State private var one: DiaryRow?

    private func label(_ key: String) -> String {
        let name = t("dy_show_\(key)")
        guard let p = table.page else { return name }
        return "\(name) (\((p.counts[key] ?? 0).formatted()))"
    }

    var body: some View {
        let p = table.page, list = table.shown?.show ?? ask.show
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                WishPicks(keys: DiaryAsk.shows, label: label, chosen: ask.show) { ask.show = $0 }
                if ask.show != DiaryAsk.library { WishPicks(keys: DiaryAsk.periods, label: { t("dy_period_\($0)") }, chosen: ask.period) { ask.period = $0 } }
                if let p { facts(p) }
                if p?.running == true {
                    HStack(spacing: 10) {
                        ProgressView()
                        Text(t("dy_reading")).font(.footnote).foregroundStyle(Color.soft)
                    }
                } else if p == nil {
                    ProgressView()
                } else if model.can("diary_look") {
                    Button(t("dy_look"), systemImage: "arrow.clockwise") { Task { await table.look(model) } }.siaButton(d)
                }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    Button { if list == DiaryAsk.games { one = r } } label: { DiaryLine(row: r, list: list) }.buttonStyle(.plain).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, p.loaded { Text(t("cl_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                Text(t("dy_phone")).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading)
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("dy_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.diaryOn)) { await table.follow(model, ask) }
        .sheet(item: $one) { DiaryGame(row: $0) }
    }

    @ViewBuilder private func facts(_ p: DiaryPage) -> some View {
        if !p.on || !p.watch { Label(t(p.on ? "dy_watch" : "dy_off"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
        if p.failed, !p.loaded { Label(t("dy_failed"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
        ForEach(p.playing) { g in
            Text(t("dy_now", g.name, fmtMoment(g.start), played(max(0, p.now - g.start)))).font(.subheadline)
        }
        if ask.show != DiaryAsk.library { Text(diaryText(p, ask.period)).font(.subheadline) }
        if p.libraryTotal > 0 { Text(libraryText(p)).font(.footnote).foregroundStyle(Color.soft) }
        if p.since > 0 { Text(t("dy_since", fmtDay(p.since))).font(.footnote).foregroundStyle(Color.soft) }
    }
}

/// One plain line: what and when on the left, how long on the right. Only a game has more to say.
private struct DiaryLine: View {
    var row: DiaryRow
    var list: String

    private var title: String { list != DiaryAsk.days ? row.name : row.noon > 0 ? fmtDay(row.noon) : row.day }
    private var below: String {
        switch list {
        case DiaryAsk.days: return row.name
        case DiaryAsk.sessions:
            let from = Date(timeIntervalSince1970: TimeInterval(row.start)), to = Date(timeIntervalSince1970: TimeInterval(row.end))
            return fmtWhen(row.start) + " – " + (Calendar.current.isDate(from, inSameDayAs: to) ? to.formatted(date: .omitted, time: .shortened) : fmtWhen(row.end))
        case DiaryAsk.library: return t("dy_steam") + ": " + inHours(row.total) + (row.idled > 0 ? " · " + t("dy_idled") + ": " + inHours(row.idled) : "")
        default: return t("dy_last") + ": " + fmtDay(row.end)
        }
    }

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(title).font(.subheadline.weight(.semibold))
                Text(below).font(.caption).foregroundStyle(Color.soft)
            }
            Spacer(minLength: 0)
            Text(list == DiaryAsk.library ? inHours(row.own) : played(row.seconds)).font(.subheadline).monospacedDigit()
        }
        .multilineTextAlignment(.leading)
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}

/// What is known about one game in the chosen period.
private struct DiaryGame: View {
    @Environment(\.dismiss) private var dismiss
    var row: DiaryRow

    var body: some View {
        NavigationStack {
            List {
                LabeledContent(t("dy_played"), value: played(row.seconds))
                LabeledContent(t("dy_sessions"), value: row.sessions.formatted())
                LabeledContent(t("dy_longest"), value: played(row.longest))
                LabeledContent(t("dy_last"), value: fmtWhen(row.end))
                if row.own >= 0 { LabeledContent(t("dy_own"), value: inHours(row.own)) }
            }
            .navigationTitle(row.name)
            .navigationBarTitleDisplayMode(.inline)
            .toolbar { ToolbarItem(placement: .cancellationAction) { Button(t("back")) { dismiss() } } }
        }
        .presentationDetents([.medium, .large])
    }
}
