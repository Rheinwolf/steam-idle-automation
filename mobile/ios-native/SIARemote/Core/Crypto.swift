import CryptoKit
import Foundation

/// The small crypto rules shared with both PC programs (docs/REMOTE_API.md):
/// one-time codes (TOTP, HMAC-SHA256, 30 s, 8 digits), the proof of a renewed
/// certificate and the PC id for finding a PC again. Only Apple's CryptoKit is used.
enum SiaCrypto {
    static let otpStep: Int64 = 30
    static let otpDigits = 8
    static let proofPrefix = "sia-cert-v1|"
    static let pcIdLabel = "sia-pc-id-v1"

    static func hmacHex(_ key: String, _ message: Data) -> String {
        let mac = HMAC<SHA256>.authenticationCode(for: message, using: SymmetricKey(data: Data(key.utf8)))
        return Data(mac).map { String(format: "%02x", $0) }.joined()
    }

    /// The one-time code of the 30-second step at [at] (Unix seconds).
    static func otpCode(secret: String, at: Int64, stepOffset: Int64 = 0) -> String {
        var counter = (at / otpStep + stepOffset).bigEndian
        let msg = withUnsafeBytes(of: &counter) { Data($0) }
        let mac = Array(HMAC<SHA256>.authenticationCode(for: msg, using: SymmetricKey(data: Data(secret.utf8))))
        let o = Int(mac[mac.count - 1] & 0x0f)
        let value = (UInt32(mac[o] & 0x7f) << 24) | (UInt32(mac[o + 1]) << 16) | (UInt32(mac[o + 2]) << 8) | UInt32(mac[o + 3])
        let code = String(value % 100_000_000)
        return String(repeating: "0", count: max(0, otpDigits - code.count)) + code
    }

    /// HMAC-SHA256(secret, "sia-cert-v1|" + fingerprint) as lower-case hex.
    static func certProof(secret: String, fingerprintHex: String) -> String {
        hmacHex(secret, Data((proofPrefix + fingerprintHex.lowercased()).utf8))
    }

    static func pcId(secret: String) -> String {
        String(hmacHex(secret, Data(pcIdLabel.utf8)).prefix(16))
    }

    /// 32 random bytes in base64url without padding.
    static func newKey() -> String {
        SymmetricKey(size: .bits256).withUnsafeBytes { Data($0) }.base64EncodedString()
            .replacingOccurrences(of: "+", with: "-").replacingOccurrences(of: "/", with: "_").replacingOccurrences(of: "=", with: "")
    }

    static func sha256Hex(_ data: Data) -> String {
        SHA256.hash(data: data).map { String(format: "%02x", $0) }.joined()
    }

    /// Compares two texts in constant time (no early exit that leaks where they differ).
    static func sameText(_ a: String, _ b: String) -> Bool {
        let x = Array(a.utf8), y = Array(b.utf8)
        guard x.count == y.count else { return false }
        var diff: UInt8 = 0
        for i in 0..<x.count { diff |= x[i] ^ y[i] }
        return diff == 0
    }
}
