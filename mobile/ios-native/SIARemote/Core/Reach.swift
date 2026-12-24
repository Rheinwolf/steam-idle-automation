import Foundation

/// How the phone reaches the PC (v4.6.7), shown under its name. Same rules as `mobile/lib/api/reach.dart`.
enum Reach: String, Equatable {
    case home, tailscale, cloudflare, direct

    /// `far` = through the mailbox at Cloudflare; otherwise the address of the PC tells the way.
    static func of(_ host: String, far: Bool) -> Reach {
        if far { return .cloudflare }
        let h = host.lowercased().trimmingCharacters(in: CharacterSet(charactersIn: "[]."))
        if h.contains(":") {
            if h.hasPrefix("fd7a:115c:a1e0:") { return .tailscale }
            return ["fc", "fd", "fe8", "fe9", "fea", "feb"].contains { h.hasPrefix($0) } ? .home : .direct
        }
        let parts = h.split(separator: ".", omittingEmptySubsequences: false), n = parts.compactMap { UInt8($0) }
        if parts.count == 4 && n.count == 4 {
            switch (n[0], n[1]) {
            case (100, 64...127): return .tailscale
            case (10, _), (172, 16...31), (192, 168), (169, 254): return .home
            default: return .direct
            }
        }
        if h.hasSuffix(".ts.net") { return .tailscale }
        let local = [".local", ".lan", ".home", ".internal", ".home.arpa", ".fritz.box"]
        return parts.count == 1 || local.contains { h.hasSuffix($0) } ? .home : .direct
    }

    var label: String {
        switch self {
        case .home: return t("via_home")
        case .tailscale: return "Tailscale"
        case .cloudflare: return "Cloudflare"
        case .direct: return t("via_direct")
        }
    }

    var icon: String {
        switch self {
        case .home: return "house.fill"
        case .tailscale: return "network"
        case .cloudflare: return "cloud.fill"
        case .direct: return "arrow.left.arrow.right"
        }
    }
}
