import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class LadderTable {
    private(set) var page: LadderPage?
    private(set) var items: [LadderRow] = []
    /// The list that is on the screen: until the new one is there, the old lines stay.
    @ObservationIgnored private var shown: LadderList?
    @ObservationIgnored private var asked: LadderList?

    @discardableResult
    func load(_ model: AppModel, _ ask: LadderList, offset: Int = 0) async -> LadderPage? {
        asked = ask
        let same = shown == ask
        guard let got = await model.ladder(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50) else { return nil }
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

    /// Until the PC has answered once; a new answer of Steam Ladder starts this anew.
    func follow(_ model: AppModel, _ ask: LadderList) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        while !Task.isCancelled {
            if await load(model, ask) != nil { return }
            try? await Task.sleep(for: .seconds(20))
        }
    }
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: LadderList, at: Int, busy: Bool }

/// Everybody Steam Ladder named in its last answer (v4.0.7).
struct LadderView: View {
    @Environment(AppModel.self) private var model
    @State private var table = LadderTable()
    @State private var ask = LadderList()

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                if let p, p.areas.count > 1 {
                    Picker("", selection: Binding(get: { ask.area.isEmpty ? p.area : ask.area }, set: { ask.area = $0 })) {
                        ForEach(p.areas, id: \.self) { Text(t("d_area_\($0)")).tag($0) }
                    }
                    .pickerStyle(.segmented)
                }
                VStack(spacing: 8) {
                    if let p {
                        if p.names > 0 { Text(t("d_ladder_state", p.names.formatted(), fmtWhen(p.at))) }
                        if p.missing > 0 { Text(t("d_ladder_missing", "#" + p.names.formatted(), fmtHours2(p.missing, 0))) }
                    } else {
                        ProgressView()
                    }
                    if let details = model.details, let button = details.ladderAsk { AskLadder(ask: button, read: details.read, onlyLoad: true) }
                    Link("steamladder.com", destination: URL(string: "https://steamladder.com/")!) // a condition of their API
                }
                .font(.footnote).multilineTextAlignment(.center).frame(maxWidth: .infinity)
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    LadderLine(row: r).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0 { Text(t("d_ladder_none")).font(.subheadline).foregroundStyle(Color.soft) }
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("d_ladder_all"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task { await model.followDetails() }
        .task(id: Wanted(ask: ask, at: model.details?.ladderAt ?? 0, busy: model.askingLadder)) { await table.follow(model, ask) }
    }
}

/// One plain line: place and name on the left, the hours on the right; below the gap and how fast this one is. A tap opens the Steam profile.
private struct LadderLine: View {
    @Environment(\.design) private var d
    @Environment(\.openURL) private var openURL
    var row: LadderRow

    private var below: String {
        var parts: [String] = []
        if !row.me, let gap = row.gap { parts.append(t("d_ladder_gap") + ": " + (gap > 0 ? "+" : gap < 0 ? "−" : "") + fmtHours2(abs(gap), 0)) }
        if let speed = row.speed { parts.append(t("d_ladder_speed") + ": " + fmtHours2(speed, 1)) }
        return parts.joined(separator: " · ")
    }

    var body: some View {
        Button { if let url = row.profile { openURL(url) } } label: {
            HStack(alignment: .top, spacing: 12) {
                VStack(alignment: .leading, spacing: 3) {
                    Text("#\(row.place.formatted())  \(row.name)").font(.subheadline.weight(.semibold))
                    if !below.isEmpty { Text(below).font(.caption).foregroundStyle(Color.soft) }
                }
                Spacer(minLength: 0)
                Text(fmtHours2(row.hours, 0)).font(.subheadline).monospacedDigit()
            }
            .foregroundStyle(row.me ? AnyShapeStyle(d.accent) : AnyShapeStyle(.primary))
            .multilineTextAlignment(.leading).contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .accessibilityElement(children: .combine)
    }
}
