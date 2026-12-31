import Observation
import SwiftUI

private func share(_ v: Double) -> String { v.formatted(.number.precision(.fractionLength(1))) + " %" }
/// In what is counted: a number of achievements or games, or the average in percent.
private func amount(_ v: Double, _ by: String) -> String { by == "average" ? share(v) : Int(v.rounded()).formatted() }
/// "+ 12": the friend has more than I have, "− 3": less. The same everywhere, as on the PC.
private func gap(_ v: Double, _ by: String = "") -> String { v == 0 ? "=" : (v > 0 ? "+ " : "− ") + amount(abs(v), by) }
/// The day, a plain "yes" when Steam does not say when, "–" when it is still locked.
private func since(_ at: Int?) -> String {
    guard let at else { return "–" }
    return at == 0 ? t("fa_yes") : fmtDay(at)
}

/// What the PC said, as long as the page is open.
@MainActor @Observable final class AchTable {
    private(set) var page: AchPage?
    private(set) var people: [AchPerson] = []
    private(set) var games: [AchGame] = []
    private(set) var lines: [AchLine] = []
    /// Counts the taps on "Read again" and "Stop": the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: AchAsk?
    @ObservationIgnored private var shown: AchAsk?
    @ObservationIgnored private var opened = false
    @ObservationIgnored private var again = false
    private var size: Int { page?.view == FriendAsk.friends ? people.count : page?.view == AchAsk.game ? lines.count : games.count }

    @discardableResult
    func load(_ model: AppModel, _ ask: AchAsk, offset: Int = 0) async -> AchPage? {
        asked = ask
        let same = shown == ask
        let answer = await model.friendAch(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, size)) : 50, opened: !opened, again: again && offset == 0)
        guard let got = answer, asked == ask else { return nil } // something else is wanted by now
        if offset == 0 { again = false }
        opened = true; shown = ask; page = got
        people = joined(same ? people : [], got.people, offset: offset, total: got.total)
        games = joined(same ? games : [], got.games, offset: offset, total: got.total)
        // two achievements may have the same name
        lines = offset > 0 ? Array(lines.prefix(offset)) + got.lines : Array((got.lines + (same ? Array(lines.dropFirst(got.lines.count)) : [])).prefix(max(0, got.total)))
        return got
    }

    /// The next part comes before the end is reached.
    func more(_ model: AppModel, at index: Int) async {
        guard index == size - 5 || index == size - 1, let ask = shown, ask == asked, size < page?.total ?? 0 else { return }
        await load(model, ask, offset: size)
    }

    /// Asks when the page opens or wants something else, and again and again while the PC reads.
    func follow(_ model: AppModel, _ ask: AchAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        let pulse = Pulse()
        while !Task.isCancelled, model.friendAchOn {
            let p = await pulse.next { await load(model, ask) }
            if let p, !p.reading.running, !p.loading, !pulse.follows { return }
            await pulse.rest(model.reach == .cloudflare ? 6000 : ask.view == AchAsk.game ? 1200 : 2500)
        }
    }

    func tell(_ model: AppModel, _ name: String, with: String = "") async {
        if await model.tellFriends(name, with: with) { round += 1 }
    }

    /// One game: the PC asks Steam once more.
    func anew() { again = true; round += 1 }
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: AchAsk, round: Int, on: Bool }

/// The ranking with the friends by achievements, and every game beside theirs (v3.2.6).
struct FriendAchView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = AchTable()
    @State private var ask = AchAsk() // empty = as set on the PC, until somebody taps

    var body: some View {
        let p = table.page, games = (ask.view.isEmpty ? p?.view : ask.view) == FriendAsk.games
        ScrollView {
            LazyVStack(spacing: 10) {
                Picker("", selection: Binding(get: { games ? FriendAsk.games : FriendAsk.friends }, set: { ask.view = $0 })) {
                    Text(t("fc_view_friends")).tag(FriendAsk.friends)
                    Text(t("fc_view_games")).tag(FriendAsk.games)
                }
                .pickerStyle(.segmented).labelsHidden()
                if games {
                    Started(page: p, ask: $ask)
                } else {
                    Picks(keys: ["unlocked", "perfect", "average"], label: { t("fa_by_\($0)") }, chosen: ask.by.isEmpty ? p?.by ?? "" : ask.by) { ask.by = $0 }
                }
                standing(p)
                if let p {
                    if p.view == FriendAsk.friends {
                        ForEach(Array(table.people.enumerated()), id: \.element.id) { i, r in
                            Person(row: r, by: p.by).onAppear { Task { await table.more(model, at: i) } }
                        }
                    } else {
                        ForEach(Array(table.games.enumerated()), id: \.element.id) { i, g in
                            Compared(game: g, with: g.bestId, text: g.best.isEmpty ? "" : "\(t("fa_col_best")): \(g.best), \(g.bestCount.formatted())",
                                     value: "\(g.mine.formatted()) / \(g.all.formatted())", fine: g.place > 0 ? "\(g.place) / \(g.owners)" : "")
                                .onAppear { Task { await table.more(model, at: i) } }
                        }
                    }
                    if p.total == 0, p.reading.at > 0 { Text(t("cl_empty")).font(.subheadline).foregroundStyle(.secondary) }
                }
                PhoneNote()
            }
            .padding()
        }
        .achPage(t("fa_title"), $ask.words) { await table.load(model, ask) }
        .task(id: Wanted(ask: ask, round: table.round, on: model.friendAchOn)) { await table.follow(model, ask) }
    }

    @ViewBuilder private func standing(_ p: AchPage?) -> some View {
        DetailCard(title: "") {
            if let p {
                let r = p.reading
                if !r.error.isEmpty { Label(t("fc_err_\(r.error)"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
                if let me = p.me, p.counted > 1 {
                    Text(t("fc_line_place", me.place.formatted(), p.counted.formatted())).font(.headline)
                    if let a = p.above { Text(t("fa_line_above", a.name, amount(a.ahead, p.by))).font(.subheadline) }
                    if let b = p.below { Text(t("fa_line_below", b.name, amount(-b.ahead, p.by))).font(.subheadline) }
                }
                Group {
                    if r.running {
                        Text(r.total > 0 ? t("fc_reading", r.done.formatted(), r.total.formatted()) : t("fa_loading"))
                    } else if r.at == 0 {
                        if r.error.isEmpty { Text(t("fc_never")) }
                    } else {
                        Text(t("fa_done", r.open.formatted(), r.closed.formatted()))
                        Text(t("fc_checked", fmtMoment(r.at)))
                    }
                }
                .font(.footnote).foregroundStyle(Color.soft)
                if r.running {
                    if model.can("friend_ach_stop") { Button(t("stop"), systemImage: "stop.fill") { Task { await table.tell(model, "friend_ach_stop") } }.siaButton(d) }
                } else if model.can("friend_ach_load") {
                    Button(t("fc_load"), systemImage: "arrow.clockwise") { Task { await table.tell(model, "friend_ach_load") } }.siaButton(d)
                }
            } else {
                HStack(spacing: 10) { ProgressView(); Text(t("fa_loading")).font(.subheadline) }
            }
        }
    }
}

/// One friend: every game both own, side by side.
struct OneFriendAchView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = AchTable()
    @State private var ask: AchAsk
    var who: AchPerson

    init(who: AchPerson) {
        self.who = who
        _ask = State(initialValue: AchAsk(view: FriendAsk.together, with: who.id))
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
                    Started(page: p, ask: $ask)
                }
                ForEach(Array(table.games.enumerated()), id: \.element.id) { i, g in
                    Compared(game: g, with: who.id, text: "\(t("fc_me")): \(g.mine.formatted()) · \(who.name): \(g.theirs.formatted())", value: gap(Double(g.theirs - g.mine)), fine: "/ \(g.all.formatted())")
                        .onAppear { Task { await table.more(model, at: i) } }
                }
                if let p, state == "ok", p.total == 0 { Text(t("cl_empty")).font(.subheadline).foregroundStyle(.secondary) }
                PhoneNote()
            }
            .padding()
        }
        .achPage(who.name, $ask.words) { await table.load(model, ask) }
        .task(id: Wanted(ask: ask, round: table.round, on: model.friendAchOn)) { await table.follow(model, ask) }
    }

    @ViewBuilder private func about(_ p: AchPage?, _ state: String) -> some View {
        DetailCard(title: "") {
            if state == "ok", who.state == "ok" {
                FactRow(label: t("fa_col_unlocked"), value: who.unlocked.formatted(), icon: "trophy")
                FactRow(label: t("fa_col_perfect"), value: who.perfect.formatted(), icon: "checkmark.seal")
                FactRow(label: t("fa_col_average"), value: share(who.average), icon: "percent")
                FactRow(label: t("fa_col_started"), value: who.started.formatted(), icon: "square.stack")
            }
            Group {
                switch state {
                case "ok": if let p { Text(t("fa_line_two", p.common.formatted(), p.more.formatted(), who.name, p.less.formatted())) }
                case "private": Text(t("fa_why_private", who.name))
                default: Text(t("fc_state_\(state)")).foregroundStyle(state == "error" ? Sia.warn : Color.primary)
                }
                if let r = p?.reading {
                    if r.running { Text(r.total > 0 ? t("fc_reading", r.done.formatted(), r.total.formatted()) : t("fa_loading")) }
                    else if !r.error.isEmpty { Text(t("fc_err_\(r.error)")).foregroundStyle(Sia.warn) }
                }
            }
            .font(.subheadline).fixedSize(horizontal: false, vertical: true)
            if let at = p?.friend?.at, at > 0 { Text(t("fc_checked", fmtMoment(at))).font(.footnote).foregroundStyle(Color.soft) }
            if let p, p.friend != nil, !p.reading.running, model.can("friend_ach_load") {
                Button(t("fc_again"), systemImage: "arrow.clockwise") { Task { await table.tell(model, "friend_ach_load", with: who.id) } }.siaButton(d)
            }
            if let link = who.profile { Link(destination: link) { Label(t("fc_profile"), systemImage: "arrow.up.right.square") }.siaButton(d) }
        }
    }
}

/// One game: every achievement, who has it and since when.
struct GameAchView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = AchTable()
    @State private var ask: AchAsk
    var name: String

    /// `with` empty = the friend with the most.
    init(appid: Int, name: String, with: String) {
        self.name = name
        _ask = State(initialValue: AchAsk(view: AchAsk.game, with: with, appid: appid))
    }

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(spacing: 10) {
                if let p, !p.owners.isEmpty {
                    let names = Dictionary(p.owners.map { ($0.id, "\($0.name) · \($0.unlocked.formatted())") }, uniquingKeysWith: { a, _ in a })
                    Picks(keys: p.owners.map(\.id), label: { names[$0] ?? "" }, chosen: p.friend?.id ?? "") { ask.with = $0 }
                }
                about(p)
                if let p, p.all > 0 {
                    Picks(keys: ["all", "theirs", "mine", "both", "nobody"], label: { t("fa_has_\($0)") }, chosen: ask.has) { ask.has = $0 }
                }
                ForEach(Array(table.lines.enumerated()), id: \.offset) { i, a in
                    line(a, p?.friend?.name ?? "").onAppear { Task { await table.more(model, at: i) } }
                }
                if let p, p.all > 0, p.total == 0 { Text(t("cl_empty")).font(.subheadline).foregroundStyle(.secondary) }
                PhoneNote()
            }
            .padding()
        }
        .achPage(name.isEmpty ? t("fa_title") : name, $ask.words) { await table.load(model, ask) }
        .task(id: Wanted(ask: ask, round: table.round, on: model.friendAchOn)) { await table.follow(model, ask) }
    }

    @ViewBuilder private func about(_ p: AchPage?) -> some View {
        DetailCard(title: "") {
            if let p, !p.loading {
                if let who = p.friend {
                    Group {
                        if !p.error.isEmpty { Text(t("fc_err_\(p.error)")).foregroundStyle(Sia.warn) }
                        else if p.all == 0 { Text(t("fa_no_achievements")) }
                        else {
                            Text(t("fa_line_game", p.all.formatted(), p.mine.formatted(), who.name, p.theirs.formatted(), p.both.formatted()))
                            if p.mineClosed { Text(t("fa_mine_closed")).foregroundStyle(Sia.warn) }
                            if p.theirsClosed { Text(t("fa_why_private", who.name)) }
                        }
                    }
                    .font(.subheadline).fixedSize(horizontal: false, vertical: true)
                    Button(t("fc_again"), systemImage: "arrow.clockwise") { table.anew() }.siaButton(d)
                } else {
                    Text(t("cl_empty")).font(.subheadline) // no friend has this game
                }
            } else {
                HStack(spacing: 10) { ProgressView(); Text(t("fa_loading")).font(.subheadline) }
            }
        }
    }

    private func line(_ a: AchLine, _ friend: String) -> some View {
        VStack(alignment: .leading, spacing: 5) {
            Text(a.name).font(.subheadline.weight(.semibold))
            if a.secret || !a.text.isEmpty { Text(a.secret ? t("fa_secret") : a.text).font(.caption).foregroundStyle(.secondary) }
            FactRow(label: t("fc_me"), value: since(a.mine), color: a.mine == nil ? Color.soft : d.accent)
            FactRow(label: friend, value: since(a.theirs), color: a.theirs == nil ? Color.soft : Sia.warn)
            if let v = a.percent { Text("\(t("fa_col_rare")): \(share(v))").font(.caption).monospacedDigit().foregroundStyle(.secondary) }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .padding(12)
        .siaCard(d, radius: max(12, d.radius - 6))
        .accessibilityElement(children: .combine)
    }
}

private struct PhoneNote: View {
    var body: some View { Text(t("fc_phone_note")).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading) }
}

private extension View {
    /// The frame the three pages share.
    func achPage(_ title: String, _ words: Binding<String>, refresh: @escaping () async -> Void) -> some View {
        scrollContentBackground(.hidden)
            .siaRehearsalScroll()
            .refreshable { await refresh() }
            .background { PageBackdrop() }
            .navigationTitle(title)
            .navigationBarTitleDisplayMode(.inline)
            .searchable(text: words, prompt: t("fc_search"))
    }
}

/// Only games both have started.
private struct Started: View {
    @Environment(\.design) private var d
    var page: AchPage?
    @Binding var ask: AchAsk
    var body: some View {
        Toggle(t("fa_started"), isOn: Binding(get: { ask.played ?? page?.played ?? false }, set: { ask.played = $0 })).font(.subheadline).tint(d.accent)
    }
}

/// One of several, side by side; too long for a segmented control, so the row scrolls.
private struct Picks: View {
    @Environment(\.design) private var d
    var keys: [String]
    var label: (String) -> String
    var chosen: String
    var pick: (String) -> Void

    var body: some View {
        ScrollView(.horizontal, showsIndicators: false) {
            HStack(spacing: 8) {
                ForEach(keys, id: \.self) { key in
                    Button { pick(key) } label: {
                        Text(label(key)).font(.subheadline.weight(key == chosen ? .semibold : .regular)).lineLimit(1)
                            .padding(.horizontal, 12).padding(.vertical, 8).contentShape(Capsule())
                            .background(key == chosen ? d.accent.opacity(0.25) : Color.primary.opacity(0.07), in: Capsule())
                    }
                    .buttonStyle(.plain)
                    .accessibilityAddTraits(key == chosen ? .isSelected : [])
                }
            }
        }
    }
}

private struct Person: View {
    @Environment(\.design) private var d
    var row: AchPerson, by: String

    /// What is not counted at the moment stands below.
    private var below: String {
        if row.state != "ok" { return t("fc_state_\(row.state)") }
        var parts: [String] = []
        if by != "unlocked" { parts.append("\(t("fa_col_unlocked")): \(row.unlocked.formatted())") }
        if by != "perfect" { parts.append("\(t("fa_col_perfect")): \(row.perfect.formatted())") }
        if by != "average" { parts.append("\(t("fa_col_average")): \(share(row.average))") }
        return parts.joined(separator: " · ")
    }

    var body: some View {
        if row.me { line } else { NavigationLink(value: Route.friendFeats(row)) { line }.buttonStyle(.plain) } // nothing to open behind yourself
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
                    Text(amount(row.value(by), by)).font(.subheadline.weight(.semibold)).monospacedDigit()
                    if !row.me { Text(gap(row.ahead, by)).font(.caption).monospacedDigit().foregroundStyle(row.ahead > 0 ? Sia.warn : .secondary) }
                }
            }
            if !row.me { Image(systemName: "chevron.right").font(.footnote.weight(.semibold)).foregroundStyle(.tertiary).accessibilityHidden(true) }
        }
        .padding(12).contentShape(Rectangle())
        .siaCard(d, tint: row.me ? d.accent : nil, radius: max(12, d.radius - 6))
        .accessibilityElement(children: .combine)
    }
}

private struct Compared: View {
    @Environment(\.design) private var d
    var game: AchGame, with: String, text: String, value: String, fine = ""

    var body: some View {
        NavigationLink(value: Route.gameFeats(appid: game.appid, name: game.name, with: with)) {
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
