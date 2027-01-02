import Charts
import SwiftUI

/// Every tap ends up here: one page per card and one for each game.
struct RoutePage: View {
    var route: Route
    var openList: (GameList, String) -> Void

    var body: some View {
        switch route {
        case .game(let appid, let name): GamePageView(appid: appid, name: name)
        case .playtime: DetailScroll(title: t("sec_playtime")) { PlaytimePage(openList: openList) }
        case .achievements: DetailScroll(title: t("sec_achievements")) { AchievementsPage(openList: openList) }
        case .free: DetailScroll(title: t("sec_free")) { FreePage(openList: openList) }
        case .library: DetailScroll(title: t("sec_library")) { LibraryPage() }
        case .rank: DetailScroll(title: t("d_hours")) { RankPage() }
        case .party: DetailScroll(title: t("pty_window")) { PartyPage() }
        case .tripwire: DetailScroll(title: t("d_tripwire")) { TripwirePage() }
        case .events: DetailScroll(title: t("d_events")) { EventsPage() }
        case .cards: DetailScroll(title: t("cards_open")) { CardsPage() }
        case .perfect: DetailScroll(title: t("pf_title")) { PerfectPage() }
        case .ping: DetailScroll(title: t("ping_title")) { PingPage() }
        case .internet: DetailScroll(title: t("net_group"), small: true) { InternetPage() }
        case .changelog: ChangeLogView()
        case .voice: VoiceView()
        case .hidden: DetailScroll(title: t("hide_title"), small: true) { HiddenPage() }
        case .news(let appid, let name): NewsView(appid: appid, name: name)
        case .post(let post): PostView(first: post)
        case .review(let sheet): ReviewView(sheet: sheet)
        case .friends: FriendsView()
        case .friend(let who): OneFriendView(who: who)
        case .feats: FriendAchView()
        case .paid: PaidView()
        case .wishes: WishesView()
        case .saves: SavesView()
        case .shots: ShotsView()
        case .shotsOf(let game, let name): ShotsOfView(game: game, name: name)
        case .room: RoomView()
        case .diary: DiaryView()
        case .trophies: TrophiesView()
        case .pile: PileView()
        case .downloads: DownloadsView()
        case .gone: GoneView()
        case .addons: AddonsView()
        case .launch: LaunchView()
        case .players: PlayersView()
        case .ladder: LadderView()
        case .night: NightView()
        case .cloud: CloudView()
        case .jotter: JotterView()
        case .shops: OtherShopsView()
        case .companions: CompanionsView()
        case .mods: ModsView()
        case .level: LevelView()
        case .steamcheck: SteamCheckView()
        case .friendFeats(let who): OneFriendAchView(who: who)
        case .gameFeats(let appid, let name, let with): GameAchView(appid: appid, name: name, with: with)
        case .buy: BuyView()
        case .buySet(let key, let name): BuySetView(key: key, name: name)
        case .chats: ChatsView()
        case .widget: DetailScroll(title: t("wg_title"), small: true) { WidgetPage() }
        case .talk(let id): TalkView(id: id)
        }
    }
}

/// The frame of a detail page. It keeps the moving background of the app behind it.
struct DetailScroll<Content: View>: View {
    @Environment(\.design) private var d
    @Environment(AppModel.self) private var model
    var title: String
    /// A long title: iOS cuts a large one off instead of shrinking it.
    var small = false
    @ViewBuilder var content: Content
    var body: some View {
        ScrollView {
            VStack(spacing: d.spacing) { content; OldPCNote() }.padding()
        }
        .siaRehearsalScroll()
        .refreshable { await model.refresh(); await model.loadDetails() }
        .scrollContentBackground(.hidden)
        .background { PageBackdrop() }
        .navigationTitle(title)
        .navigationBarTitleDisplayMode(small ? .inline : .large)
        .task { await model.followDetails() }
    }
}

struct PageBackdrop: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    var body: some View {
        Backdrop(style: model.prefs.background, speed: model.prefs.backgroundSpeed, accent: d.accent,
                 art: !d.covers ? nil : model.status?.active.first?.headerURL)
    }
}

/// Numbers that lead to the list behind them.
private struct CountLinks: View {
    var items: [(String, Int, () -> Void)]
    var body: some View {
        VStack(spacing: 0) {
            ForEach(Array(items.enumerated()), id: \.offset) { i, it in
                if i > 0 { Divider().opacity(0.4) }
                Button(action: it.2) {
                    HStack {
                        Text(it.0).foregroundStyle(.primary)
                        Spacer()
                        Text(it.1.formatted()).fontWeight(.semibold).monospacedDigit()
                        Image(systemName: "chevron.right").font(.caption.weight(.semibold)).foregroundStyle(.tertiary)
                    }
                    .font(.subheadline).padding(.vertical, 11).contentShape(Rectangle())
                }
                .buttonStyle(.plain)
            }
        }
    }
}

/// Big number, ring and what it stands for.
private struct Headline: View {
    @Environment(\.design) private var d
    var share: Double
    var value: String
    /// Everything below a second, from the fourth decimal on.
    var fine = ""
    var text: String
    var color: Color? = nil
    var body: some View {
        HStack(spacing: 18) {
            ZStack {
                Circle().stroke(.primary.opacity(0.10), lineWidth: 12)
                Circle().trim(from: 0, to: min(1, max(0, share)))
                    .stroke(color ?? d.accent, style: StrokeStyle(lineWidth: 12, lineCap: .round)).rotationEffect(.degrees(-90))
                    .animation(.spring(duration: 0.8), value: share)
                Text("\(Int((share * 100).rounded())) %").font(.headline).monospacedDigit()
            }
            .frame(width: 96, height: 96)
            VStack(alignment: .leading, spacing: 4) {
                Text(value).font(.figure(28)).monospacedDigit().lineLimit(1).minimumScaleFactor(0.35)
                    .contentTransition(fine.isEmpty ? .numericText() : .identity)
                if !fine.isEmpty {
                    Text(fine).font(.system(.footnote, design: .monospaced).weight(.semibold)).foregroundStyle(Sia.ok)
                        .fixedSize(horizontal: false, vertical: true)
                }
                Text(text).font(.subheadline).foregroundStyle(.secondary)
            }
            Spacer(minLength: 0)
        }
        .padding(16)
        .siaCard(d)
    }
}

// MARK: - playtime

private struct PlaytimePage: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    var openList: (GameList, String) -> Void
    @State private var slots = 0
    @State private var plan = false

    var body: some View {
        if let st = model.status {
            let pt = st.playtime
            Headline(share: pt.progress, value: pt.eta.isEmpty ? "–" : pt.eta, text: pt.etaSub.isEmpty ? t("k_eta") : pt.etaSub)
            StartStop(running: pt.running, canStart: model.can("playtime_start"), canStop: model.can("playtime_stop"), what: t("sec_playtime"),
                      onStart: { Task { await model.action("playtime_start") } }, onStop: { Task { await model.action("playtime_stop") } })
            if let why = waitText(pt.paused) { Label(why, systemImage: "pause.circle").font(.footnote).foregroundStyle(Sia.warn) }
            if !pt.etaAll.isEmpty {
                DetailCard(title: t("k_eta")) {
                    FactRow(label: t("k_eta_now"), value: "\(pt.eta.isEmpty ? "–" : pt.eta) · \(Int((pt.progress * 100).rounded())) %")
                    FactRow(label: t("k_eta_all"), value: "\(pt.etaAll) · \(Int((pt.progressAll * 100).rounded())) %")
                    Text((t("k_eta_new", pt.coming.formatted()) + "\n" + pt.etaAllSub).trimmingCharacters(in: .whitespacesAndNewlines))
                        .font(.footnote).foregroundStyle(.secondary).fixedSize(horizontal: false, vertical: true)
                }
            }
            if model.ping?.canSettings == true {
                Button { plan = true } label: {
                    Label { VStack(alignment: .leading) { Text(t("play_plan")); Text(t("play_plan_sub")).font(.footnote).foregroundStyle(.secondary) } } icon: { Image(systemName: "slider.horizontal.3") }
                        .frame(maxWidth: .infinity, alignment: .leading)
                }
                .buttonStyle(.bordered)
                .sheet(isPresented: $plan) { PlanView() }
            }
            DetailCard(title: t("sec_library")) {
                CountLinks(items: [(t("k_active"), pt.active, { openList(.playtime, "running") }), (t("k_open"), pt.open, { openList(.playtime, "open") }),
                                   (t("f_done"), pt.done, { openList(.playtime, "done") }), (t("f_all"), pt.total, { openList(.playtime, "all") })])
            }
            if model.can("set_playtime_slots") {
                DetailCard(title: t("slots"), trailing: "\(slots)") {
                    Slider(value: Binding(get: { Double(max(1, slots)) }, set: { slots = Int($0.rounded()) }), in: 1...32, step: 1) { editing in
                        if !editing && slots != pt.slots { Task { await model.action("set_playtime_slots", ["value": slots]) } }
                    }
                    .sensoryFeedback(.selection, trigger: slots) { _, _ in model.prefs.haptics }
                }
                .onAppear { slots = pt.slots }
            }
            if let s = model.details?.schedule, let m = s.modes["playtime"] { ScheduleCard(mode: m) }
            if let v = model.details?.invisible { InvisibleCard(state: v) }
            if let cost = model.details?.cost { CostCard(cost: cost) }
            if !st.active.isEmpty {
                DetailCard(title: t("active_title"), trailing: "\(st.active.count)") {}
                GameRows(games: st.active.filter { $0.mode != "achievements" }, toggle: true)
            }
        }
    }
}

/// What the Steam friends see right now, and one button to change it.
private struct InvisibleCard: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    var state: Invisible
    var body: some View {
        DetailCard(title: t("iv_title")) {
            Text(state.text).font(.footnote).foregroundStyle(state.failed ? Sia.warn : Color.soft).fixedSize(horizontal: false, vertical: true)
            if state.skip {
                if model.can("inv_hide") { button("iv_hide", "eye.slash", show: false) }
            } else if state.hidden, model.can("inv_show") { button("iv_show", "eye", show: true) }
        }
    }

    private func button(_ key: String, _ icon: String, show: Bool) -> some View {
        Button { Task { await model.setInvisible(show: show) } } label: { Label(t(key), systemImage: icon).frame(maxWidth: .infinity) }.siaButton(d, tint: d.accent)
    }
}

/// What idling costs in electricity, always as an estimate.
private struct CostCard: View {
    var cost: PowerCost
    var body: some View {
        DetailCard(title: t("d_cost"), trailing: cost.first.map { about($0.cost) } ?? "") {
            ForEach(cost.periods) { p in FactRow(label: t("d_cost_\(p.id)"), value: "\(about(p.cost)) · \(upTo(p.kwh, 2)) kWh") }
            ForEach(notes, id: \.self) { Text($0).font(.footnote).foregroundStyle(.secondary).fixedSize(horizontal: false, vertical: true) }
        }
    }

    private func about(_ v: Double) -> String { "≈ " + fmtMoney(v, cost.currency) }
    /// Without zeros at the end: "60", "0,373".
    private func upTo(_ v: Double, _ digits: Int) -> String { v.formatted(.number.precision(.fractionLength(0...digits))) }
    private var notes: [String] {
        var all = [t("d_cost_estimate", upTo(cost.watts, 1), "\(upTo(cost.price, 4)) \(cost.currency == "EUR" ? "€" : cost.currency)") + (cost.typical ? " " + t("d_cost_typical") : "")]
        if let extra = cost.extraWatts { all.append(t("d_cost_extra", upTo(extra, 1))) }
        all.append(t("d_cost_around", fmtMoney(cost.around, cost.currency)) + (cost.perThousand.map { " " + t("d_cost_thousand", fmtMoney($0, cost.currency)) } ?? ""))
        all.append(cost.since > 0 ? t("d_cost_since", Date(timeIntervalSince1970: Double(cost.since)).formatted(date: .abbreviated, time: .omitted)) : t("d_cost_none"))
        return all
    }
}

private struct ScheduleCard: View {
    var mode: ScheduleInfo.Mode
    var body: some View {
        DetailCard(title: t("d_schedule")) {
            FactRow(label: mode.allowed ? t("d_sched_on") : t("d_sched_off"),
                    value: mode.next > 0 ? t("free_pause_until", fmtWhen(mode.next)) : "", icon: "calendar.badge.clock",
                    color: mode.allowed ? nil : Sia.warn)
        }
    }
}

private struct GameRows: View {
    @Environment(AppModel.self) private var model
    var games: [Game]
    var toggle = false
    var body: some View {
        LazyVStack(spacing: 8) {
            ForEach(games) { g in
                GameRow(game: g, onTap: toggle && model.can("game_toggle") ? { want in Task { await model.toggle(g.appid, want) } } : nil)
            }
        }
    }
}

// MARK: - achievements

private struct AchievementsPage: View {
    @Environment(AppModel.self) private var model
    var openList: (GameList, String) -> Void
    @Environment(\.design) private var d
    @State private var ask = false

    var body: some View {
        if let st = model.status {
            let a = st.achievements
            Headline(share: a.progress, value: a.unlocked.formatted(), text: t("d_of_n", a.total.formatted()), color: Sia.warn)
            StartStop(running: a.running, canStart: model.can("achievements_start"), canStop: model.can("achievements_stop"), what: t("sec_achievements"),
                      onStart: { ask = true }, onStop: { Task { await model.action("achievements_stop") } })
                .alert(t("ach_confirm_title"), isPresented: $ask) {
                    Button(t("ach_confirm_ok"), role: .destructive) { Task { await model.action("achievements_start", ["confirm": true]) } }
                    Button(t("cancel"), role: .cancel) {}
                } message: { Text(t("ach_confirm_text")) }
            if let why = waitText(a.paused) { Label(why, systemImage: "pause.circle").font(.footnote).foregroundStyle(Sia.warn) }
            DetailCard(title: t("sec_library"), trailing: a.eta == "–" ? "" : a.eta) {
                CountLinks(items: [(t("k_active"), a.active, { openList(.achievements, "open") }), (t("k_open"), a.openGames, { openList(.achievements, "open") })])
            }
            if let s = model.details?.stats, s.achGames > 0 {
                DetailCard(title: t("d_stats")) {
                    FactRow(label: t("d_perfect"), value: "\(s.perfect.formatted()) / \(s.achGames.formatted())", icon: "star.fill")
                    FactRow(label: t("d_started"), value: s.started.formatted(), icon: "flag")
                    FactRow(label: t("d_ach_avg"), value: "\(s.achPercent.formatted(.number.precision(.fractionLength(1)))) %", icon: "chart.pie")
                }
            }
            if let p = model.details?.perfect {
                NavigationLink(value: Route.perfect) {
                    HStack(spacing: 10) {
                        VStack(alignment: .leading, spacing: 2) {
                            Text(t("pf_title")).font(.subheadline.weight(.semibold))
                            Text(perfectLine(p)).font(.footnote).foregroundStyle(Color.soft)
                        }
                        Spacer(minLength: 0)
                        Image(systemName: "chevron.right").font(.footnote.weight(.semibold)).foregroundStyle(.tertiary)
                    }
                    .padding(14).contentShape(Rectangle()).siaCard(d, tint: nil)
                }
                .buttonStyle(.plain)
            }
            if let s = model.details?.schedule, let m = s.modes["achievements"] { ScheduleCard(mode: m) }
            if let v = model.details?.invisible { InvisibleCard(state: v) }
            GameRows(games: st.active.filter { $0.mode == "achievements" })
        }
    }
}

// MARK: - free packages

private struct FreePage: View {
    @Environment(AppModel.self) private var model
    var openList: (GameList, String) -> Void

    var body: some View {
        if let st = model.status {
            let f = st.free
            Headline(share: f.total > 0 ? Double(f.claimed) / Double(f.total) : 0, value: f.claimed.formatted(), text: t("k_claimed"), color: Sia.ok)
            StartStop(running: f.running, canStart: model.can("free_start") && f.available, canStop: model.can("free_stop"), what: t("sec_free"),
                      onStart: { Task { await model.action("free_start") } }, onStop: { Task { await model.action("free_stop") } })
            if !f.pauseReason.isEmpty { Label(f.pauseReason, systemImage: "hourglass").font(.footnote).foregroundStyle(Sia.warn) }
            SteamLoginView().id(model.openId)
            if !f.available && f.login.isEmpty { Label(t("free_no_session"), systemImage: "person.crop.circle.badge.exclamationmark").font(.footnote).foregroundStyle(Sia.warn) }
            DetailCard(title: t("tab_lists"), trailing: "\(t("k_session")): \(f.claimedSession)") {
                CountLinks(items: [(t("k_waiting"), f.waiting, { openList(.free, "waiting") }), (t("k_claimed"), f.claimed, { openList(.free, "claimed") }),
                                   (t("f_skipped"), f.skipped, { openList(.free, "skipped") }), (t("f_all"), f.total, { openList(.free, "all") })])
            }
            if let s = model.details?.schedule, let m = s.modes["free"] { ScheduleCard(mode: m) }
        }
    }
}

// MARK: - library

/// A card that only leads to another page.
struct PageLink: View {
    @Environment(\.design) private var d
    var route: Route, title: String, icon: String
    var body: some View {
        NavigationLink(value: route) {
            HStack {
                Label(title, systemImage: icon).font(.headline)
                Spacer()
                Image(systemName: "chevron.right").font(.footnote.weight(.semibold)).foregroundStyle(.tertiary)
            }
            .padding(16).contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .siaCard(d)
    }
}

private struct LibraryPage: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d

    var body: some View {
        let lib = model.status?.library ?? Library()
        if model.ping?.canNews == true { PageLink(route: .news(appid: 0, name: ""), title: t("nw_title"), icon: "newspaper.fill") }
        if model.ping?.canReview == true { PageLink(route: .review(.cover), title: t("rv_button"), icon: "folder.fill") }
        if model.diaryOn { PageLink(route: .diary, title: t("dy_title"), icon: "book.closed.fill") }
        if model.trophiesOn { PageLink(route: .trophies, title: t("tr_title"), icon: "medal.fill") }
        if model.pileOn { PageLink(route: .pile, title: t("pl_title"), icon: "books.vertical.fill") }
        if model.downloadsOn { PageLink(route: .downloads, title: t("dn_title"), icon: "arrow.down.circle.fill") }
        if model.goneOn { PageLink(route: .gone, title: t("go_title"), icon: "cart.badge.minus") }
        if model.addonsOn { PageLink(route: .addons, title: t("ad_title"), icon: "puzzlepiece.extension") }
        if model.launchOn { PageLink(route: .launch, title: t("ln_title"), icon: "terminal.fill") }
        if model.playersOn { PageLink(route: .players, title: t("pn_title"), icon: "person.3.fill") }
        if model.cloudOn { PageLink(route: .cloud, title: t("cf_title"), icon: "cloud.fill") }
        if model.jotterOn { PageLink(route: .jotter, title: t("jo_title"), icon: "square.and.pencil") }
        if model.shopsOn { PageLink(route: .shops, title: t("os_title"), icon: "bag.fill") }
        if model.companionsOn { PageLink(route: .companions, title: t("cp_title"), icon: "play.rectangle.on.rectangle.fill") }
        if model.modsOn { PageLink(route: .mods, title: t("mo_title"), icon: "shippingbox.fill") }
        if model.friendsOn { PageLink(route: .friends, title: t("fc_title"), icon: "person.2.fill") }
        if model.friendAchOn { PageLink(route: .feats, title: t("fa_title"), icon: "trophy.fill") }
        if model.nightOn { PageLink(route: .night, title: t("ng_title"), icon: "calendar") }
        if model.paidOn { PageLink(route: .paid, title: t("pay_title"), icon: "creditcard.fill") }
        if model.wishesOn { PageLink(route: .wishes, title: t("wp_title"), icon: "tag.fill") }
        if model.savesOn { PageLink(route: .saves, title: t("sv_title"), icon: "externaldrive.fill") }
        if model.shotsOn { PageLink(route: .shots, title: t("sh_title"), icon: "photo.on.rectangle.angled") }
        if model.roomOn { PageLink(route: .room, title: t("rm_title"), icon: "internaldrive.fill") }
        if model.levelOn { PageLink(route: .level, title: t("sl_title"), icon: "trophy.circle.fill") }
        if model.buyOn { PageLink(route: .buy, title: t("buy_title"), icon: "cart.fill") }
        if model.checkOn { PageLink(route: .steamcheck, title: t("ck_title"), icon: "stethoscope") }
        if let s = model.details?.stats {
            Headline(share: s.games > 0 ? Double(s.played) / Double(s.games) : 0, value: s.games.formatted(),
                     text: t("d_played_sub", s.played.formatted(), s.unplayed.formatted()))
            DetailCard(title: t("d_buckets")) {
                Chart(s.buckets) { b in
                    BarMark(x: .value("h", b.label), y: .value("n", b.count), width: .ratio(0.7))
                        .foregroundStyle(b.key == "never" ? Sia.muted.opacity(0.6) : d.accent).cornerRadius(5)
                        .annotation(position: .top) { Text(b.count.formatted()).font(.caption2.weight(.semibold)).monospacedDigit() }
                }
                .chartYAxis(.hidden)
                .chartXAxis { AxisMarks { AxisValueLabel() } }
                .frame(height: 170)
                Text(t("d_buckets_unit")).font(.caption).foregroundStyle(.secondary)
            }
            DetailCard(title: t("d_hours")) {
                LiveHours(rank: model.details?.rank, otherwise: s.hours, read: model.details?.read ?? .now, short: true).font(.figure(24))
                FactRow(label: t("d_nonstop"), value: t("d_days_n", Int(s.hours / 24).formatted()), icon: "calendar")
                FactRow(label: t("d_two_weeks"), value: "\(fmtH(s.recentHours)) h", icon: "clock.arrow.circlepath")
                FactRow(label: t("d_avg"), value: "\(fmtH(s.avgHours)) h", icon: "divide")
            }
            if s.priced > 0 {
                DetailCard(title: t("d_value"), trailing: fmtMoney(s.chosen, s.currency)) {
                    FactRow(label: t("d_regular"), value: fmtMoney(s.regular, s.currency), icon: "tag")
                    FactRow(label: t("d_now"), value: fmtMoney(s.currentValue, s.currency), icon: "cart")
                    if let low = s.lowest { FactRow(label: t("d_lowest"), value: fmtMoney(low, s.currency), icon: "arrow.down.to.line") }
                    FactRow(label: t("d_shame"), value: fmtMoney(s.unplayedValue, s.currency), icon: "shippingbox")
                    if let per = s.perHour { FactRow(label: t("d_per_hour"), value: fmtMoney(per, s.currency), icon: "hourglass") }
                    FactRow(label: t("d_at_goal"), value: s.atGoal.formatted(), icon: "checkmark.seal")
                }
            }
            RankedCard(title: t("d_top"), games: s.top) { "\(fmtH($0.hours)) h" }
            RankedCard(title: t("d_closest"), games: s.closest) { fmtMoney($0.perHour ?? 0, s.currency) + "/h" }
            RankedCard(title: t("d_worst"), games: s.worst) { fmtMoney($0.perHour ?? 0, s.currency) + "/h" }
        } else {
            DetailCard(title: t("lib_titles", lib.total)) {
                Text(t("lib_source", lib.source.isEmpty ? "–" : lib.source)).font(.footnote).foregroundStyle(.secondary)
            }
        }
        if model.can("library_reload") {
            Button { Task { await model.action("library_reload"); await model.loadDetails() } } label: {
                Label(lib.loading ? t("lib_loading") : t("reload_library"), systemImage: "arrow.clockwise").frame(maxWidth: .infinity)
            }
            .siaButton(d, tint: d.accent).controlSize(.large).disabled(lib.loading)
        }
    }
}

private struct RankedCard: View {
    @Environment(\.design) private var d
    var title: String
    var games: [RankedGame]
    var value: (RankedGame) -> String
    @State private var all = false
    var body: some View {
        if !games.isEmpty {
            DetailCard(title: title) {
                ForEach(all ? games : Array(games.prefix(5))) { g in
                    NavigationLink(value: Route.game(appid: g.appid, name: g.name)) {
                        HStack(spacing: 10) {
                            if d.covers {
                                GameArt(urls: SteamArt.small(g.appid), name: g.name).frame(width: 74, height: 28)
                                    .clipShape(RoundedRectangle(cornerRadius: 6, style: .continuous))
                            }
                            Text(g.name).lineLimit(1)
                            Spacer(minLength: 8)
                            Text(value(g)).fontWeight(.semibold).monospacedDigit().foregroundStyle(.secondary)
                        }
                        .font(.subheadline).padding(.vertical, 4).contentShape(Rectangle())
                    }
                    .buttonStyle(.plain)
                }
                if games.count > 5 {
                    Button(all ? t("d_less") : t("d_more")) { withAnimation { all.toggle() } }.font(.subheadline.weight(.semibold)).padding(.top, 4)
                }
            }
        }
    }
}

// MARK: - total playtime

/// Total hours with the decimals chosen on the PC, counting every second while the PC idles (v2.4.9).
struct LiveHours: View {
    var rank: RankInfo?
    var otherwise = 0.0
    var read: Date
    /// Small cards show two decimals at most, the list of views three.
    var short = false
    var body: some View {
        let decimals = rank?.decimals ?? 2
        TimelineView(.periodic(from: .now, by: 1)) { tick in
            Text(fmtHours2(rank?.live(since: read, now: tick.date) ?? otherwise, min(short ? 2 : RankDigits.plain, decimals))).monospacedDigit().lineLimit(1).minimumScaleFactor(0.35)
        }
    }
}

/// The PC asks Steam Ladder again; below it what is in the way of newer hours. `onlyLoad`: without the button that has the profile read again.
struct AskLadder: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    var ask: LadderAsk
    var read: Date
    var onlyLoad = false

    var body: some View {
        let busy = model.askingLadder || ask.busy
        TimelineView(.periodic(from: .now, by: 1)) { tick in
            let free = ask.free(since: read, now: tick.date)
            VStack(spacing: 8) {
                if !ask.error.isEmpty, !busy { Text(t("d_ladder_\(ask.error)")).foregroundStyle(Sia.warn).multilineTextAlignment(.center) }
                // the numbers as they are there (PC v4.0.7); the PC of a patron never has the profile read again
                let loads = model.can("ladder_load")
                if loads {
                    Button { Task { await model.askLadder(onlyLoad: true) } } label: {
                        Label(t(busy ? "d_ladder_asking" : "d_ladder_load"), systemImage: "arrow.down.circle").frame(maxWidth: .infinity)
                    }
                    .siaButton(d, tint: d.accent).controlSize(.large).disabled(busy || !free)
                }
                if !onlyLoad, model.can("ladder_ask"), !loads || ask.rereads && !busy {
                    Button { Task { await model.askLadder() } } label: {
                        Label(t(busy ? "d_ladder_asking" : "d_ladder_ask"), systemImage: "arrow.clockwise").frame(maxWidth: .infinity)
                    }
                    .siaButton(d, tint: d.accent).controlSize(.large).disabled(busy || !free)
                }
                if !busy, let line = line(free, tick.date) { Text(line).foregroundStyle(.secondary).multilineTextAlignment(.center) }
                if ask.most > 0 { Text(t("d_ladder_limit", ask.requests.formatted(), ask.most.formatted())).foregroundStyle(.secondary).multilineTextAlignment(.center) }
            }
        }
    }

    private func line(_ free: Bool, _ now: Date) -> String? {
        if !free, ask.wait > 15 { return t("d_ladder_wait", clock(read.addingTimeInterval(Double(ask.wait)))) }
        let fresh = Date(timeIntervalSince1970: Double(ask.freshAt))
        return !onlyLoad && fresh > now ? t("d_ladder_fresh", clock(fresh)) : nil
    }

    private func clock(_ at: Date) -> String { at.formatted(date: .omitted, time: .shortened) }
}

private struct RankPage: View {
    @Environment(AppModel.self) private var model
    @AppStorage("rank_area") private var area = ""
    private var view: String { model.prefs.rankView }

    var body: some View {
        if let details = model.details, let all = details.rank {
            let chosen = view == "paid" ? details.paidRank : view == "known" ? details.knownRank : nil
            let r = chosen ?? all
            if details.paidRank != nil || details.knownRank != nil {
                DetailCard(title: "") {
                    line("all", t("d_rank_all"), all, details.read, on: chosen == nil)
                    if let paid = details.paidRank { line("paid", t("d_rank_paid"), paid, details.read, on: chosen != nil && view == "paid") }
                    if let known = details.knownRank { line("known", t("d_rank_known"), known, details.read, on: chosen != nil && view == "known") }
                    if details.learning > 0 {
                        Text(t("d_rank_learning", details.learning)).font(.footnote).foregroundStyle(.secondary)
                            .fixedSize(horizontal: false, vertical: true)
                    }
                }
            }
            TimelineView(.periodic(from: .now, by: r.beat)) { tick in
                let total = r.live(since: details.read, now: tick.date)
                let exact = r.exact(since: details.read, now: tick.date)
                Headline(share: r.share(at: total), value: exact.big, fine: exact.fine, text: t("d_per_day", Int(r.perDay).formatted()))
            }
            if r.running > 0 { Text(t("d_rank_now", r.running)).font(.footnote).foregroundStyle(.secondary) }
            if !r.steps.isEmpty {
                DetailCard(title: t("d_goals")) {
                    ForEach(r.steps) { s in
                        FactRow(label: s.name.isEmpty ? "\(Int(s.hours).formatted()) h" : "\(s.name) · \(Int(s.hours).formatted()) h",
                                value: s.days.map(left) ?? "–",
                                icon: s.place > 0 ? "person.fill" : "flag", color: s.beyond ? Sia.warn : nil)
                    }
                }
            }
            if let goal = details.party?.newest {
                NavigationLink(value: Route.party) { Text(goal.line).font(.footnote).multilineTextAlignment(.center) }
            }
            let places = details.places
            if !places.own.isEmpty {
                DetailCard(title: "") {
                    ForEach(places.own) { x in
                        FactRow(label: t("d_area_\(x.id)"), value: "#" + x.place.formatted(), icon: "trophy")
                        if let gain = x.gain {
                            Text(climb(gain, since: x.since)).font(.footnote).foregroundStyle(.secondary)
                        }
                    }
                }
            }
            if !places.next.isEmpty {
                let shown = places.of(area)
                DetailCard(title: places.areas.count > 1 ? t("d_places") : t("d_places") + " · " + t("d_area_\(places.area)")) {
                    if places.areas.count > 1 {
                        Picker("", selection: Binding(get: { shown.area }, set: { area = $0 })) {
                            ForEach(LadderPlaces.order.filter { places.areas[$0] != nil }, id: \.self) { Text(t("d_area_\($0)")).tag($0) }
                        }
                        .pickerStyle(.segmented).padding(.vertical, 4)
                    }
                    ForEach(shown.next) { x in
                        FactRow(label: "#" + x.id.formatted(), value: x.days.map { "≈ " + left($0) } ?? "–", icon: "flag")
                    }
                    Text(shown.measured > 0 ? t("d_place_measured", date(shown.measured)) : t("d_place_estimated"))
                        .font(.footnote).foregroundStyle(.secondary).fixedSize(horizontal: false, vertical: true)
                }
            }
            if details.ladderHours != nil || details.ladderAsk != nil || r.steps.contains(where: { $0.place > 0 }) {
                VStack(spacing: 8) {
                    if let known = details.ladderHours {
                        Text(t("d_rank_ladder", fmtWhen(details.ladderAt), fmtHours2(known))).foregroundStyle(.secondary).multilineTextAlignment(.center)
                    }
                    if let ask = details.ladderAsk { AskLadder(ask: ask, read: details.read) }
                    if details.ladderHours != nil, model.ping?.canLadder == true {
                        PageLink(route: .ladder, title: t("d_ladder_all"), icon: "list.number")
                    }
                    Link("steamladder.com", destination: URL(string: "https://steamladder.com/")!)
                }
                .font(.footnote)
            }
        } else if model.ping?.canDetails != false {
            ProgressView().padding(40)
        }
    }

    private func left(_ days: Double) -> String {
        days < 1 ? fmtSpan(Int(days * 86400)) : t("d_days_n", Int(days.rounded(.up)).formatted())
    }

    private func date(_ unix: Int) -> String {
        Date(timeIntervalSince1970: Double(unix)).formatted(date: .abbreviated, time: .omitted)
    }

    private func climb(_ gain: Int, since: Int) -> String {
        gain == 0 ? t("d_place_same", date(since)) : t(gain > 0 ? "d_place_up" : "d_place_down", abs(gain).formatted(), date(since))
    }

    /// One view with its hours; a tap makes the countdown and the goals below about it.
    private func line(_ name: String, _ title: String, _ rank: RankInfo, _ read: Date, on: Bool) -> some View {
        Button { var p = model.prefs; p.rankView = name; model.setPrefs(p) } label: {
            HStack {
                Image(systemName: on ? "checkmark.circle.fill" : "circle").foregroundStyle(on ? AnyShapeStyle(.tint) : AnyShapeStyle(.tertiary))
                Text(title).multilineTextAlignment(.leading)
                Spacer(minLength: 8)
                LiveHours(rank: rank, read: read).fontWeight(.semibold)
            }
            .font(.subheadline).padding(.vertical, 6).contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .accessibilityAddTraits(on ? .isSelected : [])
    }
}

// MARK: - tripwire and events

private struct TripwirePage: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var busy = false

    var body: some View {
        if let w = model.status?.tripwire {
            VStack(spacing: 12) {
                Image(systemName: w.alarm ? "exclamationmark.triangle.fill" : (w.state == "ok" ? "checkmark.shield.fill" : "shield"))
                    .font(.system(size: 54)).foregroundStyle(w.alarm ? Sia.bad : (w.state == "ok" ? Sia.ok : Sia.muted)).symbolRenderingMode(.hierarchical)
                Text(tripwireText(w)).font(.headline).multilineTextAlignment(.center)
                Text(w.wait > 0 ? t("tw_wait_hint", fmtHM(w.wait)) : t("d_tw_hint")).font(.footnote).foregroundStyle(.secondary).multilineTextAlignment(.center)
                HStack(spacing: 10) {
                    if can(w, "tripwire_check") { button("tw_check", "arrow.clockwise", "tripwire_check") }
                    if can(w, "tripwire_fix"), w.cases.filter(\.canFix).count > 1 { button("tw_fix_all", "wrench.and.screwdriver", "tripwire_fix") }
                }
            }
            .padding(20).frame(maxWidth: .infinity).siaCard(d, tint: w.alarm ? Sia.bad : nil)
            ForEach(w.cases) { one($0, w) }
            if w.checked > 0 {
                DetailCard(title: t("d_checked")) {
                    FactRow(label: fmtWhen(w.checked), value: t("d_games_n", w.games), icon: "clock")
                    if can(w, "tripwire_auto") {
                        Toggle(t("tw_auto"), isOn: Binding(get: { w.auto }, set: { on in send("tripwire_auto", ["value": on]) })).font(.subheadline).disabled(busy)
                    }
                    if !w.unknown.isEmpty { Text(t("tw_unknown", w.unknown.joined(separator: ", "))).font(.footnote).foregroundStyle(Color.soft) }
                }
            }
            if !w.fixed.isEmpty {
                DetailCard(title: t("tw_fixed")) { ForEach(Array(w.fixed.enumerated()), id: \.offset) { _, x in repair(x) } }
            }
        }
    }

    /// One game: both clocks, the offset between them, why, and the way out.
    private func one(_ c: TripwireCase, _ w: Tripwire) -> some View {
        DetailCard(title: c.name) {
            FactRow(label: t("tw_count_app"), value: fmtHM(c.app), icon: "app.badge")
            FactRow(label: t("tw_count_steam"), value: fmtHM(c.steam), icon: "cloud")
            FactRow(label: t("tw_offset"), value: (c.missing > 0 ? "−" : c.missing < 0 ? "+" : "") + fmtHM(abs(c.missing)), icon: "arrow.left.and.right", color: c.missing > 0 ? Sia.bad : nil)
            if c.stopped > 0 { FactRow(label: t("tw_since"), value: fmtMoment(c.stopped), icon: "stopwatch") }
            words("tw_why", c.why == "outage" ? t("tw_why_outage", fmtMoment(c.from), fmtMoment(c.to)) : t("tw_why_\(c.why)"))
            if !c.help.isEmpty { words("tw_what", help(c, w)) }
            HStack(spacing: 10) {
                if c.canFix, can(w, "tripwire_fix") {
                    button(c.running ? "tw_fix" : "tw_fix_ended", "arrow.triangle.2.circlepath", "tripwire_fix", ["appid": c.id])
                }
                Spacer(minLength: 0)
                if can(w, "tripwire_ignore") {
                    Menu {
                        Button(t("tw_never"), systemImage: "eye.slash") { send("tripwire_ignore", ["appid": c.id]) }
                    } label: { Image(systemName: "ellipsis.circle").font(.title3).frame(width: 44, height: 44) }
                }
            }
        }
    }

    private func help(_ c: TripwireCase, _ w: Tripwire) -> String {
        switch c.help {
        case "tw_help_gave_up": return t(c.help, "\(c.tries)")
        case "tw_help_tried": return t(c.help, "\(c.tries)", fmtHM(w.wait))
        default: return t(c.help)
        }
    }

    private func words(_ title: String, _ text: String) -> some View {
        VStack(alignment: .leading, spacing: 2) {
            Text(t(title)).font(.footnote.weight(.semibold)).foregroundStyle(Color.soft)
            Text(text).font(.subheadline).fixedSize(horizontal: false, vertical: true)
        }
        .padding(.top, 4)
        .accessibilityElement(children: .combine)
    }

    private func repair(_ x: TripwireRepair) -> some View {
        let what = [x.restart ? t("tw_fixed_restart") : "", x.minutes > 0 ? t("tw_fixed_time", fmtHM(x.minutes)) : ""].filter { !$0.isEmpty }.joined(separator: ", ")
        return HStack(alignment: .firstTextBaseline, spacing: 10) {
            Image(systemName: x.ok ? "checkmark.circle.fill" : "hourglass").foregroundStyle(x.ok ? Sia.ok : Sia.warn).frame(width: 22).accessibilityHidden(true)
            VStack(alignment: .leading, spacing: 2) {
                Text(x.name).font(.subheadline.weight(.semibold))
                Text("\(fmtMoment(x.at)) · \(what) · \(t(x.ok ? "tw_fixed_ok" : "tw_fixed_wait"))").font(.footnote).foregroundStyle(Color.soft)
            }
        }
        .padding(.vertical, 4)
        .accessibilityElement(children: .combine)
    }

    private func can(_ w: Tripwire, _ action: String) -> Bool { w.actions.contains(action) && model.status?.me?.may(action) != false }

    private func button(_ title: String, _ icon: String, _ action: String, _ body: JSON = [:]) -> some View {
        Button { send(action, body) } label: { Label(t(title), systemImage: icon).lineLimit(1).minimumScaleFactor(0.8) }
            .siaButton(d).disabled(busy)
    }

    private func send(_ action: String, _ body: JSON = [:]) {
        busy = true
        Task { await model.action(action, body); busy = false }
    }
}

func cardState(_ g: TradingCards.Entry) -> String {
    if g.state == "warming", let warm = g.warm { return t("cards_state_warm", fmtHM(warm)) }
    if g.state == "running", let next = g.next { return next > 0 ? t("cards_state_next", fmtHM(next)) : t("cards_state_soon") }
    return t(g.state == "waiting" ? "cards_state_wait" : "st_running")
}

/// The line on the first page.
func cardLine(_ c: TradingCards) -> String {
    if c.stopping { return t("cards_stopping") }
    if c.on, c.paused { return t("cards_sum_paused") }
    if c.on, let now = c.now { return "\(now.name): \(cardState(now))" }
    return c.drops > 0 ? t("cards_sum", c.count.formatted(), c.drops.formatted()) : t("cards_title")
}

/// What the card watch of the PC says: when it looked, when it looks again, what it found and why it waits.
func watchLines(_ w: TradingCards.Watch) -> [String] {
    guard w.on else { return [t("cw_off")] }
    var out: [String] = [], times: [String] = []
    if w.at > 0 { times.append(t("cw_checked", fmtMoment(w.at))) }
    if w.next > 0 { times.append(t("cw_next", fmtMoment(w.next))) }
    out.append(times.isEmpty ? t("cw_soon") : times.joined(separator: " · "))
    if w.games > 0 { out.append(t("cards_sum", w.games.formatted(), w.drops.formatted())) } else if w.at > 0, w.why != "stopped" { out.append(t(w.onlyNew ? "cw_none_new" : "cards_none")) }
    if ["play", "schedule", "refund", "few", "stopped"].contains(w.why) { out.append(t("cw_why_\(w.why)", w.least.formatted())) }
    return out
}

/// Every open trading card in one sweep (PC v3.0.4): what is left, when the next one comes and which have arrived.
private struct CardsPage: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var busy = false
    @State private var since = Int(Date.now.timeIntervalSince1970)

    var body: some View {
        if let c = model.details?.cards {
            VStack(spacing: 12) {
                if !c.games.isEmpty { Text(t("cards_sum", c.count.formatted(), c.drops.formatted())).font(.headline).multilineTextAlignment(.center) }
                if c.on, let minutes = c.minutes { Text(t("cards_sum_time", fmtHM(minutes))) }
                if c.arrived > 0 { Text(t("cards_sum_now", c.arrived.formatted())) }
                if c.on, c.paused { quiet("cards_sum_paused") }
                if c.stopping { quiet("cards_stopping") } else if c.loading { quiet("cards_loading") } else if !c.error.isEmpty {
                    Text(c.error).foregroundStyle(Sia.warn).multilineTextAlignment(.center)
                }
                if !c.ready {
                    Text(t("cards_login")).foregroundStyle(Sia.warn).multilineTextAlignment(.center)
                } else if c.loaded, c.games.isEmpty, !c.on, !c.loading { quiet("cards_none") }
                if c.on {
                    if model.can("cards_stop"), !c.stopping { button("cards_stop", "stop.fill", "cards_stop") }
                } else if c.ready {
                    if model.can("cards_start") { button("cards_title", "play.fill", "cards_start") }
                    if model.can("cards_load"), !c.loading { button("term_reload", "arrow.clockwise", "cards_load") }
                }
                if c.hold, c.on || c.ready { quiet("cards_hold_note") }
            }
            .padding(20).frame(maxWidth: .infinity).siaCard(d, tint: nil)
            .task { await model.followCards() }
            if let watch = c.watch {
                DetailCard(title: t("cw_title")) {
                    ForEach(Array(watchLines(watch).enumerated()), id: \.offset) { _, line in Text(line).font(.footnote).foregroundStyle(Color.soft) }
                }
            }
            if !c.games.isEmpty {
                DetailCard(title: t("cards_col_drops")) {
                    ForEach(c.games) { g in
                        VStack(alignment: .leading, spacing: 2) {
                            FactRow(label: g.name, value: g.drops.formatted())
                            if c.on { Text(cardState(g)).font(.footnote).foregroundStyle(g.state == "waiting" ? Color.soft : d.accent) }
                        }
                        .accessibilityElement(children: .combine)
                    }
                }
            }
            DetailCard(title: t("cards_came")) {
                if c.came.isEmpty { Text(t("cards_came_none")).foregroundStyle(Color.soft) }
                ForEach(Array(c.came.enumerated()), id: \.offset) { _, x in
                    VStack(alignment: .leading, spacing: 2) {
                        FactRow(label: x.card.isEmpty ? x.name : x.card, value: fmtMoment(x.at), color: x.at >= since ? d.accent : nil)
                        if !x.card.isEmpty { Text(x.name).font(.footnote).foregroundStyle(Color.soft) }
                    }
                    .accessibilityElement(children: .combine)
                }
            }
            if model.buyOn { PageLink(route: .buy, title: t("buy_title"), icon: "cart.fill") }
            Text(t("cards_hint")).font(.footnote).foregroundStyle(.secondary).multilineTextAlignment(.center)
        }
    }

    private func quiet(_ key: String) -> some View { Text(t(key)).font(.footnote).foregroundStyle(.secondary).multilineTextAlignment(.center) }

    private func button(_ title: String, _ icon: String, _ action: String) -> some View {
        Button {
            busy = true
            Task { await model.actCards(action); busy = false }
        } label: { Label(t(title), systemImage: icon).frame(maxWidth: .infinity) }
            .siaButton(d, tint: d.accent).controlSize(.large).disabled(busy)
    }
}

/// The line on the first page.
func perfectLine(_ p: PerfectGames) -> String { t("pf_sum", p.count.formatted(), p.open.formatted()) }

func lostWhat(_ g: PerfectGames.Lost) -> String {
    switch g.kind {
    case "new": "\(t("pf_what_new")) (+\((g.total - g.before).formatted()))"
    case "gone": t("pf_what_gone")
    default: t("pf_what_old")
    }
}

/// What becomes of this game.
func lostState(_ p: PerfectGames, _ g: PerfectGames.Lost) -> String {
    let until = p.until(g)
    let state = g.back > 0 ? t("pf_state_back", fmtDay(g.back)) : g.free > 0 ? t("pf_state_free") : until > 0 ? t("pf_state_wait", fmtDay(until)) : t("pf_state_hand")
    return g.muted ? "\(state) · \(t("pf_muted"))" : state
}

/// Games that had 100 % and lost it (PC v3.2.0): what happened, and back to the achievements mode.
private struct PerfectPage: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var ask = false
    @State private var asked: [PerfectGames.Lost] = []

    var body: some View {
        if let p = model.details?.perfect {
            let waiting = p.games.filter(\.waits), busy = p.busy || model.lookingPerfect
            VStack(spacing: 12) {
                if p.good > 0 {
                    Text(perfectLine(p)).font(.headline).multilineTextAlignment(.center)
                    quiet(t("pf_checked", fmtMoment(p.good)))
                } else { quiet(t("pf_never")) }
                if busy { quiet(t("pf_looking")) } else if !p.error.isEmpty {
                    Text(t(p.error == "hidden" ? "pf_hidden" : "pf_net")).foregroundStyle(Sia.warn).multilineTextAlignment(.center)
                }
                if p.good > 0, p.games.isEmpty { quiet(t("pf_none")) }
                if model.can("perfect_again"), waiting.count > 1 { button("\(t("pf_unlock")) (\(waiting.count.formatted()))", "trophy.fill") { asked = waiting; ask = true } }
                if model.can("perfect_look") { button(t("pf_look"), "arrow.clockwise") { Task { await model.lookPerfect() } }.disabled(busy) }
            }
            .padding(20).frame(maxWidth: .infinity).siaCard(d, tint: nil)
            .alert(t("pf_unlock"), isPresented: $ask) {
                Button(t("pf_unlock"), role: .destructive) {
                    // one game by its number; without a number the PC takes every one
                    let extra: JSON = asked.count == 1 ? ["appid": asked[0].id, "confirm": true] : ["confirm": true]
                    Task { await model.actPerfect("perfect_again", extra) }
                }
                Button(t("cancel"), role: .cancel) {}
            } message: { Text(t("pf_ask", asked.count == 1 ? asked[0].name : asked.count.formatted())) }
            ForEach(p.games) { g in
                DetailCard(title: g.name, trailing: "\(g.unlocked.formatted()) / \(g.total.formatted())") {
                    FactRow(label: lostWhat(g), value: fmtDay(g.at))
                    Text(lostState(p, g)).font(.footnote).foregroundStyle(g.back > 0 ? Sia.ok : Color.soft)
                    if g.waits, model.can("perfect_again") { button(t("pf_unlock"), "trophy.fill") { asked = [g]; ask = true } }
                    if g.back == 0, model.can("perfect_mute") {
                        button(t(g.muted ? "pf_unmute" : "pf_mute"), g.muted ? "bell" : "bell.slash") {
                            Task { await model.actPerfect("perfect_mute", ["appid": g.id, "value": !g.muted]) }
                        }
                    }
                }
            }
            quiet(t("pf_hint"))
        }
    }

    private func quiet(_ text: String) -> some View { Text(text).font(.footnote).foregroundStyle(.secondary).multilineTextAlignment(.center) }

    private func button(_ title: String, _ icon: String, _ act: @escaping () -> Void) -> some View {
        Button(action: act) { Label(title, systemImage: icon).frame(maxWidth: .infinity) }.siaButton(d, tint: d.accent).controlSize(.large)
    }
}

private struct EventsPage: View {
    @Environment(AppModel.self) private var model
    var body: some View {
        if let e = model.status?.events {
            if e.total > 0 {
                Headline(share: Double(e.earned) / Double(e.total), value: "\(e.earned) / \(e.total)",
                         text: e.ends > 0 ? t("free_pause_until", fmtWhen(e.ends)) : t("d_events"))
            }
            if e.entries.isEmpty { Text(t("d_ev_none")).font(.subheadline).foregroundStyle(.secondary) } else {
                DetailCard(title: t("d_ev_dates")) {
                    ForEach(e.entries) { x in
                        VStack(alignment: .leading, spacing: 2) {
                            HStack { if x.now { Circle().fill(Sia.ok).frame(width: 7, height: 7) }; Text(x.name).font(.subheadline.weight(.semibold)) }
                            Text("\(fmtWhen(x.start)) – \(fmtWhen(x.end))").font(.footnote).foregroundStyle(.secondary)
                        }
                        .padding(.vertical, 5)
                    }
                }
            }
            if e.checked > 0 { Text("\(t("d_checked")): \(fmtWhen(e.checked))").font(.footnote).foregroundStyle(.secondary) }
        }
    }
}
