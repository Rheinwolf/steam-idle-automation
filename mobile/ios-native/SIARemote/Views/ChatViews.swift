import SwiftUI
import UniformTypeIdentifiers

/// All chats, and everybody one could write to (v2.5.8).
struct ChatsView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var making = false

    var body: some View {
        let s = model.chat?.state
        ScrollView {
            VStack(spacing: d.spacing) {
                let problem = model.chat == nil ? t("ch_shut") : !model.chatError.isEmpty ? model.chatError : (model.ping?.canChat == false ? t("ch_missing") : "")
                if !problem.isEmpty { ChatWarning(text: problem) }
                if s?.circle.was != nil { SyncNews().padding(16).siaCard(d, tint: d.accent, radius: max(12, d.radius - 4)) }
                if let s, let who = s.asking.first { SyncAsk(who: who, name: s.title(who)).padding(16).siaCard(d, tint: d.accent, radius: max(12, d.radius - 4)) }
                if let s, !s.order.isEmpty {
                    LazyVStack(spacing: 10) { ForEach(s.order, id: \.self) { ChatRow(id: $0, state: s) } }
                } else if s != nil {
                    VStack(spacing: 18) {
                        Image(systemName: "lock.bubble.fill").font(.system(size: 64)).foregroundStyle(d.accent)
                        Text(t(model.chatOn ? "ch_empty" : "ch_hint")).foregroundStyle(Color.soft).multilineTextAlignment(.center)
                    }
                    .padding(.vertical, 50).padding(.horizontal, 20)
                }
                if let s, s.mayWrite, s.people.values.contains(where: \.canGet) {
                    Button { making = true } label: { Label(t("ch_group_new"), systemImage: "person.3.fill").frame(maxWidth: .infinity) }
                        .siaButton(d).controlSize(.large)
                }
                NavigationLink { ChatSafeView() } label: {
                    HStack {
                        Label(t("ch_safe"), systemImage: "checkmark.shield.fill")
                        Spacer()
                        Image(systemName: "chevron.right").font(.footnote.weight(.semibold)).foregroundStyle(.tertiary)
                    }
                    .padding(14).contentShape(Rectangle()).siaCard(d, radius: max(12, d.radius - 4))
                }
                .buttonStyle(.plain)
            }
            .padding()
        }
        .refreshable { await model.syncChat() }
        .scrollContentBackground(.hidden)
        .background { PageBackdrop() }
        .navigationTitle(t("ch_title"))
        .navigationBarTitleDisplayMode(.large)
        .toolbar {
            ToolbarItem(placement: .topBarTrailing) {
                NavigationLink { ChatSettingsView() } label: { Image(systemName: "slider.horizontal.3") }.accessibilityLabel(t("tab_settings"))
            }
        }
        .sheet(isPresented: $making) { if let s { GroupSheet(title: t("ch_group_new"), state: s) { name, who in model.talk { $0.setGroup("", name, who) } } } }
    }
}

private struct ChatWarning: View {
    @Environment(\.design) private var d
    var text: String
    var body: some View {
        Label(text, systemImage: "exclamationmark.triangle.fill").font(.footnote.weight(.medium))
            .padding(12).frame(maxWidth: .infinity, alignment: .leading).siaCard(d, tint: Sia.warn, radius: 16)
    }
}

private struct ChatRow: View {
    @Environment(\.design) private var d
    var id: String, state: ChatState

    var body: some View {
        let talk = state.chats[id], last = talk?.msgs.last, unread = talk?.unread ?? 0, person = state.people[id]
        NavigationLink(value: Route.talk(id: id)) {
            HStack(spacing: 12) {
                Image(systemName: person == nil ? "person.3.fill" : (person?.kind == "pc" ? "desktopcomputer" : "iphone"))
                    .font(.headline).foregroundStyle(d.accent).frame(width: 42, height: 42).background(d.accent.opacity(0.16), in: Circle())
                VStack(alignment: .leading, spacing: 2) {
                    Text(state.title(id)).font(.headline).lineLimit(1)
                    let line = line(last)
                    if !line.isEmpty { Text(line).font(.subheadline).foregroundStyle(person?.new == nil ? Color.soft : Sia.warn).lineLimit(1) }
                }
                Spacer(minLength: 0)
                VStack(alignment: .trailing, spacing: 4) {
                    if let last { Text(when(last.t)).font(.caption).foregroundStyle(.secondary) }
                    if unread > 0 { Text("\(unread)").font(.caption2.bold()).monospacedDigit().foregroundStyle(.white).padding(.horizontal, 7).padding(.vertical, 2).background(Sia.bad, in: Capsule()) }
                }
            }
            .padding(12).contentShape(Rectangle())
            .siaCard(d, tint: unread > 0 ? d.accent : nil, radius: max(12, d.radius - 4))
        }
        .buttonStyle(.plain)
        .siaZoomSource(.talk(id: id))
    }

    private func line(_ last: ChatMsg?) -> String {
        if state.people[id]?.new != nil { return t("ch_key_new", state.title(id)) }
        guard let last else { return "" }
        let mine = last.from == state.me
        let text = last.secret && (!last.open || mine) ? t("ch_secret") : last.text.replacingOccurrences(of: "\n", with: " ")
        return mine ? "\(t("ch_you")): \(text)" : text
    }

    private func when(_ unix: Int) -> String {
        let date = Date(timeIntervalSince1970: TimeInterval(unix))
        return Calendar.current.isDateInToday(date) ? date.formatted(date: .omitted, time: .shortened) : date.formatted(date: .numeric, time: .omitted)
    }
}

// MARK: - one chat

struct TalkView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @Environment(\.dismiss) private var dismiss
    @Environment(\.scenePhase) private var phase
    var id: String

    private enum Sheet: Identifiable {
        case number(String), group
        var id: String { switch self { case .number(let who): return who; case .group: return "" } }
    }
    @State private var sheet: Sheet?
    @State private var deleting: ChatMsg?
    @State private var askForget = false
    @State private var limit = 100
    @State private var atEnd = true

    var body: some View {
        if let chat = model.chat {
            let s = chat.state, talk = s.chats[id], group = id.hasPrefix(ChatState.group)
            let inside = group ? (talk?.members.keys.filter { $0 != s.me }.sorted() ?? []) : [id]
            let suspect = inside.first { s.people[$0]?.new != nil }
            VStack(spacing: 0) {
                if let suspect {
                    Button { sheet = .number(suspect) } label: { ChatWarning(text: t("ch_key_new", s.title(suspect))) }
                        .buttonStyle(.plain).padding(.horizontal).padding(.bottom, 6)
                }
                messages(s, talk?.msgs ?? [], group)
            }
            .safeAreaInset(edge: .bottom, spacing: 0) { bottom(s, talk, group, waits: suspect != nil) }
            .background { PageBackdrop() }
            .navigationTitle(s.title(id))
            .navigationBarTitleDisplayMode(.inline)
            .toolbar(.hidden, for: .tabBar)
            .toolbar { bar(s, talk, group) }
            .task(id: FreshKey(count: talk?.msgs.count ?? 0, unread: talk?.unread ?? 0, active: phase == .active)) { read(chat) }
            .task(id: s.nextBurn) {
                guard s.nextBurn > 0 else { return }
                try? await Task.sleep(for: .seconds(max(0, Double(s.nextBurn) - Date().timeIntervalSince1970) + 0.1))
                if !Task.isCancelled { withAnimation { chat.tidy() } }
            }
            .sheet(item: $sheet) { which in
                switch which {
                case .number(let who): NumberSheet(who: who)
                case .group:
                    let owner = talk?.owner ?? ""
                    GroupSheet(title: t("ch_group_edit"), state: s, owner: owner, name: talk?.name ?? "", inside: Set(inside)) { name, who in
                        model.talk { $0.setGroup(id, name, who) }
                        if owner != s.me { model.show(t("ch_sync_sent", s.title(owner))) }
                    }
                }
            }
            .confirmationDialog(t("ch_delete_msg_ask"), isPresented: Binding(get: { deleting != nil }, set: { if !$0 { deleting = nil } }), titleVisibility: .visible, presenting: deleting) { m in
                Button(t("ch_delete_msg"), role: .destructive) { withAnimation { model.talk { $0.takeBack(id, m.id) } } }
                Button(t("cancel"), role: .cancel) {}
            }
            .confirmationDialog(t("ch_delete_chat_ask"), isPresented: $askForget, titleVisibility: .visible) {
                Button(t("ch_delete_chat"), role: .destructive) { dismiss(); model.talk { $0.forget(id) } }
                Button(t("cancel"), role: .cancel) {}
            }
        } else {
            ChatWarning(text: t("ch_shut")).padding().frame(maxWidth: .infinity, maxHeight: .infinity).background { PageBackdrop() }
        }
    }

    private struct FreshKey: Equatable { var count: Int, unread: Int, active: Bool }

    private func read(_ chat: ChatClient) {
        guard phase == .active, let talk = chat.state.chats[id] else { return }
        if talk.unread > 0 || talk.msgs.contains(where: { $0.from != chat.state.me && !$0.open && !$0.secret }) { model.talk { $0.read(id) } }
    }

    @ToolbarContentBuilder private func bar(_ s: ChatState, _ talk: ChatTalk?, _ group: Bool) -> some ToolbarContent {
        ToolbarItem(placement: .principal) {
            VStack(spacing: 1) {
                Text(s.title(id)).font(.headline).lineLimit(1)
                let person = s.people[id]
                let under = group ? s.others(id).map(s.title).joined(separator: ", ") : (person?.gone == false ? t(person?.checked == true ? "ch_checked" : "ch_unchecked") : "")
                if !under.isEmpty { Label(under, systemImage: "lock.fill").labelStyle(.titleAndIcon).font(.caption2).foregroundStyle(.secondary).lineLimit(1) }
            }
        }
        ToolbarItem(placement: .topBarTrailing) {
            Menu {
                if !group, s.people[id] != nil { Button { sheet = .number(id) } label: { Label(t("ch_number"), systemImage: "checkmark.shield") } }
                if group, s.canChange(id) { Button { sheet = .group } label: { Label(t("ch_group_edit"), systemImage: "pencil") } }
                if talk != nil { Button(role: .destructive) { askForget = true } label: { Label(t("ch_delete_chat"), systemImage: "trash") } }
            } label: { Image(systemName: "ellipsis.circle") }
        }
    }

    private func messages(_ s: ChatState, _ all: [ChatMsg], _ group: Bool) -> some View {
        let shown = Array(all.suffix(limit))
        return ScrollViewReader { reader in
            ScrollView {
                LazyVStack(spacing: 3) {
                    if all.count > limit { Button(t("ch_earlier")) { limit += 100 }.padding(8) }
                    ForEach(Array(shown.enumerated()), id: \.element.id) { i, m in
                        let before = i > 0 ? shown[i - 1] : nil, date = Date(timeIntervalSince1970: TimeInterval(m.t))
                        if before.map({ !Calendar.current.isDate(Date(timeIntervalSince1970: TimeInterval($0.t)), inSameDayAs: date) }) ?? true {
                            Text(date.formatted(date: .abbreviated, time: .omitted)).font(.caption.weight(.semibold)).foregroundStyle(.secondary).padding(.vertical, 10)
                        }
                        Bubble(state: s, msg: m, name: group && m.from != s.me && before?.from != m.from ? s.title(m.from) : "", first: before?.from != m.from,
                               uncover: { withAnimation { model.talk { $0.uncover(id, m.id) } } }, delete: { deleting = m })
                    }
                    Color.clear.frame(height: 1).id("end").onAppear { atEnd = true }.onDisappear { atEnd = false }
                }
                .padding(.horizontal).padding(.vertical, 8)
            }
            .defaultScrollAnchor(.bottom)
            .scrollDismissesKeyboard(.interactively)
            .overlay { if all.isEmpty { Text(t("ch_no_msgs")).foregroundStyle(Color.soft).multilineTextAlignment(.center).padding(40) } }
            // stays at the newest message unless the user has scrolled up; an own message always leads there
            .onChange(of: all.last?.id) { if atEnd || all.last?.from == s.me { withAnimation { reader.scrollTo("end", anchor: .bottom) } } }
        }
    }

    @ViewBuilder private func bottom(_ s: ChatState, _ talk: ChatTalk?, _ group: Bool, waits: Bool) -> some View {
        let reach = s.others(id)
        let stop = !model.chatError.isEmpty ? model.chatError
            : model.ping?.canChat == false ? t("ch_missing")
            : !s.mayWrite ? t("ch_no_rights")
            : reach.isEmpty && !waits ? t(group && talk?.out == true ? "ch_group_left" : "ch_gone") : ""
        if !stop.isEmpty { ChatWarning(text: stop).padding() } else if !reach.isEmpty { Composer(id: id).id(id) }
    }
}

private struct Bubble: View {
    @Environment(\.design) private var d
    var state: ChatState, msg: ChatMsg, name: String, first: Bool
    var uncover: () -> Void, delete: () -> Void

    var body: some View {
        let mine = msg.from == state.me, covered = msg.secret && !msg.open
        let shape = UnevenRoundedRectangle(topLeadingRadius: mine || first ? 20 : 6, bottomLeadingRadius: mine ? 20 : 6,
                                           bottomTrailingRadius: mine ? 6 : 20, topTrailingRadius: !mine || first ? 20 : 6, style: .continuous)
        VStack(alignment: mine ? .trailing : .leading, spacing: 2) {
            if !name.isEmpty { Text(name).font(.caption.weight(.semibold)).foregroundStyle(d.accent).padding(.leading, 12) }
            VStack(alignment: .trailing, spacing: 3) {
                if covered { Label(t("ch_covered"), systemImage: "eye.slash.fill").font(.body.weight(.medium)) }
                else { Text(msg.text).frame(alignment: .leading).multilineTextAlignment(.leading) }
                HStack(spacing: 4) {
                    if msg.secret { Image(systemName: "lock.fill").accessibilityLabel(t("ch_secret")) }
                    if msg.burn > 0 {
                        Image(systemName: "timer").accessibilityLabel(t("ch_burn"))
                        if msg.end > 0 { Text(timerInterval: Date()...max(Date(), Date(timeIntervalSince1970: TimeInterval(msg.end))), countsDown: true).monospacedDigit() }
                    }
                    Text(Date(timeIntervalSince1970: TimeInterval(msg.t)).formatted(date: .omitted, time: .shortened))
                    if mine { Text("· \(way)") }
                }
                .font(.caption2).opacity(0.75)
            }
            .padding(.horizontal, 14).padding(.vertical, 8)
            // solid on purpose: a letter has to be read, and glass over a moving ground is hard to read
            .background(covered ? AnyShapeStyle(Sia.warn.opacity(0.35)) : (mine ? AnyShapeStyle(d.accent.opacity(0.45)) : AnyShapeStyle(.regularMaterial)), in: shape)
            .contentShape(shape)
            .onTapGesture { if covered { uncover() } }
            .contextMenu {
                if !covered { Button { copy() } label: { Label(t("ch_copy"), systemImage: "doc.on.doc") } }
                Button(role: .destructive, action: delete) { Label(t("ch_delete_msg"), systemImage: "trash") }
            }
            .accessibilityAddTraits(covered ? .isButton : [])
        }
        .frame(maxWidth: 320, alignment: mine ? .trailing : .leading)
        .frame(maxWidth: .infinity, alignment: mine ? .trailing : .leading)
        .padding(.top, first ? 6 : 0)
        .transition(.scale(scale: 0.8).combined(with: .opacity))
    }

    private var way: String {
        if msg.to.isEmpty { return t("ch_failed") }
        if state.waiting(msg.id) { return t("ch_waiting") }
        if msg.read.isEmpty { return t("ch_sent") }
        return t("ch_read") + (msg.to.count > 1 ? " \(msg.read.count)/\(msg.to.count)" : "")
    }

    /// Stays on this iPhone (no shared clipboard with the Mac) and is gone after two minutes.
    private func copy() {
        UIPasteboard.general.setItems([[UTType.utf8PlainText.identifier: msg.text]], options: [.localOnly: true, .expirationDate: Date(timeIntervalSinceNow: 120)])
    }
}

private struct Composer: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    var id: String
    @State private var text = ""
    @State private var secret = false
    @State private var burn = 0

    var body: some View {
        let bytes = text.trimmingCharacters(in: .whitespacesAndNewlines).utf8.count, fits = (1...ChatClient.maxText).contains(bytes)
        VStack(alignment: .leading, spacing: 8) {
            HStack(spacing: 8) {
                Button { Haptics.tap(model.prefs); secret.toggle() } label: { chip(t("ch_secret"), secret ? "lock.fill" : "lock.open", secret) }
                    .accessibilityAddTraits(secret ? .isSelected : [])
                Menu {
                    Picker(t("ch_burn"), selection: $burn) { ForEach(ChatClient.burns, id: \.self) { Text(t("ch_burn_\($0)")).tag($0) } }
                } label: { chip(burn > 0 ? t("ch_burn_\(burn)") : t("ch_burn"), "timer", burn > 0) }
                Spacer(minLength: 0)
                if bytes > ChatClient.maxText * 3 / 4 { Text("\(bytes) / \(ChatClient.maxText)").font(.caption2).monospacedDigit().foregroundStyle(fits ? Color.secondary : Sia.bad) }
            }
            .buttonStyle(.plain)
            HStack(alignment: .bottom, spacing: 8) {
                TextField(t("ch_input"), text: $text, axis: .vertical).lineLimit(1...6)
                    .autocorrectionDisabled(secret) // the keyboard learns from what it corrects
                    .padding(.horizontal, 16).padding(.vertical, 11)
                    .background(.regularMaterial, in: RoundedRectangle(cornerRadius: 22, style: .continuous))
                Button {
                    let what = text
                    text = ""
                    Haptics.tap(model.prefs)
                    withAnimation { model.talk { $0.write(id, what, secret: secret, burn: burn) } }
                } label: { Image(systemName: "arrow.up").font(.headline.bold()).foregroundStyle(.white).frame(width: 44, height: 44).background(Circle().fill(d.accent.gradient)) }
                    .buttonStyle(.plain).disabled(!fits).opacity(fits ? 1 : 0.4).accessibilityLabel(t("ch_send"))
            }
        }
        .padding(.horizontal).padding(.vertical, 8)
        .onAppear { text = model.drafts[id] ?? ""; secret = model.prefs.chatSecret; burn = model.prefs.chatBurn }
        .onChange(of: text) { _, now in model.drafts[id] = now }
    }

    private func chip(_ label: String, _ icon: String, _ on: Bool) -> some View {
        Label(label, systemImage: icon).font(.footnote.weight(on ? .bold : .regular)).foregroundStyle(on ? d.accent : .primary)
            .padding(.horizontal, 12).padding(.vertical, 7).background(.regularMaterial, in: Capsule())
            .overlay(Capsule().strokeBorder(on ? d.accent : .clear, lineWidth: 1))
    }
}

// MARK: - sheets

/// The 60 digits both devices show.
private struct NumberSheet: View {
    @Environment(AppModel.self) private var model
    @Environment(\.dismiss) private var dismiss
    var who: String

    var body: some View {
        if let chat = model.chat, let p = chat.state.people[who] {
            NavigationStack {
                ScrollView {
                    VStack(spacing: 20) {
                        Image(systemName: p.new != nil ? "exclamationmark.shield.fill" : "checkmark.shield.fill").font(.system(size: 54)).foregroundStyle(p.new != nil ? Sia.warn : Sia.ok)
                        if p.new != nil { Text(t("ch_key_new", p.name)).foregroundStyle(Sia.warn) }
                        Text(t("ch_number_hint"))
                        let digits = chat.number(who).split(separator: " ")
                        Text(stride(from: 0, to: digits.count, by: 3).map { digits[$0..<min($0 + 3, digits.count)].joined(separator: "  ") }.joined(separator: "\n"))
                            .font(.title2.monospaced().bold()).lineSpacing(6).textSelection(.enabled)
                        if p.checked, p.new == nil { Label(t("ch_checked"), systemImage: "checkmark").foregroundStyle(Sia.ok) }
                        Button(t("ch_number_same")) { model.talk { if p.new != nil { $0.accept(who) }; $0.check(who) }; dismiss() }
                            .buttonStyle(.borderedProminent).controlSize(.large)
                        if p.new != nil { Button(t("ch_key_accept"), role: .destructive) { model.talk { $0.accept(who) }; dismiss() } }
                    }
                    .multilineTextAlignment(.center).padding(24)
                }
                .navigationTitle("\(t("ch_number")) · \(p.name)")
                .navigationBarTitleDisplayMode(.inline)
                .toolbar { ToolbarItem(placement: .cancellationAction) { Button(t("cancel")) { dismiss() } } }
            }
            .presentationBackground(.ultraThinMaterial)
        }
    }
}

private struct GroupSheet: View {
    @Environment(\.dismiss) private var dismiss
    var title: String, state: ChatState, owner = ""
    @State var name = ""
    @State var inside: Set<String> = []
    var done: (String, [String]) -> Void

    var body: some View {
        NavigationStack {
            Form {
                Section { TextField(t("ch_group_name"), text: $name) }.listRowBackground(RowBackground())
                Section {
                    ForEach(state.people.filter { $0.value.canGet }.sorted { $0.value.name < $1.value.name }, id: \.key) { id, p in
                        Toggle(p.name, isOn: Binding(get: { inside.contains(id) }, set: { if $0 { inside.insert(id) } else { inside.remove(id) } }))
                            .disabled(id == owner) // without the one who made it there is no group
                    }
                }
                .listRowBackground(RowBackground())
            }
            .scrollContentBackground(.hidden)
            .navigationTitle(title)
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .cancellationAction) { Button(t("cancel")) { dismiss() } }
                ToolbarItem(placement: .confirmationAction) {
                    Button(t("ios_done")) { done(String(name.prefix(40)), inside.sorted()); dismiss() }
                        .disabled(name.trimmingCharacters(in: .whitespaces).isEmpty || inside.isEmpty)
                }
            }
        }
        .presentationBackground(.ultraThinMaterial)
    }
}

/// Another device wants to have the same settings everywhere: yes or no.
private struct SyncAsk: View {
    @Environment(AppModel.self) private var model
    var who: String, name: String

    var body: some View {
        VStack(alignment: .leading, spacing: 12) {
            Text(t("ch_sync_ask", name)).fixedSize(horizontal: false, vertical: true)
            HStack(spacing: 12) {
                Button(t("ch_sync_yes")) { withAnimation { model.talk { $0.joinSync(who) } } }.buttonStyle(.borderedProminent)
                Button(t("ch_sync_no")) { withAnimation { model.talk { $0.refuseSync(who) } } }.buttonStyle(.bordered)
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }
}

/// This phone took part by itself, because its PC shares its settings from the start (v3.1.5). Said once, and one tap takes it back.
struct SyncNews: View {
    @Environment(AppModel.self) private var model

    var body: some View {
        VStack(alignment: .leading, spacing: 12) {
            Text(t("ch_sync_new")).fixedSize(horizontal: false, vertical: true)
            HStack(spacing: 12) {
                Button(t("ch_sync_ok")) { withAnimation { model.talk { $0.seenSync() } } }.buttonStyle(.borderedProminent)
                Button(t("ch_sync_undo")) { withAnimation { model.undoSync() } }.buttonStyle(.bordered)
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }
}

/// Whether the settings are the same everywhere, right above everything that belongs to the PC. The rest stands in `SameView`.
struct SyncHere: View {
    @Environment(AppModel.self) private var model

    var body: some View {
        Section {
            if model.chatOn, let s = model.chat?.state {
                Toggle(t("ch_sync"), isOn: Binding(get: { s.circle.on }, set: { on in withAnimation { model.talk { if on { $0.startSync() } else { $0.stopSync() } } } }))
                NavigationLink { SameView() } label: {
                    VStack(alignment: .leading, spacing: 2) {
                        Text(t("chat_sync_pick"))
                        Text(t("chat_sync_pick_sub")).font(.footnote).foregroundStyle(Color.soft)
                    }
                }
            } else { SameLink() }
        } header: { Text(t("ch_sync")) } footer: { Text(t("ch_sync_hint")) }
        .listRowBackground(RowBackground())
    }
}

/// This phone agreed when only the messenger was shared (v2.9.5): the other settings too? `no`: the question comes by itself.
private struct MoreAsk: View {
    @Environment(AppModel.self) private var model
    var no: Bool

    var body: some View {
        VStack(alignment: .leading, spacing: 12) {
            Text(t("ch_sync_more")).fixedSize(horizontal: false, vertical: true)
            HStack(spacing: 12) {
                Button(t("ch_sync_more_yes")) { withAnimation { model.talk { $0.widenSync(true) } } }.buttonStyle(.borderedProminent)
                if no { Button(t("ch_sync_no")) { withAnimation { model.talk { $0.widenSync(false) } } }.buttonStyle(.bordered) }
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }
}

/// The way to `SameView`, with a word on how it stands.
struct SameLink: View {
    @Environment(AppModel.self) private var model
    var body: some View {
        NavigationLink { SameView() } label: {
            Label {
                VStack(alignment: .leading, spacing: 2) {
                    Text(t("ch_sync"))
                    if model.chatOn, model.chat?.state.circle.on == true { Text(t("ch_sync_in")).font(.footnote).foregroundStyle(Color.soft) }
                }
            } icon: { Image(systemName: "arrow.triangle.2.circlepath") }
        }
    }
}

/// The same settings on every device: the switch, who takes part, and what is shared.
struct SameView: View {
    @Environment(AppModel.self) private var model

    var body: some View {
        Form {
            if model.chatOn, let chat = model.chat { SyncSettings(chat: chat) } else {
                Section { Label(t("ch_sync_need"), systemImage: "exclamationmark.triangle") } footer: { Text(t("ch_sync_hint")) }.listRowBackground(RowBackground())
            }
        }
        .scrollContentBackground(.hidden)
        .background { PageBackdrop() }
        .navigationTitle(t("ch_sync"))
        .navigationBarTitleDisplayMode(.inline)
    }
}

private struct SyncSettings: View {
    @Environment(AppModel.self) private var model
    var chat: ChatClient

    private static let names = ["note": "chat_note", "receipts": "chat_receipts", "secret": "chat_secret", "burn": "chat_burn", "keep": "chat_keep_days", "keys": "chat_key_days",
                                "shade": "chat_shade", "groups": "ch_sync_groups"]
    private static let topics = ["note": "notifications", "island": "lv_title", "road": "road_title", "log": "term_title", "ping": "ping_title", "net": "net_group", "news": "cl_title", "app": "settings_title", "voice": "vo_title"]

    var body: some View {
        let s = chat.state
        Section {
            if s.circle.was != nil { SyncNews() }
            if let who = s.asking.first { SyncAsk(who: who, name: s.title(who)) }
            if s.circle.on, s.circle.wide != true { MoreAsk(no: s.circle.offersMore) }
            Toggle(t("ch_sync"), isOn: Binding(get: { s.circle.on }, set: { on in withAnimation { model.talk { if on { $0.startSync() } else { $0.stopSync() } } } }))
            if s.circle.on {
                ForEach(s.circleRows, id: \.who) { who, part in
                    HStack {
                        VStack(alignment: .leading, spacing: 2) {
                            Text(s.title(who))
                            Text(t(part == .takesPart ? "ch_sync_in" : part == .waits ? "ch_sync_wait" : "ch_sync_out")).font(.footnote).foregroundStyle(Color.soft)
                        }
                        Spacer(minLength: 8)
                        if part != .takesPart, s.canWrite(who) { Button(t("ch_sync_invite")) { model.talk { $0.inviteSync(who) } }.buttonStyle(.bordered) }
                    }
                }
            }
        } footer: { Text(t("ch_sync_hint")) }
        .listRowBackground(RowBackground())
        Section(t("chat_sync_more")) {
            ForEach(AppPrefs.topics, id: \.self) { name in Toggle(t(Self.topics[name] ?? name), isOn: shares(name, \.chatSyncMore)) }
        }
        .listRowBackground(RowBackground())
        Section(t("chat_sync_what")) {
            ForEach(AppPrefs.chatShared, id: \.self) { name in Toggle(t(Self.names[name] ?? name), isOn: shares(name, \.chatSyncWhat)) }
        }
        .listRowBackground(RowBackground())
    }

    private func shares(_ name: String, _ of: WritableKeyPath<AppPrefs, Set<String>>) -> Binding<Bool> {
        Binding(get: { model.prefs[keyPath: of].contains(name) }, set: { on in
            var p = model.prefs
            if on { p[keyPath: of].insert(name) } else { p[keyPath: of].remove(name) }
            model.setPrefs(p)
        })
    }
}

/// What is protected, and what is not.
struct ChatSafeView: View {
    var body: some View {
        Form {
            ForEach([1, 2, 3, 4, 6, 5], id: \.self) { n in Section { Text(t("ch_safe_\(n)")) }.listRowBackground(RowBackground()) }
        }
        .scrollContentBackground(.hidden)
        .background { PageBackdrop() }
        .navigationTitle(t("ch_safe"))
        .navigationBarTitleDisplayMode(.inline)
    }
}

struct ChatSettingsView: View {
    @Environment(AppModel.self) private var model
    @State private var askWipe = false

    var body: some View {
        let r = AppPrefs.recommended
        Form {
            Section {
                picker("chat_note", \.chatNote, AppPrefs.chatNotes.map { ($0, t("chat_note_\($0)")) }, r.chatNote)
                Toggle(t("chat_receipts"), isOn: binding(\.chatReceipts))
                Toggle(t("chat_secret"), isOn: binding(\.chatSecret))
                picker("chat_burn", \.chatBurn, ChatClient.burns.map { ($0, t("ch_burn_\($0)")) }, r.chatBurn)
                picker("chat_keep_days", \.chatKeepDays, AppPrefs.chatKeeps.map { ($0, t($0 == 0 ? "ch_burn_0" : "ch_day_\($0)")) }, r.chatKeepDays)
                picker("chat_key_days", \.chatKeyDays, ChatClient.keyChoices.map { ($0, t("ch_day_\($0)")) }, r.chatKeyDays)
                Toggle(t("chat_shade"), isOn: binding(\.chatShade))
            }
            .listRowBackground(RowBackground())
            Section {
                SameLink()
                NavigationLink { ChatSafeView() } label: { Label(t("ch_safe"), systemImage: "checkmark.shield") }
                Button(role: .destructive) { askWipe = true } label: { Label(t("ch_wipe"), systemImage: "trash") }.disabled(model.chat == nil)
            }
            .listRowBackground(RowBackground())
        }
        .scrollContentBackground(.hidden)
        .background { PageBackdrop() }
        .navigationTitle(t("ch_title"))
        .navigationBarTitleDisplayMode(.inline)
        .confirmationDialog(t("ch_wipe_ask"), isPresented: $askWipe, titleVisibility: .visible) {
            Button(t("ch_wipe"), role: .destructive) { model.talk { $0.wipe() } }
            Button(t("cancel"), role: .cancel) {}
        }
    }

    private func binding<V>(_ key: WritableKeyPath<AppPrefs, V>) -> Binding<V> {
        Binding(get: { model.prefs[keyPath: key] }, set: { v in var p = model.prefs; p[keyPath: key] = v; model.setPrefs(p) })
    }
    private func picker<V: Hashable>(_ title: String, _ key: WritableKeyPath<AppPrefs, V>, _ options: [(V, String)], _ def: V) -> some View {
        Picker(t(title), selection: binding(key)) { ForEach(options, id: \.0) { Text(rec($0.1, $0.0 == def)).tag($0.0) } }
    }
}

/// Lies over the chats while the app is put aside, so that the picture in the app switcher shows nothing.
struct ChatShade: View {
    var body: some View {
        ZStack {
            Rectangle().fill(.ultraThickMaterial)
            Image(systemName: "lock.fill").font(.system(size: 64)).foregroundStyle(.secondary)
        }
        .ignoresSafeArea()
    }
}
