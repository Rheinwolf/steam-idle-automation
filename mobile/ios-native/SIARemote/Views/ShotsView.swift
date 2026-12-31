import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class ShotTable {
    private(set) var page: ShotPage?
    private(set) var items: [ShotRow] = []
    /// Counts what was started from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: ShotAsk?
    @ObservationIgnored private var shown: ShotAsk?

    @discardableResult
    func load(_ model: AppModel, _ ask: ShotAsk, offset: Int = 0) async -> ShotPage? {
        asked = ask
        let same = shown == ask
        let answer = await model.shots(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50)
        guard let got = answer, asked == ask else { return nil } // something else is wanted by now
        shown = ask; page = got
        let all = offset > 0 ? Array(items.prefix(offset)) + got.items : Array((got.items + (same ? Array(items.dropFirst(got.items.count)) : [])).prefix(max(0, got.total)))
        var seen = Set<String>()
        items = all.filter { seen.insert($0.game).inserted }
        return got
    }

    /// The next part comes before the end is reached.
    func more(_ model: AppModel, at index: Int) async {
        guard index == items.count - 5 || index == items.count - 1, let ask = shown, ask == asked, items.count < page?.total ?? 0 else { return }
        await load(model, ask, offset: items.count)
    }

    /// Asks when the page opens or wants something else, soon again while the PC works, else every half minute: a game may end while the page is open.
    func follow(_ model: AppModel, _ ask: ShotAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        let pulse = Pulse()
        while !Task.isCancelled, model.shotsOn {
            let p = await pulse.next { await load(model, ask) }
            await pulse.rest(p?.busy == false ? 30_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func copy(_ model: AppModel) async {
        if await model.copyShots() { round += 1 }
    }
}

/// The lines under the switches: does the PC copy by itself, how many are there, and how did its last look end?
func shotState(_ p: ShotPage) -> [String] {
    var out = [t(p.on ? "sh_on" : "sh_off")]
    if p.loaded { out.append(t("sh_sum", p.shots.formatted(), p.saved.formatted()) + " · " + sizeText(p.size)) }
    if p.last.at > 0 {
        out.append(fmtWhen(p.last.at) + ": " + t("sh_result", p.last.done.formatted(), sizeText(p.last.size)) + (p.last.bad > 0 ? " · " + t("sh_problems", p.last.bad.formatted()) : ""))
    }
    return out
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: ShotAsk, round: Int, on: Bool }

/// The screenshots (v3.3.8): which game has how many and how many have a copy; a phone that may control can have the new ones copied.
struct ShotsView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = ShotTable()
    @State private var ask = ShotAsk()

    private func label(_ key: String) -> String {
        let name = t("sh_show_\(key)")
        guard let p = table.page else { return name }
        let n = key == ShotAsk.open ? p.open : key == ShotAsk.saved ? p.copied : p.games
        return "\(name) (\(n.formatted()))"
    }

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                WishPicks(keys: [ShotAsk.all, ShotAsk.open, ShotAsk.saved], label: label, chosen: ask.show) { ask.show = $0 }
                if let p {
                    if !p.error.isEmpty { Label(t("sh_err_\(p.error)"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
                    ForEach(shotState(p), id: \.self) { Text($0).font(.footnote).foregroundStyle(Color.soft) }
                }
                if p?.running == true {
                    HStack(spacing: 10) {
                        ProgressView()
                        Text(t("sh_running")).font(.footnote).foregroundStyle(Color.soft)
                    }
                } else if p == nil {
                    ProgressView()
                } else if model.can("shots_save") {
                    Button(t("sh_now"), systemImage: "square.and.arrow.down") { Task { await table.copy(model) } }.siaButton(d)
                }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    NavigationLink(value: Route.shotsOf(game: r.game, name: r.name)) { ShotLine(row: r) }.buttonStyle(.plain).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, p.loaded { Text(t(p.games == 0 ? "sh_none" : "cl_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                Text(t(p?.pics == true ? "sh_phone_pics" : "sh_phone")).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading)
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("sh_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.shotsOn)) { await table.follow(model, ask) }
    }
}

/// One plain line: the game and its pictures on the left, the newest one and the room they take on the right.
private struct ShotLine: View {
    var row: ShotRow

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(row.name).font(.subheadline.weight(.semibold))
                Text(t("sh_count", row.count.formatted(), row.saved.formatted())).font(.caption).foregroundStyle(Color.soft)
                if row.kept > 0 { Text(t("sh_kept", row.kept.formatted())).font(.caption).foregroundStyle(Color.soft) }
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

/// The screenshots of one game: small pictures side by side, or only their dates if the PC keeps the pictures to itself.
struct ShotsOfView: View {
    @Environment(AppModel.self) private var model
    var game: String
    var name: String
    @State private var album: ShotAlbum?
    @State private var items: [Shot] = []
    @State private var loading = false

    private func load() async {
        guard !loading else { return }
        loading = true
        defer { loading = false }
        let from = items.count
        guard let got = await model.shotsOf(game, offset: from) else { return }
        album = got; items += got.items
    }

    var body: some View {
        let pics = album?.pics == true
        ScrollView {
            VStack(alignment: .leading, spacing: 12) {
                if album == nil { ProgressView() } else if !pics { Text(t("sh_no_pics")).font(.footnote).foregroundStyle(Color.soft) }
                LazyVGrid(columns: pics ? [GridItem(.adaptive(minimum: 150), spacing: 12, alignment: .top)] : [GridItem(.flexible())], alignment: .leading, spacing: 12) {
                    ForEach(Array(items.enumerated()), id: \.offset) { i, s in
                        ShotTile(shot: s, pics: pics).task { if i >= items.count - 4, items.count < album?.total ?? 0 { await load() } }
                    }
                }
                if album?.total == 0 { Text(t("cl_empty")).font(.subheadline).foregroundStyle(Color.soft) }
            }
            .frame(maxWidth: .infinity, alignment: .leading)
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .background { PageBackdrop() }
        .navigationTitle(name.isEmpty ? album?.name ?? "" : name)
        .navigationBarTitleDisplayMode(.inline)
        .task(id: model.shotsOn) {
            while !Task.isCancelled, model.shotsOn, album == nil {
                await load()
                if album == nil { try? await Task.sleep(for: .seconds(3)) }
            }
        }
    }
}

private struct ShotTile: View {
    var shot: Shot
    var pics: Bool

    var body: some View {
        VStack(alignment: .leading, spacing: 4) {
            if pics {
                Color.primary.opacity(0.07).aspectRatio(16 / 9, contentMode: .fit)
                    .overlay { if let image = smallPicture(shot.pic) { Image(uiImage: image).resizable().scaledToFill() } }
                    .clipShape(RoundedRectangle(cornerRadius: 10))
            }
            Text(fmtWhen(shot.at)).font(.subheadline).monospacedDigit()
            Text(t(shot.saved ? "sh_show_saved" : "sh_show_open") + " · " + sizeText(shot.size)).font(.caption).foregroundStyle(Color.soft)
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .accessibilityElement(children: .combine)
    }
}

/// nil = there is none, it is broken, or it claims to be larger than a small picture ever is.
func smallPicture(_ data: Data?) -> UIImage? {
    guard let data, let image = UIImage(data: data), image.size.width * image.scale <= 1024, image.size.height * image.scale <= 1024 else { return nil }
    return image
}
