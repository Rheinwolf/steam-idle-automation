import SwiftUI

/// One PC: overview, lists, log and its settings as tabs (Liquid Glass tab bar on iOS 26).
struct RemoteView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @Environment(\.scenePhase) private var phase
    @State private var tab = 0

    var body: some View {
        TabView(selection: $tab) {
            page { OverviewView() }
                .tabItem { Label(t("tab_home"), systemImage: "gauge.with.dots.needle.67percent") }.tag(0)
            page { ListsView() }
                .tabItem { Label(t("tab_lists"), systemImage: "list.bullet.rectangle") }.tag(1)
            page { LogView() }
                .tabItem { Label(t("tab_log"), systemImage: "terminal") }.tag(2)
            page { PCSettingsView() }
                .tabItem { Label(t("tab_settings"), systemImage: "slider.horizontal.3") }.tag(3)
        }
        .siaTabBarMinimize(model.prefs.tabBarMinimize)
        .siaBottomAccessory(model.prefs.statusAccessory && model.status != nil) { StatusAccessory() }
        .task(id: model.openId) { await poll() }
        .onChange(of: tab) { _, newTab in
            Haptics.tap(model.prefs)
            if newTab == 1 { model.reloadList() }
            if newTab == 2 { Task { await model.loadLog() } }
        }
    }

    /// Asks the PC every few seconds while the app is in the foreground – like the web remote.
    private func poll() async {
        while !Task.isCancelled {
            if phase == .active {
                await model.refresh()
                if tab == 2 { await model.loadLog() }
            }
            try? await Task.sleep(for: .seconds(max(1, model.prefs.refreshSeconds)))
        }
    }

    private func page<C: View>(@ViewBuilder _ content: () -> C) -> some View {
        NavigationStack {
            content()
                .scrollContentBackground(.hidden)
                .background(Color.clear)
                .navigationTitle(model.current?.name ?? "")
                .navigationBarTitleDisplayMode(.inline)
                .toolbar {
                    ToolbarItem(placement: .topBarLeading) {
                        Button { model.close() } label: { Image(systemName: "chevron.backward") }
                            .accessibilityLabel(t("pcs_title"))
                    }
                    ToolbarItem(placement: .principal) { TitleView() }
                }
                .toolbarBackground(.hidden, for: .navigationBar)
        }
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
                Text(model.status.map { "\(pc.programLabel) v\($0.version)" } ?? "\(pc.host):\(pc.port)")
                    .font(.caption2).foregroundStyle(.secondary)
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

// MARK: - overview

struct OverviewView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var askAchievements = false
    @Namespace private var ns

    var body: some View {
        ScrollView {
            VStack(spacing: d.spacing) {
                ConnBanner(conn: model.conn)
                if let st = model.status {
                    GlassGroup { cards(st) }
                    active(st)
                } else {
                    ProgressView().controlSize(.large).padding(.top, 80)
                }
            }
            .padding()
            .animation(.spring(duration: 0.4), value: model.conn)
        }
        .refreshable { await model.refresh() }
        .alert(t("ach_confirm_title"), isPresented: $askAchievements) {
            Button(t("ach_confirm_ok"), role: .destructive) { Task { await model.action("achievements_start", ["confirm": true]) } }
            Button(t("cancel"), role: .cancel) {}
        } message: { Text(t("ach_confirm_text")) }
    }

    @ViewBuilder private func cards(_ st: Status) -> some View {
        let pt = st.playtime, ach = st.achievements, fr = st.free, lib = st.library
        VStack(spacing: d.spacing) {
            SectionCard(title: t("sec_playtime"), icon: "clock.fill", running: pt.running, standby: pt.standby) {
                KpiRow(items: [(t("k_active"), "\(pt.active) / \(pt.slots)"), (t("k_open"), "\(pt.open)"),
                               (pt.etaSub.isEmpty ? t("k_eta") : pt.etaSub, pt.eta.isEmpty ? "–" : pt.eta)])
                ProgressView2(value: pt.progress, caption: t("progress_done", Int((pt.progress * 100).rounded()), pt.done, pt.total))
                StartStop(running: pt.running, canStart: model.can("playtime_start"), canStop: model.can("playtime_stop"),
                          what: t("sec_playtime"),
                          onStart: { Task { await model.action("playtime_start") } },
                          onStop: { Task { await model.action("playtime_stop") } })
            }
            .siaGlassID("playtime", in: ns, d)

            SectionCard(title: t("sec_achievements"), icon: "trophy.fill", running: ach.running, standby: ach.standby) {
                KpiRow(items: [(t("k_active"), "\(ach.active) / \(ach.slots)"), (t("k_open"), "\(ach.openGames)"),
                               (ach.etaSub.isEmpty ? t("k_eta") : ach.etaSub, ach.eta.isEmpty ? "–" : ach.eta)])
                ProgressView2(value: ach.progress, caption: t("ach_progress", ach.unlocked, ach.total), color: Sia.warn)
                StartStop(running: ach.running, canStart: model.can("achievements_start"), canStop: model.can("achievements_stop"),
                          what: t("sec_achievements"),
                          onStart: { askAchievements = true },
                          onStop: { Task { await model.action("achievements_stop") } })
            }
            .siaGlassID("achievements", in: ns, d)

            SectionCard(title: t("sec_free"), icon: "gift.fill", running: fr.running, standby: !fr.pauseReason.isEmpty) {
                KpiRow(items: [(t("k_waiting"), "\(fr.waiting)"), (t("k_claimed"), "\(fr.claimed)"), (t("k_session"), "\(fr.claimedSession)")])
                if !fr.pauseReason.isEmpty {
                    Label(fr.pauseReason + (fr.pauseUntil.map { " · " + t("free_pause_until", clock($0)) } ?? ""),
                          systemImage: "hourglass").font(.footnote).foregroundStyle(Sia.warn)
                }
                if !fr.available { Label(t("free_no_session"), systemImage: "person.crop.circle.badge.exclamationmark").font(.footnote).foregroundStyle(Sia.warn) }
                SteamLoginView().id(model.openId)
                StartStop(running: fr.running, canStart: model.can("free_start") && fr.available, canStop: model.can("free_stop"),
                          what: t("sec_free"),
                          onStart: { Task { await model.action("free_start") } },
                          onStop: { Task { await model.action("free_stop") } })
            }
            .siaGlassID("free", in: ns, d)

            SectionCard(title: t("sec_library"), icon: "books.vertical.fill",
                        tag: lib.loading ? t("lib_loading") : t("lib_titles", lib.total)) {
                Text(t("lib_source", lib.source.isEmpty ? "–" : lib.source)).font(.footnote).foregroundStyle(.secondary)
                if model.can("library_reload") {
                    Button { Task { await model.action("library_reload") } } label: {
                        Label(t("reload_library"), systemImage: "arrow.clockwise").frame(maxWidth: .infinity)
                    }
                    .siaButton(d, tint: d.accent).disabled(lib.loading)
                }
            }
            .siaGlassID("library", in: ns, d)
        }
    }

    @ViewBuilder private func active(_ st: Status) -> some View {
        HStack {
            Text("\(t("active_title")) (\(st.active.count))").font(.title3.weight(.bold))
            Spacer()
        }
        .padding(.top, 6)
        if st.active.isEmpty {
            Text(t("nothing_running")).font(.footnote).foregroundStyle(.secondary).frame(maxWidth: .infinity, alignment: .leading)
        }
        LazyVStack(spacing: 8) {
            ForEach(st.active) { g in
                GameRow(game: g, onTap: model.can("game_toggle") && g.mode != "achievements"
                        ? { Task { await model.action("game_toggle", ["appid": g.appid]) } } : nil)
            }
        }
    }

    private func clock(_ unix: Int) -> String {
        let f = DateFormatter(); f.dateFormat = "HH:mm"
        return f.string(from: Date(timeIntervalSince1970: TimeInterval(unix)))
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

                Text(t("list_count", model.total)).font(.footnote).foregroundStyle(.secondary)
                    .frame(maxWidth: .infinity, alignment: .leading)

                LazyVStack(spacing: 8) {
                    ForEach(model.items) { g in
                        GameRow(game: g, onTap: model.can("game_toggle") && model.list == .playtime
                                ? { Task { await model.action("game_toggle", ["appid": g.appid]) } } : nil)
                    }
                    if model.listLoading {
                        ProgressView().padding()
                    } else if model.items.count < model.total {
                        Button(t("load_more")) { model.loadMore() }.siaButton(d).padding()
                    }
                }
            }
            .padding()
        }
        .searchable(text: Binding(get: { model.query }, set: { model.setQuery($0) }), prompt: t("search_hint"))
        .refreshable { model.reloadList() }
        .onAppear { if model.items.isEmpty { model.reloadList() } }
    }
}

// MARK: - log

struct LogView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d

    var body: some View {
        ScrollView {
            if model.log.isEmpty {
                Text(t("log_empty")).foregroundStyle(.secondary).padding(.top, 80)
            } else {
                LazyVStack(alignment: .leading, spacing: 3) {
                    ForEach(Array(model.log.enumerated()), id: \.offset) { _, line in
                        let up = line.uppercased()
                        Text(line)
                            .font(.system(size: model.prefs.logFontSize, design: .monospaced))
                            .foregroundStyle(up.contains("ERROR") || up.contains("FEHLER") ? Sia.bad : (up.contains("WARN") ? Sia.warn : .primary))
                            .textSelection(.enabled)
                    }
                }
                .padding(14)
                .frame(maxWidth: .infinity, alignment: .leading)
                .siaCard(d)
                .padding()
            }
        }
        .refreshable { await model.loadLog() }
    }
}
