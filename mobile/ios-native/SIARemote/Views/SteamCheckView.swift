import SwiftUI
import UIKit

/// `22 of 26 answers are as expected · different: 1`
func checkSum(_ p: CheckPage) -> String {
    guard p.at > 0 else { return t("ck_s_new") }
    var out = [t("ck_sum_good", p.good.formatted(), (p.good + p.changed + p.trouble).formatted())]
    if p.changed > 0 { out.append(t("ck_sum_changed", p.changed.formatted())) }
    if p.trouble > 0 { out.append(t("ck_sum_trouble", p.trouble.formatted())) }
    if p.skipped > 0 { out.append(t("ck_sum_skipped", p.skipped.formatted())) }
    return out.joined(separator: " · ")
}

/// What starts the question anew.
private struct Wanted: Hashable { var round: Int, on: Bool }

/// The Steam check (v3.3.7): which question of the PC does Steam still answer as expected, and what needs it?
struct SteamCheckView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var page: CheckPage?
    @State private var round = 0 // counts what was started from here: the page looks at once
    @State private var one: CheckRow?

    var body: some View {
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 12) {
                if let p = page { work(p) } else { ProgressView() }
                ForEach(page?.groups ?? []) { group in
                    Text(group.title).font(.subheadline.weight(.semibold)).foregroundStyle(d.accent).padding(.top, 8)
                    ForEach(group.rows) { r in
                        Button { one = r } label: { CheckLine(row: r) }.buttonStyle(.plain)
                        if r.id != group.rows.last?.id { Divider() }
                    }
                }
                note(t("ck_hint"))
                note(t("ck_phone"))
            }
            .padding()
        }
        .scrollContentBackground(.hidden)
        .siaRehearsalScroll()
        .refreshable { await load() }
        .background { PageBackdrop() }
        .navigationTitle(t("ck_title"))
        .navigationBarTitleDisplayMode(.inline)
        .task(id: Wanted(round: round, on: model.checkOn)) { await follow() }
        .sheet(item: $one) { r in
            CheckDetails(row: r, may: model.can("check_look") && page?.running == false) { tell("look", r.id) }
        }
    }

    private func note(_ words: String) -> some View { Text(words).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading) }

    /// How it stands, what the PC is doing and what it can be told to do.
    @ViewBuilder private func work(_ p: CheckPage) -> some View {
        Text(checkSum(p)).font(.headline)
        if p.running {
            ProgressView(value: p.of > 0 ? min(1, Double(max(0, p.n - 1)) / Double(p.of)) : 0).tint(d.accent)
            note(p.n > 0 ? t("ck_step", p.n.formatted(), p.of.formatted(), p.asking) : t("ck_running"))
            if model.can("check_stop") { Button(t("stop"), systemImage: "stop.fill") { tell("stop") }.siaButton(d) }
        } else {
            if p.at > 0 { note(t("ck_at", fmtWhen(p.at))) }
            if model.can("check_look") { Button(t("ck_look"), systemImage: "arrow.clockwise") { tell("look") }.siaButton(d) }
        }
        if p.at > 0, !p.report.isEmpty {
            Button(t("ck_copy"), systemImage: "doc.on.doc") { UIPasteboard.general.string = p.report; Haptics.success(model.prefs) }.siaButton(d)
        }
    }

    private func load() async { if let p = await model.steamCheck() { page = p } }

    /// Asks when the page opens, soon again while the PC works, else every minute.
    private func follow() async {
        let pulse = Pulse()
        while !Task.isCancelled, model.checkOn {
            await pulse.next { await load() }
            await pulse.rest(page?.running == false ? 60_000 : model.reach == .cloudflare ? 6000 : 2000)
        }
    }

    private func tell(_ what: String, _ probe: String = "") {
        Task { if await model.checkDo(what, probe: probe) { round += 1 } }
    }
}

private extension CheckRow {
    var tint: Color { changed ? .red : fine || skipped ? .soft : Sia.warn }
    var mark: String { fine ? "checkmark" : changed ? "xmark" : skipped ? "minus" : "exclamationmark" }
}

/// One plain line: what is asked, and how Steam answers.
private struct CheckLine: View {
    var row: CheckRow

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            VStack(alignment: .leading, spacing: 3) {
                Text(row.name).font(.subheadline.weight(.semibold))
                Text(row.text + (row.slow ? " (\(t("ck_slow_tag")))" : "")).font(.footnote).foregroundStyle(row.tint)
            }
            Spacer(minLength: 0)
            Image(systemName: row.mark).font(.footnote.weight(.bold)).foregroundStyle(row.tint).accessibilityHidden(true)
        }
        .multilineTextAlignment(.leading)
        .contentShape(Rectangle())
        .accessibilityElement(children: .combine)
    }
}

/// What the answer means, what needs it, and the question once more.
private struct CheckDetails: View {
    @Environment(\.dismiss) private var dismiss
    var row: CheckRow
    var may: Bool
    var go: () -> Void

    var body: some View {
        NavigationStack {
            List {
                Section {
                    Text(row.text).foregroundStyle(row.tint)
                    if !row.why.isEmpty { Text(row.why) }
                }
                Section {
                    LabeledContent(t("ck_col_uses"), value: row.uses)
                    if row.good > 0 { LabeledContent(t("ck_col_good"), value: fmtWhen(row.good)) }
                    if !row.tech.isEmpty { Text(row.tech).font(.footnote).foregroundStyle(Color.secondary) }
                }
                if may { Button(t("ck_look"), systemImage: "arrow.clockwise") { go(); dismiss() } }
            }
            .navigationTitle(row.name)
            .navigationBarTitleDisplayMode(.inline)
            .toolbar { ToolbarItem(placement: .cancellationAction) { Button(t("back")) { dismiss() } } }
        }
        .presentationDetents([.medium, .large])
    }
}
