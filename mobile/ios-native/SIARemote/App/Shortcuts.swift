import AppIntents
import SwiftUI

// What Siri, the Shortcuts app, Spotlight and the Action Button can do. None of this needs a paid Apple account.

struct StartPart: AppIntent {
    static let title = LocalizedStringResource("in_start", defaultValue: "Start")
    static let description = IntentDescription(LocalizedStringResource("in_start_text", defaultValue: "Starts playtime, achievements or free packages on the PC."))
    static var parameterSummary: some ParameterSummary { Summary("in_start_sum \(\.$part)") }
    @Parameter(title: LocalizedStringResource("in_part", defaultValue: "Area"), default: .playtime) var part: Part

    init() {}
    init(_ part: Part) { self.part = part }

    func perform() async throws -> some IntentResult & ProvidesDialog {
        // Unlocking achievements cannot be undone, so the phone asks just like the PC does.
        if part == .achievements { try await requestConfirmation(result: .result(dialog: "\(t("ach_confirm_text"))")) }
        let answer = try await Remote.turn(part, on: true)
        return .result(dialog: "\(answer.isEmpty ? t("sent") : answer)")
    }
}

struct StopPart: AppIntent {
    static let title = LocalizedStringResource("in_stop", defaultValue: "Stop")
    static let description = IntentDescription(LocalizedStringResource("in_stop_text", defaultValue: "Stops playtime, achievements or free packages on the PC."))
    static var parameterSummary: some ParameterSummary { Summary("in_stop_sum \(\.$part)") }
    @Parameter(title: LocalizedStringResource("in_part", defaultValue: "Area"), default: .playtime) var part: Part

    init() {}
    init(_ part: Part) { self.part = part }

    func perform() async throws -> some IntentResult & ProvidesDialog {
        let answer = try await Remote.turn(part, on: false)
        return .result(dialog: "\(answer.isEmpty ? t("sent") : answer)")
    }
}

struct AskStatus: AppIntent {
    static let title = LocalizedStringResource("in_status", defaultValue: "How far is my PC?")
    static let description = IntentDescription(LocalizedStringResource("in_status_text", defaultValue: "Tells how much is done, what is running and how long it still takes."))

    func perform() async throws -> some IntentResult & ReturnsValue<String> & ProvidesDialog & ShowsSnippetView {
        let (pc, s) = try await Remote.status()
        let g = Glance(s, pc: pc.name)
        let text = GlanceText.sentence(g)
        return .result(value: text, dialog: "\(text)", view: GlanceSnippet(glance: g))
    }
}

struct SetSlots: AppIntent {
    static let title = LocalizedStringResource("in_slots", defaultValue: "Set number of games at once")
    static let description = IntentDescription(LocalizedStringResource("in_slots_text", defaultValue: "Changes how many games collect playtime at the same time."))
    @Parameter(title: LocalizedStringResource("in_number", defaultValue: "Number"), default: 32, inclusiveRange: (1, 32)) var number: Int

    func perform() async throws -> some IntentResult & ProvidesDialog {
        let answer = try await Remote.send("set_playtime_slots", ["value": number])
        return .result(dialog: "\(answer.isEmpty ? t("sent") : answer)")
    }
}

/// A sentence for the PC (v3.1.1): Siri asks for it, says what the PC understood and waits for a yes, like the page in the app.
struct SayCommand: AppIntent {
    static let title = LocalizedStringResource("in_voice", defaultValue: "Voice command")
    static let description = IntentDescription(LocalizedStringResource("in_voice_text", defaultValue: "Say or type what the PC should do, for example “Start Portal 2”. It asks before it runs."))
    @Parameter(title: LocalizedStringResource("in_voice_say", defaultValue: "Command"),
               requestValueDialog: IntentDialog(LocalizedStringResource("in_voice_ask", defaultValue: "What should the PC do?"))) var command: String

    func perform() async throws -> some IntentResult & ProvidesDialog {
        let heard = try await Remote.voice(command), (pc, status) = try await Remote.status()
        guard let order = heard.order(status) else {
            return .result(dialog: "\(heard.kind == "status" ? Voice.sentence(pc.name, status) : t("in_voice_no", command))")
        }
        if !order.note.isEmpty { return .result(dialog: "\(order.title): \(order.note)") }
        if order.action.isEmpty { // the page of a game: here its number is enough
            let game = try await Remote.games("\(order.game?.appid ?? 0)").first { $0.appid == order.game?.appid }
            return .result(dialog: "\(game.map { "\($0.name): \(GameEntity($0).percent) %" } ?? order.title)")
        }
        let prefs = Store.shared.loadPrefs()
        if Voice.wait(prefs, heard, order) != 0 {
            try await requestConfirmation(result: .result(dialog: "\(order.careful ? "\(order.title). \(t("ach_confirm_text"))" : "\(order.title)?")"))
        }
        let answer = try await Remote.send(order.action, order.extra)
        return .result(dialog: "\(answer.isEmpty ? t("sent") : answer)")
    }
}

/// Brings the name from Settings into the app (v2.7.3): Apple tells it to the Shortcuts app, but not to other apps.
struct NamePhone: AppIntent {
    static let title = LocalizedStringResource("in_name", defaultValue: "Set the name of this device")
    static let description = IntentDescription(LocalizedStringResource("in_name_text", defaultValue: "Takes the name of this device from the action before it, so that the PC does not only show \"iPhone\"."))
    static var parameterSummary: some ParameterSummary { Summary("in_name_sum \(\.$name)") }
    @Parameter(title: LocalizedStringResource("in_name_is", defaultValue: "Name")) var name: String

    @MainActor
    func perform() async throws -> some IntentResult & ReturnsValue<String> {
        let model = AppModel.running
        var p = model?.prefs ?? Store.shared.loadPrefs()
        let heard = PhoneName.clean(name)
        if p.nameSettings != heard {
            p.nameSettings = heard
            if let model { model.setPrefs(p) } else { Store.shared.savePrefs(p) } // then the PC hears it when the app opens
        }
        return .result(value: PhoneName.now(p))
    }
}

/// A game of the library, so a Shortcut can name one.
struct GameEntity: AppEntity {
    static let typeDisplayRepresentation = TypeDisplayRepresentation(name: LocalizedStringResource("in_game", defaultValue: "Game"))
    static let defaultQuery = GameSearch()
    var id: Int
    var name: String
    var percent: Int
    var displayRepresentation: DisplayRepresentation {
        DisplayRepresentation(title: "\(name)", subtitle: "\(percent) %", image: SteamArt.small(id).first.map { .init(url: $0) })
    }
    init(_ g: Game) { id = g.appid; name = g.name; percent = Int((min(1, max(0, g.progress)) * 100).rounded()) }
}

struct GameSearch: EntityStringQuery {
    func entities(matching string: String) async throws -> [GameEntity] { try await Remote.games(string).map(GameEntity.init) }
    func suggestedEntities() async throws -> [GameEntity] { try await Remote.games("").map(GameEntity.init) }
    func entities(for identifiers: [Int]) async throws -> [GameEntity] {
        var out: [GameEntity] = []
        for id in identifiers {
            if let hit = try await Remote.games("\(id)").first(where: { $0.appid == id }) { out.append(GameEntity(hit)) }
        }
        return out
    }
}

struct OpenGame: OpenIntent {
    static let title = LocalizedStringResource("in_open_game", defaultValue: "Open game")
    static let description = IntentDescription(LocalizedStringResource("in_open_game_text", defaultValue: "Opens the page of a game in the app."))
    @Parameter(title: LocalizedStringResource("in_game", defaultValue: "Game")) var target: GameEntity

    @MainActor
    func perform() async throws -> some IntentResult {
        AppModel.running?.follow(Route.game(appid: target.id, name: target.name).url)
        return .result()
    }
}

struct Phrases: AppShortcutsProvider {
    static let shortcutTileColor: ShortcutTileColor = .navy
    static var appShortcuts: [AppShortcut] {
        AppShortcut(intent: AskStatus(), phrases: ["How far is \(.applicationName)", "Status of \(.applicationName)"],
                    shortTitle: LocalizedStringResource("in_status", defaultValue: "How far is my PC?"), systemImageName: "gauge.with.dots.needle.67percent")
        AppShortcut(intent: StartPart(.playtime), phrases: ["Start playtime with \(.applicationName)", "Start \(.applicationName)"],
                    shortTitle: LocalizedStringResource("in_start_playtime", defaultValue: "Start playtime"), systemImageName: "play.fill")
        AppShortcut(intent: StopPart(.playtime), phrases: ["Stop playtime with \(.applicationName)"],
                    shortTitle: LocalizedStringResource("in_stop_playtime", defaultValue: "Stop playtime"), systemImageName: "pause.fill")
        AppShortcut(intent: StopEverything(), phrases: ["Stop everything with \(.applicationName)", "Stop \(.applicationName)"],
                    shortTitle: LocalizedStringResource("in_stop_all", defaultValue: "Stop everything"), systemImageName: "stop.fill")
        AppShortcut(intent: SayCommand(), phrases: ["Command for \(.applicationName)"],
                    shortTitle: LocalizedStringResource("in_voice", defaultValue: "Voice command"), systemImageName: "mic.fill")
        AppShortcut(intent: OpenGame(), phrases: ["Open a game in \(.applicationName)"],
                    shortTitle: LocalizedStringResource("in_open_game", defaultValue: "Open game"), systemImageName: "gamecontroller.fill")
    }
}

enum GlanceText {
    static func sentence(_ g: Glance) -> String {
        let percent = Int((g.progress * 100).rounded())
        var parts = [t("lv_sentence", g.pc, percent, g.done, g.total)]
        if g.playtime, !g.eta.isEmpty, g.eta != "–" { parts.append(t("lv_left", g.eta)) }
        if !g.running { parts.append(t("lv_nothing")) }
        return parts.joined(separator: " ")
    }
}

/// The little card Siri shows under its answer.
struct GlanceSnippet: View {
    var glance: Glance
    var body: some View {
        VStack(alignment: .leading, spacing: 10) {
            HStack(alignment: .firstTextBaseline) {
                Text("\(Int((glance.progress * 100).rounded())) %").font(.figure(40))
                Spacer()
                Text(glance.eta).font(.headline).foregroundStyle(.secondary)
            }
            ProgressView(value: glance.progress).tint(Sia.accent(Store.shared.loadPrefs().accent))
            ForEach(glance.games.prefix(3)) { g in
                HStack {
                    Text(g.name).lineLimit(1)
                    Spacer()
                    Text("\(Int(g.progress * 100)) %").monospacedDigit().foregroundStyle(.secondary)
                }
                .font(.subheadline)
            }
        }
        .padding()
    }
}
