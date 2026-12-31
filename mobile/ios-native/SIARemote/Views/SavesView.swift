import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class SaveTable {
    private(set) var page: SavePage?
    private(set) var items: [SaveRow] = []
    /// Counts what was started from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: SaveAsk?
    @ObservationIgnored private var shown: SaveAsk?

    @discardableResult
    func load(_ model: AppModel, _ ask: SaveAsk, offset: Int = 0) async -> SavePage? {
        asked = ask
        let same = shown == ask
        let answer = await model.saves(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50)
        guard let got = answer, asked == ask else { return nil } // something else is wanted by now
        shown = ask; page = got
        let all = offset > 0 ? Array(items.prefix(offset)) + got.items : Array((got.items + (same ? Array(items.dropFirst(got.items.count)) : [])).prefix(max(0, got.total)))
        var seen = Set<Int>()
        items = all.filter { seen.insert($0.appid).inserted }
        return got
    }

    /// The next part comes before the end is reached.
    func more(_ model: AppModel, at index: Int) async {
        guard index == items.count - 5 || index == items.count - 1, let ask = shown, ask == asked, items.count < page?.total ?? 0 else { return }
        await load(model, ask, offset: items.count)
    }

    /// Asks when the page opens or wants something else, soon again while the PC works, else every half minute: a game may end while the page is open.
    func follow(_ model: AppModel, _ ask: SaveAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        let pulse = Pulse()
        while !Task.isCancelled, model.savesOn {
            let p = await pulse.next { await load(model, ask) }
            await pulse.rest(p?.busy == false ? 30_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    /// `appid` 0 = every game whose savegames have changed.
    func backUp(_ model: AppModel, _ appid: Int = 0) async {
        if await model.backUpSaves(appid) { round += 1 }
    }
}

/// The lines under the switches: is the PC on guard, and how did its last look end?
func saveState(_ p: SavePage) -> [String] {
    var out = [!p.on ? t("sv_off") : !p.watch ? t("sv_cannot") : p.playing > 0 ? t("sv_playing") : t("sv_waits")]
    if p.last.at > 0 {
        out.append(fmtWhen(p.last.at) + ": " + t("sv_result", p.last.done.formatted(), sizeText(p.last.size), p.last.same.formatted()) + (p.last.bad > 0 ? " · " + t("sv_problems", p.last.bad.formatted()) : ""))
    }
    return out
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: SaveAsk, round: Int, on: Bool }

/// The savegame backups (v3.3.4): which game has how many, from when; a phone that may control can have more made.
struct SavesView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = SaveTable()
    @State private var ask = SaveAsk()
    @State private var one: SaveRow?

    private func label(_ key: String) -> String {
        let name = t("sv_show_\(key)")
        guard let p = table.page else { return name }
        let n = key == SaveAsk.auto ? p.auto : key == SaveAsk.hand ? p.hand : p.games
        return "\(name) (\(n.formatted()))"
    }

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                WishPicks(keys: [SaveAsk.all, SaveAsk.auto, SaveAsk.hand], label: label, chosen: ask.show) { ask.show = $0 }
                if let p {
                    if !p.error.isEmpty { Label(t("sv_err_\(p.error)"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
                    ForEach(saveState(p), id: \.self) { Text($0).font(.footnote).foregroundStyle(Color.soft) }
                }
                if p?.running == true {
                    HStack(spacing: 10) {
                        ProgressView()
                        Text(t("sv_running")).font(.footnote).foregroundStyle(Color.soft)
                    }
                } else if p == nil {
                    ProgressView()
                } else if model.can("saves_all") {
                    Button(t("sv_now"), systemImage: "square.and.arrow.down") { Task { await table.backUp(model) } }.siaButton(d)
                }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    Button { one = r } label: { SaveLine(row: r) }.buttonStyle(.plain).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, p.loaded { Text(t(p.games == 0 ? "sv_none" : "cl_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                Text(t("sv_phone")).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading)
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("sv_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.savesOn)) { await table.follow(model, ask) }
        .sheet(item: $one) { r in
            SaveCopies(row: r, may: model.can("saves_one") && p?.running == false) { Task { await table.backUp(model, r.appid) } }
        }
    }
}

/// One plain line: the game and its backups on the left, the newest one and the room they take on the right.
private struct SaveLine: View {
    var row: SaveRow

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(row.name).font(.subheadline.weight(.semibold))
                Text(t("sv_count", row.count.formatted(), row.auto.formatted())).font(.caption).foregroundStyle(Color.soft)
            }
            Spacer(minLength: 0)
            VStack(alignment: .trailing, spacing: 3) {
                Text(fmtWhen(row.last)).font(.subheadline).monospacedDigit()
                Text(sizeText(row.size)).font(.caption).monospacedDigit().foregroundStyle(Color.soft)
            }
        }
        .multilineTextAlignment(.leading)
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}

/// All backups of one game.
private struct SaveCopies: View {
    @Environment(\.dismiss) private var dismiss
    var row: SaveRow
    var may: Bool
    var go: () -> Void

    var body: some View {
        NavigationStack {
            List {
                if may { Button(t("sv_one"), systemImage: "square.and.arrow.down") { go(); dismiss() } }
                Section {
                    ForEach(Array(row.copies.enumerated()), id: \.offset) { _, copy in
                        VStack(alignment: .leading, spacing: 3) {
                            Text("\(fmtWhen(copy.at)) · \(t(copy.tag))")
                            Text("\(t("sv_files", copy.files.formatted())) · \(sizeText(copy.size))").font(.caption).foregroundStyle(Color.secondary)
                        }
                    }
                    if row.count > row.copies.count { Text("…") }
                }
            }
            .navigationTitle(row.name)
            .navigationBarTitleDisplayMode(.inline)
            .toolbar { ToolbarItem(placement: .cancellationAction) { Button(t("back")) { dismiss() } } }
        }
        .presentationDetents([.medium, .large])
    }
}
