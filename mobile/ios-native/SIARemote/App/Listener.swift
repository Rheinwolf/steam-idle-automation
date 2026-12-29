import AVFoundation
import Speech
import SwiftUI

/// Listens to one sentence with Apple's speech recognition (v3.1.1). Nothing is recorded: the sound goes straight to the recognition.
/// A pause ends the sentence, like with Siri.
@MainActor @Observable
final class Listener {
    private(set) var on = false
    /// What was understood so far, while somebody speaks.
    private(set) var text = ""
    /// The name of the text that says what went wrong, or nothing.
    private(set) var trouble = ""

    @ObservationIgnored private var engine: AVAudioEngine?
    /// The sound of the phone belongs to this app now, also when the microphone then did not start.
    @ObservationIgnored private var loud = false
    @ObservationIgnored private var request: SFSpeechAudioBufferRecognitionRequest?
    @ObservationIgnored private var task: SFSpeechRecognitionTask?
    @ObservationIgnored private var pause: Task<Void, Never>?
    @ObservationIgnored private var done: ((String) -> Void)?
    /// Answers of an earlier sentence may still come in.
    @ObservationIgnored private var round = 0

    func start(_ language: String, hints: [String], local: Bool, done: @escaping (String) -> Void) {
        stop()
        trouble = ""; on = true; self.done = done
        let mine = round
        Task {
            let allowed = await Self.allowed()
            guard mine == round else { return }
            if allowed { listen(language, hints, local) } else { fail("vo_denied") }
        }
    }

    /// Ends the sentence now and takes what is there.
    func finish() {
        guard on else { return }
        silence()
        request?.endAudio()
        wait(1) { $0.deliver() } // the recognition may still correct the last word
    }

    /// Forgets everything.
    func stop() {
        round += 1
        silence()
        pause?.cancel(); pause = nil
        task?.cancel(); task = nil
        request = nil; done = nil
        on = false; text = ""
    }

    private func listen(_ language: String, _ hints: [String], _ local: Bool) {
        guard let recognizer = SFSpeechRecognizer(locale: Locale(identifier: language)), recognizer.isAvailable else { return fail("vo_none") }
        let request = SFSpeechAudioBufferRecognitionRequest()
        request.contextualStrings = hints
        request.requiresOnDeviceRecognition = local && recognizer.supportsOnDeviceRecognition
        let session = AVAudioSession.sharedInstance(), engine = AVAudioEngine()
        do {
            loud = true
            try session.setCategory(.record, mode: .measurement, options: .duckOthers)
            try session.setActive(true, options: .notifyOthersOnDeactivation)
            let input = engine.inputNode, format = input.outputFormat(forBus: 0)
            guard format.sampleRate > 0, format.channelCount > 0 else { return fail("vo_none") } // no microphone at all
            input.installTap(onBus: 0, bufferSize: 1024, format: format, block: Self.feed(request))
            engine.prepare()
            try engine.start()
        } catch { return fail("vo_none") }
        self.engine = engine; self.request = request
        let mine = round
        task = Self.recognise(recognizer, request) { [weak self] text, final in
            Task { @MainActor in
                guard let self, mine == self.round else { return }
                self.hear(text, final)
            }
        }
        wait(7) { $0.finish() }
    }

    private func hear(_ new: String?, _ final: Bool) {
        if let new, !new.isEmpty { text = new }
        if final { deliver() } else if engine != nil, new != nil { wait(1.6) { $0.finish() } }
    }

    private func wait(_ seconds: Double, _ then: @escaping @MainActor (Listener) -> Void) {
        pause?.cancel()
        pause = Task { [weak self] in
            try? await Task.sleep(for: .seconds(seconds))
            if !Task.isCancelled, let self { then(self) }
        }
    }

    private func deliver() {
        let said = text.trimmingCharacters(in: .whitespacesAndNewlines), done = done
        stop()
        if said.isEmpty { trouble = "vo_nothing" } else { done?(said) }
    }

    private func fail(_ why: String) { stop(); trouble = why }

    /// The microphone goes off, music of other apps comes back.
    private func silence() {
        if let engine {
            engine.stop()
            engine.inputNode.removeTap(onBus: 0)
        }
        engine = nil
        guard loud else { return }
        loud = false
        try? AVAudioSession.sharedInstance().setActive(false, options: .notifyOthersOnDeactivation)
    }

    // iOS calls these back on threads of its own, so they are made outside of the main actor.

    private nonisolated static func allowed() async -> Bool {
        let speech = await withCheckedContinuation { go in SFSpeechRecognizer.requestAuthorization { go.resume(returning: $0 == .authorized) } }
        guard speech else { return false }
        return await AVAudioApplication.requestRecordPermission()
    }

    private nonisolated static func feed(_ request: SFSpeechAudioBufferRecognitionRequest) -> AVAudioNodeTapBlock {
        { buffer, _ in request.append(buffer) }
    }

    private nonisolated static func recognise(_ recognizer: SFSpeechRecognizer, _ request: SFSpeechAudioBufferRecognitionRequest,
                                              _ said: @escaping @Sendable (String?, Bool) -> Void) -> SFSpeechRecognitionTask {
        recognizer.recognitionTask(with: request) { result, error in
            said(result?.bestTranscription.formattedString, error != nil || result?.isFinal == true)
        }
    }
}
