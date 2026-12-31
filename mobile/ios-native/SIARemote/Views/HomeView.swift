import SwiftUI

/// The first page of a PC: what runs right now on top, below it one card per part of the PC app.
/// Every card opens its page; the round buttons start and stop without leaving.
struct HomeView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    var openList: (GameList, String) -> Void
    @State private var askAchievements = false

    var body: some View {
        ScrollView {
            VStack(spacing: d.spacing) {
                ConnBanner(conn: model.conn, road: model.roadError)
                if let st = model.status {
                    if model.syncNews { SyncNews().padding(16).siaCard(d, tint: d.accent, radius: max(12, d.radius - 4)) }
                    if let net = st.net, let text = net.card(read: net.report.map { model.isRead($0) } ?? false) { NetCard(net: net, text: text) }
                    if let b = st.boom { BoomNews(boom: b) }
                    if let s = st.sale { SaleCard(sale: s) }
                    Hero(status: st)
                    // v2.0.3: only while the PC is signed out or soon will be; else it waits on the page of Free Packages
                    if st.free.login == "needed" || st.free.login == "running" || st.free.endsIn() > 0 { DetailCard(title: "") { SteamLoginView().id(model.openId) } }
                    // No GlassGroup here: it draws all its glass in one layer on top and would bury the round buttons.
                    cards(st)
                } else {
                    ProgressView().controlSize(.large).padding(.top, 80)
                }
            }
            .padding(.horizontal)
            .padding(.bottom)
            .animation(.spring(duration: 0.4), value: model.conn)
        }
        .siaRehearsalScroll()
        .refreshable { await model.refresh(); await model.loadDetails() }
        .task(id: model.openId) { await model.followDetails() }
        .toolbar {
            if model.voiceOn && model.prefs.voiceButton && model.conn != .out {
                ToolbarItem(placement: .topBarTrailing) {
                    NavigationLink(value: Route.voice) { Image(systemName: "mic.fill") }.accessibilityLabel(t("vo_title"))
                }
            }
        }
        .alert(t("ach_confirm_title"), isPresented: $askAchievements) {
            Button(t("ach_confirm_ok"), role: .destructive) { Task { await model.action("achievements_start", ["confirm": true]) } }
            Button(t("cancel"), role: .cancel) {}
        } message: { Text(t("ach_confirm_text")) }
    }

    private func act(_ name: String) -> () -> Void { { Task { await model.action(name) } } }

    @ViewBuilder private func cards(_ st: Status) -> some View {
        let pt = st.playtime, ach = st.achievements, fr = st.free
        VStack(spacing: d.spacing) {
            Tile(route: .playtime, title: t("sec_playtime"), icon: "clock.fill", running: pt.running, waiting: pt.standby || !pt.paused.isEmpty) {
                HStack(alignment: .lastTextBaseline, spacing: 10) {
                    Text("\(Int((pt.progress * 100).rounded())) %").font(.figure(40)).contentTransition(.numericText())
                    Text(pt.eta.isEmpty ? "" : pt.eta).font(.subheadline.weight(.semibold)).foregroundStyle(Color.soft).lineLimit(1)
                }
                Bar(value: pt.progress, color: d.accent, height: 6)
                Text(waitText(pt.paused) ?? t("d_done_of", pt.done, pt.total)).font(.footnote)
                    .foregroundStyle(pt.paused.isEmpty ? Color.soft : Sia.warn)
            } button: {
                RunButton(running: pt.running, enabled: model.can(pt.running ? "playtime_stop" : "playtime_start"),
                          what: t("sec_playtime"), start: act("playtime_start"), stop: act("playtime_stop"))
            }
            Pair {
                Tile(route: .achievements, title: t("sec_achievements"), icon: "trophy.fill", running: ach.running, waiting: ach.standby || !ach.paused.isEmpty) {
                    Text(ach.unlocked.formatted()).font(.figure(24)).lineLimit(1).minimumScaleFactor(0.6).contentTransition(.numericText())
                    Text(t("d_of_n", ach.total.formatted())).font(.footnote).foregroundStyle(Color.soft)
                } button: {
                    RunButton(running: ach.running, enabled: model.can(ach.running ? "achievements_stop" : "achievements_start"),
                              what: t("sec_achievements"), start: { askAchievements = true }, stop: act("achievements_stop"))
                }
            } second: {
                Tile(route: .free, title: t("sec_free"), icon: "gift.fill", running: fr.running, waiting: !fr.pauseReason.isEmpty) {
                    Text(fr.claimed.formatted()).font(.figure(24)).lineLimit(1).minimumScaleFactor(0.6).contentTransition(.numericText())
                    Text("\(t("k_waiting")): \(fr.waiting)").font(.footnote).foregroundStyle(Color.soft)
                } button: {
                    RunButton(running: fr.running, enabled: model.can(fr.running ? "free_stop" : "free_start") && (fr.running || fr.available),
                              what: t("sec_free"), start: act("free_start"), stop: act("free_stop"))
                }
            }
            Pair {
                Tile(route: .library, title: t("sec_library"), icon: "books.vertical.fill") {
                    Text(st.library.total.formatted()).font(.figure(24)).lineLimit(1).minimumScaleFactor(0.6)
                    if let s = model.details?.stats { Spark(buckets: s.buckets).frame(height: 30) } else {
                        Text(st.library.loading ? t("lib_loading") : t("d_games")).font(.footnote).foregroundStyle(Color.soft)
                    }
                }
            } second: {
                Tile(route: .rank, title: t("d_hours"), icon: "flag.checkered") {
                    if let r = model.details?.rank {
                        LiveHours(rank: r, read: model.details?.read ?? .now, short: true).font(.figure(24))
                        if let next = r.steps.first {
                            Bar(value: r.share, color: d.accent, height: 6)
                            Text("→ \(Int(next.hours).formatted()) h").font(.footnote).foregroundStyle(Color.soft)
                        }
                    } else {
                        Text("–").font(.figure(24)).foregroundStyle(Color.soft)
                    }
                }
            }
            if let goal = model.freshGoal { // until the person has seen the picture on this phone
                Strip(route: .party, icon: "flag.checkered", color: d.accent, title: t("pty_title", goal.title), text: t("pty_show"))
            }
            if let year = model.details?.review, year > 0, model.ping?.canReview == true { // only around New Year
                Strip(route: .review(.cover), icon: "folder.fill", color: d.accent, title: t("rv_title", String(year)), text: t("rv_button"))
            }
            if let w = st.tripwire, w.state != "off" {
                Strip(route: .tripwire, icon: w.alarm ? "exclamationmark.triangle.fill" : "checkmark.shield.fill",
                      color: w.alarm ? Sia.bad : Sia.ok, title: t("d_tripwire"), text: tripwireText(w))
            }
            if let e = st.events, e.mode != "off" {
                Strip(route: .events, icon: "calendar", color: d.accent, title: t("d_events"), text: eventText(e))
            }
            if let c = model.details?.cards {
                Strip(route: .cards, icon: "rectangle.stack.fill", color: d.accent, title: t("cards_open"), text: cardLine(c))
            }
            if let p = model.details?.perfect, p.open > 0 { // only when a game has lost its 100 %
                Strip(route: .perfect, icon: "trophy.fill", color: Sia.warn, title: t("pf_title"), text: perfectLine(p))
            }
            if model.chatOn || model.chat?.state.chats.isEmpty == false {
                let unread = model.chat?.state.unread ?? 0
                Strip(route: .chats, icon: unread > 0 ? "message.badge.filled.fill" : "message.fill", color: unread > 0 ? Sia.bad : d.accent, title: t("ch_title"),
                      text: unread > 1 ? t("ch_note_many", unread) : t(unread == 1 ? "ch_note_one" : "ch_hint"))
            }
            PingCard()
            if let b = st.boom { BoomDoor(boom: b) }
        }
    }
}

func tripwireText(_ w: Tripwire) -> String {
    switch w.state {
    case "ok": return t("d_tw_ok", w.games)
    case "bad": return w.missing > 0 ? t("tw_missing", fmtHM(w.missing)) : t("d_tw_bad")
    case "no_key": return t("d_tw_no_key")
    case "error": return t("d_tw_error")
    case "wait": return t("d_tw_wait")
    case "off": return t("d_tw_off")
    default: return t("d_tw_idle")
    }
}

func eventText(_ e: SteamEvents) -> String {
    if e.total > 0 { return t("d_ev_items", e.earned, e.total) }
    if let now = e.entries.first(where: \.now) { return now.name }
    return t("d_ev_none")
}

/// Two small cards side by side, below each other with very large text.
private struct Pair<A: View, B: View>: View {
    @Environment(\.design) private var d
    @Environment(\.dynamicTypeSize) private var size
    @ViewBuilder var first: A
    @ViewBuilder var second: B
    var body: some View {
        if size.isAccessibilitySize {
            first; second
        } else {
            HStack(spacing: d.spacing) { first; second }.fixedSize(horizontal: false, vertical: true)
        }
    }
}

/// What runs right now: a number, what it means, and the covers filling up with colour.
private struct Hero: View {
    @Environment(\.design) private var d
    var status: Status
    @ScaledMetric(relativeTo: .largeTitle) private var size = 64.0

    var body: some View {
        let count = status.active.count
        VStack(alignment: .leading, spacing: 2) {
            HStack(alignment: .lastTextBaseline, spacing: 12) {
                Text("\(count)").font(.figure(min(size, 96))).contentTransition(.numericText()).foregroundStyle(count > 0 ? .primary : .secondary)
                VStack(alignment: .leading, spacing: 1) {
                    Text(t("active_title")).font(.headline)
                    Text(count > 0 ? t("d_rate", status.playtime.active) : t("nothing_running")).font(.footnote).foregroundStyle(Color.soft)
                }
            }
            if !status.active.isEmpty {
                ScrollView(.horizontal, showsIndicators: false) {
                    LazyHStack(spacing: 10) {
                        ForEach(status.active) { g in
                            NavigationLink(value: g.route) { FillCover(game: g) }
                                .buttonStyle(.plain)
                                .siaZoomSource(g.route)
                                .scrollTransition(.interactive, axis: .horizontal) { v, phase in
                                    v.scaleEffect(phase.isIdentity ? 1 : 0.92).opacity(phase.isIdentity ? 1 : 0.7)
                                }
                        }
                    }
                    .scrollTargetLayout()
                    .padding(.horizontal)
                }
                .scrollTargetBehavior(.viewAligned)
                .frame(height: 156)
                .padding(.horizontal, -16)
                .padding(.vertical, 8)
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }
}

/// A card that opens a page. The button lies on top of it, so both can be hit safely.
private struct Tile<Content: View, Control: View>: View {
    @Environment(\.design) private var d
    var route: Route
    var title: String
    var icon: String
    var running = false
    var waiting = false
    @ViewBuilder var content: Content
    @ViewBuilder var button: Control

    var body: some View {
        let color = stateColor(running: running, standby: waiting && running)
        NavigationLink(value: route) {
            VStack(alignment: .leading, spacing: 8) {
                Image(systemName: icon).font(.title3.weight(.semibold)).foregroundStyle(running ? Color.primary : d.accent)
                    .symbolEffect(.pulse, isActive: running && !waiting)
                    .frame(height: 34, alignment: .leading)
                Text(title).font(.subheadline.weight(.semibold)).lineLimit(2).minimumScaleFactor(0.75).multilineTextAlignment(.leading)
                content
                Spacer(minLength: 0)
            }
            .padding(16)
            .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .leading)
            .contentShape(Rectangle())
            .siaCard(d, tint: running ? color : nil)
        }
        .buttonStyle(.plain)
        .siaZoomSource(route)
        .overlay(alignment: .topTrailing) { button.padding(10) }
    }
}

extension Tile where Control == EmptyView {
    init(route: Route, title: String, icon: String, @ViewBuilder content: () -> Content) {
        self.init(route: route, title: title, icon: icon, running: false, waiting: false, content: content) { EmptyView() }
    }
}

/// A slim card for something that only speaks up now and then.
private struct Strip: View {
    @Environment(\.design) private var d
    var route: Route, icon: String, color: Color, title: String, text: String
    var body: some View {
        NavigationLink(value: route) {
            HStack(spacing: 12) {
                Image(systemName: icon).font(.title3).foregroundStyle(color).frame(width: 30)
                VStack(alignment: .leading, spacing: 2) {
                    Text(title).font(.subheadline.weight(.semibold))
                    Text(text).font(.footnote).foregroundStyle(Color.soft).multilineTextAlignment(.leading).fixedSize(horizontal: false, vertical: true)
                }
                Spacer(minLength: 0)
                Image(systemName: "chevron.right").font(.footnote.weight(.semibold)).foregroundStyle(.tertiary)
            }
            .padding(14).contentShape(Rectangle())
            .siaCard(d, radius: max(12, d.radius - 4))
        }
        .buttonStyle(.plain)
        .siaZoomSource(route)
    }
}

/// The playtime distribution as tiny bars without words.
private struct Spark: View {
    @Environment(\.design) private var d
    var buckets: [HourBucket]
    var body: some View {
        let peak = max(1, buckets.map(\.count).max() ?? 1)
        GeometryReader { geo in
            HStack(alignment: .bottom, spacing: 3) {
                ForEach(buckets) { b in
                    RoundedRectangle(cornerRadius: 2).fill(b.key == "never" ? Sia.muted.opacity(0.5) : d.accent)
                        .frame(height: max(2, geo.size.height * Double(b.count) / Double(peak)))
                }
            }
            .frame(maxHeight: .infinity, alignment: .bottom)
        }
        .accessibilityHidden(true)
    }
}
