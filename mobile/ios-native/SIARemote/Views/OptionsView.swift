import SwiftUI

/// The settings of the program (v2.9.8): the same pages as in its window, with a search over all of them.
struct OptionsView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.dismiss) private var dismiss
    @State private var words = ""
    @State private var path: [OptionMenu.Entry] = []
    @State private var desk = OptionDesk()

    var body: some View {
        NavigationStack(path: $path) {
            Form {
                if !model.optionError.isEmpty { OptionTrouble(text: model.optionError) }
                if let menu = model.optionMenu {
                    if !menu.change { Text(t("pcset_look")).font(.footnote).foregroundStyle(.secondary).listRowBackground(RowBackground()) }
                    if searching { hits } else { areas(menu) }
                } else if model.optionError.isEmpty {
                    ProgressView().frame(maxWidth: .infinity).listRowBackground(Color.clear)
                }
            }
            .scrollContentBackground(.hidden)
            .navigationTitle(t("pcset_title"))
            .navigationBarTitleDisplayMode(.inline)
            .searchable(text: $words, placement: .navigationBarDrawer(displayMode: .always), prompt: t("pcset_search"))
            .autocorrectionDisabled()
            .toolbar { ToolbarItem(placement: .confirmationAction) { Button(t("ios_done")) { dismiss() } } }
            .modifier(OptionSaveBar(desk: desk, group: ""))
            .navigationDestination(for: OptionMenu.Entry.self) { OptionPageView(page: $0, desk: desk) }
            .modifier(OptionDialogs(desk: desk, active: path.isEmpty))
        }
        .presentationBackground(.ultraThinMaterial)
        .task(id: model.rights) { await model.loadOptionMenu() }
        .task(id: words) {
            if searching { // while somebody is still typing, nothing is asked
                try? await Task.sleep(for: .milliseconds(350))
                if Task.isCancelled { return }
            }
            await model.findOptions(words)
        }
        .onChange(of: model.conn) { _, now in if now == .out { dismiss() } }
        #if DEBUG
        .task { // for the pictures of the simulator
            if ProcessInfo.processInfo.environment["SIA_TAB"] == "options-run" { path = [.init(key: "run", title: "")] }
        }
        #endif
    }

    private var searching: Bool { !words.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty }

    @ViewBuilder private func areas(_ menu: OptionMenu) -> some View {
        ForEach(menu.areas, id: \.title) { area in
            Section(area.title) { ForEach(area.pages) { NavigationLink($0.title, value: $0) } }.listRowBackground(RowBackground())
        }
        if menu.hidden > 0 { Section {} footer: { Text(t("pcset_hidden", menu.hidden)) } }
    }

    @ViewBuilder private var hits: some View {
        if let hits = model.optionHits {
            ForEach(hits.groups) { group in
                Section(group.page.title) {
                    ForEach(group.options) { OptionRow(option: $0, desk: desk) }
                    NavigationLink(group.page.title, value: group.page)
                }
                .listRowBackground(RowBackground())
            }
            if hits.groups.isEmpty { Text(t("pcset_none")).foregroundStyle(.secondary).listRowBackground(RowBackground()) }
            if hits.more { Section {} footer: { Text(t("pcset_many")) } }
        }
    }
}

/// The Playtime page's way to its plan (v3.1.7): the same page as in the settings, on its own.
struct PlanView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.dismiss) private var dismiss
    @State private var desk = OptionDesk()

    var body: some View {
        NavigationStack {
            OptionPageView(page: .init(key: "run", title: t("play_plan")), desk: desk)
                .toolbar { ToolbarItem(placement: .confirmationAction) { Button(t("ios_done")) { dismiss() } } }
        }
        .presentationBackground(.ultraThinMaterial)
        .onChange(of: model.conn) { _, now in if now == .out { dismiss() } }
    }
}

/// The buttons that move, add or remove a block.
private struct StepRow: View {
    @Environment(AppModel.self) private var model
    let steps: [PcOption]
    let desk: OptionDesk

    var body: some View {
        let mine = steps.filter(\.lock.isEmpty)
        if !mine.isEmpty {
            ViewThatFits(in: .horizontal) {
                HStack(spacing: 10) { buttons(mine) }
                VStack(alignment: .leading, spacing: 10) { buttons(mine) }
            }
        }
    }

    private func buttons(_ all: [PcOption]) -> some View {
        ForEach(all) { o in
            let away = o.step == "drop" || o.step == "gone"
            Button(role: away ? .destructive : nil) { desk.send(model, o.key, o.value) } label: {
                Label(o.name, systemImage: ["up": "arrow.up", "down": "arrow.down", "add": "plus"][o.step] ?? "trash").lineLimit(1)
            }
            .buttonStyle(.bordered).controlSize(.small) // with a plain style the whole row would be one button
        }
    }
}

/// One page: its sections, and what is meant for experts folded away as in the window.
private struct OptionPageView: View {
    @Environment(AppModel.self) private var model
    let page: OptionMenu.Entry
    let desk: OptionDesk
    @State private var advanced = false

    var body: some View {
        Form {
            if !model.optionError.isEmpty { OptionTrouble(text: model.optionError) }
            if let now = model.optionPages[page.key] {
                if !now.change { Text(t("pcset_look")).font(.footnote).foregroundStyle(.secondary).listRowBackground(RowBackground()) }
                if !now.hint.isEmpty { Section {} footer: { Text(now.hint) } }
                parts(now.parts.filter { !$0.advanced })
                let more = now.parts.filter(\.advanced)
                if !more.isEmpty {
                    Button { withAnimation { advanced.toggle() } } label: {
                        HStack {
                            Label(t("pcset_more"), systemImage: "slider.horizontal.3")
                            Spacer()
                            Image(systemName: "chevron.down").rotationEffect(.degrees(advanced ? 180 : 0)).foregroundStyle(.secondary)
                        }
                    }
                    .listRowBackground(RowBackground())
                    if advanced { parts(more) }
                }
                if now.more { Section {} footer: { Text(t("pcset_rest")) } }
            } else if model.optionError.isEmpty {
                ProgressView().frame(maxWidth: .infinity).listRowBackground(Color.clear)
            }
        }
        .scrollContentBackground(.hidden)
        .navigationTitle(model.optionPages[page.key]?.title ?? page.title)
        .navigationBarTitleDisplayMode(.inline)
        .modifier(OptionSaveBar(desk: desk, group: page.key))
        .task(id: model.rights) { await model.loadOptions(page.key) }
        .modifier(OptionDialogs(desk: desk, active: true))
    }

    private func parts(_ all: [OptionPage.Part]) -> some View {
        ForEach(Array(all.enumerated()), id: \.offset) { _, part in
            Section {
                ForEach(OptionPage.rows(part.options), id: \.[0].id) { row in
                    if row[0].step.isEmpty { OptionRow(option: row[0], desk: desk) } else { StepRow(steps: row, desk: desk) }
                }
            } header: { if !part.title.isEmpty { Text(part.title) } } footer: { if !part.hint.isEmpty { Text(part.hint) } }
            .listRowBackground(RowBackground())
        }
    }
}

/// v3.1.6: below the page, as long as something is changed but not saved.
private struct OptionSaveBar: ViewModifier {
    @Environment(AppModel.self) private var model
    let desk: OptionDesk
    let group: String
    @State private var busy = false

    func body(content: Content) -> some View {
        content.safeAreaInset(edge: .bottom) {
            if !model.optionDrafts.isEmpty {
                VStack(alignment: .leading, spacing: 6) {
                    Text(t("pcset_open", model.optionDrafts.count)).font(.headline)
                    Text(t("pcset_open_hint")).font(.footnote).foregroundStyle(.secondary)
                    HStack {
                        Button(t("pcset_drop"), role: .destructive) { Task { await model.dropOptions(group) } }.buttonStyle(.bordered)
                        Spacer()
                        Button(t("pcset_save")) { Task { busy = true; desk.said = await model.saveOptions(group); busy = false } }.buttonStyle(.borderedProminent)
                    }
                    .disabled(busy)
                }
                .padding(16)
                .frame(maxWidth: .infinity)
                .background(.regularMaterial)
            }
        }
    }
}

private struct OptionTrouble: View {
    let text: String
    var body: some View { Label(text, systemImage: "exclamationmark.triangle.fill").foregroundStyle(Sia.warn).listRowBackground(RowBackground()) }
}

/// One setting as a row. What cannot be changed from here shows its value and why.
private struct OptionRow: View {
    @Environment(AppModel.self) private var model
    let option: PcOption
    let desk: OptionDesk

    var body: some View {
        let o = shown, now = o.value
        VStack(alignment: .leading, spacing: 4) {
            if o.kind == "note" {
                Text(o.name).font(.footnote).foregroundStyle(o.warn ? Sia.warn : Color.secondary)
            } else if o.kind == "pc" {
                Label(o.name, systemImage: "desktopcomputer")
            } else if o.button {
                Button { desk.press(model, o.key) } label: { Label(o.name, systemImage: "play.fill") }.disabled(!o.lock.isEmpty)
            } else if !o.open {
                pair(o, now, Color.secondary)
            } else if o.kind == "switch" {
                Toggle(o.name, isOn: Binding(get: { now.isOn }, set: { send(.flag($0)) }))
            } else if o.kind == "choice" {
                Picker(o.name, selection: Binding(get: { now }, set: { send($0) })) {
                    ForEach(o.choices, id: \.self) { Text($0.text).tag($0.value) }
                    if !o.choices.contains(where: { $0.value == now }) { Text(o.words(now)).tag(now) }
                }
            } else {
                Button { desk.editing = o } label: { pair(o, now, Color.accentColor).contentShape(Rectangle()) }.buttonStyle(.plain)
            }
            if o.kind != "note" {
                if !o.hint.isEmpty { small(o.hint) }
                if o.open && !o.recommended { small(t("pcset_default", o.normalText)) }
                if let why = ["pc": "pcset_only_pc", "admin": "pcset_only_admin", "long": "pcset_long"][o.lock] { Label(t(why), systemImage: "lock").font(.footnote).foregroundStyle(.secondary) }
            }
        }
        .opacity(o.on ? 1 : 0.5)
    }

    /// With what was chosen here and is not on the PC yet.
    private var shown: PcOption { option.with(model.optionDrafts[option.key] ?? model.setting[option.key]) }

    private func small(_ text: String) -> some View { Text(text).font(.footnote).foregroundStyle(.secondary) }

    /// A long value goes below its name.
    private func pair(_ o: PcOption, _ now: OptionValue, _ color: Color) -> some View {
        ViewThatFits(in: .horizontal) {
            HStack { Text(o.name).lineLimit(1); Spacer(minLength: 12); Text(o.words(now)).lineLimit(1).foregroundStyle(color) }
            VStack(alignment: .leading, spacing: 2) { Text(o.name); Text(o.words(now)).foregroundStyle(color) }.frame(maxWidth: .infinity, alignment: .leading)
        }
    }

    private func send(_ value: OptionValue) { if value != shown.value { desk.send(model, option.key, value) } }
}

/// What belongs to a change: the question of the PC, a refusal, and the field for a number or a text.
@MainActor @Observable private final class OptionDesk {
    struct Doubt { let key: String, value: OptionValue, text: String }
    var doubt: Doubt?
    var said = ""
    var editing: PcOption?
    /// Entered in the sheet; it goes out when the sheet is gone, because a question cannot appear above a closing sheet.
    var entered: (key: String, value: OptionValue)?

    func press(_ model: AppModel, _ key: String) { Task { said = await model.pressOption(key) } }

    func send(_ model: AppModel, _ key: String, _ value: OptionValue, sure: Bool = false) {
        Task {
            let answer = await model.setOption(key, value, sure: sure)
            if !answer.ask.isEmpty { doubt = Doubt(key: key, value: value, text: answer.ask) } else { said = answer.say }
        }
    }
}

/// Only the page on top (`active`) shows them, a page below cannot.
private struct OptionDialogs: ViewModifier {
    @Environment(AppModel.self) private var model
    @Bindable var desk: OptionDesk
    let active: Bool

    func body(content: Content) -> some View {
        content
            .alert(t("pcset_title"), isPresented: Binding(get: { active && desk.doubt != nil }, set: { if !$0 { desk.doubt = nil } }), presenting: desk.doubt) { d in
                Button(t("pcset_sure")) { desk.send(model, d.key, d.value, sure: true) }
                Button(t("cancel"), role: .cancel) {}
            } message: { Text($0.text) }
            .alert(desk.said, isPresented: Binding(get: { active && !desk.said.isEmpty }, set: { if !$0 { desk.said = "" } })) { Button(t("ios_done")) {} }
            .sheet(item: Binding(get: { active ? desk.editing : nil }, set: { desk.editing = $0 }), onDismiss: {
                if let new = desk.entered { desk.entered = nil; desk.send(model, new.key, new.value) }
            }) { o in OptionEditor(option: o) { desk.entered = $0 == o.value ? nil : (o.key, $0) } }
    }
}

private struct OptionEditor: View {
    @Environment(\.dismiss) private var dismiss
    let option: PcOption
    let done: (OptionValue) -> Void
    @State private var typed = ""
    @State private var chosen: [OptionValue] = []
    @FocusState private var focus: Bool

    private var new: OptionValue? {
        switch option.kind {
        case "number": return option.read(typed)
        case "multi": return .many(option.choices.map(\.value).filter(chosen.contains)) // in the order of the PC
        default: return .text(typed.replacingOccurrences(of: "\n", with: ",").trimmingCharacters(in: .whitespaces))
        }
    }

    var body: some View {
        let o = option
        NavigationStack {
            Form {
                Section {
                    if o.kind == "multi" {
                        ForEach(o.choices, id: \.self) { c in
                            Toggle(c.text, isOn: Binding(get: { chosen.contains(c.value) }, set: { on in if on { chosen.append(c.value) } else { chosen.removeAll { $0 == c.value } } }))
                        }
                    } else {
                        TextField(o.name, text: $typed, axis: o.kind == "ids" || o.kind == "words" ? .vertical : .horizontal)
                            .keyboardType(o.kind != "number" ? .default : o.low < 0 ? .numbersAndPunctuation : o.digits > 0 ? .decimalPad : .numberPad)
                            .autocorrectionDisabled().textInputAutocapitalization(.never).focused($focus)
                    }
                } header: { Text(o.name) } footer: {
                    if o.kind == "number" { Text(t("pcset_range", o.shown(o.low), o.shown(o.high))).foregroundStyle(new == nil ? Sia.bad : Color.secondary) }
                }
                if !o.normalText.isEmpty { Button("\(t("pcset_back")) (\(o.normalText))") { finish(o.normal) } }
            }
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .cancellationAction) { Button(t("cancel")) { dismiss() } }
                ToolbarItem(placement: .confirmationAction) { Button(t("pcset_save")) { if let new { finish(new) } }.disabled(new == nil) }
            }
        }
        .presentationDetents([.medium, .large])
        .onAppear { typed = o.kind == "number" ? o.typing(o.value.number) : o.value.text; chosen = o.value.many; focus = o.kind != "multi" }
    }

    private func finish(_ value: OptionValue) { done(value); dismiss() }
}
