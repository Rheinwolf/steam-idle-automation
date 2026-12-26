import Darwin
import Foundation

/// One address of a device. `kind`: the text `net_ip_…`, `net`: the name of the adapter.
struct Address: Equatable {
    var ip: String, kind: String, net = ""
}

/// The address the internet sees, and the country (two letters) it belongs to.
struct PublicAddress: Equatable {
    var ip: String, country = ""

    /// The country in the language of the app, "" when nobody knows it.
    var countryName: String { country.isEmpty ? "" : Locale(identifier: L10n.language).localizedString(forRegionCode: country) ?? country }
}

/// Which addresses this phone has (v5.2.3). The same rules as `own_addresses.py` of the PC program and `Addresses.kt` of the Android app.
enum Addresses {
    private static let trace = URL(string: "https://www.cloudflare.com/cdn-cgi/trace")! // says from which address one came, nothing else
    private static let order = ["wifi", "lan", "home", "mobile", "vpn", "tailscale", "other"]

    /// What stands behind an adapter. A VPN of Tailscale only shows by its address; mobile networks use the same range.
    static func kind(_ name: String, _ ip: String = "") -> String {
        func starts(_ with: String...) -> Bool { with.contains { name.hasPrefix($0) } }
        if starts("pdp_ip") { return "mobile" }
        if name == "en0" { return "wifi" }
        if starts("utun", "ipsec", "ppp", "tap", "tun") {
            let n = ip.split(separator: ".").compactMap { Int($0) }
            return n.count == 4 && n[0] == 100 && (64...127).contains(n[1]) || ip.hasPrefix("fd7a:115c:a1e0:") ? "tailscale" : "vpn"
        }
        return starts("en") ? "lan" : "other"
    }

    /// One address for each adapter, IPv4 where there is a real one; 192.0.0.x only stands in for it. A phone keeps more
    /// lines to its mobile network and hidden tunnels for calls over Wi-Fi: only the one for the internet counts.
    static func tidy(_ found: [Address]) -> [Address] {
        func four(_ rows: [Address]) -> [Address] { rows.filter { !$0.ip.contains(":") } }
        let nets = Dictionary(grouping: found, by: \.net).filter { !$0.key.hasPrefix("ipsec") || !four($0.value).isEmpty }
        let mobile = nets.filter { $0.value[0].kind == "mobile" }
        let line = mobile.keys.min { (four(mobile[$0]!).isEmpty ? 1 : 0, $0) < (four(mobile[$1]!).isEmpty ? 1 : 0, $1) }
        var out: [Address] = []
        for (name, rows) in nets where rows[0].kind != "mobile" || name == line {
            let real = four(rows).filter { !$0.ip.hasPrefix("192.0.0.") }, six = rows.filter { $0.ip.contains(":") }.prefix(1)
            out += !real.isEmpty ? real : (!six.isEmpty ? Array(six) : four(rows))
        }
        func place(_ a: Address) -> (Int, String, String) { (order.firstIndex(of: a.kind) ?? order.count, a.net, a.ip) }
        return Array(out.sorted { place($0) < place($1) }.prefix(12))
    }

    /// No address of the phone to itself, and none it only made up because nobody gave it one.
    static func useful(_ ip: String) -> Bool {
        let low = ip.lowercased()
        return !(ip.isEmpty || ip.hasPrefix("127.") || ip.hasPrefix("169.254.") || ip == "0.0.0.0" || low == "::1" || low == "::"
                 || ["fe8", "fe9", "fea", "feb", "ff"].contains { low.hasPrefix($0) && low.contains(":") })
    }

    static func mine() -> [Address] {
        var first: UnsafeMutablePointer<ifaddrs>?
        guard getifaddrs(&first) == 0 else { return [] }
        defer { freeifaddrs(first) }
        var found: [Address] = [], next = first
        while let row = next {
            next = row.pointee.ifa_next
            guard let at = row.pointee.ifa_addr, Int32(bitPattern: row.pointee.ifa_flags) & IFF_UP != 0,
                  [AF_INET, AF_INET6].contains(Int32(at.pointee.sa_family)) else { continue }
            var text = [CChar](repeating: 0, count: Int(NI_MAXHOST))
            guard getnameinfo(at, socklen_t(at.pointee.sa_len), &text, socklen_t(text.count), nil, 0, NI_NUMERICHOST) == 0 else { continue }
            let ip = String(String(cString: text).prefix { $0 != "%" }), name = String(cString: row.pointee.ifa_name)
            if useful(ip) { found.append(Address(ip: ip, kind: kind(name, ip), net: name)) }
        }
        return tidy(found)
    }

    static func read(_ text: String) -> PublicAddress? {
        var said: [String: String] = [:]
        for line in text.split(whereSeparator: \.isNewline) {
            let parts = line.split(separator: "=", maxSplits: 1).map(String.init)
            if parts.count == 2 { said[parts[0]] = parts[1].trimmingCharacters(in: .whitespaces) }
        }
        guard let ip = said["ip"], ip.range(of: "^[0-9a-fA-F.:]{3,45}$", options: .regularExpression) != nil else { return nil }
        let country = said["loc"] ?? ""
        return PublicAddress(ip: ip, country: country != "XX" && country.range(of: "^[A-Z]{2}$", options: .regularExpression) != nil ? country : "")
    }

    static func publicOne() async -> PublicAddress? {
        let cfg = URLSessionConfiguration.ephemeral
        cfg.timeoutIntervalForRequest = 6; cfg.timeoutIntervalForResource = 6
        let session = URLSession(configuration: cfg)
        defer { session.finishTasksAndInvalidate() }
        guard let (data, answer) = try? await session.data(from: trace), (answer as? HTTPURLResponse)?.statusCode == 200, data.count < 20_000 else { return nil }
        return read(String(decoding: data, as: UTF8.self))
    }

    /// What the PC is told; without an address it forgets this phone's.
    static func letter(_ mine: [Address], _ seen: PublicAddress?) -> JSON {
        ["do": "addresses", "addresses": mine.map { ["ip": $0.ip, "kind": $0.kind] as JSON }, "public": seen?.ip ?? "", "country": seen?.country ?? ""]
    }
}

/// One time without internet. `verdict`: what Steam knew afterwards, the text `net_res_…`, or "" when it was too short to look.
struct Outage: Equatable, Identifiable {
    var start: Int, end: Int, seconds: Int, verdict: String
    var id: Int { start }
}

/// What the PC says about its internet (`GET /api/v1/net`, PC v5.2.3+): its addresses and when the line was gone, newest first.
struct NetBook: Equatable {
    var name = "", addresses: [Address] = [], asks = true, seen: PublicAddress?
    var keep = true, total = 0, seconds = 0, longest = 0, outages: [Outage] = []

    init(_ j: JSON) {
        let pc = J.m(j["pc"]), h = J.m(j["history"]), out = J.m(pc["public"])
        name = J.s(pc["name"]); asks = J.b(pc["public_on"], true)
        addresses = J.ml(pc["addresses"]).map { Address(ip: J.s($0["ip"]), kind: J.s($0["kind"]), net: J.s($0["net"])) }.filter { !$0.ip.isEmpty }
        if !J.s(out["ip"]).isEmpty { seen = PublicAddress(ip: J.s(out["ip"]), country: J.s(out["country"])) }
        keep = J.b(h["keep"], true); total = J.i(h["total"]); seconds = J.i(h["seconds"]); longest = J.i(h["longest"])
        outages = J.ml(h["outages"]).map { o in
            let v = J.s(o["verdict"])
            return Outage(start: J.i(o["start"]), end: J.i(o["end"]), seconds: J.i(o["seconds"]), verdict: ["good", "partly", "unsure", "checking"].contains(v) ? v : "")
        }
    }
}
