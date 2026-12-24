import SwiftUI

/// "184 ms", or what happened instead (v4.6.8).
func pingText(_ ms: Double?) -> String { ms.map { "\(max(1, Int($0.rounded())).formatted()) ms" } ?? "–" }

/// Quick is green, slow is orange, very slow or no answer red.
func pingColor(_ ms: Double?) -> Color {
    guard let ms else { return Sia.bad }
    switch PingLog.remark(ms) { case 1...3: return Sia.ok; case 4, 5: return Sia.warn; default: return Sia.bad }
}

private func remark(_ log: PingLog, jokes: Bool) -> String {
    guard log.run > 0 else { return t("ping_hint") }
    guard let ms = log.result else { return t("ping_none") }
    return jokes ? t("ping_j\(PingLog.remark(ms))") : ""
}

/// The milliseconds: counting while the call is on its way, then the result.
private struct PingNumber: View {
    @Environment(AppModel.self) private var model
    var size: CGFloat
    var body: some View {
        Group {
            if let since = model.pingSince {
                TimelineView(.animation) { line in
                    Text(pingText(max(0, line.date.timeIntervalSince(since)) * 1000)).foregroundStyle(Color.soft)
                }
                .accessibilityLabel(t("ping_wait"))
            } else {
                Text(pingText(model.pings.result))
                    .foregroundStyle(model.pings.run == 0 ? Color.soft : pingColor(model.pings.result))
                    .contentTransition(.numericText())
            }
        }
        .font(.figure(size)).lineLimit(1).minimumScaleFactor(0.5)
    }
}

private struct PingButton: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    var body: some View {
        Button { Task { await model.measure() } } label: {
            Label(t("ping_go"), systemImage: "dot.radiowaves.left.and.right").font(.subheadline.weight(.bold))
                .symbolEffect(.variableColor.iterative, isActive: model.pingSince != nil)
        }
        .buttonStyle(.borderedProminent).buttonBorderShape(.capsule).tint(d.accent)
        .disabled(model.pingSince != nil)
        .accessibilityIdentifier("ping")
    }
}

/// The last card of the first page: press, wait, read the milliseconds. A tap beside the button opens the page.
struct PingCard: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    var body: some View {
        let log = model.pings
        NavigationLink(value: Route.ping) {
            VStack(alignment: .leading, spacing: 6) {
                Text(t("ping_title")).font(.subheadline.weight(.semibold)).frame(minHeight: 36)
                if log.run > 0 || model.pingSince != nil {
                    HStack(alignment: .firstTextBaseline, spacing: 10) {
                        PingNumber(size: 34)
                        if model.pingSince == nil, let way = log.shots.last?.reach {
                            Label(way.label, systemImage: way.icon).font(.footnote.weight(.semibold)).foregroundStyle(Color.soft).lineLimit(1)
                        }
                    }
                }
                if model.pingSince == nil, let down = log.down {
                    Text("\(t("ping_down")): \(pingText(down))").font(.footnote.weight(.semibold)).foregroundStyle(Color.soft)
                }
                let text = model.pingSince == nil ? remark(log, jokes: model.prefs.pingJokes) : t("ping_wait")
                if !text.isEmpty { Text(text).font(.footnote).foregroundStyle(Color.soft).multilineTextAlignment(.leading) }
            }
            .padding(16).frame(maxWidth: .infinity, alignment: .leading).contentShape(Rectangle())
            .siaCard(d)
        }
        .buttonStyle(.plain)
        .siaZoomSource(.ping)
        .overlay(alignment: .topTrailing) { PingButton().padding(12) }
        .animation(.spring(duration: 0.35), value: log)
    }
}

/// The page behind it: the last measurements, what the number means, and the options.
struct PingPage: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d

    var body: some View {
        let log = model.pings, last = log.shots.last
        DetailCard(title: "") {
            VStack(spacing: 10) {
                PingNumber(size: 56)
                if model.pingSince == nil, let way = last?.reach {
                    Label(t("via_now", way.label), systemImage: way.icon).font(.subheadline.weight(.semibold)).foregroundStyle(Color.soft)
                }
                let text = model.pingSince == nil ? remark(log, jokes: model.prefs.pingJokes) : t("ping_wait")
                if !text.isEmpty { Text(text).font(.subheadline).multilineTextAlignment(.center) }
                if model.pingSince == nil, let why = roadText(last?.problem ?? "") {
                    Text(why).font(.footnote).foregroundStyle(Sia.warn).multilineTextAlignment(.center)
                }
                if model.pingSince == nil, log.run > 1, log.result != nil {
                    Text(t("ping_avg", log.run)).font(.caption).foregroundStyle(Color.soft)
                }
                if model.pingSince == nil, let down = log.down {
                    VStack(spacing: 0) {
                        FactRow(label: t("ping_up"), value: pingText(log.result), icon: "iphone", color: pingColor(log.result))
                        FactRow(label: t("ping_down"), value: pingText(down), icon: "desktopcomputer", color: pingColor(down))
                    }
                }
                PingButton().controlSize(.large).padding(.top, 4)
            }
            .frame(maxWidth: .infinity)
        }
        if model.ping?.canPings == true {
            PingHistoryCard()
        } else if !log.shots.isEmpty {
            DetailCard(title: t("ping_history")) {
                PingBars(times: log.shots.map(\.ms))
                if let best = log.best, let mean = log.mean, let slowest = log.slowest {
                    FactRow(label: t("ping_best"), value: pingText(best), icon: "hare.fill")
                    FactRow(label: t("ping_mean"), value: pingText(mean), icon: "equal.circle.fill")
                    FactRow(label: t("ping_slowest"), value: pingText(slowest), icon: "tortoise.fill")
                }
            }
        }
        DetailCard(title: t("ping_what")) {
            Text(t("ping_what_text")).font(.subheadline).foregroundStyle(Color.soft)
            if model.ping?.canPings == true { Text(t("ping_both_text")).font(.subheadline).foregroundStyle(Color.soft) }
            if last?.reach == .cloudflare { Text(t("ping_far_text")).font(.subheadline).foregroundStyle(Color.soft) }
        }
        DetailCard(title: t("ping_options")) {
            HStack {
                Text(t("ping_count")).font(.subheadline)
                Spacer()
                Picker(t("ping_count"), selection: pref(\.pingCount)) {
                    ForEach([1, 3, 5, 10], id: \.self) { Text(rec("\($0)", $0 == AppPrefs.recommended.pingCount)).tag($0) }
                }
                .labelsHidden()
            }
            if model.ping?.canPings == true {
                Toggle(rec(t("ping_both"), AppPrefs.recommended.pingBoth), isOn: pref(\.pingBoth)).font(.subheadline)
            }
            Toggle(rec(t("ping_jokes"), AppPrefs.recommended.pingJokes), isOn: pref(\.pingJokes)).font(.subheadline)
        }
    }

    private func roadText(_ code: String) -> String? {
        switch code {
        case "": return nil
        case "key", "limit", "gone": return t("road_\(code)")
        default: return t("road_offline")
        }
    }

    private func pref<T>(_ key: WritableKeyPath<AppPrefs, T>) -> Binding<T> {
        Binding(get: { model.prefs[keyPath: key] }, set: { v in var p = model.prefs; p[keyPath: key] = v; model.setPrefs(p) })
    }
}

/// One bar per measurement; nil = no answer.
private struct PingBars: View {
    var times: [Double?]
    var body: some View {
        let top = max(times.compactMap { $0 }.max() ?? 1, 1)
        HStack(alignment: .bottom, spacing: 3) {
            ForEach(Array(times.enumerated()), id: \.offset) { _, ms in
                Capsule().fill(pingColor(ms).gradient)
                    .frame(maxWidth: 14).frame(height: ms.map { max(4, 64 * $0 / top) } ?? 64)
                    .opacity(ms == nil ? 0.35 : 1)
            }
        }
        .frame(maxWidth: .infinity, minHeight: 64, alignment: .bottomLeading)
        .accessibilityHidden(true)
    }
}

/// What the PC wrote down (v4.7.2), split by direction; loaded when the page opens and after every press.
private struct PingHistoryCard: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var open = false

    var body: some View {
        let dir = model.prefs.pingDir, h = model.pingHistory
        DetailCard(title: t("ping_history")) {
            Picker(t("ping_period"), selection: pref(\.pingPeriod)) {
                Text(t("ping_day")).tag("day"); Text(t("ping_week")).tag("week"); Text(t("ping_everything")).tag("all")
            }
            .pickerStyle(.segmented)
            HStack {
                Text(t("ping_dir")).font(.subheadline)
                Spacer()
                Picker(t("ping_dir"), selection: pref(\.pingDir)) {
                    Text(t("ping_dir_both")).tag("both"); Text(t("ping_up")).tag("up"); Text(t("ping_down")).tag("down")
                }
                .labelsHidden()
            }
            if let h {
                let rows = Array(h.entries.reversed().filter { dir == "both" || $0.down == (dir == "down") })
                if !h.keep { Text(t("ping_off")).font(.footnote).foregroundStyle(Sia.warn) }
                if rows.isEmpty { Text(t("ping_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                if dir != "down" { side(h, down: false) }
                if dir != "up" { side(h, down: true) }
                if !rows.isEmpty { list(rows, total: h.total) }
            } else {
                ProgressView().frame(maxWidth: .infinity).padding(8)
            }
        }
        .task(id: "\(model.prefs.pingPeriod)-\(model.openId ?? "")") { await model.loadPings() }
    }

    @ViewBuilder private func side(_ h: PingHistory, down: Bool) -> some View {
        let stats = down ? h.down : h.up
        if stats.count > 0 {
            VStack(alignment: .leading, spacing: 4) {
                Label(t(down ? "ping_down" : "ping_up"), systemImage: down ? "desktopcomputer" : "iphone").font(.subheadline.weight(.bold)).padding(.top, 8)
                PingBars(times: h.of(down: down).suffix(30).map(\.ms))
                FactRow(label: t("ping_best"), value: pingText(stats.best), icon: "hare.fill")
                FactRow(label: t("ping_mean"), value: pingText(stats.mean), icon: "equal.circle.fill")
                FactRow(label: t("ping_slowest"), value: pingText(stats.slowest), icon: "tortoise.fill")
            }
        }
    }

    private func list(_ rows: [PingHistory.Entry], total: Int) -> some View {
        DisclosureGroup(isExpanded: $open) {
            LazyVStack(spacing: 0) {
                ForEach(rows.prefix(50)) { e in
                    FactRow(label: line(e), value: pingText(e.ms), icon: e.down ? "desktopcomputer" : "iphone", color: pingColor(e.ms))
                        .accessibilityHint(t(e.down ? "ping_down" : "ping_up"))
                }
            }
        } label: {
            VStack(alignment: .leading, spacing: 2) {
                Text(t("ping_list")).font(.subheadline.weight(.semibold))
                Text(t("ping_kept", total)).font(.caption).foregroundStyle(Color.soft)
            }
        }
        .tint(d.accent).padding(.top, 6)
    }

    private func line(_ e: PingHistory.Entry) -> String {
        [e.at.formatted(date: .numeric, time: .shortened), e.reach?.label ?? "", e.name].filter { !$0.isEmpty }.joined(separator: " · ")
    }

    private func pref(_ key: WritableKeyPath<AppPrefs, String>) -> Binding<String> {
        Binding(get: { model.prefs[keyPath: key] }, set: { v in var p = model.prefs; p[keyPath: key] = v; model.setPrefs(p) })
    }
}
