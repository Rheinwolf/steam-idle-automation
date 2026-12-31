import Observation
import SwiftUI

private func cash(_ cents: Int, _ currency: String) -> String { fmtMoney(Double(cents) / 100, currency) }

/// The wish in short: "≤ 9,99 € · ≥ 50 %", the same as in the list on the PC.
func wishText(_ w: Wish) -> String {
    if w.mute { return t("wp_silent") }
    var out: [String] = []
    if w.most > 0 { out.append("≤ " + cash(w.most, w.currency)) }
    if w.cut > 0 { out.append("≥ \(w.cut) %") }
    if w.low { out.append(t("wp_col_low")) }
    return out.joined(separator: " · ")
}

/// The lowest price with its story, "" while nobody knows it.
func lowText(_ r: WishRow) -> String {
    if r.low <= 0 { return "" }
    if r.lowEver { return t("wp_low_ever", cash(r.low, r.currency) + (r.lowAt > 0 ? " (\(fmtDay(r.lowAt)))" : "")) }
    return t("wp_low_seen", fmtDay(r.lowSince), cash(r.low, r.currency))
}

private func priceText(_ r: WishRow) -> String { r.free ? t("d_kind_free") : r.text.isEmpty ? "–" : r.text }

/// What the PC said, as long as the page is open.
@MainActor @Observable final class WishTable {
    private(set) var page: WishPage?
    private(set) var items: [WishRow] = []
    /// Counts what was changed from here: the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: WishAsk?
    @ObservationIgnored private var shown: WishAsk?

    @discardableResult
    func load(_ model: AppModel, _ ask: WishAsk, offset: Int = 0) async -> WishPage? {
        asked = ask
        let same = shown == ask
        let answer = await model.wishes(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50)
        guard let got = answer, asked == ask else { return nil } // something else is wanted by now
        shown = ask; page = got
        let all = offset > 0 ? Array(items.prefix(offset)) + got.items : Array((got.items + (same ? Array(items.dropFirst(got.items.count)) : [])).prefix(max(0, got.total)))
        var seen = Set<Int>()
        items = all.filter { seen.insert($0.appid).inserted }
        return got
    }

    /// The next part comes before the end is reached.
    func more(_ model: AppModel, at index: Int) async {
        guard index == items.count - 5 || index == items.count - 1, let ask = shown, ask == asked, items.count < page?.total ?? 0 else { return }
        await load(model, ask, offset: items.count)
    }

    /// Asks when the page opens or wants something else, and again and again while the PC looks.
    func follow(_ model: AppModel, _ ask: WishAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        let pulse = Pulse()
        while !Task.isCancelled, model.wishesOn {
            let p = await pulse.next { await load(model, ask) }
            if let p, !p.running, !pulse.follows { return }
            await pulse.rest(model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func look(_ model: AppModel) async {
        if await model.tellFriends("wish_look", with: "") { round += 1 }
    }

    func set(_ model: AppModel, _ appid: Int, _ wish: Wish) async {
        if await model.setWish(appid, wish) { round += 1 }
    }
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: WishAsk, round: Int, on: Bool }

/// The wishlist (v3.3.3): what every game costs today, how cheap it has been, and what it may cost.
struct WishesView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = WishTable()
    @State private var ask = WishAsk()
    @State private var one: WishRow?

    private func label(_ key: String) -> String {
        let name = t("wp_show_\(key)")
        guard let p = table.page else { return name }
        let n = key == WishAsk.sale ? p.sale : key == WishAsk.fits ? p.fits : key == WishAsk.own ? p.own : p.games
        return "\(name) (\(n.formatted()))"
    }

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                WishPicks(keys: [WishAsk.all, WishAsk.sale, WishAsk.fits, WishAsk.own], label: label, chosen: ask.show) { ask.show = $0 }
                if let p, !p.error.isEmpty { Label(t("wp_err_\(p.error)"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
                if let p, p.at > 0 { Text(t("wp_checked", fmtWhen(p.at))).font(.footnote).foregroundStyle(Color.soft) }
                if p == nil || p?.running == true {
                    HStack(spacing: 10) {
                        ProgressView()
                        Text(t("wp_looking")).font(.footnote).foregroundStyle(Color.soft)
                    }
                } else if model.can("wish_look") {
                    Button(t("wp_look"), systemImage: "arrow.clockwise") { Task { await table.look(model) } }.siaButton(d)
                }
                ForEach(Array(table.items.enumerated()), id: \.element.id) { i, r in
                    Button { one = r } label: { WishLine(row: r) }.buttonStyle(.plain).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, p.at > 0 { Text(t("cl_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                Text(t("wp_phone")).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading)
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("wp_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.wishesOn)) { await table.follow(model, ask) }
        .sheet(item: $one) { r in
            WishEditor(row: r, currency: r.text.isEmpty || r.currency.isEmpty ? p?.currency ?? "EUR" : r.currency, may: model.can("wish_set"), store: model.current?.id != Demo.id) { w in Task { await table.set(model, r.appid, w) } }
        }
    }
}

/// One plain line: the game and its wish on the left, today's price on the right.
private struct WishLine: View {
    @Environment(\.design) private var d
    var row: WishRow

    var body: some View {
        let fits = !row.why.isEmpty, wish = wishText(row.wish)
        let more = [row.low > 0 ? "\(t("wp_col_low")): \(cash(row.low, row.currency))" : "", row.cut > 0 && row.until > 0 ? t("wp_until", fmtWhen(row.until)) : ""].filter { !$0.isEmpty }
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(row.name).font(.subheadline.weight(.semibold))
                if !wish.isEmpty { Text(wish).font(.caption).foregroundStyle(fits ? d.accent : Color.soft) }
                if !more.isEmpty { Text(more.joined(separator: " · ")).font(.caption).foregroundStyle(Color.soft) }
            }
            Spacer(minLength: 0)
            VStack(alignment: .trailing, spacing: 3) {
                Text(priceText(row)).font(.subheadline.weight(.semibold)).monospacedDigit().foregroundStyle(fits ? d.accent : Color.primary)
                if row.cut > 0 { Text("−\(row.cut) % · \(row.was)").font(.caption).monospacedDigit().foregroundStyle(Color.soft) }
            }
        }
        .multilineTextAlignment(.leading)
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}

/// What may this one game cost? A phone that may only look sees the wish and the way to the store.
private struct WishEditor: View {
    @Environment(\.dismiss) private var dismiss
    var row: WishRow
    var currency: String
    var may: Bool
    var store: Bool
    var save: (Wish) -> Void
    @State private var most = ""
    @State private var cut = ""
    @State private var low = false
    @State private var mute = false

    private var wish: Wish? {
        guard let cents = Wish.cents(most), let off = Wish.percent(cut) else { return nil }
        return Wish(most: cents, currency: currency, cut: off, low: low, mute: mute)
    }

    var body: some View {
        NavigationStack {
            Form {
                Section {
                    Text(t("wp_today", priceText(row)) + (row.cut > 0 ? " (−\(row.cut) %)" : ""))
                    if row.low > 0 { Text(lowText(row)).foregroundStyle(Color.secondary) }
                    if !may, !row.wish.isEmpty { Text("\(t("wp_set")): \(wishText(row.wish))") }
                    if store, let url = storeURL(row.appid) { Link(destination: url) { Label(t("d_store"), systemImage: "cart") } }
                } header: { Text(row.name) }
                if may {
                    Section {
                        LabeledContent("\(t("wp_most")) (\(currency))") {
                            TextField("0", text: $most).keyboardType(.decimalPad).multilineTextAlignment(.trailing).foregroundStyle(Wish.cents(most) == nil ? Sia.bad : Color.primary)
                        }
                        LabeledContent(t("wp_cut")) {
                            TextField("0", text: $cut).keyboardType(.numberPad).multilineTextAlignment(.trailing).foregroundStyle(Wish.percent(cut) == nil ? Sia.bad : Color.primary)
                        }
                        Toggle(t("wp_at_low"), isOn: $low)
                        Toggle(t("wp_mute"), isOn: $mute)
                    } footer: { Text(t("wp_own_hint")) }
                    if !row.wish.isEmpty { Button(t("wp_clear"), role: .destructive) { finish(Wish()) } }
                }
            }
            .navigationTitle(t("wp_set"))
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .cancellationAction) { Button(may ? t("cancel") : t("back")) { dismiss() } }
                if may { ToolbarItem(placement: .confirmationAction) { Button(t("pcset_save")) { if let wish { finish(wish) } }.disabled(wish == nil) } }
            }
        }
        .presentationDetents([.medium, .large])
        .onAppear {
            let w = row.wish
            most = w.most > 0 && w.currency == currency ? (Double(w.most) / 100).formatted(.number.precision(.fractionLength(2)).grouping(.never)) : ""
            cut = w.cut > 0 ? "\(w.cut)" : ""; low = w.low; mute = w.mute
        }
    }

    private func finish(_ wish: Wish) { save(wish); dismiss() }
}

/// One of several, side by side; the row scrolls when the words are long.
struct WishPicks: View {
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
