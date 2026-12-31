import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class RoomTable {
    private(set) var page: RoomPage?
    private(set) var items: [RoomRow] = []
    /// Counts what was started from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: RoomAsk?
    @ObservationIgnored private var shown: RoomAsk?

    @discardableResult
    func load(_ model: AppModel, _ ask: RoomAsk, offset: Int = 0) async -> RoomPage? {
        asked = ask
        let same = shown == ask
        let answer = await model.room(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50)
        guard let got = answer, asked == ask else { return nil } // something else is wanted by now
        shown = ask; page = got
        let all = offset > 0 ? Array(items.prefix(offset)) + got.items : Array((got.items + (same ? Array(items.dropFirst(got.items.count)) : [])).prefix(max(0, got.total)))
        var seen = Set<String>()
        items = all.filter { seen.insert($0.id).inserted }
        return got
    }

    /// The next part comes before the end is reached.
    func more(_ model: AppModel, at index: Int) async {
        guard index == items.count - 5 || index == items.count - 1, let ask = shown, ask == asked, items.count < page?.total ?? 0 else { return }
        await load(model, ask, offset: items.count)
    }

    /// Asks when the page opens or wants something else, soon again while the PC works, else every half minute.
    func follow(_ model: AppModel, _ ask: RoomAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        var missed = 0
        let pulse = Pulse()
        while !Task.isCancelled, model.roomOn {
            let p = await pulse.next { await load(model, ask) }
            missed = p == nil ? missed + 1 : 0 // a PC that does not answer is not asked every other second for ever
            await pulse.rest(p?.busy == false || missed >= 10 ? 30_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func look(_ model: AppModel) async {
        if await model.lookAtRoom() { round += 1 }
    }

    func keep(_ model: AppModel, _ row: RoomRow) async {
        if await model.keepRoom(row.appid, !row.never) { round += 1 }
    }
}

/// When the person really played it: idling does not count.
func playedText(_ r: RoomRow) -> String {
    r.lately ? t("rm_date_lately") : r.played > 0 ? fmtDay(r.played) : t(r.idled ? "rm_date_idled" : "rm_date_none")
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: RoomAsk, round: Int, on: Bool }

/// Room on full drives (v3.4.0): how full they are and which games could go; a phone that may control can protect a game.
struct RoomView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = RoomTable()
    @State private var ask = RoomAsk()
    @State private var one: RoomRow?

    private func label(_ key: String) -> String {
        let name = t("rm_show_\(key)")
        guard let p = table.page else { return name }
        return "\(name) (\((p.counts[key] ?? 0).formatted()))"
    }

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                WishPicks(keys: RoomAsk.shows, label: label, chosen: ask.show) { ask.show = $0 }
                if let p {
                    if p.drives.count > 1 { WishPicks(keys: [""] + p.drives.map(\.name), label: { $0.isEmpty ? t("rm_all_drives") : $0 }, chosen: ask.drive) { ask.drive = $0 } }
                    if !p.error.isEmpty { Label(t("rm_err_\(p.error)"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
                    ForEach(Array(p.drives.enumerated()), id: \.offset) { _, drive in
                        if ask.drive.isEmpty || ask.drive == drive.name { Text(drive.text).font(.subheadline).foregroundStyle(drive.low ? Sia.warn : Color.primary) }
                    }
                    Text(t(p.on ? "rm_on" : "rm_off")).font(.footnote).foregroundStyle(Color.soft)
                }
                if p?.running == true {
                    HStack(spacing: 10) {
                        ProgressView()
                        Text(t("rm_reading")).font(.footnote).foregroundStyle(Color.soft)
                    }
                } else if p == nil {
                    ProgressView()
                } else if model.can("room_look") {
                    Button(t("rm_look"), systemImage: "arrow.clockwise") { Task { await table.look(model) } }.siaButton(d)
                }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    Button { one = r } label: { RoomLine(row: r) }.buttonStyle(.plain).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, p.loaded { Text(t("cl_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                Text(t("rm_phone")).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading)
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("rm_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.roomOn)) { await table.follow(model, ask) }
        .onChange(of: table.page) { _, new in
            if let new, new.loaded, !ask.drive.isEmpty, !new.drives.contains(where: { $0.name == ask.drive }) { ask.drive = "" } // unplugged
        }
        .sheet(item: $one) { r in
            RoomGame(row: r, may: model.can("room_keep")) { Task { await table.keep(model, r) } }
        }
    }
}

/// One plain line: the game and what is to become of it on the left, its size and the last real play on the right.
private struct RoomLine: View {
    @Environment(\.design) private var d
    var row: RoomRow

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(row.name).font(.subheadline.weight(.semibold))
                Text(t(row.keep.isEmpty ? "rm_pick" : "rm_keep_\(row.keep)")).font(.caption).foregroundStyle(row.pick ? d.accent : Color.soft)
            }
            Spacer(minLength: 0)
            VStack(alignment: .trailing, spacing: 3) {
                Text(sizeText(row.size)).font(.subheadline).monospacedDigit()
                Text(playedText(row)).font(.caption).foregroundStyle(Color.soft).multilineTextAlignment(.trailing)
            }
        }
        .multilineTextAlignment(.leading)
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}

/// What is known about one game.
private struct RoomGame: View {
    @Environment(\.dismiss) private var dismiss
    var row: RoomRow
    var may: Bool
    var go: () -> Void

    var body: some View {
        NavigationStack {
            List {
                if may { Button(t(row.never ? "rm_again" : "rm_never"), systemImage: row.never ? "arrow.uturn.backward" : "lock") { go(); dismiss() } }
                Section {
                    LabeledContent(row.drive, value: sizeText(row.size))
                    LabeledContent(t("rm_played"), value: playedText(row))
                    if row.minutes >= 0 { LabeledContent(t("rm_hours"), value: fmtHours2(Double(row.minutes) / 60, 1)) }
                    if row.backup >= 0 { LabeledContent(t("rm_backup"), value: row.backup > 0 ? fmtDay(row.backup) : t("rm_backup_none")) }
                } footer: {
                    if !row.keep.isEmpty { Text(t("rm_keep_\(row.keep)")) }
                }
            }
            .navigationTitle(row.name)
            .navigationBarTitleDisplayMode(.inline)
            .toolbar { ToolbarItem(placement: .cancellationAction) { Button(t("back")) { dismiss() } } }
        }
        .presentationDetents([.medium, .large])
    }
}
