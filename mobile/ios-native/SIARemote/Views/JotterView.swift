import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class JotterTable {
    private(set) var page: JotterPage?
    private(set) var items: [JotterRow] = []
    /// Counts what was written from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: JotterAsk?
    @ObservationIgnored private var shown: JotterAsk?

    @discardableResult
    func load(_ model: AppModel, _ ask: JotterAsk, offset: Int = 0) async -> JotterPage? {
        asked = ask
        let same = shown == ask
        let answer = await model.jotter(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50)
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

    /// Asks when the page opens or wants something else, once more soon after that, then every half minute.
    func follow(_ model: AppModel, _ ask: JotterAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        var missed = 0, seen = 0
        let pulse = Pulse()
        while !Task.isCancelled, model.jotterOn {
            let p = await pulse.next { await load(model, ask) }
            missed = p == nil ? missed + 1 : 0 // a PC that does not answer is not asked every other second for ever
            if p?.loaded == true { seen += 1 } // the first answer may be older than the file
            await pulse.rest(seen >= 2 || missed >= 10 ? 30_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func write(_ model: AppModel, _ changes: JSON) async -> Bool {
        let taken = await model.jot(changes)
        if taken { round += 1 }
        return taken
    }
}

private func stateText(_ r: JotterRow) -> String { r.state.isEmpty ? "" : t("pl_state_\(r.state)") + (r.hand ? " ✋" : "") }

/// How many notes there are and what the games are worth, worded as at the PC.
func jotterText(_ p: JotterPage) -> String {
    let noted = p.counts[JotterAsk.noted] ?? 0, rated = p.counts[JotterAsk.rated] ?? 0
    if noted == 0, rated == 0 { return t("jo_empty") }
    var out = [t("jo_sum", noted.formatted())]
    if rated > 0 { out.append(t("jo_sum_rated", rated.formatted(), Rating.text(p.average, p.scale))) }
    return out.joined(separator: " · ")
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: JotterAsk, round: Int, on: Bool }

/// The own notes about the games (v3.5.5): where the person stopped, what a game is worth, and whether it is done; a phone that may control can write.
struct JotterView: View {
    @Environment(AppModel.self) private var model
    @State private var table = JotterTable()
    @State private var ask = JotterAsk()
    @State private var one: JotterRow?

    private func label(_ key: String) -> String {
        guard let p = table.page else { return t("jo_show_\(key)") }
        return "\(t("jo_show_\(key)")) (\((p.counts[key] ?? 0).formatted()))"
    }

    var body: some View {
        let p = table.page, scale = p?.scale ?? "stars"
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                WishPicks(keys: JotterAsk.shows, label: label, chosen: ask.show) { ask.show = $0 }
                if let p, p.loaded { Text(jotterText(p)).font(.subheadline) } else { ProgressView() }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    Button { one = r } label: { JotterLine(row: r, scale: scale) }.buttonStyle(.plain).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, p.loaded { Text(t("cl_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                Text(t("jo_phone")).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading)
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("jo_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.jotterOn)) { await table.follow(model, ask) }
        .sheet(item: $one) { r in
            JotterEditor(row: r, scale: scale, most: p?.max ?? 2000, may: model.can("jot_set")) { await table.write(model, $0) }
        }
    }
}

/// One plain line: the game and the beginning of its note on the left, the rating and the state on the right.
private struct JotterLine: View {
    var row: JotterRow
    var scale: String

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text((row.pin ? "📌 " : "") + row.name).font(.subheadline.weight(.semibold))
                if !row.line.isEmpty { Text(row.line).font(.caption).foregroundStyle(Color.soft).lineLimit(2) }
            }
            Spacer(minLength: 0)
            VStack(alignment: .trailing, spacing: 3) {
                if row.rating > 0 { Text(Rating.text(row.rating, scale)).font(.subheadline).monospacedDigit() }
                if !row.state.isEmpty { Text(stateText(row)).font(.caption).foregroundStyle(Color.soft) }
            }
        }
        .multilineTextAlignment(.leading)
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}

/// The page of one game. `save` says whether the PC took it; until then nothing that was written goes away.
private struct JotterEditor: View {
    @Environment(\.dismiss) private var dismiss
    var row: JotterRow
    var scale: String
    var most: Int
    var may: Bool
    var save: (JSON) async -> Bool
    @State private var text = ""
    @State private var rating = 0
    @State private var pin = false
    @State private var state = ""
    @State private var ready = false
    @State private var busy = false
    @State private var failed = false

    private var changes: JSON { ready && may ? row.changes(text: text, rating: rating, pin: pin, state: row.state.isEmpty ? nil : state) : [:] }
    private var letters: Int { text.trimmingCharacters(in: .whitespacesAndNewlines).unicodeScalars.count }
    private var said: String { rating > 0 ? Rating.text(rating, scale) : t("jo_no_rating") }
    private var step: Binding<Double> {
        Binding(get: { Double(Rating.step(rating, scale)) }, set: { v in
            let n = Int(v.rounded())
            if n != Rating.step(rating, scale) { rating = Rating.points(n, scale) }
        })
    }

    private func addDate() {
        let day = String(DiaryRow.days.string(from: Date()).prefix(10))
        text += (text.isEmpty || text.hasSuffix("\n") ? "" : "\n") + day + ": "
    }

    var body: some View {
        NavigationStack {
            Form {
                Section {
                    if may {
                        TextField(t("jo_text"), text: $text, axis: .vertical).lineLimit(4...12).accessibilityLabel(t("jo_note"))
                        Button(t("jo_date"), systemImage: "calendar") { addDate() }
                    } else if !row.text.isEmpty { Text(row.text).textSelection(.enabled) }
                } header: {
                    Text([stateText(row), row.here ? fmtHours2(Double(row.minutes) / 60, 1) : ""].filter { !$0.isEmpty }.joined(separator: " · "))
                } footer: {
                    if may { Text(t("jo_letters", letters.formatted(), most.formatted())).foregroundStyle(letters > most ? Sia.bad : Color.secondary) }
                }
                if may {
                    if failed { Label(t("jo_failed"), systemImage: "exclamationmark.triangle").foregroundStyle(Sia.bad) }
                    Section {
                        LabeledContent(t("jo_rating"), value: said)
                        Slider(value: step, in: 0...Double(Rating.most(scale)), step: 1).accessibilityLabel(t("jo_rating")).accessibilityValue(said)
                        Toggle(t("jo_pin"), isOn: $pin)
                        if !row.state.isEmpty {
                            Picker(t("jo_state"), selection: $state) {
                                Text(t("jo_auto")).tag("")
                                ForEach(PileAsk.marks, id: \.self) { Text(t("pl_state_\($0)")).tag($0) }
                            }
                        }
                    }
                    if !row.isEmpty { Button(t("jo_clear"), role: .destructive) { text = ""; rating = 0; pin = false } } // gone only once it is saved
                } else if row.rating > 0 { LabeledContent(t("jo_rating"), value: Rating.text(row.rating, scale)) }
                if row.at > 0, !row.isEmpty { LabeledContent(t("jo_at"), value: fmtDay(row.at)) }
            }
            .navigationTitle(row.name)
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .cancellationAction) { Button(may ? t("cancel") : t("back")) { dismiss() } }
                if may {
                    ToolbarItem(placement: .confirmationAction) {
                        Button(t("pcset_save")) {
                            let new = changes
                            busy = true
                            Task {
                                failed = !(await save(new))
                                busy = false
                                if !failed { dismiss() }
                            }
                        }
                        .disabled(changes.isEmpty || busy || letters > most)
                    }
                }
            }
        }
        .presentationDetents([.large])
        .interactiveDismissDisabled(!changes.isEmpty) // a swipe does not throw a text away
        .onAppear {
            guard !ready else { return }
            text = row.text; rating = row.rating; pin = row.pin; state = row.hand ? row.state : ""; ready = true
        }
    }
}
