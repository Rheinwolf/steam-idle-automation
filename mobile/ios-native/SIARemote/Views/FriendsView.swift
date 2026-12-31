import Observation
import SwiftUI

private func played(_ minutes: Int) -> String { shortTime(Double(minutes) / 60) }
/// "+ 12 h": the friend has more than I have, "− 3 h": less. The same everywhere, as on the PC.
private func gap(_ minutes: Int) -> String { minutes == 0 ? "=" : (minutes > 0 ? "+ " : "− ") + played(abs(minutes)) }

/// What the PC said about the friends, as long as the page is open.
@MainActor @Observable final class FriendTable {
    private(set) var page: FriendPage?
    private(set) var people: [FriendRow] = []
    private(set) var games: [FriendGame] = []
    /// Counts the taps on "Read again" and "Stop": the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: FriendAsk?
    @ObservationIgnored private var shown: FriendAsk?
    @ObservationIgnored private var opened = false
    private var size: Int { page?.view == FriendAsk.friends ? people.count : games.count }

    @discardableResult
    func load(_ model: AppModel, _ ask: FriendAsk, offset: Int = 0) async -> FriendPage? {
        asked = ask
        let same = shown == ask
        let answer = await model.friends(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, size)) : 50, opened: !opened)
        guard let got = answer, asked == ask else { return nil } // something else is wanted by now
        opened = true; shown = ask; page = got
        people = joined(same ? people : [], got.people, offset: offset, total: got.total)
        games = joined(same ? games : [], got.games, offset: offset, total: got.total)
        return got
    }

    /// The next part comes before the end is reached.
    func more(_ model: AppModel, at index: Int) async {
        guard index == size - 5 || index == size - 1, let ask = shown, ask == asked, size < page?.total ?? 0 else { return }
        await load(model, ask, offset: size)
    }

    /// Asks when the page opens or wants something else, and again and again while the PC reads.
    func follow(_ model: AppModel, _ ask: FriendAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        let pulse = Pulse()
        while !Task.isCancelled, model.friendsOn {
            let p = await pulse.next { await load(model, ask) }
            if let p, !p.reading.running, !pulse.follows { return }
            await pulse.rest(model.reach == .cloudflare ? 6000 : 2500)
        }
    }

    func tell(_ model: AppModel, _ name: String, with: String = "") async {
        if await model.tellFriends(name, with: with) { round += 1 }
    }
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: FriendAsk, round: Int, on: Bool }

/// The ranking with the friends, and every game beside theirs (v3.2.1).
struct FriendsView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = FriendTable()
    @State private var ask = FriendAsk() // empty = as set on the PC, until somebody taps

    var body: some View {
        let p = table.page, games = (ask.view.isEmpty ? p?.view : ask.view) == FriendAsk.games
        ScrollView {
            LazyVStack(spacing: 10) {
                Picker("", selection: Binding(get: { games ? FriendAsk.games : FriendAsk.friends }, set: { ask.view = $0 })) {
                    Text(t("fc_view_friends")).tag(FriendAsk.friends)
                    Text(t("fc_view_games")).tag(FriendAsk.games)
                }
                .pickerStyle(.segmented).labelsHidden()
                Measures(page: p, ask: $ask, both: games)
                standing(p)
                if let p {
                    if p.view == FriendAsk.friends {
                        ForEach(Array(table.people.enumerated()), id: \.element.id) { i, r in
                            Person(row: r, by: p.by).onAppear { Task { await table.more(model, at: i) } }
                        }
                    } else {
                        ForEach(Array(table.games.enumerated()), id: \.element.id) { i, g in
                            PlayedRow(game: g, text: g.best.isEmpty ? "" : "\(t("fc_col_best")): \(g.best), \(played(g.bestMinutes))", value: played(g.mine), fine: g.place > 0 ? "\(g.place) / \(g.owners)" : "")
                                .onAppear { Task { await table.more(model, at: i) } }
                        }
                    }
                    if p.total == 0, p.reading.at > 0 { Text(t("cl_empty")).font(.subheadline).foregroundStyle(.secondary) }
                }
                Text(t("fc_phone_note")).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading)
            }
            .padding()
        }
        .friendsPage(t("fc_title"), $ask.words) { await table.load(model, ask) }
        .task(id: Wanted(ask: ask, round: table.round, on: model.friendsOn)) { await table.follow(model, ask) }
    }

    @ViewBuilder private func standing(_ p: FriendPage?) -> some View {
        DetailCard(title: "") {
            if let p {
                let r = p.reading
                if !r.error.isEmpty { Label(t("fc_err_\(r.error)"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
                if let me = p.me, p.counted > 1 {
                    Text(t("fc_line_place", me.place.formatted(), p.counted.formatted())).font(.headline)
                    if let a = p.above { Text(t("fc_line_above", a.name, played(a.ahead))).font(.subheadline) }
                    if let b = p.below { Text(t("fc_line_below", b.name, played(-b.ahead))).font(.subheadline) }
                }
                Group {
                    if r.running {
                        Text(r.total > 0 ? t("fc_reading", r.done.formatted(), r.total.formatted()) : t("fc_loading"))
                    } else if r.at == 0 {
                        if r.error.isEmpty { Text(t("fc_never")) }
                    } else {
                        Text(t("fc_done", r.open.formatted(), r.closed.formatted()))
                        Text(t("fc_checked", fmtMoment(r.at)))
                    }
                }
                .font(.footnote).foregroundStyle(Color.soft)
                if r.running {
                    if model.can("friends_stop") { Button(t("stop"), systemImage: "stop.fill") { Task { await table.tell(model, "friends_stop") } }.siaButton(d) }
                } else if model.can("friends_load") {
                    Button(t("fc_load"), systemImage: "arrow.clockwise") { Task { await table.tell(model, "friends_load") } }.siaButton(d)
                }
            } else {
                HStack(spacing: 10) { ProgressView(); Text(t("fc_loading")).font(.subheadline) }
            }
        }
    }
}

/// One friend: every game both own, side by side.
struct OneFriendView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = FriendTable()
    @State private var ask: FriendAsk
    var who: FriendRow

    init(who: FriendRow) {
        self.who = who
        _ask = State(initialValue: FriendAsk(view: FriendAsk.together, with: who.id))
    }

    var body: some View {
        let p = table.page, state = p == nil ? who.state : p?.friend?.state ?? "error"
        ScrollView {
            LazyVStack(spacing: 10) {
                about(p, state)
                if state == "ok" {
                    Picker("", selection: $ask.show) {
                        Text(t("f_all")).tag("all"); Text(t("fc_show_ahead")).tag("ahead"); Text(t("fc_show_behind")).tag("behind")
                    }
                    .pickerStyle(.menu).labelsHidden().tint(d.accent).frame(maxWidth: .infinity, alignment: .leading) // three of these are too long side by side
                    Measures(page: p, ask: $ask, both: true)
                }
                ForEach(Array(table.games.enumerated()), id: \.element.id) { i, g in
                    PlayedRow(game: g, text: "\(t("fc_me")): \(played(g.mine)) · \(who.name): \(played(g.theirs))", value: gap(g.theirs - g.mine))
                        .onAppear { Task { await table.more(model, at: i) } }
                }
                if let p, state == "ok", p.total == 0 { Text(t("cl_empty")).font(.subheadline).foregroundStyle(.secondary) }
                Text(t("fc_phone_note")).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading)
            }
            .padding()
        }
        .friendsPage(who.name, $ask.words) { await table.load(model, ask) }
        .task(id: Wanted(ask: ask, round: table.round, on: model.friendsOn)) { await table.follow(model, ask) }
    }

    @ViewBuilder private func about(_ p: FriendPage?, _ state: String) -> some View {
        DetailCard(title: "") {
            if state == "ok", who.state == "ok" {
                FactRow(label: t("fc_col_total"), value: played(who.minutes), icon: "clock")
                FactRow(label: t("fc_col_recent"), value: played(who.recent), icon: "clock.arrow.circlepath")
                FactRow(label: t("fc_col_games"), value: who.games.formatted(), icon: "square.stack")
                if who.place > 0 { FactRow(label: t("fc_col_ahead"), value: gap(who.ahead), icon: "person.2") }
            }
            Group {
                switch state {
                case "ok": if let p { Text(t("fc_line_two", p.common.formatted(), p.more.formatted(), who.name, p.less.formatted())) }
                case "private", "no_hours": Text(t("fc_why_\(state)", who.name))
                default: Text(t("fc_state_\(state)")).foregroundStyle(state == "error" ? Sia.warn : Color.primary)
                }
                if let r = p?.reading {
                    if r.running { Text(r.total > 0 ? t("fc_reading", r.done.formatted(), r.total.formatted()) : t("fc_loading")) }
                    else if !r.error.isEmpty { Text(t("fc_err_\(r.error)")).foregroundStyle(Sia.warn) }
                }
            }
            .font(.subheadline).fixedSize(horizontal: false, vertical: true)
            if let at = p?.friend?.at, at > 0 { Text(t("fc_checked", fmtMoment(at))).font(.footnote).foregroundStyle(Color.soft) }
            if let p, p.friend != nil, !p.reading.running, model.can("friends_load") {
                Button(t("fc_again"), systemImage: "arrow.clockwise") { Task { await table.tell(model, "friends_load", with: who.id) } }.siaButton(d)
            }
            if let link = who.profile { Link(destination: link) { Label(t("fc_profile"), systemImage: "arrow.up.right.square") }.siaButton(d) }
        }
    }
}

private extension View {
    /// The frame both pages share.
    func friendsPage(_ title: String, _ words: Binding<String>, refresh: @escaping () async -> Void) -> some View {
        scrollContentBackground(.hidden)
            .siaRehearsalScroll()
            .refreshable { await refresh() }
            .background { PageBackdrop() }
            .navigationTitle(title)
            .navigationBarTitleDisplayMode(.inline)
            .searchable(text: words, prompt: t("fc_search"))
    }
}

/// All hours or the last two weeks, and only games that both have played.
private struct Measures: View {
    @Environment(\.design) private var d
    var page: FriendPage?
    @Binding var ask: FriendAsk
    var both: Bool

    var body: some View {
        VStack(spacing: 10) {
            Picker("", selection: Binding(get: { ask.by.isEmpty ? page?.by ?? "total" : ask.by }, set: { ask.by = $0 })) {
                Text(t("fc_by_total")).tag("total"); Text(t("fc_by_recent")).tag("recent")
            }
            .pickerStyle(.segmented).labelsHidden()
            if both { Toggle(t("fc_played"), isOn: Binding(get: { ask.played ?? page?.played ?? false }, set: { ask.played = $0 })).font(.subheadline).tint(d.accent) }
        }
    }
}

private struct Person: View {
    @Environment(\.design) private var d
    var row: FriendRow, by: String

    private var below: String {
        if row.state != "ok" { return t("fc_state_\(row.state)") }
        let games = "\(t("fc_col_games")): \(row.games.formatted())"
        return row.me ? games : "\(games) · \(t("fc_col_shared")): \(row.shared.formatted())"
    }

    var body: some View {
        if row.me { line } else { NavigationLink(value: Route.friend(row)) { line }.buttonStyle(.plain) } // nothing to open behind yourself
    }

    private var line: some View {
        HStack(spacing: 12) {
            Text(row.place > 0 ? row.place.formatted() : "–").font(.title3.weight(.semibold)).monospacedDigit().foregroundStyle(d.accent).frame(minWidth: 30)
            VStack(alignment: .leading, spacing: 3) {
                Text(row.me ? t("fc_me") : row.name).font(.subheadline.weight(.semibold)).lineLimit(1)
                Text(below).font(.caption).foregroundStyle(.secondary)
            }
            Spacer(minLength: 0)
            if row.state == "ok" {
                VStack(alignment: .trailing, spacing: 3) {
                    Text(played(by == "recent" ? row.recent : row.minutes)).font(.subheadline.weight(.semibold)).monospacedDigit()
                    if !row.me { Text(gap(row.ahead)).font(.caption).monospacedDigit().foregroundStyle(row.ahead > 0 ? Sia.warn : .secondary) }
                }
            }
            if !row.me { Image(systemName: "chevron.right").font(.footnote.weight(.semibold)).foregroundStyle(.tertiary).accessibilityHidden(true) }
        }
        .padding(12).contentShape(Rectangle())
        .siaCard(d, tint: row.me ? d.accent : nil, radius: max(12, d.radius - 6))
        .accessibilityElement(children: .combine)
    }
}

private struct PlayedRow: View {
    @Environment(\.design) private var d
    var game: FriendGame, text: String, value: String, fine = ""

    var body: some View {
        NavigationLink(value: Route.game(appid: game.appid, name: game.name)) {
            HStack(spacing: 12) {
                if d.covers {
                    GameArt(urls: SteamArt.small(game.appid), name: game.name).frame(width: 74, height: 28).clipShape(RoundedRectangle(cornerRadius: 7, style: .continuous))
                }
                VStack(alignment: .leading, spacing: 3) {
                    Text(game.name).font(.subheadline.weight(.semibold)).lineLimit(2)
                    if !text.isEmpty { Text(text).font(.caption).foregroundStyle(.secondary) }
                }
                Spacer(minLength: 0)
                VStack(alignment: .trailing, spacing: 3) {
                    Text(value).font(.subheadline.weight(.semibold)).monospacedDigit()
                    if !fine.isEmpty { Text(fine).font(.caption).monospacedDigit().foregroundStyle(.secondary) }
                }
            }
            .padding(12).contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .siaCard(d, radius: max(12, d.radius - 6))
        .accessibilityElement(children: .combine)
    }
}
