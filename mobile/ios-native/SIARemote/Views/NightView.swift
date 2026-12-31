import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class NightTable {
    private(set) var page: NightPage?
    private(set) var items: [NightGame] = []
    /// The game that was drawn, until the group changes.
    private(set) var drawn: NightGame?
    /// Counts what was started from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: NightAsk?
    @ObservationIgnored private var shown: NightAsk?
    @ObservationIgnored private var read: NightAsk?

    @discardableResult
    func load(_ model: AppModel, _ ask: NightAsk, offset: Int = 0) async -> NightPage? {
        if asked?.with != ask.with { drawn = nil }
        asked = ask
        // the PC may read what a group lacks once, and once more when it was busy with the group before
        let same = shown == ask, opened = offset == 0 && (read == nil || read?.with != ask.with || page?.running == true)
        let answer = await model.night(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50, opened: opened)
        guard let got = answer else { return nil }
        if opened { read = ask }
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
    func follow(_ model: AppModel, _ ask: NightAsk) async {
        if !ask.words.isEmpty || ask.with != nil { try? await Task.sleep(for: .milliseconds(300)) } // still typing, or ticking one friend after the other
        var missed = 0
        let pulse = Pulse()
        while !Task.isCancelled, model.nightOn {
            let p = await pulse.next { await load(model, ask) }
            missed = p == nil ? missed + 1 : 0 // a PC that does not answer is not asked every other second for ever
            await pulse.rest(p?.running == false || missed >= 10 ? 30_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func roll(_ model: AppModel, _ ask: NightAsk) async {
        guard let p = await model.night(ask, offset: 0, limit: 1, roll: true), asked == ask else { return }
        drawn = p.drawn
    }

    func tell(_ model: AppModel, _ action: String, _ body: JSON = [:]) async {
        if await model.nightDo(action, body) { round += 1 }
    }
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: NightAsk, round: Int, on: Bool }

private func names(_ people: [NightFriend]) -> String { people.map(\.name).joined(separator: ", ") }
private func ids(_ people: [NightFriend]) -> String { people.map(\.id).joined(separator: ",") }

/// Who has it, in words: everyone, one copy is enough, or the names of those who lack it.
private func has(_ g: NightGame) -> String {
    if g.state == "share" { return t("ng_state_share") }
    return g.missing.isEmpty ? t("ng_state_all") : t("ng_lacks", g.missing.map { $0.isEmpty ? t("ng_me") : $0 }.joined(separator: ", "))
}

/// What several friends can play together tonight (v3.6.7).
struct NightView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = NightTable()
    @State private var ask = NightAsk() // no group = the one of the PC, until somebody taps
    @State private var choosing = false
    @State private var naming = false
    @State private var name = ""
    @State private var copied = false

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                if let p {
                    who(p)
                    if !p.chosen.isEmpty { choices(p) }
                    work(p)
                } else {
                    ProgressView()
                }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, g in
                    NightLine(game: g).onAppear { Task { await table.more(model, at: i) } }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, !p.chosen.isEmpty, !p.running { Text(t("cl_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                note(t("ng_no_max"))
                note(t("ng_phone"))
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("ng_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.nightOn)) { await table.follow(model, ask) }
        .sheet(isPresented: $choosing) { if let p { NightPeople(page: p, ticked: ask.with ?? p.chosen.map(\.id)) { ask.with = $0 } } }
        .alert(t("ng_save"), isPresented: $naming) {
            TextField(t("ng_save_name"), text: $name)
            Button(t("pcset_save")) { save() }
            Button(t("cancel"), role: .cancel) {}
        }
    }

    private func note(_ words: String) -> some View { Text(words).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading) }

    private func save() {
        let title = String(name.trimmingCharacters(in: .whitespaces).prefix(40))
        guard !title.isEmpty, let p = table.page else { return }
        Task { await table.tell(model, "night_save", ["name": title, "with": ids(p.chosen)]) }
    }

    /// The friends, and the groups that were saved.
    @ViewBuilder private func who(_ p: NightPage) -> some View {
        Button { choosing = true } label: {
            HStack(spacing: 12) {
                VStack(alignment: .leading, spacing: 3) {
                    Text(t("ng_who")).font(.subheadline.weight(.semibold))
                    Text(p.chosen.isEmpty ? t("ng_pick_one") : names(p.chosen)).font(.subheadline).foregroundStyle(Color.soft).multilineTextAlignment(.leading)
                }
                Spacer(minLength: 0)
                Image(systemName: "chevron.forward").font(.footnote).foregroundStyle(Color.soft)
            }
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        let unknown = p.chosen.filter(\.unknown)
        if !unknown.isEmpty { note(t("ng_unknown", names(unknown))) }
        if !p.groups.isEmpty {
            WishPicks(keys: p.groups.map(\.name), label: { $0 }, chosen: p.group, pick: { key in ask.with = p.groups.first { $0.name == key }?.ids })
        }
        if !p.chosen.isEmpty {
            HStack(spacing: 8) {
                if model.can("night_save") { Button(t("ng_save"), systemImage: "plus") { name = p.group; naming = true }.siaButton(d) }
                if !p.group.isEmpty, model.can("night_forget") {
                    Button(t("ng_forget"), systemImage: "trash") { Task { await table.tell(model, "night_forget", ["name": p.group]) } }.siaButton(d)
                }
            }
        }
    }

    @ViewBuilder private func choices(_ p: NightPage) -> some View {
        WishPicks(keys: NightAsk.shows, label: { key in key == NightAsk.any ? t("ng_show_any") : "\(t("ng_show_\(key)")) (\((p.counts[key] ?? 0).formatted()))" }, chosen: p.show, pick: { ask.show = $0 })
        VStack(spacing: 4) {
            choice(t("ng_kind"), NightAsk.kinds.map { ($0, t("ng_kind_\($0)")) }, p.kind) { ask.kind = $0 }
            choice(t("ng_played"), NightAsk.plays.map { ($0, t("ng_played_\($0)")) }, p.played) { ask.played = $0 }
            choice(t("ng_sort"), NightAsk.sorts.map { ($0, t("ng_sort_\($0)")) }, p.sort) { ask.sort = $0 }
        }
    }

    private func choice(_ title: String, _ all: [(String, String)], _ now: String, _ pick: @escaping (String) -> Void) -> some View {
        HStack {
            Text(title).font(.subheadline)
            Spacer(minLength: 8)
            Picker(title, selection: Binding(get: { now }, set: pick)) { ForEach(all, id: \.0) { Text($0.1).tag($0.0) } }.pickerStyle(.menu).labelsHidden().tint(d.accent)
        }
    }

    private func far(_ p: NightPage) -> String {
        if p.todo <= 0 { return t("fc_loading") }
        if p.step == "people" { return t("fc_reading", min(p.done + 1, p.todo).formatted(), p.todo.formatted()) }
        return t(p.step == "prices" ? "ng_reading_prices" : "ng_reading_store", min(p.done, p.todo).formatted(), p.todo.formatted())
    }

    /// How far the PC is, the draw and the list for a chat.
    @ViewBuilder private func work(_ p: NightPage) -> some View {
        if !p.error.isEmpty, !p.running { Label(t("fc_err_\(p.error)"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
        if p.running {
            HStack(spacing: 10) { ProgressView(); Text(far(p)).font(.footnote).foregroundStyle(Color.soft) }
        }
        if p.left > 0 { note(t("ng_left", p.left.formatted())) }
        if let g = table.drawn {
            VStack(alignment: .leading, spacing: 3) {
                Text(t("ng_drawn", g.name)).font(.title3.weight(.semibold))
                Text(has(g)).font(.subheadline).foregroundStyle(Color.soft)
            }
        }
        if p.total > 0 {
            Button(t("ng_draw"), systemImage: "dice") { Task { await table.roll(model, ask) } }.siaButton(d)
            Button(t(copied ? "ng_copied" : "ng_copy"), systemImage: copied ? "checkmark" : "doc.on.doc") { Task { await copy() } }.siaButton(d)
        }
        if p.running {
            if model.can("night_stop") { Button(t("stop"), systemImage: "stop.fill") { Task { await table.tell(model, "night_stop") } }.siaButton(d) }
        } else if model.can("night_load") {
            Button(t("fc_load"), systemImage: "arrow.clockwise") { Task { await table.tell(model, "night_load", ["with": ids(p.chosen)]) } }.siaButton(d)
        }
    }

    private func copy() async {
        guard let words = await model.night(ask, offset: 0, limit: 1, text: true)?.text, !words.isEmpty else { return }
        UIPasteboard.general.string = words
        Haptics.success(model.prefs)
        copied = true
        try? await Task.sleep(for: .seconds(2))
        copied = false
    }
}

/// One plain line: the game and who has it on the left, what it costs whoever lacks it on the right.
private struct NightLine: View {
    @Environment(\.design) private var d
    @Environment(\.openURL) private var openURL
    var game: NightGame

    private var fine: String { shortTime(Double(game.minutes) / 60) + (game.reviews < 0 ? "" : " · \(t("ng_col_reviews")): \(game.reviews.formatted()) %") }

    var body: some View {
        if game.missing.contains("") { // the library has no page for a game that is not in it
            Button { if let shop = storeURL(game.appid) { openURL(shop) } } label: { line }.buttonStyle(.plain)
        } else {
            NavigationLink(value: Route.game(appid: game.appid, name: game.name)) { line }.buttonStyle(.plain)
        }
    }

    private var line: some View {
        HStack(alignment: .top, spacing: 12) {
            if d.covers { GameArt(urls: SteamArt.small(game.appid), name: game.name).frame(width: 74, height: 28).clipShape(RoundedRectangle(cornerRadius: 7, style: .continuous)) }
            VStack(alignment: .leading, spacing: 3) {
                Text(game.name).font(.subheadline.weight(.semibold))
                Text(has(game)).font(.caption).foregroundStyle(Color.soft)
                Text(fine).font(.caption).foregroundStyle(Color.soft)
            }
            Spacer(minLength: 0)
            if !game.missing.isEmpty, game.state != "share" {
                VStack(alignment: .trailing, spacing: 3) {
                    Text(game.free ? t("ng_free_game") : game.price).font(.subheadline).monospacedDigit()
                    if game.cut > 0 { Text("−\(game.cut.formatted()) %").font(.caption).monospacedDigit().foregroundStyle(Sia.ok) }
                }
            }
        }
        .multilineTextAlignment(.leading)
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}

/// Everybody who may be ticked; those who are ticked when the list opens stand on top.
private struct NightPeople: View {
    @Environment(\.dismiss) private var dismiss
    var page: NightPage
    @State var ticked: [String]
    var choose: ([String]) -> Void
    @State private var words = ""
    @State private var first: Set<String>

    init(page: NightPage, ticked: [String], choose: @escaping ([String]) -> Void) {
        self.page = page; self.choose = choose
        _ticked = State(initialValue: ticked); _first = State(initialValue: Set(ticked))
    }

    private var shown: [NightFriend] {
        let q = words.trimmingCharacters(in: .whitespaces)
        let all = page.people.filter { q.isEmpty || $0.name.localizedCaseInsensitiveContains(q) }
        return all.filter { first.contains($0.id) } + all.filter { !first.contains($0.id) }
    }

    var body: some View {
        NavigationStack {
            Form {
                Section {
                    ForEach(shown) { f in
                        Toggle(isOn: Binding(get: { ticked.contains(f.id) }, set: { tick(f.id, $0) })) {
                            VStack(alignment: .leading, spacing: 2) {
                                Text(f.name)
                                if f.unknown { Text(t("fc_state_private")).font(.footnote).foregroundStyle(Color.soft) }
                            }
                        }
                        .disabled(ticked.count >= page.most && !ticked.contains(f.id))
                    }
                } footer: {
                    if ticked.count >= page.most { Text(t("ng_full", page.most.formatted())) }
                }
                .listRowBackground(RowBackground())
            }
            .scrollContentBackground(.hidden)
            .searchable(text: $words, prompt: t("ng_find"))
            .navigationTitle(t("ng_who"))
            .navigationBarTitleDisplayMode(.inline)
            .toolbar { ToolbarItem(placement: .confirmationAction) { Button(t("ios_done")) { dismiss() } } }
        }
        .presentationBackground(.ultraThinMaterial)
    }

    private func tick(_ id: String, _ on: Bool) {
        if on { if !ticked.contains(id) { ticked.append(id) } } else { ticked.removeAll { $0 == id } }
        choose(ticked)
    }
}
