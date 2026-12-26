import SwiftUI

/// The maker before the model, also in the app settings (v2.9.3). It says when it changes nothing because a name is shown.
struct MakerToggle: View {
    @Environment(AppModel.self) private var model

    var body: some View {
        let p = model.prefs
        Toggle(isOn: Binding(get: { p.nameMaker }, set: { v in var new = model.prefs; new.nameMaker = v; model.setPrefs(new) })) {
            Text(t("name_maker"))
            Text(verbatim: PhoneName.now(p) == PhoneName.shown(p, PhoneName.model) ? "Apple \(PhoneName.model)" : t("name_maker_off"))
        }
    }
}

/// What the PC calls this phone (v2.7.3): the name from Settings, the exact model or a name of one's own.
struct PhoneNameView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.openURL) private var openURL
    @State private var own = ""

    var body: some View {
        let p = model.prefs, heard = p.nameSettings
        Form {
            Section {
                LabeledContent(t("name_title")) { Text(PhoneName.now(p)).fontWeight(.semibold).multilineTextAlignment(.trailing) }
                Picker(t("name_title"), selection: Binding(get: { p.nameFrom }, set: { v in change { $0.nameFrom = v } })) {
                    Text(rec(t("name_auto"), true)).tag("auto")
                    Text(t("name_model")).tag("model")
                    Text(t("name_own")).tag("own")
                }
                .pickerStyle(.inline).labelsHidden()
                if p.nameFrom == "own" {
                    TextField(PhoneName.shown(p, PhoneName.model), text: $own)
                        .onChange(of: own) { if own.count > PhoneName.limit { own = String(own.prefix(PhoneName.limit)) }; change { $0.nameOwn = own } }
                }
                MakerToggle()
            } footer: { Text(t("name_hint")) }
            .listRowBackground(RowBackground())

            Section {
                LabeledContent(t("name_sys"), value: heard.isEmpty ? t("name_none") : heard)
                ForEach(1..<5) { n in Label(t("name_step\(n)"), systemImage: "\(n).circle").font(.callout) }
                Button { if let url = URL(string: "shortcuts://create-shortcut") { openURL(url) } } label: { Label(t("name_open"), systemImage: "arrow.up.forward.app") }
                if !heard.isEmpty {
                    Button(role: .destructive) { change { $0.nameSettings = "" } } label: { Label(t("name_forget"), systemImage: "trash") }
                }
            } header: { Text(t("name_sys")) } footer: { Text(t("name_why")) }
            .listRowBackground(RowBackground())
        }
        .scrollContentBackground(.hidden)
        .navigationTitle(t("name_title"))
        .navigationBarTitleDisplayMode(.inline)
        .onAppear { own = model.prefs.nameOwn }
    }

    private func change(_ work: (inout AppPrefs) -> Void) {
        var p = model.prefs
        work(&p)
        if p != model.prefs { model.setPrefs(p) }
    }
}
