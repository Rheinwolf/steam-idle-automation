import SwiftUI

/// Voice commands (v3.1.1): the iPhone listens, the PC says what the sentence means, and this page shows it before anything happens.
struct VoiceView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @Environment(\.openURL) private var openURL
    @State private var ear = Listener()
    @State private var heard: Heard?
    @State private var asking = false
    @State private var question: Task<Void, Never>?
    @State private var typed = ""
    @State private var began = false
    @FocusState private var typing: Bool

    var body: some View {
        ScrollView {
            VStack(spacing: d.spacing) {
                microphone
                TextField(t("vo_type"), text: $typed)
                    .focused($typing).submitLabel(.send).onSubmit { ask(typed) }
                    .padding(14).siaCard(d)
                if asking { ProgressView().controlSize(.large).padding() }
                if let heard {
                    Understood(heard: heard, go: go) { self.heard = nil }.id(heard.text + heard.kind)
                    if !heard.others.isEmpty { others(heard.others) }
                }
                if !asking && !ear.on && (heard == nil || heard?.kind == "unknown") { examples }
                Text(t("vo_privacy_ios")).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading).padding(.horizontal, 4)
            }
            .padding()
        }
        .scrollDismissesKeyboard(.interactively)
        .scrollContentBackground(.hidden)
        .background { PageBackdrop() }
        .navigationTitle(t("vo_title"))
        .navigationBarTitleDisplayMode(.inline)
        .task {
            await model.loadVoiceHints() // the names of the games help the recognition
            guard !began, !Task.isCancelled else { return }
            began = true
            #if DEBUG
            if let say = ProcessInfo.processInfo.environment["SIA_SAY"] { return say.isEmpty ? () : ask(say) } // for the pictures of the simulator
            #endif
            if model.prefs.voiceAuto { speak() }
        }
        .onDisappear { ear.stop(); question?.cancel(); heard = nil; asking = false } // neither the ear nor a countdown goes on behind another page
    }

    private var microphone: some View {
        VStack(spacing: 12) {
            let label = t(heard == nil ? "vo_speak" : "vo_again")
            Button { ear.on ? ear.finish() : speak() } label: {
                Image(systemName: ear.on ? "waveform" : "mic.fill").font(.system(size: 34, weight: .semibold))
                    .symbolEffect(.variableColor.iterative, isActive: ear.on)
                    .frame(width: 60, height: 60)
            }
            .buttonStyle(.borderedProminent).buttonBorderShape(.circle).tint(ear.on ? Sia.bad : d.accent)
            .accessibilityLabel(ear.on ? t("vo_listening") : label)
            Text(ear.on ? (ear.text.isEmpty ? t("vo_listening") : ear.text) : ear.trouble.isEmpty ? (heard == nil ? t("vo_say") : label) : t(ear.trouble))
                .multilineTextAlignment(.center).foregroundStyle(ear.on && !ear.text.isEmpty ? .primary : Color.soft)
            if ear.trouble == "vo_denied" {
                Button(t("tab_settings")) { if let url = URL(string: UIApplication.openSettingsURLString) { openURL(url) } }
            }
        }
        .frame(maxWidth: .infinity).padding(.vertical, 8)
    }

    private var examples: some View {
        DetailCard(title: t("vo_examples")) {
            ForEach(Voice.examples(model.voiceHints), id: \.self) { text in
                Button { ask(text) } label: { Text(text).frame(maxWidth: .infinity, alignment: .leading).contentShape(Rectangle()).padding(.vertical, 5) }
                    .buttonStyle(.plain)
            }
        }
    }

    private func others(_ all: [VoiceOrder]) -> some View {
        DetailCard(title: t("vo_else")) {
            ForEach(Array(all.enumerated()), id: \.offset) { _, order in
                Button { go(order) } label: {
                    HStack {
                        VStack(alignment: .leading, spacing: 2) {
                            Text(order.title)
                            if !order.note.isEmpty { Text(order.note).font(.footnote).foregroundStyle(Color.soft) }
                        }
                        Spacer()
                        if order.note.isEmpty { Image(systemName: "chevron.right").font(.footnote).foregroundStyle(Color.soft) }
                    }
                    .contentShape(Rectangle()).padding(.vertical, 5)
                }
                .buttonStyle(.plain).disabled(!order.note.isEmpty)
            }
        }
    }

    private func speak() {
        question?.cancel(); heard = nil; asking = false; typing = false
        Haptics.tap(model.prefs)
        ear.start(Voice.spoken(model.prefs), hints: model.voiceHints, local: model.prefs.voiceLocal) { ask($0) }
    }

    /// Asks the PC what the text means. Nothing happens on the PC before `go`.
    private func ask(_ text: String) {
        ear.stop(); question?.cancel(); heard = nil; typing = false
        guard !text.trimmingCharacters(in: .whitespaces).isEmpty else { return }
        asking = true
        question = Task {
            let got = await model.understand(text)
            guard !Task.isCancelled else { return }
            asking = false; heard = got
        }
    }

    private func go(_ order: VoiceOrder) {
        heard = nil; typed = ""
        if order.action.isEmpty, let game = order.game { model.wanted = .game(appid: game.appid, name: game.name) }
        else { Task { await model.action(order.action, order.extra, title: order.title) } }
    }
}

/// What was heard and what it means, with the button that does it.
private struct Understood: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    var heard: Heard
    var go: (VoiceOrder) -> Void
    var cancel: () -> Void
    @State private var order: VoiceOrder?
    @State private var left: Int?

    var body: some View {
        DetailCard(title: t("vo_heard")) {
            Text("„\(heard.text)“").foregroundStyle(Color.soft)
            if let order {
                Text(order.title).font(.title2.weight(.semibold))
                if order.careful { Text(t("ach_confirm_text")).font(.subheadline).foregroundStyle(Sia.bad) }
                if order.note.isEmpty {
                    Button { go(order) } label: { Text(t(order.careful ? "ach_confirm_ok" : "vo_go")).frame(maxWidth: .infinity) }
                        .siaProminentButton(d, tint: order.careful ? Sia.bad.opacity(0.85) : d.accent)
                } else { Text(order.note).font(.subheadline) }
                if let left, left > 0 { Text(t("vo_in", left)).monospacedDigit().frame(maxWidth: .infinity) }
                Button(t("cancel"), role: .cancel, action: cancel).frame(maxWidth: .infinity).padding(.top, 4)
            } else if heard.kind == "status", let s = model.status {
                Text(Voice.sentence(model.current?.name ?? "", s)).font(.title3)
            } else if heard.order(model.status) == nil {
                Text(t("vo_unknown")).font(.title3)
            }
        }
        .task { // as it was when the PC answered: the button must not change under the finger
            order = heard.order(model.status)
            guard let order, let wait = Voice.wait(model.prefs, heard, order) else { return }
            for n in stride(from: wait, to: 0, by: -1) {
                left = n
                do { try await Task.sleep(for: .seconds(1)) } catch { return }
            }
            go(order)
        }
    }
}
