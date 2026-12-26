import Foundation
#if canImport(CryptoKit)
import CryptoKit
#else
import Crypto // Apple's swift-crypto: the same calls on Linux, where the letters are tested against the PC program
#endif

/// Not for this phone, not from this sender, or changed on the way.
struct LetterError: Error { let why: String; init(_ why: String) { self.why = why } }

/// What a device hands out: `s` who it is (never changes), `k` the key for letters to it, `t` since when, `g` signed by `s`.
struct ChatCard: Codable, Equatable, Sendable {
    var s: String, k: String, t: Int, g: String
    var json: [String: Any] { ["s": s, "k": k, "t": t, "g": g] }

    init(s: String, k: String, t: Int, g: String) { self.s = s; self.k = k; self.t = t; self.g = g }

    /// A card somebody shows, only with its own signature.
    init(checking raw: Any?) throws {
        guard let j = raw as? [String: Any], let s = j["s"] as? String, let k = j["k"] as? String, let g = j["g"] as? String,
              let t = j["t"] as? Int, t > 0, t < 1 << 40 else { throw LetterError("not a card") }
        let key = try ChatLetters.unb64(k, 32), signature = try ChatLetters.unb64(g, 64)
        guard try ChatLetters.signed(by: ChatLetters.unb64(s, 32), signature, ChatLetters.cardText(key, t)) else { throw LetterError("card not signed") }
        self.init(s: s, k: k, t: t, g: g)
    }
}

/// What a letter says. Which fields there are depends on `k`: text, read, del, group or leave.
struct ChatContent: Codable, Equatable, Sendable {
    var k = "", c: String?, i: String?, x: String?, sec: Bool?, burn: Int?, t: Int?
    var ids: [String]?, name: String?, m: [String: String]?, rev: Int?
    // the same settings on every device, see `ChatCircle`
    var on: Bool?, since: Int?, v: [String: String]?, w: [String: Int]?, g: Bool?, to: [String]?
}

/// The letters of the messenger: sealed on one device, opened on one other, unreadable in between.
///
/// No cryptography of our own: HPKE (RFC 9180, X25519 / HKDF-SHA256 / AES-256-GCM) seals, Ed25519 signs, both from Apple's
/// CryptoKit. The PC does the same in `chat_letters.py`, the Android app in `ChatLetters.kt`; all are held against
/// `chat_vectors.json`. Format: docs/REMOTE_API.md, "Messenger".
enum ChatLetters {
    private static let prefix = Data("sia-chat-v1|".utf8)
    private static let pad = 256, longest = 9000
    private static let suite = HPKE.Ciphersuite(kem: .Curve25519_HKDF_SHA256, kdf: .HKDF_SHA256, aead: .AES_GCM_256)
    typealias SignKey = Curve25519.Signing.PrivateKey
    typealias LetterKey = Curve25519.KeyAgreement.PrivateKey

    static func b64(_ data: Data) -> String {
        data.base64EncodedString().replacingOccurrences(of: "+", with: "-").replacingOccurrences(of: "/", with: "_").replacingOccurrences(of: "=", with: "")
    }
    static func unb64(_ text: String, _ size: Int? = nil) throws -> Data {
        let plain = text.replacingOccurrences(of: "-", with: "+").replacingOccurrences(of: "_", with: "/")
        guard let data = Data(base64Encoded: plain + String(repeating: "=", count: (4 - plain.utf8.count % 4) % 4)), b64(data) == text else { throw LetterError("not base64url") }
        if let size, data.count != size { throw LetterError("wrong length") }
        return data
    }

    static func newSeed() -> String { b64(LetterKey().rawRepresentation) }
    private static func signKey(_ seed: String) throws -> SignKey { try SignKey(rawRepresentation: unb64(seed, 32)) }
    private static func letterKey(_ seed: String) throws -> LetterKey { try LetterKey(rawRepresentation: unb64(seed, 32)) }
    static func signPublic(_ seed: String) throws -> String { b64(try signKey(seed).publicKey.rawRepresentation) }
    static func signed(by key: Data, _ signature: Data, _ data: Data) -> Bool {
        (try? Curve25519.Signing.PublicKey(rawRepresentation: key))?.isValidSignature(signature, for: data) ?? false
    }

    // MARK: - the card

    static func cardText(_ k: Data, _ t: Int) -> Data { prefix + Data("key|".utf8) + k + Data(String(t).utf8) }

    static func makeCard(_ signSeed: String, _ letterSeed: String, _ t: Int) throws -> ChatCard {
        let me = try signKey(signSeed), k = try letterKey(letterSeed).publicKey.rawRepresentation
        return ChatCard(s: b64(me.publicKey.rawRepresentation), k: b64(k), t: t, g: b64(try me.signature(for: cardText(k, t))))
    }

    /// 60 digits both devices show: the same on both means that nobody swapped a key in between.
    static func number(_ a: String, _ b: String) -> String {
        guard let one = try? unb64(a, 32), let two = try? unb64(b, 32) else { return "" }
        let sorted = one.lexicographicallyPrecedes(two) ? one + two : two + one
        let digest = Array(SHA512.hash(data: prefix + Data("number|".utf8) + sorted))
        return stride(from: 0, to: 60, by: 5).map { i in
            let n = String(digest[i..<(i + 5)].reduce(0) { $0 * 256 + Int($1) } % 100_000)
            return String(repeating: "0", count: 5 - n.count) + n
        }.joined(separator: " ")
    }

    // MARK: - letters

    private static func keyId(_ k: Data) -> Data { Data(SHA256.hash(data: k).prefix(8)) }
    private static func info(_ sender: Data, _ reader: Data) -> Data { prefix + Data("letter|".utf8) + sender + reader }

    /// `0x01 | key id (8) | HPKE enc (32) | ciphertext` of `signature (64) | JSON, filled up with spaces`.
    static func seal(_ signSeed: String, to: ChatCard, _ content: ChatContent) throws -> String {
        let me = try signKey(signSeed), k = try unb64(to.k, 32)
        let info = info(me.publicKey.rawRepresentation, try unb64(to.s, 32))
        let encoder = JSONEncoder()
        encoder.outputFormatting = .withoutEscapingSlashes
        var text = try encoder.encode(content)
        text += Data(repeating: UInt8(ascii: " "), count: (pad - text.count % pad) % pad)
        var sender = try HPKE.Sender(recipientKey: Curve25519.KeyAgreement.PublicKey(rawRepresentation: k), ciphersuite: suite, info: info)
        let sealed = try sender.seal(me.signature(for: info + k + text) + text)
        let letter = Data([1]) + keyId(k) + sender.encapsulatedKey + sealed
        guard letter.count <= longest else { throw LetterError("too long") }
        return b64(letter)
    }

    /// `sender`: the key `s` this phone knows of the one who is said to have written it.
    static func unseal(_ signSeed: String, _ letterSeeds: [String], from sender: String, _ letter: String) throws -> ChatContent {
        let raw = [UInt8](try unb64(letter)), writer = try unb64(sender, 32)
        guard raw.count > 105, raw.count <= longest, raw[0] == 1 else { throw LetterError("not a letter") }
        guard let key = letterSeeds.lazy.compactMap({ try? letterKey($0) }).first(where: { keyId($0.publicKey.rawRepresentation) == Data(raw[1..<9]) }) else { throw LetterError("key is gone") }
        let info = info(writer, try signKey(signSeed).publicKey.rawRepresentation)
        guard var recipient = try? HPKE.Recipient(privateKey: key, ciphersuite: suite, info: info, encapsulatedKey: Data(raw[9..<41])),
              let plain = try? recipient.open(Data(raw[41...])), plain.count > 64 else { throw LetterError("does not open") }
        let text = Data(plain.dropFirst(64))
        guard signed(by: writer, Data(plain.prefix(64)), info + key.publicKey.rawRepresentation + text) else { throw LetterError("not signed by the sender") }
        guard let content = try? JSONDecoder().decode(ChatContent.self, from: text) else { throw LetterError("not a letter") }
        return content
    }
}
