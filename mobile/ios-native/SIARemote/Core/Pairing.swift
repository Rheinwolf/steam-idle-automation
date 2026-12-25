import Foundation

/// What the phone needs to reach a PC: address, port and pairing code, and for
/// an encrypted PC the certificate fingerprint (hex) and the pairing secret.
struct PairTarget: Equatable {
    var host: String
    var port: Int
    var token: String
    /// true/false when the link named the scheme; nil when only an address was typed.
    var https: Bool?
    var fp: String = ""
    var secret: String = ""
    /// Pair through the letter box, from anywhere (v5.1.0).
    var invite: RelayWay?

    func withFp(_ fp: String) -> PairTarget { var c = self; c.fp = fp; c.https = true; return c }
    func plain() -> PairTarget { PairTarget(host: host, port: port, token: token, https: false) }
}

enum Pairing {
    static let defaultPort = 8765
    static let alphabet = Set("ABCDEFGHJKMNPQRSTUVWXYZ23456789")

    /// Upper case, letters and digits only – exactly the PC's rule.
    static func normalizeCode(_ raw: String) -> String {
        String(raw.uppercased().filter { ($0.isASCII && $0.isLetter) || ($0.isASCII && $0.isNumber) })
    }

    static func isPlausibleCode(_ code: String) -> Bool { code.count == 8 && code.allSatisfy { alphabet.contains($0) } }

    /// Reads the QR code / link of the PC: `https://<ip>:<port>/?t=<CODE>&fp=<b64url>&s=<secret>`
    /// (or `http://…?t=…`). Also accepts `host:port` or a bare host with a separate [code].
    /// `https://<letter box>/#a=<access>&i=<key>` is an invitation, which works from anywhere.
    static func parse(_ text: String, code: String = "") -> PairTarget? {
        let raw = text.trimmingCharacters(in: .whitespacesAndNewlines)
        guard !raw.isEmpty else { return nil }
        let hasScheme = raw.contains("://")
        guard let comps = URLComponents(string: hasScheme ? raw : "http://\(raw)"),
              let scheme = comps.scheme?.lowercased(), scheme == "http" || scheme == "https",
              var host = comps.host, !host.isEmpty else { return nil }
        if host.hasPrefix("[") && host.hasSuffix("]") { host = String(host.dropFirst().dropLast()) }
        let port = (comps.port.map { $0 > 0 && $0 <= 65535 } ?? false) ? comps.port! : defaultPort
        if hasScheme, let hidden = comps.fragment?.split(separator: "&"), hidden.contains(where: { $0.hasPrefix("i=") }) {
            func h(_ name: String) -> String { hidden.first { $0.hasPrefix(name + "=") }.map { String($0.dropFirst(name.count + 1)) } ?? "" }
            guard comps.user == nil, comps.password == nil else { return nil }
            let url = "\(scheme)://\(host.lowercased())" + (comps.port.map { ":\($0)" } ?? "")
            guard let invite = RelayWay(["url": url, "access": h("a"), "key": h("i")]) else { return nil }
            return PairTarget(host: host, port: port, token: "", https: true, invite: invite)
        }
        func q(_ name: String) -> String { comps.queryItems?.first(where: { $0.name == name })?.value ?? "" }
        let token = normalizeCode(q("t").isEmpty ? code : q("t"))
        guard !token.isEmpty else { return nil }
        let fp = fingerprintFromB64(q("fp"))
        let https: Bool? = hasScheme ? (scheme == "https" || !fp.isEmpty) : (fp.isEmpty ? nil : true)
        return PairTarget(host: host, port: port, token: token, https: https, fp: fp,
                          secret: q("s").trimmingCharacters(in: .whitespaces))
    }

    /// base64url (43 characters) → 64 hex characters; "" when it is not 32 bytes.
    static func fingerprintFromB64(_ b64: String) -> String {
        var s = b64.trimmingCharacters(in: .whitespaces).replacingOccurrences(of: "-", with: "+").replacingOccurrences(of: "_", with: "/")
        guard !s.isEmpty else { return "" }
        while s.count % 4 != 0 { s += "=" }
        guard let d = Data(base64Encoded: s), d.count == 32 else { return "" }
        return d.map { String(format: "%02x", $0) }.joined()
    }

    /// `AB12 CD34 …` – the same grouping the PC shows.
    static func prettyFingerprint(_ hex: String, groups: Int = 8) -> String {
        let up = Array(hex.uppercased().prefix(groups * 4))
        return stride(from: 0, to: up.count, by: 4).map { String(up[$0..<min($0 + 4, up.count)]) }.joined(separator: " ")
    }
}
