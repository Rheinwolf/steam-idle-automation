import Observation
import SwiftUI

private func cash(_ cents: Int, _ currency: String) -> String { fmtMoney(Double(cents) / 100, currency) }

/// What became of it: the same words as in the list on the PC.
func paidState(_ r: PaidRow) -> String {
    if r.back { return t("pay_state_back") }
    if r.kind == "gift" { return t("pay_kind_gift") }
    if r.kind == "ingame" { return t("pay_kind_ingame") }
    if !r.known { return t("pay_state_unknown") }
    if r.appid == 0 { return t("pay_state_none") }
    if r.extra { return t("pay_state_extra", r.of) }
    return r.until > 0 ? t("pay_state_until", fmtDay(r.until)) : r.of
}

/// What the PC said, as long as the page is open.
@MainActor @Observable final class PaidTable {
    private(set) var page: PaidPage?
    private(set) var items: [PaidRow] = []
    /// Counts the taps on "Read": the page looks at once.
    private(set) var round = 0
    @ObservationIgnored private var asked: PaidAsk?
    @ObservationIgnored private var shown: PaidAsk?

    @discardableResult
    func load(_ model: AppModel, _ ask: PaidAsk, offset: Int = 0) async -> PaidPage? {
        asked = ask
        let same = shown == ask
        let answer = await model.paid(ask, offset: offset, limit: offset == 0 && same ? min(200, max(50, items.count)) : 50)
        guard let got = answer, asked == ask else { return nil } // something else is wanted by now
        shown = ask; page = got
        // the same name can be there twice
        items = offset > 0 ? Array(items.prefix(offset)) + got.items : Array((got.items + (same ? Array(items.dropFirst(got.items.count)) : [])).prefix(max(0, got.total)))
        return got
    }

    /// The next part comes before the end is reached.
    func more(_ model: AppModel, at index: Int) async {
        guard index == items.count - 5 || index == items.count - 1, let ask = shown, ask == asked, items.count < page?.total ?? 0 else { return }
        await load(model, ask, offset: items.count)
    }

    /// Asks when the page opens or wants something else, and again and again while the PC reads.
    func follow(_ model: AppModel, _ ask: PaidAsk) async {
        if !ask.words.isEmpty { try? await Task.sleep(for: .milliseconds(250)) } // still typing
        let pulse = Pulse()
        while !Task.isCancelled, model.paidOn {
            let p = await pulse.next { await load(model, ask) }
            if let p, !p.running, !pulse.follows { return }
            await pulse.rest(model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    func look(_ model: AppModel) async {
        if await model.tellFriends("paid_look", with: "") { round += 1 }
    }
}

/// What starts the question anew.
private struct Wanted: Hashable { var ask: PaidAsk, round: Int, on: Bool }

/// What the games have really cost (v3.3.0), out of the purchase history the PC reads.
struct PaidView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var table = PaidTable()
    @State private var ask = PaidAsk()

    private func label(_ key: String) -> String {
        switch key {
        case PaidAsk.refund: return "\(t("pay_refundable")) (\((table.page?.refundable ?? 0).formatted()))"
        case PaidAsk.unknown: return t("pay_state_unknown")
        default: return t("nw_all")
        }
    }

    var body: some View {
        let p = table.page
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                PaidPicks(keys: [PaidAsk.all, PaidAsk.refund, PaidAsk.unknown], label: label, chosen: ask.show) { ask.show = $0 }
                if let p { PaidSums(page: p) }
                if p == nil || p?.running == true {
                    HStack(spacing: 10) {
                        ProgressView()
                        Text(t("pay_looking")).font(.footnote).foregroundStyle(Color.soft)
                    }
                } else if model.ping?.can("paid_look") == true {
                    Button(t("pay_look"), systemImage: "arrow.clockwise") { Task { await table.look(model) } }.siaButton(d)
                }
                ForEach(Array(table.items.enumerated()), id: \.offset) { i, r in
                    PaidLine(row: r).task { await table.more(model, at: i) }
                    if i < table.items.count - 1 { Divider() }
                }
                if let p, p.total == 0, p.at > 0 { Text(t("cl_empty")).font(.subheadline).foregroundStyle(Color.soft) }
                Text(t("pay_phone")).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading)
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await table.load(model, ask) }
        .background { PageBackdrop() }
        .navigationTitle(t("pay_title"))
        .navigationBarTitleDisplayMode(.inline)
        .searchable(text: $ask.words, prompt: t("fc_search"))
        .task(id: Wanted(ask: ask, round: table.round, on: model.paidOn)) { await table.follow(model, ask) }
    }
}

/// The sums as plain lines, and what went wrong.
private struct PaidSums: View {
    var page: PaidPage
    var body: some View {
        VStack(alignment: .leading, spacing: 4) {
            if !page.error.isEmpty { Label(t("pay_err_\(page.error)"), systemImage: "exclamationmark.triangle").font(.subheadline).foregroundStyle(Sia.warn) }
            if page.at > 0 {
                Text(t("pay_sum", cash(page.spent, page.currency), page.games.formatted())).font(.headline)
                Group {
                    if let rate = page.perHour { Text(t("pay_per_hour", fmtMoney(rate, page.currency))) }
                    if page.refunded > 0 { Text(t("pay_refunded", cash(page.refunded, page.currency))) }
                    if !page.years.isEmpty { Text(page.years.map { "\($0.year): \(cash($0.cents, page.currency))" }.joined(separator: " · ")) }
                    if page.unknown > 0 { Text(t("pay_unknown", page.unknown.formatted())) }
                    Text(t("pay_checked", fmtWhen(page.at)))
                }
                .font(.footnote).foregroundStyle(Color.soft)
            } else if page.error.isEmpty, !page.running {
                Text(t("pay_never")).font(.subheadline).foregroundStyle(Color.soft)
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }
}

/// One plain line: what and when on the left, the price and what an hour has cost on the right.
private struct PaidLine: View {
    @Environment(\.design) private var d
    var row: PaidRow

    private var line: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(row.name).font(.subheadline.weight(.semibold))
                Text([fmtDay(row.at), paidState(row)].filter { !$0.isEmpty }.joined(separator: " · ")).font(.caption)
                    .foregroundStyle(row.until > 0 && !row.back ? d.accent : Color.soft)
            }
            Spacer(minLength: 0)
            VStack(alignment: .trailing, spacing: 3) {
                Text((row.guess ? "≈ " : "") + cash(row.cents, row.currency)).font(.subheadline.weight(.semibold)).monospacedDigit().foregroundStyle(row.back ? Color.soft : Color.primary)
                if let rate = row.perHour { Text("\(fmtMoney(rate, row.currency)) / h").font(.caption).monospacedDigit().foregroundStyle(Color.soft) }
            }
        }
        .multilineTextAlignment(.leading)
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }

    var body: some View {
        if row.appid > 0 {
            NavigationLink(value: Route.game(appid: row.appid, name: row.of.isEmpty ? row.name : row.of)) { line }.buttonStyle(.plain)
        } else {
            line
        }
    }
}

/// One of several, side by side; the row scrolls when the words are long.
private struct PaidPicks: View {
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
