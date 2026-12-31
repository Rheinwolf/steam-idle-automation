import Foundation

// Live pages (v3.7.1), docs/REMOTE_API.md, "Live pages": the PC answers when something has changed, and only says what.
// The same rules as in Live.kt.

/// Everything asked inside of it is a live question. `waits`: the PC may wait for a change, otherwise it answers at once.
final class Live: @unchecked Sendable {
    @TaskLocal static var now: Live?
    static let home = 15 // seconds; not longer, so that a phone that leaves the house notices it soon
    static let road = 45

    let waits: Bool
    private let lock = NSLock()
    private var following = false
    /// The next question will be answered with the next change.
    var follows: Bool { lock.lock(); defer { lock.unlock() }; return following }

    init(waits: Bool) { self.waits = waits }

    /// `on`, `home` (not through the mailbox) or `off`: AppPrefs.realtime.
    static var mode: String {
        get { memory.lock.lock(); defer { memory.lock.unlock() }; return memory.mode }
        set { memory.lock.lock(); memory.mode = newValue; memory.lock.unlock() }
    }

    /// What the phone has of the pages looked at last.
    private final class Memory: @unchecked Sendable {
        let lock = NSLock()
        var mode = "on"
        private var had: [String: (rev: String, json: JSON)] = [:]
        private var order: [String] = []

        func get(_ key: String) -> (rev: String, json: JSON)? { lock.lock(); defer { lock.unlock() }; return had[key] }

        func set(_ key: String, _ rev: String, _ json: JSON) {
            lock.lock(); defer { lock.unlock() }
            order.removeAll { $0 == key }
            order.append(key)
            had[key] = (rev, json)
            if order.count > 24 { had[order.removeFirst()] = nil }
        }
    }
    private static let memory = Memory()

    /// What the phone has after `answer`, see tests/fixtures/shared/live_vectors.json.
    static func put(_ have: JSON, _ answer: JSON) -> JSON {
        var out = J.b(answer["all"]) ? [:] : have
        for name in answer["drop"] as? [String] ?? [] { out[name] = nil }
        return out.merging(answer["part"] as? JSON ?? [:]) { $1 }
    }

    static func path(_ path: String, known: String, wait: Int) -> String {
        path + (path.contains("?") ? "&" : "?") + "known=\(known)&wait=\(wait)"
    }

    /// One question: `ask` gets what the phone has and how long the PC may wait, and says what came back.
    func through(_ key: String, wait: Int, _ ask: (_ known: String, _ wait: Int) async throws -> JSON) async throws -> JSON {
        let old = Self.memory.get(key)
        let got = try await ask(old?.rev ?? "0", waits && old != nil ? wait : 0)
        let rev = J.s(got["rev"])
        guard !rev.isEmpty, got["part"] != nil else { return got } // an older PC, or it has no place left to wait
        let now = Self.put(old?.json ?? [:], got)
        Self.memory.set(key, rev, now)
        lock.withLock { following = wait > 0 }
        return now
    }
}

/// The rhythm of one page: it asks, and asks again as soon as the answer is there, because the PC waits for the next change.
@MainActor
final class Pulse {
    private static let least = 0.9
    private var begun = false
    private var asked = Date.distantPast
    /// The PC waits for the next change by itself.
    private(set) var follows = false

    func next<T>(_ work: @MainActor () async -> T) async -> T {
        if Live.mode == "off" { follows = false; return await work() }
        let live = Live(waits: begun && follows)
        begun = true
        asked = Date()
        let got = await Live.$now.withValue(live) { await work() }
        follows = live.follows
        return got
    }

    /// As long as somebody looks at the page: `load`, and again with every change on the PC. Where the PC cannot wait for one, every `millis`.
    static func follow(_ millis: Int = 30_000, _ load: @MainActor () async -> Void) async {
        let pulse = Pulse()
        while !Task.isCancelled {
            await pulse.next(load)
            await pulse.rest(millis)
        }
    }

    /// `millis`: how long to wait where the PC cannot do it.
    func rest(_ millis: Int) async {
        // a live answer comes when there is news, but none may make this a race
        let left = follows ? min(Self.least, Self.least - Date().timeIntervalSince(asked)) : Double(millis) / 1000
        if left > 0 { try? await Task.sleep(for: .seconds(left)) }
    }
}

/// A line to the mailbox that stays open as long as a page is looked at. Letters travel over it the same way as to `/call`,
/// but Cloudflare counts twenty of them as one request.
final class Tunnel: NSObject, URLSessionWebSocketDelegate, @unchecked Sendable {
    private static let beat = 15.0, quiet = 30.0
    private static let oldFor = 600.0 // a box from before v3.7.1
    private static let shutFor = 60.0

    private let lock = NSLock()
    private var waiting: [UInt64: CheckedContinuation<Data, Error>] = [:]
    private var number = UInt64.random(in: 1...(1 << 48))
    private var opening: CheckedContinuation<Int, Never>?
    private var code: Int?      // HTTP status, 0 = no answer
    private var closed = false
    private var used = Date(), heard = Date()
    private var task: URLSessionWebSocketTask!
    private var session: URLSession!

    private init(_ way: RelayWay) {
        super.init()
        let cfg = URLSessionConfiguration.ephemeral
        cfg.timeoutIntervalForRequest = 60
        cfg.waitsForConnectivity = false
        session = URLSession(configuration: cfg, delegate: self, delegateQueue: nil)
        // URLSession wants ws and wss for such a line, the rest of the address is the same
        var req = URLRequest(url: URL(string: "ws" + way.url.dropFirst(4) + "/live") ?? URL(fileURLWithPath: "/"), timeoutInterval: 60)
        req.setValue("Bearer " + way.access, forHTTPHeaderField: "Authorization")
        task = session.webSocketTask(with: req)
        task.maximumMessageSize = 16 << 20
    }

    private func locked<T>(_ work: () -> T) -> T { lock.lock(); defer { lock.unlock() }; return work() }

    // MARK: opening

    private func open() async -> Int {
        task.resume()
        let late = Task { try? await Task.sleep(for: .seconds(15)); if !Task.isCancelled { self.answered(0) } }
        defer { late.cancel() }
        return await withCheckedContinuation { c in
            if let code: Int = locked({ if code == nil { opening = c }; return code }) { c.resume(returning: code) }
        }
    }

    private func answered(_ status: Int) {
        let c: CheckedContinuation<Int, Never>? = locked {
            if code == nil { code = status }
            defer { opening = nil }
            return opening
        }
        c?.resume(returning: status)
    }

    func urlSession(_ session: URLSession, webSocketTask: URLSessionWebSocketTask, didOpenWithProtocol protocol: String?) {
        answered((webSocketTask.response as? HTTPURLResponse)?.statusCode ?? 101)
    }

    func urlSession(_ session: URLSession, webSocketTask: URLSessionWebSocketTask, didCloseWith closeCode: URLSessionWebSocketTask.CloseCode, reason: Data?) {
        over(closeCode.rawValue == 4003 ? "out" : "net")
    }

    func urlSession(_ session: URLSession, task: URLSessionTask, didCompleteWithError error: Error?) {
        answered((task.response as? HTTPURLResponse)?.statusCode ?? 0)
        over(self.task.closeCode.rawValue == 4003 ? "out" : "net")
    }

    func urlSession(_ session: URLSession, task: URLSessionTask, willPerformHTTPRedirection response: HTTPURLResponse,
                    newRequest request: URLRequest, completionHandler: @escaping (URLRequest?) -> Void) { completionHandler(nil) }

    // MARK: letters

    private func listen() {
        task.receive { [weak self] got in
            guard let self else { return }
            guard case .success(let message) = got else { return self.over("net") }
            self.locked { self.heard = Date() }
            switch message {
            case .string("pc:0"): self.fail("offline")
            case .data(let data) where data.count >= 9:
                let id = data.prefix(8).reduce(UInt64(0)) { $0 << 8 | UInt64($1) }
                switch data[data.startIndex + 8] {
                case 0: self.end(id, .success(Data(data.dropFirst(9))))
                case 1: self.end(id, .failure(ApiError.road("key")))
                default: self.end(id, .failure(ApiError.road("offline")))
                }
            default: break
            }
            self.listen()
        }
    }

    private func end(_ id: UInt64, _ result: Result<Data, Error>) { locked { waiting.removeValue(forKey: id) }?.resume(with: result) }

    private func fail(_ code: String) {
        let all = locked { defer { waiting = [:] }; return waiting }
        for c in all.values { c.resume(throwing: ApiError.road(code)) }
    }

    private func over(_ code: String) {
        locked { closed = true }
        fail(code)
        session.invalidateAndCancel() // a session keeps its delegate until then
    }

    func close() { over("net") }

    func post(_ letter: Data, patience: Double) async throws -> Data {
        let id: UInt64 = locked { number += 1; used = Date(); return number }
        let frame = withUnsafeBytes(of: id.bigEndian) { Data($0) } + letter
        let late = Task { try? await Task.sleep(for: .seconds(patience)); if !Task.isCancelled { self.end(id, .failure(ApiError.road("silent"))) } }
        defer { late.cancel(); locked { used = Date() } }
        return try await withTaskCancellationHandler {
            try await withCheckedThrowingContinuation { c in
                let gone = locked { if !closed { waiting[id] = c }; return closed }
                if gone { return c.resume(throwing: ApiError.road("net")) }
                if Task.isCancelled { return end(id, .failure(ApiError.road("net"))) }
                task.send(.data(frame)) { error in if error != nil { self.over("net") } }
            }
        } onCancel: { end(id, .failure(ApiError.road("net"))) }
    }

    /// Asks every 15 seconds whether the line still lives (that wakes nobody at Cloudflare), and hangs up when nobody looks any more.
    private func watch() async {
        while !locked({ closed }) {
            let asked = Date()
            task.send(.string("ping")) { error in if error != nil { self.over("net") } }
            try? await Task.sleep(for: .seconds(Self.beat))
            if locked({ heard < asked || waiting.isEmpty && Date().timeIntervalSince(used) > Self.quiet }) { break }
        }
        close()
    }

    private var alive: Bool { locked { !closed && (0..<2 * Self.beat).contains(Date().timeIntervalSince(heard)) } }

    // MARK: the lines of this app

    /// One line per mailbox; whoever comes while it is being opened waits for the same one.
    private actor Lines {
        private var lines: [String: Tunnel] = [:]
        private var opening: [String: Task<Tunnel?, Never>] = [:]
        private var not: [String: Date] = [:]

        func ready(_ way: RelayWay) -> Tunnel? { lines[way.url + way.access].flatMap { $0.alive ? $0 : nil } }

        func of(_ way: RelayWay) async -> Tunnel? {
            let key = way.url + way.access
            if let line = ready(way) { return line }
            if let on = opening[key] { return await on.value }
            if let until = not[key], until > Date() { return nil }
            lines.removeValue(forKey: key)?.close() // asleep for too long
            let work = Task { () -> Tunnel? in
                let line = Tunnel(way), code = await line.open()
                if code == 101 {
                    line.listen()
                    Task { await line.watch() }
                    return line
                }
                line.close()
                self.shut(key, code == 404 ? Tunnel.oldFor : Tunnel.shutFor)
                return nil
            }
            opening[key] = work
            let line = await work.value
            opening[key] = nil
            if let line { lines[key] = line }
            return line
        }

        private func shut(_ key: String, _ seconds: Double) { not[key] = Date(timeIntervalSinceNow: seconds) }
        func closeAll() { not = [:]; lines.values.forEach { $0.close() }; lines = [:] }
    }
    private static let lines = Lines()

    /// The line that is open already, for what is asked beside the page.
    static func ready(_ way: RelayWay) async -> Tunnel? { await lines.ready(way) }
    /// Opens one if need be. nil = there is none for now, the letter goes to `/call` as ever, which also says why.
    static func of(_ way: RelayWay) async -> Tunnel? { await lines.of(way) }
    static func closeAll() async { await lines.closeAll() }
}
