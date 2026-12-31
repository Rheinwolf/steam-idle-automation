import CryptoKit
import Foundation

/// The way to a PC on the road (v2.1.6), as `GET /api/v1/relay` tells it at home: the user's own letter box
/// at Cloudflare. The letters are sealed; the format is the one of `remote_relay.py` and `Relay.kt`.
struct RelayWay: Codable, Equatable {
    var url: String
    var access: String
    var key: String

    init(url: String, access: String, key: String) { self.url = url; self.access = access; self.key = key }

    /// nil when the PC has no letter box or the answer is not usable. Plain http only to this device (tests).
    init?(_ j: JSON) {
        let url = J.s(j["url"]), access = J.s(j["access"]), key = J.s(j["key"])
        guard J.b(j["enabled"], true), Letter.validKey(access), Letter.validKey(key),
              url.range(of: "^(https://[-.a-z0-9]+|http://127\\.0\\.0\\.1)(:[0-9]{1,5})?$", options: .regularExpression) != nil,
              URL(string: url)?.host != nil else { return nil }
        self.init(url: url, access: access, key: key)
    }
}

/// Seals and opens letters: 1 byte version, 12 bytes nonce, AES-256-GCM.
enum Letter {
    static let window = 120
    private static let info = "sia-relay-v1|"
    static let ask = Data("ask".utf8)

    struct Keys {
        let up: SymmetricKey    // phone -> PC
        let down: SymmetricKey  // PC -> phone
    }

    static func validKey(_ text: String) -> Bool {
        text.range(of: "^[-_A-Za-z0-9]{42}[AEIMQUYcgkosw048]$", options: .regularExpression) != nil
    }

    static func keys(_ key: String, pairSecret: String) -> Keys? {
        let b64 = key.replacingOccurrences(of: "-", with: "+").replacingOccurrences(of: "_", with: "/") + "="
        guard validKey(key), !pairSecret.isEmpty, let raw = Data(base64Encoded: b64) else { return nil }
        let salt = Data(SHA256.hash(data: Data(pairSecret.utf8)))
        func one(_ name: String) -> SymmetricKey {
            HKDF<SHA256>.deriveKey(inputKeyMaterial: SymmetricKey(data: raw), salt: salt, info: Data((info + name).utf8), outputByteCount: 32)
        }
        return Keys(up: one("up"), down: one("down"))
    }

    /// An answer only fits the letter it belongs to.
    static func replyTo(_ letter: Data) -> Data { Data("answer|".utf8) + letter.dropFirst().prefix(12) }

    static func seal(_ key: SymmetricKey, _ content: JSON, bound: Data, nonce: AES.GCM.Nonce = AES.GCM.Nonce()) throws -> Data {
        let box = try AES.GCM.seal(JSONSerialization.data(withJSONObject: content), using: key, nonce: nonce,
                                   authenticating: Data(info.utf8) + bound)
        return Data([1]) + Data(nonce) + box.ciphertext + box.tag
    }

    /// nil = not sealed with this key, or somebody changed it.
    static func open(_ key: SymmetricKey, _ letter: Data, bound: Data) -> JSON? {
        guard letter.count >= 29, letter.first == 1, let box = try? AES.GCM.SealedBox(combined: letter.dropFirst()),
              let plain = try? AES.GCM.open(box, using: key, authenticating: Data(info.utf8) + bound) else { return nil }
        return (try? JSONSerialization.jsonObject(with: plain)) as? JSON
    }
}

/// The way that worked last, per secret of the phone, for all calls of the app.
final class Roads: @unchecked Sendable {
    static let shared = Roads()
    static let good: TimeInterval = 60
    private let lock = NSLock()
    private var ways: [String: (far: Bool, until: Date)] = [:]
    /// The way the last answer really took (v2.8.5). A doubt about the next one does not change it.
    private var came: [String: Bool] = [:]
    private var looking: Set<String> = []
    private var chosen: String?

    /// `auto`, `home` (never through the letter box) or `only` (never directly): AppPrefs.road.
    var mode: String {
        get {
            lock.lock(); defer { lock.unlock() }
            if chosen == nil { chosen = Store.shared.loadPrefs().road } // widgets have no model that sets it
            return chosen ?? "auto"
        }
        set { lock.lock(); if chosen != newValue { ways = [:] }; chosen = newValue; lock.unlock() }
    }

    /// Through the letter box or not, and whether that still counts; nil = not known.
    func way(_ secret: String) -> (far: Bool, fresh: Bool)? {
        lock.lock(); defer { lock.unlock() }
        return ways[secret].map { ($0.far, $0.until > Date()) }
    }

    func set(_ secret: String, far: Bool?) {
        lock.lock(); ways[secret] = far.map { (far: $0, until: Date(timeIntervalSinceNow: Self.good)) }; lock.unlock()
    }

    func arrived(_ secret: String, far: Bool) { lock.lock(); came[secret] = far; lock.unlock() }
    func forgetAnswers() { lock.lock(); came = [:]; lock.unlock() }

    /// How the last answer of this PC came: true = through the letter box, false = directly, nil = there was none yet.
    func last(_ pc: PC) -> Bool? {
        guard pc.relay != nil, !pc.sign.isEmpty, mode != "home" else { return false }
        if mode == "only" { return true }
        lock.lock(); defer { lock.unlock() }
        return came[pc.sign]
    }

    func beginLook(_ secret: String) -> Bool { lock.lock(); defer { lock.unlock() }; return looking.insert(secret).inserted }
    func endLook(_ secret: String) { lock.lock(); looking.remove(secret); lock.unlock() }
}

/// Follows no redirect: it would carry the key to another address.
private final class NoRedirect: NSObject, URLSessionTaskDelegate, @unchecked Sendable {
    func urlSession(_ session: URLSession, task: URLSessionTask, willPerformHTTPRedirection response: HTTPURLResponse,
                    newRequest request: URLRequest, completionHandler: @escaping (URLRequest?) -> Void) { completionHandler(nil) }
}

extension RelayWay {
    /// Asks the PC through its box: status and content, as at home. Corrects a wrong clock once.
    /// `line`: the open one, if there is one; the PC may take `wait` seconds.
    func call(pairSecret: String, _ method: String, _ path: String, body: JSON?, line: Tunnel? = nil, wait: Int = 0) async throws -> (Int, JSON) {
        guard let keys = Letter.keys(key, pairSecret: pairSecret), let target = URL(string: url + "/call") else { throw ApiError.road("key") }
        for attempt in 0... {
            let now = Int(Date().timeIntervalSince1970)
            var content: JSON = ["v": 1, "t": now + ApiMemory.shared.offset(url), "m": method, "p": "/api/v1/" + path]
            if let body { content["b"] = body }
            let letter = try Letter.seal(keys.up, content, bound: Letter.ask)
            let raw: Data
            if let line { raw = try await line.post(letter, patience: Double(wait) + 22) } else { raw = try await post(target, letter) }
            guard let got = Letter.open(keys.down, raw, bound: Letter.replyTo(letter)) else { throw ApiError.road("key") }
            let status = J.i(got["s"])
            if status == 408, attempt == 0, got["t"] != nil {
                ApiMemory.shared.setOffset(url, J.i(got["t"]) - Int(Date().timeIntervalSince1970))
                continue // was not carried out, so it may be sent again
            }
            return (status, got["b"] as? JSON ?? [:])
        }
        throw ApiError.road("key")
    }

    /// Can this box ring at an iPhone? (v2.3.7; an older one does not say)
    func canPush() async -> Bool {
        guard let target = URL(string: url + "/health"), let raw = try? await post(target, nil) else { return false }
        return J.b(((try? JSONSerialization.jsonObject(with: raw)) as? JSON)?["push"])
    }

    func registerDevice(_ device: JSON) async {
        guard let target = URL(string: url + "/device"), let body = try? JSONSerialization.data(withJSONObject: device) else { return }
        _ = try? await post(target, body)
    }

    /// Without a letter it only asks.
    private func post(_ target: URL, _ letter: Data?) async throws -> Data {
        let cfg = URLSessionConfiguration.ephemeral
        cfg.timeoutIntervalForRequest = 25
        cfg.timeoutIntervalForResource = 30
        cfg.waitsForConnectivity = false
        let session = URLSession(configuration: cfg, delegate: NoRedirect(), delegateQueue: nil)
        defer { session.finishTasksAndInvalidate() }
        var req = URLRequest(url: target, timeoutInterval: 25)
        req.httpMethod = letter == nil ? "GET" : "POST"
        req.httpBody = letter
        req.setValue("application/octet-stream", forHTTPHeaderField: "Content-Type")
        req.setValue("Bearer " + access, forHTTPHeaderField: "Authorization")
        guard let (data, resp) = try? await session.data(for: req) else { throw ApiError.road("net") }
        let code = (resp as? HTTPURLResponse)?.statusCode ?? 0
        if code == 200 { return data }
        throw ApiError.road(Self.problem(code))
    }

    static func problem(_ code: Int) -> String {
        switch code {
        case 401, 404: return "gone"
        case 409: return "key"
        case 410: return "out"
        case 429: return "limit"
        case 503: return "offline"
        case 504: return "silent"
        default: return code >= 500 ? "net" : "http"
        }
    }
}
