import AppIntents
import Foundation

/// One of the three things the PC can do on its own.
enum Part: String, AppEnum {
    case playtime, achievements, free

    static let typeDisplayRepresentation = TypeDisplayRepresentation(name: LocalizedStringResource("in_part", defaultValue: "Area"))
    static let caseDisplayRepresentations: [Part: DisplayRepresentation] = [
        .playtime: DisplayRepresentation(title: LocalizedStringResource("sec_playtime", defaultValue: "Playtime")),
        .achievements: DisplayRepresentation(title: LocalizedStringResource("sec_achievements", defaultValue: "Achievements")),
        .free: DisplayRepresentation(title: LocalizedStringResource("sec_free", defaultValue: "Free packages")),
    ]

    var label: String {
        switch self { case .playtime: return t("sec_playtime"); case .achievements: return t("sec_achievements"); case .free: return t("sec_free") }
    }
    var route: String { "steamidle://\(rawValue)" }
    func running(_ s: Status) -> Bool {
        switch self { case .playtime: return s.playtime.running; case .achievements: return s.achievements.running; case .free: return s.free.running }
    }
}

enum RemoteError: Error, CustomLocalizedStringResourceConvertible {
    case noPC, offline, refused(String)
    var localizedStringResource: LocalizedStringResource {
        switch self {
        case .noPC: return LocalizedStringResource("in_no_pc", defaultValue: "No PC is paired yet. Open the app and pair one first.")
        case .offline: return LocalizedStringResource("err_offline", defaultValue: "The PC does not answer.")
        case .refused(let text): return LocalizedStringResource(stringLiteral: text)
        }
    }
}

/// Talks to the PC without a screen: for Siri, Shortcuts, Control Center and the button of the Live Activity.
/// All of them run inside the app's own process, because only the app can open the safe with the PC's code.
enum Remote {
    /// The app hangs itself in here to refresh the Live Activity and the widgets after a command.
    nonisolated(unsafe) static var news: (@Sendable (PC, Status) async -> Void)?

    static func pc() throws -> PC {
        let store = Store.shared
        let list = store.inView()
        guard let pc = list.first(where: { $0.id == store.loadPrefs().lastOpen }) ?? list.first else { throw RemoteError.noPC }
        return pc
    }

    private static func api(_ pc: PC) -> API { API(pc: pc) { Store.shared.update(pc.id, $0) } }

    static func status() async throws -> (PC, Status) {
        let pc = try pc()
        do {
            let s = try await api(pc).status()
            await news?(pc, s)
            return (pc, s)
        } catch { throw plain(error) }
    }

    @discardableResult
    static func send(_ action: String, _ extra: JSON = [:]) async throws -> String {
        let pc = try pc()
        do {
            let answer = try await api(pc).action(action, extra)
            try? await Task.sleep(for: .milliseconds(700))
            _ = try? await status()
            return answer
        } catch { throw plain(error) }
    }

    @discardableResult
    static func turn(_ part: Part, on: Bool) async throws -> String {
        try await send("\(part.rawValue)_\(on ? "start" : "stop")", on && part == .achievements ? ["confirm": true] : [:])
    }

    /// Stops whatever is running, one after the other.
    static func stopAll() async throws {
        let (_, s) = try await status()
        for part in [Part.playtime, .achievements, .free] where part.running(s) { try await turn(part, on: false) }
    }

    /// What the PC makes of a sentence (v3.1.1); an older PC does not know the question.
    static func voice(_ text: String) async throws -> Heard {
        do { return try await api(pc()).voice(String(text.prefix(200)), Voice.language(Store.shared.loadPrefs())) } catch { throw plain(error) }
    }

    static func games(_ query: String, limit: Int = 30) async throws -> [Game] {
        do { return try await api(pc()).games(.playtime, filter: "all", query: query, offset: 0, limit: limit).items } catch { throw plain(error) }
    }

    private static func plain(_ error: Error) -> Error {
        if error is RemoteError { return error }
        if case ApiError.server(_, let text) = error { return RemoteError.refused(text) }
        if case ApiError.signedOut = error { return RemoteError.refused(t("fleet_out_title")) }
        return RemoteError.offline
    }
}

/// The stop button of the Live Activity and of Control Center.
struct StopEverything: LiveActivityIntent {
    static let title = LocalizedStringResource("in_stop_all", defaultValue: "Stop everything")
    static let description = IntentDescription(LocalizedStringResource("in_stop_all_text", defaultValue: "Stops playtime, achievements and free packages on the PC."))
    func perform() async throws -> some IntentResult {
        try await Remote.stopAll()
        return .result()
    }
}

/// The buttons of a widget (v3.1.3): `act` is one of `WidgetDesk.acts`, or empty = only fresh numbers.
/// iOS starts the app for it without showing it, paints the widget anew afterwards and lets nobody press it on a locked phone.
struct PressWidget: LiveActivityIntent {
    static let title = LocalizedStringResource("wg_now", defaultValue: "Refresh now")
    static let isDiscoverable = false
    static let authenticationPolicy = IntentAuthenticationPolicy.requiresAuthentication
    @Parameter(title: LocalizedStringResource("wg_pc", defaultValue: "PC")) var pc: String
    @Parameter(title: LocalizedStringResource("in_part", defaultValue: "Area")) var act: String

    init() {}
    init(pc: String, act: String = "") { self.pc = pc; self.act = act }

    func perform() async throws -> some IntentResult {
        let list = SharedBox.inWidget ? WidgetDesk.share()?.inView() ?? [] : Store.shared.inView()
        // the widget may show an old picture: the PC could be gone meanwhile, or the demo open
        if let pc = list.first(where: { $0.id == pc }), act.isEmpty || WidgetDesk.acts.contains(act) { _ = await WidgetDesk.ask(pc, act) }
        WidgetDesk.reload()
        return .result()
    }
}

/// The switches of Control Center. Without the shared drawer the switch cannot know the PC's state:
/// then every tap turns it over, whatever the switch shows.
@available(iOS 18.0, *)
struct SwitchPlaytime: SetValueIntent, LiveActivityIntent {
    static let title = LocalizedStringResource("in_switch_playtime", defaultValue: "Playtime on or off")
    static let isDiscoverable = false
    @Parameter(title: LocalizedStringResource("in_on", defaultValue: "On")) var value: Bool
    func perform() async throws -> some IntentResult {
        try await turnOver(.playtime, value)
        return .result()
    }
}

@available(iOS 18.0, *)
struct SwitchFree: SetValueIntent, LiveActivityIntent {
    static let title = LocalizedStringResource("in_switch_free", defaultValue: "Free packages on or off")
    static let isDiscoverable = false
    @Parameter(title: LocalizedStringResource("in_on", defaultValue: "On")) var value: Bool
    func perform() async throws -> some IntentResult {
        try await turnOver(.free, value)
        return .result()
    }
}

private func turnOver(_ part: Part, _ wanted: Bool) async throws {
    var on = wanted
    if !SharedBox.available { on = !part.running(try await Remote.status().1) }
    try await Remote.turn(part, on: on)
}
