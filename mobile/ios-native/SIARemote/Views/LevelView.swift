import Observation
import SwiftUI

/// What the PC said, as long as the page is open.
@MainActor @Observable final class LevelTable {
    private(set) var page: LevelPage?
    private(set) var items: [LevelRow] = []
    /// Counts what was started from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked = -1
    @ObservationIgnored private var shown = -1
    @ObservationIgnored private var opened = false

    @discardableResult
    func load(_ model: AppModel, _ goal: Int, offset: Int = 0) async -> LevelPage? {
        asked = goal
        let same = shown == goal
        let answer = await model.level(goal, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50, opened: !opened)
        guard let got = answer, asked == goal else { return nil } // something else is wanted by now
        opened = true; shown = goal; page = got
        items = joined(same ? items : [], got.items, offset: offset, total: got.total)
        return got
    }

    /// The next part comes before the end is reached.
    func more(_ model: AppModel, at index: Int) async {
        guard index == items.count - 5 || index == items.count - 1, shown == asked, items.count < page?.total ?? 0 else { return }
        await load(model, shown, offset: items.count)
    }

    /// Asks when the page opens or wants another goal, soon again while the PC works, else every minute.
    func follow(_ model: AppModel, _ goal: Int) async {
        let pulse = Pulse()
        while !Task.isCancelled, model.levelOn {
            let p = await pulse.next { await load(model, goal) }
            await pulse.rest(p?.busy == false ? 60_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func tell(_ model: AppModel, _ what: String, goal: Int = 0) async {
        if await model.levelDo(what, goal: goal) { round += 1 }
    }
}

/// Where the XP come from, how fast they grow and what the goal is good for.
func levelStory(_ p: LevelPage) -> [String] {
    guard p.at > 0 else { return [] }
    var out = [t("sl_from", p.badges.formatted(), p.cardsXp.formatted(), p.foilXp.formatted(), p.otherXp.formatted())]
    if !p.rare.isEmpty { out.append(t("sl_rare", p.rare, p.rarePeople.formatted())) }
    if p.gained > 0, p.days > 0 { out.append(t("sl_pace", p.gained.formatted(), p.days.formatted()) + (p.on.isEmpty ? "" : ", " + t("sl_when", p.goal.formatted(), p.on))) }
    out.append(t("sl_gives", p.goal.formatted(), p.friends.formatted(), p.showcases.formatted(), p.booster.formatted()))
    return out
}

/// What the way to the goal takes, and what is still in the dark.
func levelPlan(_ p: LevelPage) -> [String] {
    guard p.at > 0 else { return [] }
    if p.need == 0 { return [t("sl_reached", p.goal.formatted())] }
    var out = [t("sl_need", p.goal.formatted(), p.need.formatted())]
    if p.steps > 0 { out.append(t("sl_plan", p.steps.formatted(), p.free.formatted(), fmtMoney(Double(p.cents) / 100, p.currency), p.reaches.formatted())) }
    if !p.login { out.append(t("sl_login")) } else if p.cardsAt == 0 { out.append(t("sl_first")) } else if p.held { out.append(t("sl_held")) } else if p.steps == 0, let why = p.out, p.unpriced > 0 || why.isEmpty { out.append(t(p.unpriced > 0 ? "sl_ask" : "sl_none")) }
    if p.login { out += (p.out ?? []).map { t("sl_out_\($0.why)", $0.count.formatted()) } }
    if p.opened > 0 { out.append(t("sl_opened", p.opened.formatted())) }
    if p.unpriced > 0 { out.append(t("sl_unknown", p.unpriced.formatted())) }
    return out
}

/// What starts the question anew.
private struct Wanted: Hashable { var goal: Int, round: Int, on: Bool }

/// The Steam level (v3.3.5): how far it is, and which badges are the cheapest way to the next one.
struct LevelView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = LevelTable()
    @State private var goal = 0 // 0 = as the PC wants it
    @State private var typing = false
    @State private var words = ""

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                if let p {
                    if p.at > 0 { standing(p) }
                    if !p.error.isEmpty { warning("sl_err_\(p.error)") }
                    ForEach(levelPlan(p), id: \.self) { note($0) }
                    work(p)
                } else {
                    ProgressView()
                }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    line(r).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                note(t("wp_phone"))
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, goal) }
        .background { PageBackdrop() }
        .navigationTitle(t("sl_title"))
        .navigationBarTitleDisplayMode(.inline)
        .task(id: Wanted(goal: goal, round: table.round, on: model.levelOn)) { await table.follow(model, goal) }
        .alert(t("sl_goal"), isPresented: $typing) {
            TextField(t("sl_own"), text: $words).keyboardType(.numberPad)
            Button(t("pcset_save")) { if let level = LevelPage.typed(words) { goal = level } }.disabled(LevelPage.typed(words) == nil)
            Button(t("cancel"), role: .cancel) {}
        }
    }

    private func note(_ words: String) -> some View { Text(words).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading) }
    private func warning(_ key: String) -> some View { Label(t(key), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }

    /// The level, the bar, where it came from and the goals.
    @ViewBuilder private func standing(_ p: LevelPage) -> some View {
        Text(t("sl_now", p.level.formatted(), p.xp.formatted())).font(.title3.weight(.semibold))
        ProgressView(value: min(1, Double(p.into) / Double(p.span))).tint(d.accent)
        note(t("sl_left", p.left.formatted(), (p.level + 1).formatted()))
        ForEach(levelStory(p), id: \.self) { note($0) }
        let kind = LevelPage.kind(p.goal, p.level)
        WishPicks(keys: LevelPage.goals, label: { t("sl_goal_\($0)") + ($0 == LevelPage.own && kind == $0 ? " (\(p.goal.formatted()))" : "") }, chosen: kind) { key in
            switch key {
            case LevelPage.next: goal = p.level + 1
            case LevelPage.ten: goal = LevelPage.nextTen(p.level)
            default: words = "\(p.goal)"; typing = true
            }
        }
    }

    /// What the PC is doing, and what it can be told to do.
    @ViewBuilder private func work(_ p: LevelPage) -> some View {
        if p.wait > 0 {
            note(t("buy_waiting", p.wait.formatted()))
        } else if p.reading {
            note(p.of > 0 ? t("buy_reading", p.done.formatted(), p.of.formatted()) : t("buy_loading"))
        } else if !p.trouble.isEmpty {
            warning("buy_err_\(p.trouble)")
        }
        if p.running {
            HStack(spacing: 10) {
                ProgressView()
                note(t("sl_reading"))
            }
        } else if model.can("level_look") {
            Button(t("sl_look"), systemImage: "arrow.clockwise") { Task { await table.tell(model, "look") } }.siaButton(d)
        }
        if p.reading, model.can("level_stop") {
            Button(t("stop"), systemImage: "stop.fill") { Task { await table.tell(model, "stop") } }.siaButton(d)
        } else if p.at > 0, p.login, !p.reading, p.unpriced > 0 || p.cardsAt == 0, model.can("level_prices") {
            Button(t("sl_prices"), systemImage: "magnifyingglass") { Task { await table.tell(model, "prices", goal: p.goal) } }.siaButton(d)
        }
    }

    @ViewBuilder private func line(_ r: LevelRow) -> some View {
        let row = LevelLine(row: r, currency: table.page?.currency ?? "EUR")
        if model.buyOn { NavigationLink(value: Route.buySet(key: r.key, name: r.name)) { row }.buttonStyle(.plain) } else { row }
    }
}

/// One plain line: the badge on the left, what its missing cards cost on the right.
private struct LevelLine: View {
    var row: LevelRow, currency: String

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(row.name + (row.foil ? " ✨" : "")).font(.subheadline.weight(.semibold))
                Text("\(row.level.formatted()) → \((row.level + row.more).formatted())  ·  +\((row.more * 100).formatted()) XP" + (row.cents == 0 ? "  ·  " + t("sl_free") : "")).font(.footnote).foregroundStyle(Color.soft)
            }
            Spacer(minLength: 0)
            VStack(alignment: .trailing, spacing: 3) {
                Text(row.cents > 0 ? fmtMoney(Double(row.cents) / 100, currency) : "✓").font(.subheadline)
                if row.cents > 0 { Text("\(row.pieces.formatted()) ×" + (row.current ? "" : " · " + t("sl_old"))).font(.footnote).foregroundStyle(Color.soft) }
            }
        }
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}
