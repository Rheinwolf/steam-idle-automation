import SwiftUI

/// The hidden games (v3.2.2), and the way back for one or all of them.
struct HiddenPage: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @State private var games: [Game]?
    @State private var asking = false

    var body: some View {
        VStack(alignment: .leading, spacing: d.spacing) {
            if let games {
                Text(games.isEmpty ? t("hide_none") : t("hide_hint")).font(.footnote).foregroundStyle(.secondary)
                if games.count > 1 {
                    Button(t("hide_back_all")) { asking = true }.font(.subheadline)
                        .confirmationDialog(t("hide_count", games.count), isPresented: $asking, titleVisibility: .visible) {
                            Button(t("hide_back_all")) { back(nil) }
                            Button(t("cancel"), role: .cancel) {}
                        }
                }
                LazyVStack(spacing: 8) { ForEach(games) { row($0) } }
            } else {
                ProgressView().frame(maxWidth: .infinity).padding()
            }
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .task(id: model.status?.hidden) { games = await model.hiddenGames() ?? games }
    }

    private func row(_ g: Game) -> some View {
        HStack(spacing: 12) {
            NavigationLink(value: Route.game(appid: g.appid, name: g.name)) {
                VStack(alignment: .leading, spacing: 2) {
                    Text(g.name).font(.subheadline.weight(.semibold)).lineLimit(2)
                    Text("\(fmtH(g.hours ?? 0)) h").font(.caption).foregroundStyle(.secondary)
                }
                .multilineTextAlignment(.leading).frame(maxWidth: .infinity, alignment: .leading).contentShape(Rectangle())
            }
            .buttonStyle(.plain)
            Button { back(g.appid) } label: { Image(systemName: "eye").frame(width: 44, height: 44).contentShape(Rectangle()) }
                .accessibilityLabel("\(t("hide_back")): \(g.name)")
        }
        .padding(.leading, 14).padding(.vertical, 6)
        .siaCard(d)
    }

    private func back(_ appid: Int?) {
        Task { await model.hide(appid, false); games = await model.hiddenGames() ?? games }
    }
}
