import SwiftUI

/// One PC: overview, lists, log and its settings as tabs (Liquid Glass tab bar on iOS 26).
struct RemoteView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @Environment(\.scenePhase) private var phase
    @State private var tab = 0
    @State private var home: [Route] = []
    @State private var lists: [Route] = []
    @Namespace private var zoom

    var body: some View {
        TabView(selection: $tab) {
            page($home) { HomeView(openList: openList) }
                .tabItem { Label(t("tab_home"), systemImage: "gauge.with.dots.needle.67percent") }.tag(0)
                .badge(model.chat?.state.unread ?? 0)
            page($lists) { ListsView() }
                .tabItem { Label(t("tab_lists"), systemImage: "list.bullet.rectangle") }.tag(1)
            page(.constant([])) { LogView() }
                .tabItem { Label(t("tab_log"), systemImage: "terminal") }.tag(2)
            page(.constant([]), always: true) { PCSettingsView() }
                .tabItem { Label(t("tab_settings"), systemImage: "slider.horizontal.3") }.tag(3)
        }
        .siaTabBarMinimize(model.prefs.tabBarMinimize)
        .siaBottomAccessory(model.prefs.statusAccessory && model.status != nil) { StatusAccessory() }
        .sheet(item: Binding(get: { model.board }, set: { if $0 == nil { model.closeBoard() } })) { NetBoard(report: $0) }
        .fullScreenCover(item: Binding(get: { model.armed }, set: { if $0 == nil { model.disarm() } })) { BoomAlarm(armed: $0) }
        .fullScreenCover(isPresented: Binding(get: { model.spared }, set: { model.spared = $0 })) { BoomSpared() }
        .task(id: model.openId) { await poll() }
        .task(id: model.openId) { await model.followChat() }
        .task(id: LogWatch(pc: model.openId, on: tab == 2 && phase == .active, every: model.prefs.logEvery)) {
            if tab == 2 && phase == .active { await model.followLog() }
        }
        .onChange(of: Front(tab: tab, page: home.last), initial: true) { _, now in
            var talk: String?
            if now.tab == 0, case .talk(let id) = now.page { talk = id }
            model.chatting = talk != nil || now.tab == 0 && now.page == .chats
            model.look(talk)
        }
        .onDisappear { model.chatting = false; model.look(nil) }
        .onChange(of: model.wanted, initial: true) { _, route in
            guard let route else { return }
            tab = 0; model.wanted = nil
            if case .talk = route { home = [.chats, route] } else { home = [route] }
        }
        .onChange(of: tab) { _, newTab in
            Haptics.tap(model.prefs)
            if newTab == 1 && model.items.isEmpty { model.openLists() }
            if newTab == 2 { Task { await model.openLog() } }
        }
    }

    /// What the user has in front of the eyes.
    private struct Front: Equatable { var tab: Int, page: Route? }

    /// The log is only asked for while somebody looks at it.
    private struct LogWatch: Equatable { var pc: String?, on: Bool, every: Int }

    /// A number on a card leads to the list with that filter.
    private func openList(_ list: GameList, _ filter: String) {
        model.showList(list, filter)
        lists = []
        tab = 1
    }

    /// Asks the PC every few seconds while the app is in the foreground – like the web remote.
    private func poll() async {
        #if DEBUG
        switch ProcessInfo.processInfo.environment["SIA_TAB"] { // for the pictures of the simulator
        case "log": tab = 2
        case "boom": model.spared = true // v3.0.2
        case "phones", "invite", "options", "options-run": tab = 3
        default: break
        }
        #endif
        let pulse = Pulse()
        while !Task.isCancelled {
            if phase == .active { await pulse.next { await model.refresh() } } else { try? await Task.sleep(for: .seconds(1)) }
            await pulse.rest(max(1, model.prefs.refreshSeconds) * 1000)
        }
    }

    private func page<C: View>(_ path: Binding<[Route]>, always: Bool = false, @ViewBuilder _ content: () -> C) -> some View {
        NavigationStack(path: path) {
            Group { if model.conn == .out && !always { SignedOutView() } else { content() } }
                .frame(maxWidth: .infinity, maxHeight: .infinity) // a narrow page would get a narrow ground
                .navigationDestination(for: Route.self) { route in
                    RoutePage(route: route, openList: openList)
                        .siaZoomTarget(route)
                        .environment(\.zoom, zoom)
                }
                .siaSoftTop()
                .scrollContentBackground(.hidden)
                .background { PageBackdrop() } // the stack paints its own ground over the one of the window
                .navigationTitle(model.openId == Demo.id ? "" : model.current?.name ?? "")
                .navigationBarTitleDisplayMode(.inline)
                .toolbar {
                    if model.prefs.overview {
                        ToolbarItem(placement: .topBarLeading) {
                            Button { model.close() } label: { Image(systemName: "chevron.backward") }
                                .accessibilityLabel(t("pcs_title"))
                        }
                    }
                    ToolbarItem(placement: .principal) { if model.openId != Demo.id { TitleView() } } // the demo banner sits there
                }
                .toolbarBackground(.hidden, for: .navigationBar)
        }
        .environment(\.zoom, zoom)
    }
}

private struct TitleView: View {
    @Environment(AppModel.self) private var model
    var body: some View {
        let color: Color = model.conn == .online ? Sia.ok : (model.conn == .connecting ? Sia.muted : Sia.bad)
        VStack(spacing: 1) {
            HStack(spacing: 6) {
                Circle().fill(color).frame(width: 8, height: 8)
                Text(model.current?.name ?? "").font(.headline).lineLimit(1)
                if model.current?.encrypted == true { Image(systemName: "lock.fill").font(.caption2).foregroundStyle(Sia.ok) }
            }
            if let pc = model.current {
                HStack(spacing: 4) {
                    Text(model.status.map { "\(pc.programLabel) v\($0.version)" } ?? "\(pc.host):\(pc.port)")
                    if let way = model.reach {
                        Text("·")
                        Image(systemName: way.icon).imageScale(.small)
                        Text(way.label)
                    }
                }
                .font(.caption2).foregroundStyle(.secondary).lineLimit(1).minimumScaleFactor(0.8)
            }
        }
    }
}

/// iOS 26: the small bar above the tabs – what runs right now, at a glance.
private struct StatusAccessory: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    var body: some View {
        let pt = model.status?.playtime ?? Playtime()
        HStack(spacing: 10) {
            Image(systemName: pt.running ? "play.circle.fill" : "pause.circle.fill")
                .foregroundStyle(pt.running ? Sia.ok : Sia.muted)
            Text("\(t("k_active")) \(pt.active)/\(pt.slots)").font(.footnote.weight(.semibold)).monospacedDigit()
            Spacer()
            Text(pt.eta.isEmpty ? "–" : pt.eta).font(.footnote).foregroundStyle(.secondary).lineLimit(1)
            Text("\(Int((pt.progress * 100).rounded()))%").font(.footnote.weight(.bold)).monospacedDigit()
        }
        .padding(.horizontal, 16)
    }
}

// MARK: - lists

func filterLabel(_ f: String) -> String {
    switch f {
    case "running": return t("f_running"); case "open": return t("f_open"); case "done": return t("f_done")
    case "checked": return t("f_checked"); case "skipped": return t("f_skipped"); case "waiting": return t("f_waiting")
    case "claimed": return t("f_claimed"); case "cooldown": return t("f_cooldown"); default: return t("f_all")
    }
}

struct ListsView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @Namespace private var ns

    var body: some View {
        ScrollView {
            VStack(spacing: 10) {
                Picker("", selection: Binding(get: { model.list }, set: { model.setList($0) })) {
                    ForEach(GameList.allCases) { Text($0.label).tag($0) }
                }
                .pickerStyle(.segmented)

                ScrollView(.horizontal, showsIndicators: false) {
                    GlassGroup(spacing: 8) {
                        HStack(spacing: 8) {
                            ForEach(model.list.filters, id: \.self) { f in
                                let on = model.filter == f
                                Button { Haptics.tap(model.prefs); model.setFilter(f) } label: {
                                    Text(filterLabel(f)).font(.subheadline.weight(on ? .bold : .regular))
                                        .padding(.horizontal, 14).padding(.vertical, 8)
                                        .foregroundStyle(on ? d.accent : .primary)
                                }
                                .buttonStyle(.plain)
                                .siaCapsule(d, tint: on ? d.accent : nil)
                                .siaGlassID("f-\(f)", in: ns, d)
                            }
                        }
                        .padding(.vertical, 4)
                    }
                }

                HStack {
                    Text(t("list_count", model.total)).foregroundStyle(.secondary)
                    Spacer()
                    if let n = model.status?.hidden, n > 0, model.canHide { NavigationLink(value: Route.hidden) { Text(t("hide_count", n)) } }
                }
                .font(.footnote)

                LazyVStack(spacing: 8) {
                    ForEach(model.items) { g in
                        GameRow(game: g, onTap: model.can("game_toggle") && model.list == .playtime
                                ? { want in Task { await model.toggle(g.appid, want) } } : nil)
                    }
                    if model.listLoading {
                        ProgressView().padding()
                    } else if model.items.count < model.total { // seen = the end is near; the button stays for when the PC did not answer
                        Button(t("load_more")) { model.loadMore() }.siaButton(d).padding().onAppear { if !model.items.isEmpty && !model.listFailed { model.loadMore() } }
                    }
                }
            }
            .padding()
        }
        .siaSwipeContainer()
        .searchable(text: Binding(get: { model.query }, set: { model.setQuery($0) }), prompt: t("search_hint"))
        .refreshable { model.reloadList() }
        .onAppear { if model.items.isEmpty { model.openLists() } }
        .task(id: "\(model.openId ?? "")|\(model.list)|\(model.filter)|\(model.query)") { await Pulse.follow { await model.freshList() } }
    }
}
