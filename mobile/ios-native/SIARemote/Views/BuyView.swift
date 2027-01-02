import Observation
import SwiftUI

private func price(_ cents: Int?, _ currency: String) -> String { cents.map { fmtMoney(Double($0) / 100, currency) } ?? "?" }
private func pieces(_ n: Int?) -> String { n?.formatted() ?? "?" }
/// nil as soon as one of them is unknown.
private func sum(_ all: [Int?]) -> Int? { all.reduce(Int?(0)) { so, x in so.flatMap { a in x.map { a + $0 } } } }

private func stateText(_ r: BuySet, _ round: BuyRound) -> String {
    if r.opened > 0, !r.current { return t("buy_state_opened", fmtDay(r.opened)) }
    if r.cents == nil { return t(r.failed ? "buy_state_failed" : round.alive ? "buy_state_soon" : "buy_state_new") }
    if r.nowhere > 0, r.current || r.at > 0 { return t("buy_state_short", r.nowhere.formatted()) }
    return r.current ? t("buy_state_ready") : r.at > 0 ? t("buy_state_from", fmtDay(r.at)) : t("buy_state_new")
}

/// How far the background is with the whole list, and why prices are still missing. "" = nothing to say, or an older PC.
private func roundText(_ r: BuyRound) -> String {
    if r.total == 0 || r.state.isEmpty || r.state == "never" { return "" }
    var all = [t("buy_all_done", r.done.formatted(), r.total.formatted())]
    if r.failed > 0 { all.append(t("buy_all_failed", r.failed.formatted())) }
    switch r.state {
    case "run":
        let time = shortTime(Double(r.left) / 60)
        all.append(r.open > 0 ? t("buy_all_run", time.hasSuffix(".") ? String(time.dropLast()) : time) : t("buy_all_renew")) // "11 min." at the end of a sentence
    case "wait":
        switch r.why {
        case "limit": if r.until > 0 { all.append(t("buy_all_limit", Date(timeIntervalSince1970: TimeInterval(r.until)).formatted(date: .omitted, time: .shortened))) }
        case "busy": all.append(t("buy_all_busy"))
        case "failed": all.append(t("buy_all_trouble"))
        case "login", "offline": all.append(t("buy_err_\(r.why)"))
        default: break
        }
    case "off": all.append(t("buy_all_off"))
    case "rest": all.append(t("buy_all_rest", t("buy_prices")))
    default: break
    }
    return all.joined(separator: " ")
}

/// v4.0.1: the way to the next Steam level, what the whole list would bring, and what comes for nothing.
private func gainLines(_ p: BuyList) -> [String] {
    guard let g = p.gain else { return [] }
    var all: [String] = []
    if let s = p.steam {
        let way = [s.next, s.left, s.badges].map { $0.formatted() }
        all.append(s.cents == nil ? t("buy_gain_next_open", way[0], way[1], way[2]) : t("buy_gain_next", way[0], way[1], way[2], price(s.cents, p.currency)))
    }
    if g.sets > 0 {
        let known = price(g.cents, p.currency), cost = g.open == 0 ? known : g.cents > 0 ? known + " + ?" : "?" // a part of the prices is not the price
        var whole = [t("buy_gain_all", g.sets.formatted(), g.xp.formatted(), cost)]
        if let s = p.steam, s.reaches > s.level { whole.append(t("buy_gain_reach", s.reaches.formatted())) }
        if g.open > 0 { whole.append(t("buy_gain_open", g.open.formatted())) }
        if g.short > 0 { whole.append(t("buy_gain_short", g.short.formatted())) }
        all.append(whole.joined(separator: " "))
    }
    if g.made > 0 { all.append(t("buy_gain_made", g.made.formatted(), g.madeXp.formatted())) }
    if g.cards > 0 {
        all.append(t("buy_gain_drops", g.cards.formatted(), g.games.formatted()) + (g.full > 0 ? " " + t("buy_gain_full", g.full.formatted(), g.fullXp.formatted()) : ""))
    }
    return all
}

/// The words, the goal and the order of a question.
struct BuyWish: Hashable { var words = "", goal = "", order = "" }

/// What the PC said about the sets, as long as the page is open.
@MainActor @Observable final class BuyTable {
    private(set) var page: BuyList?
    private(set) var items: [BuySet] = []
    /// Counts what was started here: the page looks at once.
    private(set) var round = 0
    /// Every set that was on the screen once, for the sum of the ticked ones.
    @ObservationIgnored private(set) var seen: [String: BuySet] = [:]
    @ObservationIgnored private var asked: BuyWish?
    @ObservationIgnored private var shown: BuyWish?
    @ObservationIgnored private var opened = false

    @discardableResult
    func load(_ model: AppModel, _ words: String, key: String = "", offset: Int = 0) async -> BuyList? {
        let wish = BuyWish(words: words, goal: model.buyGoal, order: model.buyOrder)
        asked = wish
        let same = shown == wish
        let answer = await model.buy(words: words, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50, key: key, opened: !opened)
        guard let got = answer, asked == wish else { return nil } // something else is wanted by now
        opened = true
        if shown?.goal != wish.goal { seen = [:] } // those numbers were for another goal
        shown = wish
        for r in got.items { seen[r.key] = r }
        items = joined(same ? items : [], got.items, offset: offset, total: got.rows)
        page = got
        return got
    }

    /// See `BuyList.whole`.
    var whole: [String]? { page?.whole(words: shown?.words ?? "", seen: items) }

    /// The next part comes before the end is reached.
    func more(_ model: AppModel, at index: Int) async {
        guard index == items.count - 5 || index == items.count - 1, let wish = shown, wish == asked, items.count < page?.rows ?? 0 else { return }
        await load(model, wish.words, offset: items.count)
    }

    /// Asks when the page opens or wants something else, and again and again while the PC reads.
    func follow(_ model: AppModel, _ words: String, key: String = "") async {
        if !words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        let pulse = Pulse()
        while !Task.isCancelled, model.buyOn {
            let p = await pulse.next { await load(model, words, key: key) }
            let quick = p?.busy ?? true || model.basketBusy
            if let p, !quick, !p.round.alive, !pulse.follows { return }
            await pulse.rest(!quick ? 30_000 : model.reach == .cloudflare ? 6000 : 2000) // the background needs a minute for a set
        }
    }

    func tell(_ model: AppModel, _ what: String, _ keys: [String]? = nil) async {
        if await model.buyDo(what, keys) != nil { round += 1 }
    }
}

/// What starts the question anew.
private struct Wanted: Hashable { var words: BuyWish, round: Int, on: Bool, busy: Bool, at: Int }

/// Every set with missing cards, and what the PC would buy (v3.2.7).
struct BuyView: View {
    @Environment(AppModel.self) private var model
    @State private var table = BuyTable()
    @State private var words = ""
    @State private var ticked: [String] = []

    var body: some View {
        ScrollView {
            LazyVStack(spacing: 10) {
                if let p = table.page, !p.goal.isEmpty { views(p) }
                standing
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    SetRow(row: r, state: table.page.map { stateText(r, $0.round) } ?? "", currency: table.page?.currency ?? "EUR", ticked: model.mayBuy ? ticked.contains(r.key) : nil) {
                        if let at = ticked.firstIndex(of: r.key) { ticked.remove(at: at) } else { ticked.append(r.key) }
                    }
                    .onAppear { Task { await table.more(model, at: i) } }
                }
                BuyNotes(keys: table.page?.goal.isEmpty == false ? ["buy_hint", "buy_goal_hint", "buy_note"] : ["buy_hint", "buy_note"])
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, words) }
        .background { PageBackdrop() }
        .navigationTitle(t("buy_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $words, prompt: t("fc_search"))
        .buyQuestion()
        .onChange(of: table.whole) { _, whole in
            if let whole { ticked = ticked.filter(whole.contains) }
        }
        .onChange(of: model.basketThrough, initial: true) { _, through in
            guard !through.isEmpty else { return }
            ticked.removeAll(where: through.contains)
            model.basketThrough = []
        }
        .task(id: Wanted(words: BuyWish(words: words, goal: model.buyGoal, order: model.buyOrder), round: table.round, on: model.buyOn, busy: model.basketBusy, at: model.basketAt)) { await table.follow(model, words) }
    }

    private var line: String {
        guard let p = table.page else { return t("buy_loading") }
        if !ticked.isEmpty {
            let mine = ticked.map { table.seen[$0] }
            return t("buy_picked", mine.count.formatted(), pieces(sum(mine.map { $0?.need })), price(sum(mine.map { $0?.cents }), p.currency))
        }
        if p.sets > 0 { return t("buy_sum", p.sets.formatted(), p.suggest.sets.formatted(), pieces(p.suggest.pieces), price(p.suggest.cents, p.currency)) }
        if p.busy || !p.error.isEmpty { return "" }
        return t(p.at == 0 ? "buy_never" : p.library ? "buy_none" : "buy_library")
    }

    /// What the list is for and what comes first. Only this phone sees it so, the options of the PC stay as they are.
    private func views(_ p: BuyList) -> some View {
        VStack(alignment: .leading, spacing: 8) {
            WishPicks(keys: BuyList.goals, label: { t("buy_goal_\($0)") }, chosen: model.buyGoal.isEmpty ? p.goal : model.buyGoal) { model.viewBuy(goal: $0) }
            WishPicks(keys: BuyList.orders, label: { t("buy_order_\($0)") }, chosen: model.buyOrder.isEmpty ? p.order : model.buyOrder) { model.viewBuy(order: $0) }
        }
    }

    @ViewBuilder private var standing: some View {
        let keys = ticked.isEmpty ? nil : ticked
        DetailCard(title: "") {
            if let p = table.page {
                BuyState(page: p)
                let far = roundText(p.round)
                if !far.isEmpty { Text(far).font(.footnote).foregroundStyle(Color.soft).fixedSize(horizontal: false, vertical: true) }
            }
            if !line.isEmpty { Text(line).font(.subheadline.weight(.semibold)).fixedSize(horizontal: false, vertical: true) }
            if let p = table.page {
                ForEach(gainLines(p), id: \.self) { Text($0).font(.footnote).foregroundStyle(Color.soft).fixedSize(horizontal: false, vertical: true) }
                if p.steam != nil, model.levelOn { PageLink(route: .level, title: t("sl_title"), icon: "trophy.circle.fill") }
            }
            if let p = table.page, model.mayBuy, p.error != "login" {
                BuyButtons(table: table, page: p, keys: keys, some: p.sets > 0, badges: true)
            }
        }
    }
}

/// The cards of one set: how many there are and how many are missing.
struct BuySetView: View {
    @Environment(AppModel.self) private var model
    @State private var table = BuyTable()
    var key: String, name: String

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(spacing: 10) {
                DetailCard(title: "") {
                    if let p {
                        BuyState(page: p)
                        if let r = p.set {
                            FactRow(label: t("buy_level"), value: "\(r.level) → \(r.target)", icon: "star")
                            FactRow(label: t("buy_col_need"), value: pieces(r.need), icon: "square.stack")
                            FactRow(label: t("buy_col_cost"), value: price(r.cents, p.currency), icon: "eurosign.circle")
                            if r.xp > 0 { FactRow(label: "XP", value: "+\(r.xp.formatted())", icon: "sparkles") }
                            Text(stateText(r, p.round)).font(.footnote).foregroundStyle(Color.soft)
                            if model.mayBuy { BuyButtons(table: table, page: p, keys: [key], some: true, badges: false) }
                        } else {
                            Text(t("buy_none")).font(.subheadline)
                        }
                    } else {
                        HStack(spacing: 10) { ProgressView(); Text(t("buy_loading")).font(.subheadline) }
                    }
                }
                if let p, !p.cards.isEmpty {
                    DetailCard(title: "") { ForEach(Array(p.cards.enumerated()), id: \.offset) { _, c in CardLine(card: c, currency: p.currency) } }
                }
                if let r = p?.set { PageLink(route: .game(appid: r.appid, name: r.name), title: r.name, icon: "gamecontroller.fill") }
                BuyNotes(keys: ["buy_note"])
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, "", key: key) }
        .background { PageBackdrop() }
        .navigationTitle(name.isEmpty ? p?.set?.name ?? "" : name)
        .navigationBarTitleDisplayMode(.inline)
        .buyQuestion()
        .task(id: Wanted(words: BuyWish(goal: model.buyGoal, order: model.buyOrder), round: table.round, on: model.buyOn, busy: model.basketBusy, at: model.basketAt)) { await table.follow(model, "", key: key) }
    }
}

/// How far the PC is, and what went wrong.
private struct BuyState: View {
    var page: BuyList
    var body: some View {
        if page.wait > 0 {
            Text(t("buy_waiting", page.wait.formatted())).font(.footnote).foregroundStyle(Color.soft)
        } else if page.busy {
            HStack(spacing: 10) {
                ProgressView()
                Text(page.total > 0 ? t("buy_reading", page.done.formatted(), page.total.formatted()) : t("buy_loading")).font(.footnote).foregroundStyle(Color.soft)
            }
        } else if !page.error.isEmpty {
            Label(t("buy_err_\(page.error)"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn)
        }
    }
}

/// The basket for the ticked sets, one set or the PC's suggestion. Once a page is open, the next one.
private struct BuyButtons: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @Environment(\.openURL) private var openURL
    var table: BuyTable, page: BuyList, keys: [String]?, some: Bool, badges: Bool

    var body: some View {
        let busy = page.busy || model.basketBusy
        if let b = model.basket, model.basketAt > 0 {
            Button(t("buy_next", (model.basketAt + 1).formatted(), b.pages.count.formatted()), systemImage: "cart.fill") { model.openBasket { openURL($0, completion: $1) } }.siaButton(d, tint: d.accent)
            Button(t("cancel"), systemImage: "xmark") { model.dropBasket() }.siaButton(d)
        } else if some, !busy {
            Button(t("buy_cart"), systemImage: "cart.fill") { model.fillBasket(keys) }.siaButton(d, tint: d.accent)
        }
        if busy || badges && page.round.alive {
            Button(t("stop"), systemImage: "stop.fill") { model.dropBasket(); Task { await table.tell(model, "stop") } }.siaButton(d)
        }
        if !busy {
            if some { Button(t("buy_prices"), systemImage: "eurosign.circle") { Task { await table.tell(model, "prices", keys) } }.siaButton(d) }
            if badges { Button(t("buy_load"), systemImage: "arrow.clockwise") { Task { await table.tell(model, "load") } }.siaButton(d) }
        }
    }
}

private struct SetRow: View {
    @Environment(\.design) private var d
    var row: BuySet, state: String, currency: String
    /// nil = this phone may only look.
    var ticked: Bool?
    var tick: () -> Void

    private var below: String {
        var all = ["\(row.have) / \(row.total)"]
        if let h = row.hours { all.append(shortTime(h)) }
        if row.foil { all.append(t("buy_foil")) }
        if row.xp > 0 { all.append("+\(row.xp.formatted()) XP") }
        all.append(state)
        return all.joined(separator: " · ")
    }

    var body: some View {
        HStack(spacing: 12) {
            if let ticked {
                Button(action: tick) {
                    Image(systemName: ticked ? "checkmark.circle.fill" : "circle").font(.title2).foregroundStyle(ticked ? d.accent : .secondary).frame(minWidth: 32, minHeight: 44).contentShape(Rectangle())
                }
                .buttonStyle(.plain)
                .accessibilityLabel(row.name).accessibilityAddTraits(ticked ? .isSelected : [])
            }
            NavigationLink(value: Route.buySet(key: row.key, name: row.name)) {
                HStack(spacing: 12) {
                    VStack(alignment: .leading, spacing: 3) {
                        Text(row.name).font(.subheadline.weight(.semibold)).lineLimit(2)
                        Text(below).font(.caption).foregroundStyle(.secondary)
                    }
                    Spacer(minLength: 0)
                    VStack(alignment: .trailing, spacing: 3) {
                        Text(price(row.cents, currency)).font(.subheadline.weight(.semibold)).monospacedDigit()
                        Text("\(pieces(row.need)) ×").font(.caption).monospacedDigit().foregroundStyle(.secondary)
                    }
                    Image(systemName: "chevron.right").font(.footnote.weight(.semibold)).foregroundStyle(.tertiary).accessibilityHidden(true)
                }
                .contentShape(Rectangle())
                .accessibilityElement(children: .combine)
            }
            .buttonStyle(.plain)
        }
        .padding(12)
        .siaCard(d, tint: ticked == true ? d.accent : nil, radius: max(12, d.radius - 6))
    }
}

private struct CardLine: View {
    var card: BuyCard, currency: String

    private var below: String {
        var all = ["\(t("buy_col_owned")): \(card.owned.formatted())"]
        if card.gone { all.append(t("buy_gone")) } else if card.need > 0, let c = card.cents { all.append(price(c, currency)) }
        return all.joined(separator: " · ")
    }

    var body: some View {
        VStack(alignment: .leading, spacing: 2) {
            FactRow(label: card.name, value: card.need > 0 ? "\(card.need.formatted()) ×" : "✓")
            Text(below).font(.footnote).foregroundStyle(card.gone ? Sia.warn : Color.soft)
        }
        .accessibilityElement(children: .combine)
    }
}

private struct BuyNotes: View {
    var keys: [String]
    var body: some View {
        ForEach(keys, id: \.self) { key in
            Text(t(key)).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading)
        }
    }
}

/// Says what would be in the basket, before anything opens.
private struct BuyQuestion: ViewModifier {
    @Environment(AppModel.self) private var model
    @Environment(\.openURL) private var openURL

    private func text(_ b: BuyBasket) -> String {
        var all = [t("buy_confirm", b.pieces.formatted(), b.sets.formatted(), price(b.cents, b.currency))]
        if b.pages.count > 1 { all.append(t("buy_pages", b.pages.count.formatted())) }
        all.append(t("buy_note"))
        return all.joined(separator: "\n\n")
    }

    func body(content: Content) -> some View {
        content.alert(t("buy_title"), isPresented: Binding(get: { model.basket != nil && model.basketAt == 0 && !model.basketOpening }, set: { _ in }), presenting: model.basket) { _ in
            Button(t("buy_yes")) { model.openBasket { openURL($0, completion: $1) } }
            Button(t("cancel"), role: .cancel) { model.dropBasket() }
        } message: { Text(text($0)) }
    }
}

private extension View {
    func buyQuestion() -> some View { modifier(BuyQuestion()) }
}
