import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class LoadTable {
    private(set) var page: LoadPage?
    private(set) var items: [LoadDone] = []
    /// Counts what was started from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: String?
    @ObservationIgnored private var shown: String?

    @discardableResult
    func load(_ model: AppModel, _ words: String, offset: Int = 0) async -> LoadPage? {
        asked = words
        let same = shown == words
        let answer = await model.downloads(words, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50)
        guard let got = answer, asked == words else { return nil } // something else is wanted by now
        let all = offset > 0 ? Array(items.prefix(offset)) + got.items : Array((got.items + (same ? Array(items.dropFirst(got.items.count)) : [])).prefix(max(0, got.total)))
        var seen = Set<String>()
        items = all.filter { seen.insert($0.id).inserted }
        shown = words; page = got
        return got
    }

    /// The next part comes before the end is reached.
    func more(_ model: AppModel, at index: Int) async {
        guard index == items.count - 5 || index == items.count - 1, let words = shown, words == asked, items.count < page?.total ?? 0 else { return }
        await load(model, words, offset: items.count)
    }

    /// Asks when the page opens or something else is searched, often while something is open, else every half minute.
    func follow(_ model: AppModel, _ words: String) async {
        if !words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        var missed = 0
        let pulse = Pulse()
        while !Task.isCancelled, model.downloadsOn {
            let p = await pulse.next { await load(model, words) }
            missed = p == nil ? missed + 1 : 0 // a PC that does not answer is not asked every other second for ever
            await pulse.rest(missed >= 10 ? 30_000 : (p?.soon ?? 2) * (model.reach == .cloudflare ? 2000 : 1000))
        }
    }

    func look(_ model: AppModel) async {
        guard await model.lookAtDownloads() else { return }
        try? await Task.sleep(for: .milliseconds(700))
        round += 1
    }

    func makeWay(_ model: AppModel, _ on: Bool) async {
        if await model.makeWay(on) { round += 1 }
    }
}

/// "41 s", "13 min": a download may be over before a minute has passed.
private func lasted(_ seconds: Int) -> String { seconds < 60 ? "\(seconds) s" : fmtSpan(seconds) }

/// What is open in one line, worded as at the PC.
func loadText(_ p: LoadPage) -> String {
    guard p.games > 0 else { return t("dn_none") }
    var out = [t("dn_open", p.games.formatted())]
    if p.need > 0 { out.append(t("dn_of", sizeText(p.have), sizeText(p.need))) }
    if p.speed > 0 { out.append(speedText(p.speed, bits: p.bits)) }
    if p.seconds >= 0 { out.append(t("dn_left", lasted(p.seconds))) }
    return out.joined(separator: " · ")
}

/// Why nothing loads, and what Steam's own settings have to do with it.
func loadWhy(_ p: LoadPage) -> String {
    var out: [String] = []
    if p.way { out += [t("dn_way_on"), t("dn_way_until", fmtMoment(p.until))] } else if p.open.contains(where: { $0.state == LoadItem.held }) { out.append(t("dn_held_now")) }
    out.append(t(p.allow ? "dn_rule_yes" : "dn_rule_no"))
    if p.hours.count == 2 { out.append(t("dn_rule_hours", "\(p.hours[0]):00", "\(p.hours[1]):00")) }
    if p.limit > 0 { out.append(t("dn_rule_limit", speedText(p.limit, bits: p.bits))) }
    return out.joined(separator: " ")
}

private func stateText(_ x: LoadItem) -> String { x.planned > 0 ? t("dn_planned", fmtMoment(x.planned)) : t("dn_state_\(x.state)") }

/// What starts the question anew.
private struct Wanted: Hashable { var words: String, round: Int, on: Bool }

/// Steam's downloads (v3.4.6): what loads, what waits and why; a phone that may control can let idling make way.
struct DownloadsView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = LoadTable()
    @State private var words = ""

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                if let p { facts(p) } else { ProgressView() }
                if let p {
                    ForEach(p.open) { x in LoadOpen(item: x) }
                    Text(p.allGames > 0 ? t("dn_done_sum", p.allGames.formatted(), sizeText(p.allSize), p.bigName, sizeText(p.bigSize)) : t("dn_done_none")).font(.footnote).foregroundStyle(Color.soft)
                }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, x in
                    LoadLine(name: x.name, under: t(x.install ? "dn_install" : "dn_update") + " · " + fmtMoment(x.at), number: sizeText(x.size),
                             small: x.speed > 0 ? speedText(x.speed, bits: p?.bits == true) + " · " + lasted(x.secs) : "").task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, p.allGames > 0 { Text(t("cl_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                Text(t("dn_phone")).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading)
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, words) }
        .background { PageBackdrop() }
        .navigationTitle(t("dn_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $words, prompt: t("fc_search"))
        .task(id: Wanted(words: words, round: table.round, on: model.downloadsOn)) { await table.follow(model, words) }
    }

    @ViewBuilder private func facts(_ p: LoadPage) -> some View {
        if !p.on { warning("dn_off") }
        if !p.error.isEmpty {
            warning(p.error == "nosteam" ? "rm_err_nosteam" : "dn_failed")
        } else if p.loaded {
            Text(loadText(p)).font(.subheadline.weight(.semibold))
            Text(loadWhy(p)).font(.subheadline)
        }
        if model.can("down_way"), p.way || (p.on && p.waits) {
            Button(t(p.way ? "dn_way_stop" : "dn_way_now"), systemImage: p.way ? "play.fill" : "pause.fill") { Task { await table.makeWay(model, !p.way) } }.siaButton(d)
        }
        if p.on, model.can("down_look") { Button(t("dn_look"), systemImage: "arrow.clockwise") { Task { await table.look(model) } }.siaButton(d) }
    }

    private func warning(_ key: String) -> some View { Label(t(key), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
}

/// One game that is open: the plain line, and how far it is.
private struct LoadOpen: View {
    @Environment(\.design) private var d
    var item: LoadItem

    var body: some View {
        VStack(spacing: 6) {
            LoadLine(name: item.name, under: t(item.install ? "dn_install" : "dn_update") + " · " + stateText(item), number: item.share >= 0 ? "\(item.share) %" : "?",
                     small: item.need > 0 ? t("dn_of", sizeText(item.have), sizeText(item.need)) : "")
            if item.share >= 0 { ProgressView(value: Double(min(100, item.share)) / 100).tint(d.accent) }
        }
    }
}

/// One plain line: the game on the left, the numbers on the right.
private struct LoadLine: View {
    var name: String, under: String, number: String, small: String

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(name).font(.subheadline.weight(.semibold))
                Text(under).font(.caption).foregroundStyle(Color.soft)
            }
            Spacer(minLength: 0)
            VStack(alignment: .trailing, spacing: 3) {
                Text(number).font(.subheadline).monospacedDigit()
                if !small.isEmpty { Text(small).font(.caption).foregroundStyle(Color.soft).monospacedDigit() }
            }
        }
        .multilineTextAlignment(.leading)
        .accessibilityElement(children: .combine)
    }
}
