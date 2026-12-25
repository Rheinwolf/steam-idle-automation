import SwiftUI

/// The version of the app; a tap opens the change log (v4.6.8).
struct VersionButton: View {
    @Environment(AppModel.self) private var model
    @State private var open = false
    @State private var newest: PhoneRelease?
    var body: some View {
        Button { open = true } label: {
            HStack(spacing: 6) {
                Text(t("app_version", AppInfo.version))
                Text("·")
                Text(newest.map { t("upd_new", $0.version) } ?? t("cl_title")).fontWeight(.semibold)
                Image(systemName: "chevron.right").imageScale(.small)
            }
            .contentShape(Rectangle())
        }
        .buttonStyle(.borderless)
        .accessibilityIdentifier("changelog")
        .task(id: model.prefs.updateTell) { newest = model.prefs.updateTell && PhoneRelease.byHand ? await LogLoader().newest() : nil }
        .sheet(isPresented: $open) {
            NavigationStack {
                ChangeLogView().toolbar { ToolbarItem(placement: .confirmationAction) { Button(t("ios_done")) { open = false } } }
            }
        }
    }
}

/// Every version, newest first: the copy on this phone at once, the newest one as soon as GitHub answers.
struct ChangeLogView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var entries: [LogEntry] = []
    @State private var unfinished: Set<String> = []
    @State private var english = false
    @State private var offline = false
    @State private var loading = true
    @State private var query = ""
    @State private var toggled: Set<String> = []
    @State private var newest: PhoneRelease?

    private struct Wish: Equatable { var others: Bool, tests: Bool }
    private var wish: Wish { Wish(others: model.prefs.logOthers, tests: model.prefs.logTests) }

    var body: some View {
        let shown = query.isEmpty ? entries : entries.filter { ChangeLog.matches($0, query) }
        ScrollView {
            LazyVStack(spacing: d.spacing) {
                if let newest, query.isEmpty, model.prefs.updateTell, PhoneRelease.byHand { update(newest) }
                if loading { Label { Text(t("cl_loading")) } icon: { ProgressView() }.font(.footnote).foregroundStyle(Color.soft) }
                if offline { note(t("cl_offline"), "wifi.slash") }
                if english { note(t("cl_english"), "globe") }
                ForEach(shown) { card($0, open: !query.isEmpty || (shown.prefix(3).contains($0) != toggled.contains($0.version))) }
                if shown.isEmpty && !loading { Text(t("cl_empty")).foregroundStyle(Color.soft).padding(.top, 40) }
            }
            .padding()
        }
        .searchable(text: $query, prompt: t("cl_search"))
        .refreshable { await load() }
        .scrollContentBackground(.hidden)
        .background { PageBackdrop() }
        .navigationTitle(t("cl_title"))
        .navigationBarTitleDisplayMode(.inline)
        .toolbar {
            ToolbarItem(placement: .topBarTrailing) {
                Menu {
                    Toggle(t("cl_others"), isOn: pref(\.logOthers))
                    Toggle(t("cl_tests"), isOn: pref(\.logTests))
                    if PhoneRelease.byHand { Toggle(t("upd_tell_new"), isOn: pref(\.updateTell)) }
                } label: { Image(systemName: "line.3.horizontal.decrease.circle") }
                    .accessibilityLabel(t("ping_options"))
            }
        }
        .task(id: wish) { await load() }
    }

    private func load() async {
        loading = true
        let loader = LogLoader(), wish = self.wish, language = L10n.language
        await show(loader.stored(), wish, language)
        let got = await loader.load(language, others: wish.others)
        guard !Task.isCancelled else { return }
        await show(got.cache, wish, language)
        offline = got.offline
        loading = false
    }

    /// Some hundred kilobytes of text: put together beside the screen, not on it.
    private func show(_ cache: LogCache, _ wish: Wish, _ language: String) async {
        let got = await Task.detached(priority: .userInitiated) {
            let (texts, english) = cache.texts(language)
            return (ChangeLog.build(texts, others: wish.others, tests: wish.tests), english)
        }.value
        guard !Task.isCancelled else { return }
        (entries, english) = got
        unfinished = Set(cache.unfinished)
        newest = cache.newest.flatMap { ChangeLog.isNewer($0.version, AppInfo.version) ? $0 : nil }
    }

    /// iOS lets nobody but Apple's own ways replace an app, so this only leads to the file.
    private func update(_ new: PhoneRelease) -> some View {
        VStack(alignment: .leading, spacing: 10) {
            Label(t("upd_new", new.version), systemImage: "arrow.down.circle.fill").font(.headline).foregroundStyle(d.accent)
            Text(t("upd_iphone")).font(.subheadline)
            Link(destination: new.url) { Label(t("upd_file"), systemImage: "arrow.down.doc").frame(maxWidth: .infinity) }.siaButton(d)
        }
        .padding(16).frame(maxWidth: .infinity, alignment: .leading)
        .siaCard(d)
    }

    private func note(_ text: String, _ icon: String) -> some View {
        Label(text, systemImage: icon).font(.footnote).padding(12).frame(maxWidth: .infinity, alignment: .leading).siaCard(d, radius: 16)
    }

    private func marks(_ v: String) -> [(String, Color)] {
        var out: [(String, Color)] = []
        if v == AppInfo.version { out.append((t("cl_installed"), Sia.ok)) }
        if v == model.status?.version { out.append((t("cl_on_pc"), d.accent)) }
        if ChangeLog.isNewer(v, AppInfo.version) { out.append((t("cl_new"), Sia.warn)) }
        if unfinished.contains(v) { out.append(("(\(t("cl_preview")))", Color.soft)) }
        return out
    }

    private func card(_ e: LogEntry, open: Bool) -> some View {
        VStack(alignment: .leading, spacing: 10) {
            Button {
                withAnimation(.spring(duration: 0.3)) { toggled.formSymmetricDifference([e.version]) }
            } label: {
                VStack(alignment: .leading, spacing: 6) {
                    HStack(alignment: .firstTextBaseline) {
                        Text("v\(e.version)").font(.title3.weight(.heavy))
                        Text(e.date).font(.footnote).foregroundStyle(Color.soft)
                        Spacer()
                        Image(systemName: "chevron.down").font(.footnote.weight(.semibold)).foregroundStyle(.secondary)
                            .rotationEffect(.degrees(open ? 180 : 0))
                    }
                    let marks = self.marks(e.version)
                    if !marks.isEmpty {
                        HStack(spacing: 10) {
                            ForEach(marks, id: \.0) { Text($0.0).foregroundStyle($0.1) }
                        }
                        .font(.caption.weight(.bold))
                    }
                    if !open, let first = e.parts.first.flatMap({ ChangeLog.lines($0.text).first }) {
                        Text(first.spans.map(\.text).joined()).font(.footnote).foregroundStyle(Color.soft).lineLimit(2).multilineTextAlignment(.leading)
                    }
                }
                .contentShape(Rectangle())
            }
            .buttonStyle(.plain)
            .disabled(!query.isEmpty)
            .accessibilityAddTraits(.isHeader)
            if open {
                if e.parts.isEmpty { Text(t("cl_nothing")).font(.subheadline).foregroundStyle(Color.soft) }
                ForEach(e.parts, id: \.kind) { part in
                    let title = ChangeLog.title(part.kind, e.version)
                    if !title.isEmpty { Text(title).font(.subheadline.weight(.bold)).foregroundStyle(d.accent) }
                    ForEach(Array(ChangeLog.lines(part.text).enumerated()), id: \.offset) { line($0.element) }
                }
            }
        }
        .padding(16).frame(maxWidth: .infinity, alignment: .leading)
        .siaCard(d)
    }

    @ViewBuilder private func line(_ l: ChangeLog.Line) -> some View {
        let text = l.spans.reduce(Text("")) { all, s in
            let piece = Text(verbatim: s.text)
            switch s.style {
            case "b": return all + piece.bold()
            case "i": return all + piece.italic()
            case "code": return all + piece.monospaced()
            default: return all + piece
            }
        }
        switch l.kind {
        case "li":
            HStack(alignment: .firstTextBaseline, spacing: 8) { Text("•").foregroundStyle(d.accent); text }.font(.subheadline)
        case "p": text.font(.subheadline)
        default: text.font(.subheadline.weight(.bold)).padding(.top, 4).accessibilityAddTraits(.isHeader)
        }
    }

    private func pref(_ key: WritableKeyPath<AppPrefs, Bool>) -> Binding<Bool> {
        Binding(get: { model.prefs[keyPath: key] }, set: { v in var p = model.prefs; p[keyPath: key] = v; model.setPrefs(p) })
    }
}
