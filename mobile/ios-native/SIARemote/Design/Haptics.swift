import CoreHaptics
import UIKit

/// What the phone lets you feel. Every kind of news has its own little pattern, so you know without
/// looking whether something started, stopped or reached its goal. Phones without the engine for
/// patterns (iPad) fall back to the system's standard taps.
@MainActor
enum Haptics {
    private static var engine: CHHapticEngine?

    static func tap(_ p: AppPrefs) { if p.haptics { UIImpactFeedbackGenerator(style: .light).impactOccurred(intensity: p.hapticStrength) } }
    static func success(_ p: AppPrefs) { if p.haptics { UINotificationFeedbackGenerator().notificationOccurred(.success) } }
    static func error(_ p: AppPrefs) { if p.haptics { UINotificationFeedbackGenerator().notificationOccurred(.error) } }

    /// Three taps that get stronger: the engine starts.
    static func started(_ p: AppPrefs) { play(p, [(0, 0.35, 0.3, 0), (0.09, 0.6, 0.45, 0), (0.18, 1, 0.7, 0)]) }
    /// Two soft taps that fade out.
    static func stopped(_ p: AppPrefs) { play(p, [(0, 0.7, 0.3, 0), (0.13, 0.35, 0.1, 0)]) }
    /// A swell and a clear hit: a game reached its goal.
    static func goal(_ p: AppPrefs) { play(p, [(0, 0.45, 0.2, 0.35), (0.38, 1, 0.9, 0), (0.5, 0.6, 0.6, 0)]) }

    /// Each note: start, strength, sharpness, length (0 = a single tap).
    private static func play(_ p: AppPrefs, _ notes: [(Double, Double, Double, Double)]) {
        guard p.haptics else { return }
        guard CHHapticEngine.capabilitiesForHardware().supportsHaptics else { return success(p) }
        do {
            if engine == nil {
                engine = try CHHapticEngine()
                engine?.isAutoShutdownEnabled = true
            }
            let events = notes.map { note in
                CHHapticEvent(eventType: note.3 > 0 ? .hapticContinuous : .hapticTransient, parameters: [
                    CHHapticEventParameter(parameterID: .hapticIntensity, value: Float(note.1 * p.hapticStrength)),
                    CHHapticEventParameter(parameterID: .hapticSharpness, value: Float(note.2)),
                ], relativeTime: note.0, duration: note.3)
            }
            try engine?.start()
            try engine?.makePlayer(with: CHHapticPattern(events: events, parameters: [])).start(atTime: CHHapticTimeImmediate)
        } catch {
            engine = nil
            success(p)
        }
    }
}
