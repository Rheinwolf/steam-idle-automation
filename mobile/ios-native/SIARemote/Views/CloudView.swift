import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class CloudTable {
    private(set) var page: CloudPage?
    private(set) var items: [CloudRow] = []
    /// The list that is on the screen: until the new one is there, the old lines stay.
    private(set) var shown: CloudAsk?
    /// Counts what was started from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: CloudAsk?
    @ObservationIgnored private var opened = false

    @discardableResult
    func load(_ model: AppModel, _ ask: CloudAsk, offset: Int = 0) async -> CloudPage? {
        asked = ask
        let same = shown == ask
        let answer = await model.cloud(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50, opened: !opened)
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
    func follow(_ model: AppModel, _ ask: CloudAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        var missed = 0
        let pulse = Pulse()
        while !Task.isCancelled, model.cloudOn {
            let p = await pulse.next { await load(model, ask) }
            missed = p == nil ? missed + 1 : 0 // a PC that does not answer is not asked every other second for ever
            await pulse.rest(p?.running == false || missed >= 10 ? 30_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func tell(_ model: AppModel, _ action: String, appid: Int = 0) async {
        if await model.cloudDo(action, appid: appid) { round += 1 }
    }
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: CloudAsk, round: Int, on: Bool }

/// The savegames in the Steam Cloud: which games have some, how large they are, and whether the PC has a copy (v3.5.3).
struct CloudView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = CloudTable()
    @State private var ask = CloudAsk()
    /// The game with its button.
    @State private var chosen = 0

    private func label(_ key: String) -> String {
        let name = t("cf_show_\(key)")
        guard let p = table.page else { return name }
        return "\(name) (\((p.counts[key] ?? 0).formatted()))"
    }

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                WishPicks(keys: CloudAsk.shows, label: label, chosen: ask.show, pick: { ask.show = $0 })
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
                if let p, p.total == 0, !p.running { Text(t("go_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                note(t("cf_hint"))
                note(t("cf_phone"))
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("cf_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.cloudOn)) { await table.follow(model, ask) }
    }

    private func note(_ words: String) -> some View { Text(words).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading) }

    /// A tap shows the button of the game, so that nothing is copied by accident.
    @ViewBuilder private func line(_ r: CloudRow, busy: Bool) -> some View {
        let may = model.can("cloud_save") && !r.gone
        VStack(alignment: .leading, spacing: 8) {
            Button { chosen = chosen == r.appid ? 0 : r.appid } label: { CloudLine(row: r) }.buttonStyle(.plain).allowsHitTesting(may)
            if may, !busy, chosen == r.appid {
                Button(t("cf_these"), systemImage: "square.and.arrow.down") { chosen = 0; Task { await table.tell(model, "cloud_save", appid: r.appid) } }.siaButton(d)
            }
        }
    }

    @ViewBuilder private func facts(_ p: CloudPage) -> some View {
        if !p.error.isEmpty, !p.running { Label(t(CloudPage.errorKey(p.error)), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
        if p.games > 0 { Text(t("cf_sum", p.games.formatted(), p.files.formatted(), p.size, p.copied.formatted())).font(.subheadline) }
    }

    /// How old it is, or how far the PC is.
    @ViewBuilder private func work(_ p: CloudPage) -> some View {
        if p.running {
            HStack(spacing: 10) {
                ProgressView()
                Text(p.copying && p.todo > 0 ? t("cf_progress", p.done.formatted(), p.todo.formatted(), p.game) : t("go_reading")).font(.footnote).foregroundStyle(Color.soft)
            }
            if model.can("cloud_stop") { Button(t("stop"), systemImage: "stop.fill") { Task { await table.tell(model, "cloud_stop") } }.siaButton(d) }
        } else {
            if p.at > 0 { note(t("go_at", fmtWhen(p.at))) } else if p.error.isEmpty { note(t("go_never")) }
            if model.can("cloud_look") { Button(t("go_look"), systemImage: "arrow.clockwise") { Task { await table.tell(model, "cloud_look") } }.siaButton(d) }
            if model.can("cloud_save") { Button(t("cf_now"), systemImage: "square.and.arrow.down") { Task { await table.tell(model, "cloud_save") } }.siaButton(d) }
        }
    }
}

/// One plain line: the game with its files and its copy on the left, the size on the right.
private struct CloudLine: View {
    var row: CloudRow

    private var under: String { t("sv_files", row.files.formatted()) + (row.installed || row.gone ? "" : " · " + t("cf_show_absent")) }

    private var copy: String {
        if row.copied <= 0 { return t("cf_none") }
        return row.fresh ? fmtWhen(row.copied) : t("cf_new", fmtWhen(row.copied))
    }

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(row.name).font(.subheadline.weight(.semibold))
                Text(under).font(.caption).foregroundStyle(Color.soft)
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
