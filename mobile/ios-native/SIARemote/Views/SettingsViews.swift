import SwiftUI
import UserNotifications

/// "Name (recommended)" for the default choice – nothing is forced, the default is only marked.
func rec(_ label: String, _ isDefault: Bool) -> String { isDefault ? "\(label) \(t("ios_recommended"))" : label }

/// Settings of the open PC: parallel games, notifications, offline alarm, about, forget.
struct PCSettingsView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var slots: Double?
    @State private var askForget = false
    @State private var appSettings = false
    @State private var pairing = false
    @State private var testing = false
    @State private var fleet = false
    @State private var options = false
    @State private var chat = false
    @State private var blocked = false
    @Environment(\.scenePhase) private var phase

    var body: some View {
        if let pc = model.current {
            Form {
                if let st = model.status, model.can("set_playtime_slots") {
                    Section(t("slots")) {
                        let v = slots ?? Double(min(32, max(1, st.playtime.slots)))
                        HStack {
                            Slider(value: Binding(get: { v }, set: { slots = $0 }), in: 1...32, step: 1) { editing in
                                if !editing, let s = slots {
                                    Task { await model.action("set_playtime_slots", ["value": Int(s)]); slots = nil }
                                }
                            }
                            Text("\(Int(v))").monospacedDigit().frame(width: 32)
                        }
                    }
                    .listRowBackground(rowBackground)
                }
                if model.syncNews { Section { SyncNews() }.listRowBackground(rowBackground) }
                Section {
                    Toggle(t("push_own_ios"), isOn: Binding(get: { pc.notify }, set: { on in Task { await model.setNotify(pc.id, on) } }))
                    if pc.notify {
                        if blocked {
                            Text(t("notify_blocked_ios")).font(.callout).foregroundStyle(Sia.warn)
                            if let url = URL(string: UIApplication.openNotificationSettingsURLString) { Link(t("allow"), destination: url) }
                        }
                        if model.push?.enabled == true { Text(t("push_double")).font(.callout).foregroundStyle(Sia.warn) }
                        if model.ping?.canNotifyTest == true {
                            Button { testing = true; Task { await model.testNotify(); testing = false } } label: { Label(t("push_test"), systemImage: "bell.badge") }
                                .disabled(testing)
                        }
                    }
                } header: { Text(t("notifications")) } footer: { Text(t("nt_direct")) }
                .listRowBackground(rowBackground)
                .task(id: model.openId) { if model.ping?.canPush == true { await model.loadPush() } }
                .task(id: "\(pc.notify) \(phase)") { blocked = await UNUserNotificationCenter.current().notificationSettings().authorizationStatus == .denied } // also back from Settings

                if pc.notify {
                    Section(t("nt_what")) {
                        kind("nt_free", \.notifyFreeClaimed)
                        kind("nt_game", \.notifyGameFinished)
                        kind("nt_done", \.notifyModuleFinished)
                        kind("nt_stopped", \.notifyStopped)
                        kind("nt_standby", \.notifyStandby)
                        kind("nt_started", \.notifyStarted)
                        kind("nt_news", \.notifyNews)
                        kind("nt_version", \.notifyVersion)
                        Text("\(t("nt_version_hint")) \(t("nt_version_ios"))").font(.callout).foregroundStyle(.secondary)
                        Toggle(t("offline_alarm_text"), isOn: Binding(get: { pc.offlineAlarm }, set: { model.setOfflineAlarm(pc.id, on: $0) }))
                        if pc.offlineAlarm {
                            Picker(t("offline_after"), selection: Binding(get: { [15, 30, 60, 120, 240].contains(pc.offlineMinutes) ? pc.offlineMinutes : 30 },
                                                                         set: { model.setOfflineAlarm(pc.id, minutes: $0) })) {
                                ForEach([15, 30, 60, 120, 240], id: \.self) { Text(rec(t("minutes_n", $0), $0 == 30)).tag($0) }
                            }
                        }
                    }
                    .listRowBackground(rowBackground)
                    if let at = model.push?.whenTo, model.can("notify_when") { WhenSection(at: at).listRowBackground(rowBackground)
                        if !at.versions.isEmpty, model.prefs.notifyVersion { VersionWhenSection(at: at).listRowBackground(rowBackground) }
                    }
                }

                if let me = model.status?.me {
                    Section {
                        LabeledContent(t("fleet_mine"), value: t("fleet_role_\(me.role)"))
                        if me.admin { Button { fleet = true } label: { Label(t("fleet_title"), systemImage: "ipad.and.iphone") } }
                    } footer: { Text(t("fleet_roles")) }
                    .listRowBackground(rowBackground)
                }

                if model.chatOn {
                    Section { Button { chat = true } label: { Label(t("ch_title"), systemImage: "message") } }.listRowBackground(rowBackground)
                }

                if model.ping?.canPush == true, model.can("push_on") { PushSection().listRowBackground(rowBackground) }

                Section(t("about")) {
                    LabeledContent(t("pc_program"), value: "\(pc.programLabel) v\(model.status?.version ?? pc.version)")
                    LabeledContent(t("pair_host"), value: "\(pc.host):\(pc.port)")
                    Label(pc.encrypted ? "\(t("enc_on")) · \(Pairing.prettyFingerprint(pc.fp, groups: 4))" : t("enc_off"),
                          systemImage: pc.encrypted ? "lock.fill" : "lock.open.trianglebadge.exclamationmark")
                        .foregroundStyle(pc.encrypted ? Sia.ok : Sia.warn)
                    if let way = model.reach { Label(t("via_now", way.label), systemImage: way.icon) }
                    Button { Haptics.tap(model.prefs); model.wanted = .internet } label: { Label(t("net_group"), systemImage: "network") }
                    VersionButton()
                }
                .listRowBackground(rowBackground)

                if !model.prefs.overview { // the overview is switched off: its list lives here
                    Section(t("pcs_title")) {
                        ForEach(model.pcs) { other in
                            Button { Haptics.tap(model.prefs); Task { await model.open(other.id) } } label: {
                                HStack {
                                    VStack(alignment: .leading) {
                                        Text(other.name).foregroundStyle(Color.primary)
                                        Text("\(other.host):\(other.port)").font(.caption).foregroundStyle(.secondary)
                                    }
                                    Spacer()
                                    if other.id == pc.id { Image(systemName: "checkmark") }
                                }
                                .contentShape(Rectangle())
                            }
                            .disabled(other.id == pc.id)
                        }
                        Button { pairing = true } label: { Label(t("add_pc"), systemImage: "plus") }
                    }
                    .listRowBackground(rowBackground)
                }

                Section {
                    Button { appSettings = true } label: { Label(t("settings_title"), systemImage: "paintpalette") }
                    Button(role: .destructive) { askForget = true } label: { Label(t("forget_pc"), systemImage: "trash") }
                }
                .listRowBackground(rowBackground)

                // v3.1.5: at the bottom everything that can be set on the PC, and right above it whether all devices share their settings
                SyncHere()
                if model.ping?.canSettings == true {
                    Section { Button { options = true } label: { Label(t("pcset_title"), systemImage: "slider.horizontal.3") } } footer: { Text(t("pcset_sub")) }
                        .listRowBackground(rowBackground)
                } else if model.ping != nil && pc.encrypted && pc.id != Demo.id {
                    Section(t("pcset_title")) { Text(t("pcset_old")).font(.footnote).foregroundStyle(.secondary) }.listRowBackground(rowBackground)
                }
            }
            .confirmationDialog(t("forget_confirm", pc.name), isPresented: $askForget, titleVisibility: .visible) {
                Button(t("remove"), role: .destructive) { model.forget(pc.id) }
                Button(t("cancel"), role: .cancel) {}
            }
            .sheet(isPresented: $appSettings) { AppSettingsView() }
            .sheet(isPresented: $pairing) { PairView() }
            .sheet(isPresented: $fleet) { FleetView() }
            .sheet(isPresented: $options) { OptionsView() }
            #if DEBUG
            .task { // for the pictures of the simulator
                let tab = ProcessInfo.processInfo.environment["SIA_TAB"]
                if tab == "invite" { await model.loadFleet(); await model.invite(role: "control", minutes: 10, count: 1) }
                try? await Task.sleep(for: .seconds(2)) // a sheet asked for while its tab still slides in never comes
                try? await Task.sleep(for: .seconds(2)) // a sheet asked for while its tab still slides in never comes
                if tab == "invite" || tab == "phones" { fleet = true }
                if tab?.hasPrefix("options") == true { options = true }
            }
            #endif
            .sheet(isPresented: $chat) {
                NavigationStack { ChatSettingsView().toolbar { ToolbarItem(placement: .confirmationAction) { Button(t("ios_done")) { chat = false } } } }
            }
        }
    }

    private var rowBackground: some View { RowBackground() }

    private func kind(_ key: String, _ path: WritableKeyPath<AppPrefs, Bool>) -> some View {
        Toggle(rec(t(key), AppPrefs.recommended[keyPath: path]),
               isOn: Binding(get: { model.prefs[keyPath: path] }, set: { v in var p = model.prefs; p[keyPath: path] = v; model.setPrefs(p) }))
    }
}

/// One by one or combined (v2.9.6). The PC collects, so this counts for all its phones.
struct WhenSection: View {
    @Environment(AppModel.self) private var model
    let at: WhenTo

    var body: some View {
        Section {
            Picker(t("nt_when"), selection: say("way", at.way)) {
                ForEach(["calm", "every", "daily", "each"], id: \.self) { Text(t("nt_way_\($0)")).tag($0) }
            }
            .pickerStyle(.inline).labelsHidden()
            if at.way == "calm" {
                minutes("nt_quiet", "quiet_minutes", at.quiet, [1, 5, 10, 15, 30, 60])
                minutes("nt_max", "max_minutes", at.most, [15, 30, 60, 120, 240])
            }
            if at.way == "every" { minutes("nt_every", "every_minutes", at.every, [15, 30, 60, 120, 240, 480]) }
            if at.way == "daily" {
                Picker(t("nt_hour"), selection: say("hour", at.hour)) { ForEach(0..<24, id: \.self) { Text("\($0):00").tag($0) } }
            }
        } header: { Text(t("nt_when")) } footer: { Text(t("nt_when_hint")) }
    }

    private func say<V: Hashable>(_ key: String, _ now: V) -> Binding<V> {
        Binding(get: { now }, set: { v in Task { await model.action("notify_when", [key: v]); await model.loadPush() } })
    }

    private func minutes(_ title: String, _ key: String, _ now: Int, _ all: [Int]) -> some View {
        Picker(t(title), selection: say(key, now)) {
            ForEach(Array(Set(all + [now])).sorted(), id: \.self) { Text(t("minutes_n", $0)).tag($0) }
        }
    }
}

/// New versions of the program: at once, in a while or once a day (v4.0.2). The PC collects here too.
struct VersionWhenSection: View {
    @Environment(AppModel.self) private var model
    let at: WhenTo

    var body: some View {
        Section(t("nt_version")) {
            Picker(t("nt_version"), selection: say("ver_way", at.versions)) {
                Text(t("nt_ver_pace")).tag("pace")
                Text(t("nt_way_daily")).tag("daily")
                Text(t("nt_way_each")).tag("each")
            }
            .pickerStyle(.inline).labelsHidden()
            if at.versions == "pace" {
                Picker(t("nt_ver_hours"), selection: say("ver_hours", at.versionHours)) {
                    ForEach(Array(Set([1, 3, 6, 12, 24, 48, at.versionHours])).sorted(), id: \.self) { Text(t("hours", $0)).tag($0) }
                }
            }
            if at.versions == "daily" {
                Picker(t("nt_hour"), selection: say("ver_hour", at.versionHour)) { ForEach(0..<24, id: \.self) { Text("\($0):00").tag($0) } }
            }
        }
    }

    private func say<V: Hashable>(_ key: String, _ now: V) -> Binding<V> {
        Binding(get: { now }, set: { v in Task { await model.action("notify_when", [key: v]); await model.loadPush() } })
    }
}

/// Messages that arrive even when this app is closed: the PC sends them through the free app "ntfy" (v1.8.8).
struct PushSection: View {
    @Environment(AppModel.self) private var model
    @Environment(\.openURL) private var openURL
    @State private var busy = false
    @State private var open = false

    var body: some View {
        let p = model.push ?? PushInfo()
        Section {
            DisclosureGroup(t("push_title"), isExpanded: $open) {
                Text(t("nt_other_ios")).font(.callout)
                Toggle(t("push_enable"), isOn: Binding(get: { p.enabled }, set: { run($0 ? "push_on" : "push_off") }))
                    .disabled(busy || model.push == nil)
                if p.enabled {
                    Text([1, 2, 3].map { t("push_step\($0)") }.joined(separator: "\n")).font(.callout)
                    Button { openURL(PushInfo.appStore) } label: { Label(t("push_get"), systemImage: "arrow.down.app") }
                    if p.topic.isEmpty {
                        Label(t("push_plain"), systemImage: "lock.open.trianglebadge.exclamationmark").foregroundStyle(Sia.warn)
                    } else {
                        VStack(alignment: .leading, spacing: 4) {
                            Text(t("push_topic")).font(.caption).foregroundStyle(.secondary)
                            Text(p.topic).font(.body.monospaced().bold()).textSelection(.enabled)
                            if p.server != PushInfo.defaultServer { Text(p.server).font(.callout).textSelection(.enabled) }
                        }
                        Button {
                            UIPasteboard.general.string = p.topic
                            model.show(t("push_copied"))
                        } label: { Label(t("push_copy"), systemImage: "doc.on.doc") }
                    }
                    Button { run("push_test") } label: { Label(t("push_test"), systemImage: "paperplane") }.disabled(busy)
                    if !p.state.isEmpty { Text(p.state).font(.callout).foregroundStyle(p.error.isEmpty ? Color.secondary : Sia.bad) }
                }
                Text(t("push_hint")).font(.footnote).foregroundStyle(.secondary)
            }
        }
    }

    private func run(_ action: String) {
        busy = true
        Task {
            await model.pushAction(action)
            busy = false
            try? await Task.sleep(for: .seconds(3)) // by then the test went out
            await model.loadPush()
        }
    }
}

/// Row background of the settings lists: glass-like on every look.
struct RowBackground: View {
    @Environment(\.design) private var d
    var body: some View {
        Rectangle().fill(d.mode == .solid ? AnyShapeStyle(Sia.card) : AnyShapeStyle(.ultraThinMaterial))
    }
}

/// Settings of the app itself: start screen, shown PCs, design (basic + Advanced), behaviour, notifications.
struct AppSettingsView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.dismiss) private var dismiss
    @State private var advanced = false
    @State private var liveMore = false
    @State private var voiceMore = false

    var body: some View {
        let r = AppPrefs.recommended
        NavigationStack {
            Form {
                Section {
                    Toggle(rec(t("ov_show"), r.overview), isOn: Binding(get: { model.prefs.overview }, set: { on in withAnimation { model.setOverview(on) } }))
                    if model.prefs.overview {
                        picker(t("start_title"), \.start, [("auto", t("start_auto")), ("overview", t("start_overview")), ("last", t("start_last"))]
                               + model.pcs.map { ($0.id, t("start_pc", model.label($0))) }, r.start)
                    } else {
                        Picker(t("main_pc"), selection: Binding(get: { model.pcs.contains { $0.id == model.prefs.start } ? model.prefs.start : "last" },
                                                                set: { v in var p = model.prefs; p.start = v; model.setPrefs(p) })) {
                            ForEach(model.pcs) { Text(model.label($0)).tag($0.id) }
                            Text(t("start_last")).tag("last")
                        }
                    }
                } header: { Text(t("start_title")) } footer: { Text(t("ov_hint")) }
                .listRowBackground(RowBackground())

                Section { SameLink() }.listRowBackground(RowBackground())

                Section {
                    DesignPreview()
                        .listRowInsets(EdgeInsets())
                        .listRowBackground(Color.clear)
                }

                Section {
                    picker(t("ios_look"), \.look, [("auto", t("ios_look_auto")), ("glass", t("ios_look_glass")),
                                                   ("material", t("ios_look_material")), ("solid", t("ios_look_solid"))], r.look)
                    if !Design.liquidAvailable && (model.prefs.look == "auto" || model.prefs.look == "glass") {
                        Text(t("ios_look_glass_note", UIDevice.current.systemVersion)).font(.footnote).foregroundStyle(.secondary)
                    }
                    picker(t("ios_glass_variant"), \.glassVariant, [("regular", t("ios_glass_regular")), ("clear", t("ios_glass_clear"))], r.glassVariant)
                    toggle(t("ios_tint"), \.tintByStatus)
                    picker(t("ios_accent"), \.accent, Sia.accents.map { ($0.0, t("ios_acc_\($0.0)")) }, r.accent)
                    picker(t("ios_background"), \.background, [("aurora", t("ios_bg_aurora")), ("gradient", t("ios_bg_gradient")),
                                                               ("art", t("ios_bg_art")), ("plain", t("ios_bg_plain"))], r.background)
                    picker(t("ios_scheme"), \.scheme, [("dark", t("ios_scheme_dark")), ("light", t("ios_scheme_light")),
                                                       ("system", t("ios_scheme_system"))], r.scheme)
                    toggle(t("ios_haptics"), \.haptics)
                } header: { Text(t("ios_design")) } footer: { Text(t("ios_design_hint")) }
                .listRowBackground(RowBackground())

                if !L10n.dialects.isEmpty {
                    Section {
                        Picker(t("dialect"), selection: Binding(get: { L10n.dialects.contains { $0.code == model.dialect } ? model.dialect : "" }, set: { model.dialect = $0 })) {
                            Text(t("ios_scheme_system")).tag("")
                            ForEach(L10n.dialects, id: \.code) { Text($0.name).tag($0.code) }
                        }
                    } header: { Text(t("dialects")) } footer: { Text(t("dialects_hint")) }
                    .listRowBackground(RowBackground())
                }

                Section {
                    DisclosureGroup(t("ios_advanced"), isExpanded: $advanced) {
                        slider(t("ios_haptic_strength"), \.hapticStrength, 0.3...1, 0.1, r.hapticStrength, "%.1f")
                        toggle(t("ios_interactive"), \.interactiveGlass)
                        toggle(t("ios_morph"), \.morphing)
                        slider(t("ios_radius"), \.cornerRadius, 8...32, 1, r.cornerRadius, "%.0f pt")
                        slider(t("ios_spacing"), \.cardSpacing, 6...28, 1, r.cardSpacing, "%.0f pt")
                        slider(t("ios_bg_speed"), \.backgroundSpeed, 0.25...3, 0.25, r.backgroundSpeed, "%.2f×")
                        toggle(t("ios_tab_minimize"), \.tabBarMinimize)
                        toggle(t("ios_accessory"), \.statusAccessory)
                        toggle(t("ios_covers"), \.showCovers)
                        picker(t("ios_progress"), \.progressStyle, [("ring", t("ios_progress_ring")), ("bar", t("ios_progress_bar"))], r.progressStyle)
                        picker(t("now_title"), \.realtime, [("on", t("now_on")), ("home", t("now_home")), ("off", t("now_off"))], r.realtime)
                        Text(t("now_hint")).font(.footnote).foregroundStyle(.secondary)
                        stepper(t("ios_refresh"), \.refreshSeconds, 1...60, r.refreshSeconds) { t("ios_seconds_n", $0) }
                        toggle(t("ios_confirm_stop"), \.confirmStop)
                        Button(t("ios_reset_design"), role: .destructive) {
                            var p = model.prefs; p.resetDesign(); model.setPrefs(p)
                        }
                    }
                }
                .listRowBackground(RowBackground())

                Section(t("term_title")) {
                    picker(t("term_replay"), \.termReplay, [("once", t("term_once")), ("always", t("term_always"))], r.termReplay)
                    picker(t("term_speed"), \.termSpeed, [(60, t("term_slow")), (150, t("term_normal")), (400, t("term_fast")),
                                                          (0, t("term_instant"))], r.termSpeed)
                    picker(t("term_color"), \.termColor, [("green", t("term_green")), ("amber", t("term_amber")),
                                                          ("white", t("term_white")), ("app", t("term_app"))], r.termColor)
                    picker(t("ios_log_lines"), \.logLines, LogMenu.lines, r.logLines)
                    picker(t("term_source"), \.logSource, LogMenu.sources, r.logSource)
                    picker(t("term_new"), \.logEvery, LogMenu.paces, r.logEvery)
                    slider(t("ios_log_size"), \.logFontSize, 8...18, 0.5, r.logFontSize, "%.1f pt")
                    toggle(t("term_wrap"), \.termWrap)
                }
                .listRowBackground(RowBackground())

                Section {
                    toggle(t("lv_on"), \.liveActivity)
                    DisclosureGroup(t("ios_advanced"), isExpanded: $liveMore) {
                        toggle(t("sec_playtime"), \.livePlaytime)
                        toggle(t("sec_achievements"), \.liveAchievements)
                        toggle(t("sec_free"), \.liveFree)
                        toggle(t("lv_button"), \.liveButton)
                        toggle(t("lv_clock"), \.liveClock)
                    }
                    NavigationLink {
                        ScrollView { VStack(spacing: 14) { WidgetPage() }.padding() }
                            .navigationTitle(t("wg_title")).navigationBarTitleDisplayMode(.inline)
                    } label: { LabeledContent(t("wg_title"), value: t(SharedBox.available ? "wi_ready" : "wi_unsure")) }
                } header: { Text(t("lv_title")) } footer: { Text(t("lv_hint")) }
                .listRowBackground(RowBackground())

                Section {
                    toggle(t("vo_button"), \.voiceButton)
                    picker(t("vo_ask"), \.voiceAsk, Voice.asks.map { ($0, t("vo_ask_\($0)")) }, r.voiceAsk)
                    picker(t("vo_lang"), \.voiceLang, [("app", t("vo_lang_app"))] + Voice.languages.map { ($0.app, Voice.name($0.app)) }, r.voiceLang)
                    DisclosureGroup(t("ios_advanced"), isExpanded: $voiceMore) {
                        toggle(t("vo_auto"), \.voiceAuto)
                        toggle(t("vo_local"), \.voiceLocal)
                        Text(t("vo_local_hint")).font(.footnote).foregroundStyle(.secondary)
                    }
                } header: { Text(t("vo_title")) } footer: { Text(t("vo_ask_hint") + "\n\n" + t("vo_privacy_ios")) }
                .listRowBackground(RowBackground())

                Section {
                    picker(t("road_title"), \.road, [("auto", t("road_auto")), ("home", t("road_home")), ("only", t("road_only"))], "")
                        .pickerStyle(.inline).labelsHidden()
                    ForEach(model.pcs) { pc in
                        VStack(alignment: .leading) {
                            Text(pc.name)
                            Text(t(pc.relay == nil ? "road_none" : "road_ready")).font(.caption).foregroundStyle(.secondary)
                        }
                    }
                } header: { Text(t("road_title")) } footer: { Text(t("road_hint")) }
                .listRowBackground(RowBackground())

                Section {
                    NavigationLink { PhoneNameView() } label: { LabeledContent(t("name_title"), value: PhoneName.now(model.prefs)) }
                    MakerToggle()
                }
                .listRowBackground(RowBackground())

                if model.pcs.count > 1 && model.prefs.overview {
                    Section {
                        ForEach(model.pcs) { pc in
                            Toggle(isOn: Binding(get: { !model.prefs.hidden.contains(pc.id) }, set: { model.setHidden(pc.id, !$0) })) {
                                VStack(alignment: .leading) {
                                    Text(pc.name)
                                    Text("\(pc.host):\(pc.port)").font(.caption).foregroundStyle(.secondary)
                                }
                            }
                        }
                    } header: { Text(t("shown_title")) } footer: { Text(t("shown_hint")) }
                    .listRowBackground(RowBackground())
                }

                Section {
                    NavigationLink { AboutView { dismiss() } } label: { Label(t("about"), systemImage: "info.circle") }
                } footer: { VersionButton() }
                    .listRowBackground(RowBackground())
            }
            .scrollContentBackground(.hidden)
            .navigationTitle(t("settings_title"))
            .navigationBarTitleDisplayMode(.inline)
            .toolbar { ToolbarItem(placement: .confirmationAction) { Button(t("ios_done")) { dismiss() } } }
        }
        .presentationBackground(.ultraThinMaterial)
    }

    // MARK: - small builders bound to one key of the preferences

    private func binding<T>(_ key: WritableKeyPath<AppPrefs, T>) -> Binding<T> {
        Binding(get: { model.prefs[keyPath: key] }, set: { v in var p = model.prefs; p[keyPath: key] = v; model.setPrefs(p) })
    }

    private func toggle(_ title: String, _ key: WritableKeyPath<AppPrefs, Bool>) -> some View {
        Toggle(rec(title, AppPrefs.recommended[keyPath: key]), isOn: binding(key))
    }

    private func picker<V: Hashable>(_ title: String, _ key: WritableKeyPath<AppPrefs, V>, _ options: [(V, String)], _ def: V) -> some View {
        Picker(title, selection: binding(key)) {
            ForEach(options, id: \.0) { Text(rec($0.1, $0.0 == def)).tag($0.0) }
        }
    }

    private func slider(_ title: String, _ key: WritableKeyPath<AppPrefs, Double>, _ range: ClosedRange<Double>, _ step: Double,
                        _ def: Double, _ fmt: String) -> some View {
        VStack(alignment: .leading, spacing: 4) {
            HStack {
                Text(title)
                Spacer()
                Text(String(format: fmt, model.prefs[keyPath: key])).monospacedDigit().foregroundStyle(.secondary)
            }
            Slider(value: binding(key), in: range, step: step)
            Text(rec(String(format: fmt, def), true)).font(.caption2).foregroundStyle(.secondary)
        }
    }

    private func stepper(_ title: String, _ key: WritableKeyPath<AppPrefs, Int>, _ range: ClosedRange<Int>, _ def: Int,
                         step: Int = 1, _ label: @escaping (Int) -> String) -> some View {
        Stepper(value: binding(key), in: range, step: step) {
            HStack {
                Text(title)
                Spacer()
                Text(rec(label(model.prefs[keyPath: key]), model.prefs[keyPath: key] == def)).monospacedDigit().foregroundStyle(.secondary)
            }
        }
    }
}

/// A live sample of the chosen look at the top of the settings.
private struct DesignPreview: View {
    @Environment(\.design) private var d
    var body: some View {
        GlassGroup {
            HStack(spacing: d.spacing) {
                VStack(alignment: .leading, spacing: 8) {
                    Label(t("ios_preview"), systemImage: "sparkles").font(.headline)
                    ProgressView2(value: 0.72, caption: t("progress_done", 72, 1100, 1510))
                }
                .padding(14)
                .siaCard(d, tint: Sia.ok)
                Image(systemName: "play.fill").font(.title2).foregroundStyle(Sia.ok)
                    .frame(width: 58, height: 58)
                    .siaCapsule(d, tint: Sia.ok)
            }
        }
        .padding(.vertical, 8)
    }
}
