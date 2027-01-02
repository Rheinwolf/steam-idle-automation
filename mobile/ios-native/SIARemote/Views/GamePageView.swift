import SwiftUI

/// Everything the PC knows about one game.
struct GamePageView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    var appid: Int
    var name: String
    @State private var game: GameDetails?
    @State private var list: AchievementList?
    @State private var show = "all"
    @State private var revealed: Set<String> = []
    @State private var askStop = false

    private var live: Game? { model.status?.active.first { $0.appid == appid && $0.mode != "achievements" } }
    private var title: String { game?.name ?? (name.isEmpty ? "\(appid)" : name) }
    /// While it runs, the status (every few seconds) is newer than the page.
    private var row: Game { live ?? game?.playtime ?? model.items.first { $0.appid == appid } ?? Game(appid: appid, name: title) }

    var body: some View {
        ScrollView {
            VStack(spacing: d.spacing) {
                header
                VStack(spacing: d.spacing) {
                    controls
                    playtime
                    hiding
                    if model.ping?.canNews == true { PageLink(route: .news(appid: appid, name: title), title: t("nw_game"), icon: "newspaper.fill") }
                    if model.friendAchOn, let all = list?.items, !all.isEmpty { PageLink(route: .gameFeats(appid: appid, name: title, with: ""), title: t("fa_title"), icon: "trophy.fill") }
                    if let g = game { more(g) }
                    achievements
                    OldPCNote()
                }
                .padding(.horizontal)
            }
            .padding(.bottom, 24)
        }
        .siaRehearsalScroll()
        .ignoresSafeArea(edges: .top)
        .scrollContentBackground(.hidden)
        .background { PageBackdrop() }
        .navigationTitle(title)
        .navigationBarTitleDisplayMode(.inline)
        .toolbar {
            ToolbarItem(placement: .principal) { Color.clear.frame(width: 1, height: 1).accessibilityHidden(true) }
            if let url = storeURL(appid) {
                ToolbarItem(placement: .topBarTrailing) { ShareLink(item: url) }
            }
        }
        .refreshable { await load() }
        .task(id: "\(appid)-\(model.ping?.canDetails == true)") {
            list = await model.achievementList(appid) ?? list
        }
        .task(id: "\(appid)-\(model.ping?.canDetails == true)") { await Pulse.follow { game = await model.gameDetails(appid) ?? game } }
        .onChange(of: live == nil) { _, _ in Task { game = await model.gameDetails(appid) ?? game } }
    }

    private func load() async {
        game = await model.gameDetails(appid) ?? game
        list = await model.achievementList(appid) ?? list
    }

    /// The big picture, pulled larger when scrolling beyond the top.
    private var header: some View {
        GeometryReader { geo in
            let pull = max(0, geo.frame(in: .scrollView).minY)
            GameArt(urls: SteamArt.wide(appid), name: title)
                .frame(width: geo.size.width, height: geo.size.height + pull)
                .clipped()
                .siaExtendUnderBars()
                .overlay(alignment: .bottom) {
                    LinearGradient(colors: [.clear, .black.opacity(0.75)], startPoint: .center, endPoint: .bottom)
                }
                .offset(y: -pull)
        }
        .frame(height: 300)
        .overlay(alignment: .bottomLeading) {
            VStack(alignment: .leading, spacing: 4) {
                Text(title).font(.title.weight(.bold)).foregroundStyle(.white).lineLimit(3).minimumScaleFactor(0.7)
                Text(kindLine).font(.subheadline.weight(.medium)).foregroundStyle(.white.opacity(0.8))
            }
            .padding()
        }
    }

    private var kindLine: String {
        var parts = [stateLabel(row.state)]
        if let k = game?.kind, ["free", "app", "tool", "demo", "family"].contains(k) { parts.append(t("d_kind_\(k)")) }
        return parts.filter { !$0.isEmpty }.joined(separator: " · ")
    }

    private func toggle(_ want: String) {
        Task { await model.toggle(appid, want); game = await model.gameDetails(appid) ?? game }
    }

    @ViewBuilder private var controls: some View {
        let running = row.state == "running"
        HStack(spacing: 10) {
            if model.can("game_toggle") {
                Button {
                    Haptics.tap(model.prefs)
                    if !running { toggle("start") } else if model.prefs.confirmStop { askStop = true } else { toggle("stop") }
                } label: {
                    Label(running ? t("stop") : t("start"), systemImage: running ? "stop.fill" : "play.fill")
                        .contentTransition(.symbolEffect(.replace)).frame(maxWidth: .infinity)
                }
                .siaProminentButton(d, tint: running ? Sia.bad.opacity(0.85) : Sia.ok.opacity(0.85))
                .confirmationDialog(t("ios_stop_confirm", title), isPresented: $askStop, titleVisibility: .visible) {
                    Button(t("stop"), role: .destructive) { toggle("stop") }
                    Button(t("cancel"), role: .cancel) {}
                }
            }
            if let url = storeURL(appid) {
                Link(destination: url) { Label(t("d_store"), systemImage: "cart").frame(maxWidth: .infinity) }.siaButton(d)
            }
        }
        .controlSize(.large)
    }

    @ViewBuilder private var playtime: some View {
        let hours = max(row.hours ?? 0, game?.hours ?? 0), target = row.targetHours ?? 0
        HStack(alignment: .top, spacing: 16) {
            FillCover(game: row, width: 96)
            VStack(alignment: .leading, spacing: 0) {
                HStack(alignment: .lastTextBaseline, spacing: 6) {
                    Text(fmtH(hours)).font(.figure(36)).contentTransition(.numericText())
                    Text("h").font(.title3.weight(.semibold)).foregroundStyle(.secondary)
                }
                if target > 0 {
                    FactRow(label: t("d_goal"), value: shortTime(target))
                    if hours < target { FactRow(label: t("d_left"), value: fmtSpan(Int((target - hours) * 3600))) }
                }
                if let g = game, g.recentHours > 0 { FactRow(label: t("d_two_weeks"), value: "\(fmtH(g.recentHours)) h") }
                if let run = game?.playRun { FactRow(label: t("k_session"), value: fmtSpan(run.elapsed)) }
            }
        }
        .padding(16).frame(maxWidth: .infinity, alignment: .leading)
        .siaCard(d, tint: row.state == "running" ? Sia.ok : nil)
    }

    /// Out of all lists, or back into them (v3.2.2).
    @ViewBuilder private var hiding: some View {
        if model.canHide, let away = game?.hidden {
            Button {
                Task { await model.hide(appid, !away); game = await model.gameDetails(appid) ?? game }
            } label: {
                Label(t(away ? "hide_back" : "hide_btn"), systemImage: away ? "eye" : "eye.slash")
            }
            .font(.subheadline).frame(maxWidth: .infinity, alignment: .leading)
        }
    }

    @ViewBuilder private func more(_ g: GameDetails) -> some View {
        if let p = g.price, p.chosen != nil || p.regular != nil {
            DetailCard(title: t("d_price"), trailing: p.perHour.map { fmtMoney($0, p.currency) + " / h" } ?? "") {
                if let v = p.current { FactRow(label: t("d_now"), value: fmtMoney(v, p.currency), color: (p.regular ?? v) > v ? Sia.ok : nil) }
                if let v = p.regular { FactRow(label: t("d_regular"), value: fmtMoney(v, p.currency)) }
                if let v = p.lowest { FactRow(label: t("d_lowest"), value: fmtMoney(v, p.currency)) }
                if let v = p.own { FactRow(label: t("d_paid"), value: fmtMoney(v, p.currency)) }
                if let h = p.targetHours { FactRow(label: t("d_zero_at"), value: "\(fmtH(h)) h") }
            }
        }
        if let b = g.beat, b.main != nil || b.extra != nil || b.full != nil || b.own != nil {
            DetailCard(title: t("d_length")) {
                if let v = b.main { FactRow(label: t("d_beat_main"), value: "\(fmtH(v)) h") }
                if let v = b.extra { FactRow(label: t("d_beat_extra"), value: "\(fmtH(v)) h") }
                if let v = b.full { FactRow(label: t("d_beat_full"), value: "\(fmtH(v)) h") }
                if let v = b.own { FactRow(label: t("d_own"), value: "\(fmtH(v)) h") }
            }
        }
        if !g.rivals.isEmpty {
            DetailCard(title: t("d_chase")) {
                if let h = g.pace { FactRow(label: t("d_chase_pace"), value: "\(fmtH(h)) h") }
                ForEach(Array(g.rivals.enumerated()), id: \.offset) { _, r in
                    Divider()
                    HStack {
                        Text(r.name.isEmpty ? "–" : r.name)
                        Spacer(minLength: 12)
                        Text("\(fmtH(r.hours)) h").monospacedDigit()
                    }
                    .font(.subheadline.weight(.semibold)).padding(.top, 7)
                    ForEach(r.cases, id: \.id) { c in FactRow(label: t("d_chase_\(c.id)"), value: when(c), color: tint(c.kind)) }
                }
            }
        }
        if ["native", "platinum", "gold", "silver", "bronze", "borked"].contains(g.proton) {
            DetailCard(title: "ProtonDB", trailing: t("d_proton_\(g.proton)")) {
                Text(t("d_reports", g.protonReports)).font(.footnote).foregroundStyle(.secondary)
            }
        }
    }

    private func when(_ c: GameDetails.Rival.Case) -> String {
        guard let days = c.days else { return t("d_chase_\(c.kind)") }
        return "≈ " + (days < 1 ? fmtSpan(Int(days * 86400)) : t("d_days_n", Int(days.rounded(.up)).formatted()))
    }

    private func tint(_ kind: String) -> Color? {
        switch kind {
        case "passed": return Sia.ok
        case "keeps", "grows": return Sia.warn
        default: return nil
        }
    }

    // MARK: achievements

    @ViewBuilder private var achievements: some View {
        let total = list?.items.count ?? max(0, game?.achievements?.achTotal ?? 0)
        if total > 0, let all = list?.items, !all.isEmpty {
            let got = all.filter { $0.unlocked == true }.count
            let known = all.contains { $0.unlocked != nil }
            let shown = all.filter { show == "all" || (show == "got") == ($0.unlocked == true) }
            DetailCard(title: t("sec_achievements"), trailing: known ? "\(got) / \(all.count)" : "\(all.count)") {
                if known {
                    Bar(value: Double(got) / Double(all.count), color: Sia.warn, height: 6)
                    Picker("", selection: $show) {
                        Text(t("d_ach_all")).tag("all"); Text(t("d_ach_got")).tag("got"); Text(t("d_ach_open")).tag("open")
                    }
                    .pickerStyle(.segmented).padding(.vertical, 4)
                }
                if let n = game?.protected, n > 0 { Label(t("d_protected", n), systemImage: "lock.fill").font(.footnote).foregroundStyle(.secondary) }
                LazyVStack(spacing: 0) {
                    ForEach(shown) { a in
                        AchievementRowView(item: a, covered: a.hidden && a.unlocked != true && !revealed.contains(a.id)) {
                            withAnimation { _ = revealed.insert(a.id) }
                        }
                    }
                }
            }
        } else if total > 0, let g = game?.achievements {
            DetailCard(title: t("sec_achievements"), trailing: "\(g.achUnlocked) / \(g.achTotal)") {
                Bar(value: Double(g.achUnlocked) / Double(max(1, g.achTotal)), color: Sia.warn, height: 6)
                if list == nil && model.ping?.canDetails == true { ProgressView().frame(maxWidth: .infinity).padding(8) } else if list != nil {
                    Text(t("d_ach_none")).font(.footnote).foregroundStyle(.secondary)
                }
            }
        }
    }
}

/// One achievement. A secret one stays covered until it is tapped.
private struct AchievementRowView: View {
    @Environment(\.design) private var d
    var item: AchievementItem
    var covered: Bool
    var reveal: () -> Void

    var body: some View {
        Button { if covered { reveal() } } label: {
            HStack(spacing: 12) {
                AsyncImage(url: d.covers ? item.icon : nil) { $0.resizable().scaledToFit() } placeholder: { Rectangle().fill(.primary.opacity(0.08)) }
                    .frame(width: 44, height: 44)
                    .clipShape(RoundedRectangle(cornerRadius: 9, style: .continuous))
                    .overlay(RoundedRectangle(cornerRadius: 9, style: .continuous).strokeBorder(item.rare && item.unlocked == true ? Color(hex: 0xF5C84B) : .clear, lineWidth: 2))
                    .blur(radius: covered ? 8 : 0)
                VStack(alignment: .leading, spacing: 2) {
                    Text(covered ? t("d_ach_hidden") : item.display).font(.subheadline.weight(.semibold)).lineLimit(2)
                    Text(covered ? t("d_tap_reveal") : (item.desc.isEmpty && item.hidden ? t("d_ach_hidden") : item.desc))
                        .font(.caption).foregroundStyle(.secondary).lineLimit(3)
                    if item.unlocked == true && item.time > 0 { Text(fmtWhen(item.time)).font(.caption2).foregroundStyle(Sia.ok) }
                }
                Spacer(minLength: 6)
                VStack(alignment: .trailing, spacing: 3) {
                    if item.unlocked == true { Image(systemName: "checkmark.circle.fill").foregroundStyle(Sia.ok) }
                    if let p = item.percent { Text("\(p.formatted(.number.precision(.fractionLength(p < 10 ? 1 : 0)))) %").font(.caption.monospacedDigit()).foregroundStyle(.secondary) }
                }
            }
            .multilineTextAlignment(.leading)
            .padding(.vertical, 8).contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .accessibilityElement(children: .combine)
    }
}
