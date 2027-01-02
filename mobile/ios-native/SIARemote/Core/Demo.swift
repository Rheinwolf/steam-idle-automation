import Foundation

/// The demo: a PC that only exists inside the app. It answers the same questions as a real PC
/// (docs/REMOTE_API.md) with invented games, so everybody – Apple's reviewers too – can try every
/// screen without the PC program. It is openly offered on the start screen and in "About", and a
/// banner says "Demo" the whole time. Nothing leaves the phone.
final class Demo: @unchecked Sendable {
    static let shared = Demo()
    static let id = "demo"
    /// ".invalid" can never be a real address (RFC 2606): even a mistake could not reach anybody.
    static let host = "demo.invalid"

    /// The invented games start here; real Steam AppIDs end far below. Steam is never asked for their pictures.
    private static let firstId = 900_000_001
    static func isDemo(_ appid: Int) -> Bool { appid >= firstId }

    /// Name, hours, unlocked achievements and all achievements (-1 = the game has none).
    private static let games: [(name: String, hours: Double, ach: Int, total: Int)] = [
        ("Potato Farmer 2077", 11.2, 12, 40), ("Dungeons & Deadlines", 24.6, 31, 50), ("Goat Accountant", 3.4, 4, 25),
        ("Submarine Barista", 17.9, 9, 30), ("Lost in Laundry", 8.0, 0, 12), ("Space Snail Racing", 1.5, 2, 60),
        ("Medieval Tax Office", 26, 45, 45), ("Zen Traffic Jam", 26, 18, 20), ("Ghosts Need Naps", 0, 0, -1),
        ("Castle of Cables", 5.7, 7, 35), ("The Last Spreadsheet", 13.1, 20, 100), ("Penguin Parking", 0.4, 1, 15),
    ]

    static func handles(_ baseURL: String) -> Bool { URL(string: baseURL)?.host == host }

    static func pc() -> PC {
        var pc = PC(id: id, host: host, port: 1, token: "DEMO", name: t("ios_demo_pc"))
        pc.phone = "me" // the messenger only talks to phones the PC knows by name
        pc.app = "python"; pc.os = "Windows 11"; pc.version = AppInfo.version; pc.notify = false; pc.offlineAlarm = false
        return pc
    }

    private struct Row { let appid: Int; let name: String; var hours: Double; let target: Double; var picked: Bool; let ach: Int; let achTotal: Int; var hidden = false }

    private let lock = NSLock()
    private var playtimeOn = true, achievementsOn = false, freeOn = false
    private var slots = 4
    private var boomKey: (token: String, since: Date)?, boomSince: Date?
    private var last = Date()
    private var saleDone = 41, saleHeld = false, salePause = 10.0, saleAt = Date()
    private static let saleTotal = 340
    /// Free packages that are still to come.
    private static let coming = 3
    private lazy var lines: [String] = (0..<180).map { n in
        let g = Demo.games[n % Demo.games.count], f = Demo.clock
        return "\(f.string(from: Date(timeIntervalSinceNow: Double(n - 180) * 40)))  \(g.name): \(n / 60):\(String(format: "%02d", n % 60)):00"
    }
    private var dropped = 0
    private static let clock: DateFormatter = {
        let f = DateFormatter(); f.locale = Locale(identifier: "en_US_POSIX"); f.dateFormat = "HH:mm:ss"
        return f
    }()
    private var rows: [Row] = Demo.games.enumerated().map { i, g in
        Row(appid: Demo.firstId + i, name: g.name, hours: g.hours, target: 26, picked: true, ach: g.ach, achTotal: g.total)
    }

    /// Answers like the PC. An unknown address gets the same "not found" an older PC would send.
    func answer(_ method: String, _ path: String, _ body: JSON?) throws -> JSON {
        lock.lock(); defer { lock.unlock() }
        advance()
        let url = URLComponents(string: path)
        func q(_ name: String) -> String { url?.queryItems?.first { $0.name == name }?.value ?? "" }
        switch url?.path ?? "" {
        case "ping":
            return ["ok": true, "app": "python", "version": AppInfo.version, "api": 1, "name": t("ios_demo_pc"), "tls": true,
                    "capabilities": ["details", "review", "news", "pings", "net", "phones", "chat", "action:playtime_start", "action:playtime_stop", "action:achievements_start", "action:achievements_stop",
                                     "action:free_start", "action:free_stop", "action:set_playtime_slots", "action:library_reload", "action:game_toggle", "action:game_hide", "action:game_unhide", "voice", "action:stop_all",
                                     "cards", "action:cards_start", "action:cards_stop", "action:cards_load", "friends", "action:friends_load", "action:friends_stop", "friend_ach", "action:friend_ach_load", "action:friend_ach_stop", "night", "action:night_load", "action:night_stop", "action:night_save", "action:night_forget", "paid", "action:paid_look", "wishes", "action:wish_look", "action:wish_set", "saves", "action:saves_look", "action:saves_all", "action:saves_one", "shots", "action:shots_look", "action:shots_save", "room", "action:room_look", "action:room_keep", "diary", "action:diary_look", "trophies", "action:trophy_look", "action:trophy_stop", "pile", "action:pile_look", "action:pile_mark", "downloads", "action:down_look", "action:down_way", "gone", "action:gone_look", "action:gone_stop", "addons", "action:addon_look", "action:addon_stop", "launch", "action:launch_look", "players", "action:players_look", "action:players_stop", "cloud", "action:cloud_look", "action:cloud_save", "action:cloud_stop", "jotter", "action:jot_set", "shops", "action:shops_look", "action:shops_stop", "companions", "action:comp_set", "mods", "action:mods_look", "action:mods_save", "action:mods_stop", "level", "action:level_look", "action:level_prices", "action:level_stop", "steamcheck", "action:check_look", "action:check_stop", "buy",
                                     "action:inv_show", "action:inv_hide", "action:perfect_look", "action:perfect_again", "action:perfect_mute",
                                     "boom", "action:boom_arm", "action:boom_start", "action:boom_cancel", "action:boom_stop", "action:boom_seen",
                                     "sale", "action:sale_hold", "action:sale_go_on", "action:sale_stop", "action:sale_pace"]]
        case "status": return status()
        case "phones": return try method == "POST" ? managed(body ?? [:]) : ["ok": true, "phones": phones, "invite": invitation]
        case "games": return games(q("list"), q("filter"), q("q"), Int(q("offset")) ?? 0, Int(q("limit")) ?? 50)
        case "log": return log(Int(q("n")) ?? 150, after: Int(q("after")))
        case "details": return details()
        case "game": return try game(J.i(q("appid")))
        case "review": return review(Int(q("year")) ?? 0)
        case "news" where method == "POST": return try markPost(body ?? [:])
        case "news" where !q("id").isEmpty: return try wholePost(q("id"))
        case "news": return posts(J.i(q("appid")), q("view"), q("q"), q("unread") == "1", q("stars") == "1", J.i(q("offset")), J.i(q("limit"), 40))
        case "achievements": return try achievements(J.i(q("appid")))
        case "friends": return friends(q)
        case "friend_ach": return friendAch(q)
        case "night": return night(q, with: url?.queryItems?.first { $0.name == "with" }?.value)
        case "paid": return paid(q)
        case "wishes": return wishes(q)
        case "saves": return saves(q)
        case "shots": return shots(q)
        case "room": return room(q)
        case "diary": return diary(q)
        case "trophies": return trophies(q)
        case "pile": return pile(q)
        case "downloads": return downloads(q)
        case "gone": return gone(q)
        case "addons": return addons(q)
        case "launch": return launch(q)
        case "players": return players(q)
        case "ladder": return ["ok": true, "at": 0, "area": "", "areas": [String](), "names": 0, "missing": 0, "total": 0, "offset": 0, "items": [JSON]()]      // no ladder in the demo
        case "cloud": return cloud(q)
        case "jotter": return jotter(q)
        case "shops": return otherShops(q)
        case "companions": return companions()
        case "mods": return mods(q)
        case "level": return level(q)
        case "steamcheck": return steamCheck()
        case "buy": return try method == "POST" ? order(body ?? [:]) : shop(q)
        case "voice": return voice(q("q"))
        case "events": return ["ok": true, "seq": 0, "events": [JSON]()]
        case "pings": return method == "POST" ? timed(body ?? [:]) : history(Int(q("since")) ?? 0)
        case "net": return method == "POST" ? ["ok": true] : net(Int(q("limit")) ?? 100)
        case "chat/people", "chat/hello", "chat/box", "chat/send", "chat/got": return try office.answer(String(path.dropFirst(5)), body ?? [:], phones)
        case "action" where method == "POST": return try act(J.s(body?["action"]), body ?? [:])
        default: throw ApiError.server(code: 404, text: "not found")
        }
    }

    /// Invented addresses (203.0.113.x belongs to nobody, RFC 5737) and outages.
    static let phoneAddresses = [Address(ip: "192.168.178.31", kind: "wifi", net: "en0")], phonePublic = PublicAddress(ip: "203.0.113.20", country: "DE")
    private let began = Int(Date().timeIntervalSince1970)

    private func net(_ limit: Int) -> JSON {
        let rows: [JSON] = [(2, 74, "unsure"), (5, 2, ""), (6, 17, "good"), (11, 126, "partly"), (15, 3, ""), (23, 41, "good")].map { days, minutes, verdict in
            let start = began - days * 86_400 - minutes * 60
            return ["start": start, "end": start + minutes * 60, "seconds": minutes * 60, "games": 4, "verdict": verdict, "missing": 0]
        }
        let all = rows.map { J.i($0["seconds"]) }
        return ["ok": true,
                "pc": ["name": t("ios_demo_pc"), "addresses": [["ip": "192.168.178.20", "kind": "lan", "net": "Ethernet"] as JSON], "public_on": true,
                       "public": ["ip": "203.0.113.20", "country": "DE"] as JSON] as JSON,
                "history": ["keep": true, "total": rows.count, "seconds": all.reduce(0, +), "longest": all.max() ?? 0, "outages": Array(rows.prefix(max(1, limit)))] as JSON]
    }

    /// Invented phones, so that the page for managing them can be tried as well.
    private lazy var phones: [JSON] = [
        ["id": "me", "name": "iPhone", "os": "iOS", "app": AppInfo.version, "role": "admin", "seen": Int(Date().timeIntervalSince1970), "way": "home"],
        ["id": "tablet", "name": "Kitchen tablet", "os": "Android 16", "app": AppInfo.version, "role": "read", "seen": Int(Date().timeIntervalSince1970) - 5400, "way": "home"],
        ["id": "old", "name": "Phone in the sofa", "os": "Android 13", "app": AppInfo.version, "role": "control", "seen": Int(Date().timeIntervalSince1970) - 900_000, "way": "cloudflare"],
    ]

    /// It leads nowhere, so nobody comes in with it.
    private var invitation: JSON = ["why": "", "link": "", "role": "control", "minutes": 10, "count": 1]

    private let office = DemoOffice()

    private func managed(_ body: JSON) throws -> JSON {
        if J.s(body["do"]) == "join" { phones[0].merge(body.filter { ["name", "model", "os"].contains($0.key) }) { $1 }; return ["ok": true, "phone": phones[0]] }
        if J.s(body["do"]) == "invite" {
            invitation.merge(["link": "https://demo.example/#a=\(String(repeating: "A", count: 43))&i=\(String(repeating: "E", count: 43))", "role": J.s(body["role"]),
                              "until": Int(Date().timeIntervalSince1970) + 60 * J.i(body["minutes"]), "left": J.i(body["count"])]) { $1 }
            return ["ok": true, "invite": invitation]
        }
        if J.s(body["do"]) == "invite_end" { invitation["link"] = ""; return ["ok": true] }
        guard let i = phones.firstIndex(where: { J.s($0["id"]) == J.s(body["id"]) }) else { throw ApiError.server(code: 404, text: "not found") }
        switch J.s(body["do"]) {
        case "rename": phones[i]["name"] = J.s(body["name"])
        case "role" where i > 0: phones[i]["role"] = J.s(body["role"])
        case "remove" where i > 0: phones.remove(at: i)
        default: throw ApiError.server(code: 400, text: t("ios_demo_banner")) // the demo keeps this phone
        }
        return ["ok": true]
    }

    private func log(_ n: Int, after: Int?) -> JSON {
        let end = dropped + lines.count, low = after.map { min(end, max(dropped, $0)) } ?? max(dropped, end - n), high = min(end, low + n)
        return ["ok": true, "lines": Array(lines[(low - dropped)..<(high - dropped)].reversed()), "from": low, "to": high,
                "start": dropped, "end": end, "run": "demo", "src": "file", "size": lines.reduce(0) { $0 + $1.utf8.count + 1 }, "level": "all"]
    }

    /// Invented pings of the last days, and those of this visit.
    private lazy var pings: [JSON] = (0..<24).flatMap { n -> [JSON] in
        let t = Int(Date().timeIntervalSince1970 * 1000) - (24 - n) * 5 * 3_600_000, far = n % 5 == 3
        let ms = far ? 210.0 + Double(n * 37 % 90) : 24.0 + Double(n * 13 % 31)
        return [["t": t, "dir": "up", "ms": ms, "way": far ? "cloudflare" : "home", "name": "iPhone"],
                ["t": t + 400, "dir": "down", "ms": ms + Double(n * 7 % 17) - 5, "way": far ? "cloudflare" : "home", "name": "iPhone"]]
    }
    private var marked: Date?

    private func timed(_ body: JSON) -> JSON {
        let now = Date(), stamp = Int(now.timeIntervalSince1970 * 1000)
        var out: JSON = ["ok": true]
        for shot in J.ml(body["shots"]) { pings.append(["t": J.i(shot["t"]), "dir": "up", "ms": J.d(shot["ms"]), "way": "", "name": J.s(body["name"])]) }
        if J.s(body["mark"]) == "demo", let start = marked {
            let ms = max(0.1, now.timeIntervalSince(start) * 1000)
            pings.append(["t": stamp, "dir": "down", "ms": ms, "way": "", "name": J.s(body["name"])]); out["ms"] = ms
        }
        marked = nil
        if J.b(body["next"]) { marked = Date(); out["mark"] = "demo" }
        return out
    }

    private func history(_ since: Int) -> JSON {
        let rows = pings.filter { J.i($0["t"]) >= since }
        func sum(_ dir: String) -> JSON {
            let v = rows.filter { J.s($0["dir"]) == dir }.map { J.d($0["ms"]) }
            guard let best = v.min(), let slowest = v.max() else { return ["count": 0] }
            return ["count": v.count, "best": best, "mean": v.reduce(0, +) / Double(v.count), "slowest": slowest]
        }
        return ["ok": true, "keep": true, "total": rows.count, "up": sum("up"), "down": sum("down"), "pings": rows]
    }

    /// The demo clock: one real second counts as one minute, so that something moves on the screen.
    private func advance(now: Date = Date()) {
        let hours = min(1, max(0, now.timeIntervalSince(last)) / 60)
        load(now.timeIntervalSince(last))
        last = now
        guard playtimeOn, cardsAt == nil, wayAt == nil else { return }
        for i in running() { rows[i].hours = min(rows[i].target, rows[i].hours + hours) }
    }

    private func running() -> [Int] {
        guard playtimeOn, cardsAt == nil, wayAt == nil else { return [] }
        return Array(rows.indices.filter { rows[$0].picked && rows[$0].hours < rows[$0].target }.prefix(slots))
    }

    private func json(_ i: Int, _ running: Set<Int>) -> JSON {
        let r = rows[i]
        let state = r.hours >= r.target ? "done" : (running.contains(i) ? "running" : "queued")
        return ["appid": r.appid, "name": r.name, "mode": "playtime", "state": state, "hours": (r.hours * 10).rounded() / 10,
                "target_hours": r.target, "progress": r.hours / r.target, "ach_unlocked": r.ach, "ach_total": r.achTotal]
    }

    private func status() -> JSON {
        let run = running(), set = Set(run)
        let done = rows.filter { $0.hours >= $0.target }.count
        let left = rows.reduce(0) { $0 + $1.target - $1.hours } / Double(slots)
        let withAch = rows.filter { $0.achTotal > 0 }
        return ["ok": true, "api": 1, "app": "Desktop app (Windows 11)", "os": "Windows 11", "version": AppInfo.version, "host": t("ios_demo_pc"), "time": Int(Date().timeIntervalSince1970),
                "library": ["total": rows.count, "loading": false, "source": "Demo"],
                "playtime": ["running": playtimeOn, "standby": false, "paused": cardsAt != nil ? "cards" : wayAt != nil ? "downloads" : "", "slots": slots, "active": run.count, "open": rows.count - done, "done": done,
                             "total": rows.count, "progress": Double(done) / Double(rows.count), "eta": "\(Int(left.rounded(.up))) h", "eta_sub": "",
                             "eta_all": freeOn ? "~\(Int((left + Double(Demo.coming) * 26 / Double(slots)).rounded(.up))) h" : "", "eta_all_sub": "", "coming": freeOn ? Demo.coming : 0,
                             "progress_all": freeOn ? Double(done) / Double(rows.count + Demo.coming) : 0.0] as JSON,
                "achievements": ["running": achievementsOn, "standby": false, "paused": cardsAt != nil ? "cards" : wayAt != nil ? "downloads" : "", "slots": 4, "active": achievementsOn ? 2 : 0,
                                 "open_games": withAch.filter { $0.ach < $0.achTotal }.count, "unlocked": withAch.reduce(0) { $0 + $1.ach },
                                 "total": withAch.reduce(0) { $0 + $1.achTotal }, "eta": "–", "eta_sub": ""] as JSON,
                "free": ["running": freeOn, "available": true, "waiting": Demo.coming, "claimed": 5, "skipped": 1, "total": 9, "claimed_session": 0, "pause_reason": ""] as JSON,
                "active": run.filter { !rows[$0].hidden }.map { json($0, set) }, "hidden": rows.filter(\.hidden).count, "me": ["id": "me", "role": J.s(phones.first?["role"], "admin"), "friends": true, "friend_ach": true, "night": true, "paid": true, "wishes": true, "saves": true, "shots": true, "shot_pics": true, "room": true, "diary": true, "trophies": true, "pile": true, "downloads": true, "gone": true, "addons": true, "launch": true, "players": true, "cloud": true, "jotter": true, "shops": true, "companions": true, "mods": true, "level": true, "steam_check": true], "boom": boom(), "sale": sale().map { $0 as Any } ?? NSNull()]
    }

    /// The demo blows nothing up: its library "starts" on paper only, but the timer is the real one.
    private func boom() -> JSON {
        var out: JSON = ["phase": boomSince == nil ? "" : "running", "ready": true, "count": rows.count, "need_mb": rows.count * 45, "ram_free_mb": 9_200, "ram_total_mb": 16_384]
        if let since = boomSince {
            let on = min(rows.count, Int(Date().timeIntervalSince(since) * 2))
            out["running"] = on; out["failed"] = 0; out["ram_free_mb"] = 9_200 - on * 45
        }
        return out
    }

    /// Nothing is sold here either: an invented sale that counts its pieces, and is over at some point.
    private func sale() -> JSON? {
        let now = Date()
        if saleHeld { saleAt = now }
        while now.timeIntervalSince(saleAt) >= salePause, saleDone < Demo.saleTotal { saleAt += salePause; saleDone += 1 }
        if saleDone >= Demo.saleTotal { return nil }
        let next = saleHeld ? 0 : Int((salePause - now.timeIntervalSince(saleAt)).rounded(.up))
        return ["kind": "sell", "done": saleDone, "total": Demo.saleTotal, "held": saleHeld, "why": saleHeld ? "held" : "pause", "next": next,
                "left": Int(Double(Demo.saleTotal - saleDone - 1) * salePause) + next, "sent": saleDone, "limit": 0, "pause": salePause]
    }

    private func games(_ list: String, _ filter: String, _ query: String, _ offset: Int, _ limit: Int) -> JSON {
        let run = Set(running())
        var items: [JSON] = rows.indices.filter { rows[$0].hidden == (list == "hidden") }.map { i in
            var j = json(i, run)
            if list == "hidden" {
                j = ["appid": rows[i].appid, "name": rows[i].name, "hours": (rows[i].hours * 10).rounded() / 10]
            } else if list == "achievements" {
                j["mode"] = "achievements"
                j["state"] = rows[i].achTotal < 0 ? "skipped" : (rows[i].ach >= rows[i].achTotal ? "done" : "open")
            } else if list == "free" {
                j = ["appid": rows[i].appid, "subid": rows[i].appid + 1000, "name": rows[i].name, "mode": "free",
                     "state": ["waiting", "claimed", "claimed", "skipped"][i % 4], "detail": ""]
            }
            return j
        }
        if !filter.isEmpty && filter != "all" {
            items = items.filter { filter == "open" ? ["open", "running", "queued"].contains(J.s($0["state"])) : J.s($0["state"]) == filter }
        }
        if !query.isEmpty { items = items.filter { J.s($0["name"]).localizedCaseInsensitiveContains(query) } }
        let from = min(max(0, offset), items.count)
        return ["ok": true, "total": items.count, "offset": from, "items": Array(items[from...].prefix(max(0, limit)))]
    }

    // MARK: - the detail pages (v2.0.5)

    private func details() -> JSON {
        let hours = rows.reduce(0) { $0 + $1.hours }, sorted = rows.sorted { $0.hours > $1.hours }
        let limits: [(String, Double, Double?)] = [("never", 0, 0), ("lt1", 0, 1), ("h1_5", 1, 5), ("h5_20", 5, 20), ("h20_100", 20, 100), ("h100", 100, nil)]
        let buckets: [JSON] = limits.map { key, from, to in
            let n = rows.filter { r in
                if key == "never" { return r.hours == 0 }
                return r.hours > 0 && r.hours >= from && r.hours < (to ?? .infinity)
            }.count
            return ["key": key, "from": from, "to": to.map { $0 as Any } ?? NSNull(), "count": n]
        }
        let ranked: [JSON] = sorted.filter { !$0.hidden }.map { ["appid": $0.appid, "name": $0.name, "hours": $0.hours, "price": 9.99, "per_hour": 9.99 / max(1, $0.hours)] }
        let ach = rows.filter { $0.achTotal > 0 }
        let unlocked = ach.reduce(0) { $0 + $1.ach }, total = ach.reduce(0) { $0 + $1.achTotal }
        let value = 9.99 * Double(rows.count)
        let next = (hours / 100).rounded(.down) * 100 + 100
        let steps: [JSON] = [next, next + 100, next + 400].map { goal in
            ["hours": goal, "name": "", "place": 0, "missing": goal - hours, "days": (goal - hours) / 96, "beyond": false]
        }
        let part = hours * 0.6, goal = (part / 100).rounded(.down) * 100 + 100, active = running().count
        let paidStep: JSON = ["hours": goal, "name": "", "place": 0, "missing": goal - part, "days": (goal - part) / 48, "beyond": false]
        let paid: JSON = ["total_hours": part, "running": active / 2, "per_day": 48, "reached": goal - 100, "steps": [paidStep]]
        let counted = hours * 0.8, knownStep: JSON = ["hours": next, "name": "", "place": 0, "missing": next - counted, "days": (next - counted) / 72, "beyond": false]
        let known: JSON = ["total_hours": counted, "running": active, "per_day": 72, "reached": next - 100, "steps": [knownStep], "left_out": 3]
        return ["ok": true,
                "stats": ["games": rows.count, "played": rows.filter { $0.hours > 0 }.count, "unplayed": rows.filter { $0.hours == 0 }.count,
                          "hours": hours, "avg_hours": hours / Double(rows.count), "median_hours": sorted[rows.count / 2].hours, "recent_hours": hours / 2,
                          "buckets": buckets, "top": ranked, "closest": Array(ranked.prefix(5)), "worst": Array(ranked.suffix(5)),
                          "achievements": ["games": ach.count, "unlocked": unlocked, "total": total, "perfect": ach.filter { $0.ach == $0.achTotal }.count,
                                           "started": ach.filter { $0.ach > 0 }.count, "percent": 100 * Double(unlocked) / Double(total)] as JSON,
                          "value": ["currency": "EUR", "priced": rows.count, "at_goal": 2, "regular": value * 2, "current": value, "lowest": value / 2,
                                    "chosen": value, "unplayed": 9.99, "per_hour": value / max(1, hours)] as JSON] as JSON,
                "rank": ["total_hours": hours, "per_day": 96, "reached": next - 100, "games": rows.count, "steps": steps,
                         "running": active, "paid": paid, "known": known, "ladder": NSNull()] as JSON,
                "party": ["reached": [["hours": next - 100, "name": "", "at": began - 7200, "total": next - 99.8, "games": rows.count, "view": "all"] as JSON],
                          "animate": true, "humor": true,
                          "picture": ["form": "square", "look": "auto", "name": "", "date": true, "days": true, "games": true] as JSON] as JSON,
                "schedule": ["enabled": false, "rules": 0, "modes": JSON()] as JSON,
                "review": Calendar(identifier: .gregorian).component(.year, from: .now), "cards": cards(), "perfect": perfect(), "invisible": invisible(), "cost": cost()]
    }

    // MARK: missing trading cards: invented sets, and no page of Steam's opens
    private struct Shelf {
        let row: Int, level: Int, have: Int, total: Int, cents: Int
        var foil = false, gone = 0, priced = true, opened = 0
        /// "level" = everything up to the last badge, else what the next one lacks, as a new PC wants it.
        var goal = ""
        var top: Int { foil ? 1 : 5 }
        var target: Int { goal == "level" ? top : level + 1 }
        var xp: Int { 100 * (target - level) }
        func owned(_ card: Int) -> Int { card < have ? 1 : 0 }
        func need(_ card: Int) -> Int { target - level - owned(card) }
        func gone(_ card: Int) -> Bool { !sold(card) && need(card) > 0 }
        var nowhere: Int { (0..<total).filter(gone).count }
        func cost(_ card: Int) -> Int { need(card) * (cents + card * 2) }
        func sold(_ card: Int) -> Bool { card >= gone }
        var need: Int { (0..<total).reduce(0) { $0 + need($1) } }
        var onSale: Int { (gone..<total).reduce(0) { $0 + need($1) } }
        var cost: Int { (gone..<total).reduce(0) { $0 + cost($1) } }
    }
    private var shelf = [Shelf(row: 1, level: 2, have: 6, total: 8, cents: 4), Shelf(row: 0, level: 0, have: 5, total: 10, cents: 5), Shelf(row: 3, level: 1, have: 4, total: 6, cents: 7, gone: 1),
                         Shelf(row: 10, level: 0, have: 3, total: 9, cents: 11), Shelf(row: 9, level: 0, have: 6, total: 7, cents: 38, foil: true), Shelf(row: 5, level: 0, have: 1, total: 12, cents: 6, priced: false)]
    private var shopJob = "", shopAt = Date(), shopKeys: Set<String> = []
    private func key(_ s: Shelf) -> String { "\(rows[s.row].appid)" + (s.foil ? "f" : "") }
    private func offered(_ s: Shelf) -> Bool { s.priced && s.opened == 0 && !s.foil }

    private func json(_ s: Shelf) -> JSON {
        let r = rows[s.row], cost: Any = s.priced ? s.cost as Any : NSNull()
        return ["key": key(s), "appid": r.appid, "name": r.name, "foil": s.foil, "level": s.level, "target": s.target, "have": s.have, "total": s.total, "drops": 0,
                "hours": (r.hours * 10).rounded() / 10, "need": s.need, "cost": cost, "nowhere": s.nowhere, "xp": s.xp, "current": s.priced && s.opened == 0, "opened": s.opened, "take": offered(s),
                "at": s.priced ? Int(Date().timeIntervalSince1970) - 1800 : 0, "failed": false]
    }

    private var shopRests = false
    private func views(_ goal: String, _ order: String) -> [Shelf] {
        let all = shelf.map { s in var s = s; s.goal = goal; return s }
        switch order {
        case "cheap": return all.sorted { ($0.priced ? $0.cost : .max) < ($1.priced ? $1.cost : .max) }
        case "played": return all.sorted { rows[$0.row].hours > rows[$1.row].hours }
        case "name": return all.sorted { rows[$0.row].name.lowercased() < rows[$1.row].name.lowercased() }
        default: return all.sorted { $0.need < $1.need }
        }
    }
    private func points(_ level: Int) -> Int { let tens = level / 10; return 100 * (10 * tens * (tens + 1) / 2 + level % 10 * (tens + 1)) }
    private func reach(_ xp: Int, from level: Int) -> Int {
        var at = level
        while at < LevelPage.top, points(at + 1) <= xp { at += 1 }
        return at
    }

    /// A reading that is over ends.
    @discardableResult
    private func shopTick() -> (done: Int, many: Int) {
        let many = shopJob == "prices" ? shopKeys.count : shelf.count, done = Int(Date().timeIntervalSince(shopAt) / 0.7)
        if !shopJob.isEmpty, done >= many {
            if shopJob == "prices" { for i in shelf.indices where shopKeys.contains(key(shelf[i])) { shelf[i].priced = true; shelf[i].opened = 0 } }
            shopJob = ""
        }
        return (done, many)
    }

    private func shop(_ q: (String) -> String) -> JSON {
        let (done, many) = shopTick(), now = Int(Date().timeIntervalSince1970), goal = q("goal"), order = q("order")
        let shelf = views(goal, order), take = shelf.filter(offered), busy = !shopJob.isEmpty
        let sum: JSON = ["sets": take.count, "pieces": take.reduce(0) { $0 + $1.onSale }, "cost": take.reduce(0) { $0 + $1.cost }]
        var out: JSON = ["ok": true, "login": true, "job": shopJob, "done": busy ? done : 0, "total": busy ? many : 0, "wait": 0, "error": "", "at": now - 1800, "now": now,
                         "currency": "EUR", "level": 5, "sets": shelf.count, "library": true, "suggest": sum]
        out["goal"] = goal.isEmpty ? "set" : goal; out["order"] = order.isEmpty ? "fewest" : order
        let drops = Array(deal.dropFirst(cardsNow)), xp = shelf.reduce(0) { $0 + $1.xp }, full = shelf.filter { s in !s.foil && s.total - s.have <= drops.filter { $0 == s.row }.count }.count
        out["gain"] = ["sets": shelf.count, "xp": xp, "cost": shelf.filter(\.priced).reduce(0) { $0 + $1.cost }, "open": shelf.filter { !$0.priced }.count, "short": shelf.filter { $0.nowhere > 0 }.count,
                       "made": 0, "made_xp": 0, "cards": drops.count, "games": Set(drops).count, "full": full, "full_xp": 100 * full] as JSON
        let next = level { $0 == "goal" ? "59" : "" }, have = J.i(next["xp"]), at = J.i(next["level"]), price: Any = J.i(next["short"]) > 0 ? NSNull() : J.i(next["cost"]) as Any
        out["steam"] = ["level": at, "xp": have, "next": 59, "left": J.i(next["need_xp"]), "badges": J.i(next["need"]), "cost": price, "reaches": reach(have + xp, from: at)] as JSON
        let far = shelf.filter(\.priced).count
        out["round"] = ["state": far == shelf.count ? "done" : shopRests ? "rest" : "run", "why": "", "done": far, "total": shelf.count, "failed": 0, "left": 2 * (shelf.count - far), "until": 0] as JSON
        if !q("key").isEmpty {
            guard let s = shelf.first(where: { key($0) == q("key") }) else { out["set"] = NSNull(); out["cards"] = [JSON](); return out }
            var cards: [JSON] = []
            for i in 0..<s.total {
                let cost: Any = s.priced && s.sold(i) ? s.cost(i) as Any : NSNull()
                cards.append(["name": "\(rows[s.row].name) #\(i + 1)", "owned": s.owned(i), "need": s.need(i), "cost": cost, "gone": s.priced && s.gone(i)])
            }
            out["set"] = json(s); out["cards"] = cards
            return out
        }
        let found = shelf.filter { q("q").isEmpty || rows[$0.row].name.localizedCaseInsensitiveContains(q("q")) }, from = min(max(0, Int(q("offset")) ?? 0), found.count)
        out["rows"] = found.count; out["offset"] = from; out["items"] = found[from...].prefix(max(0, Int(q("limit")) ?? 50)).map(json)
        return out
    }

    private func order(_ b: JSON) throws -> JSON {
        let keys = b["keys"] as? [String]
        let chosen = shelf.indices.filter { i in keys.map { $0.contains(key(shelf[i])) } ?? offered(shelf[i]) }, names = chosen.map { key(shelf[$0]) }
        switch J.s(b["do"]) {
        case "round": shopRests = false
        case "load", "prices": shopRests = false; shopJob = J.s(b["do"]); shopAt = Date(); shopKeys = Set(chosen.map { key(shelf[$0]) })
        case "stop": shopJob = ""; shopRests = true
        case "opened": for i in chosen { shelf[i].opened = Int(Date().timeIntervalSince1970) }
        case "cart":
            let old = chosen.filter { !shelf[$0].priced || shelf[$0].opened > 0 }.map { key(shelf[$0]) }
            if !old.isEmpty { return ["ok": true, "ready": false, "missing": old, "pages": [JSON]()] }
            var pages: [JSON] = []
            let views = views(J.s(b["goal"]), J.s(b["order"])).filter { names.contains(key($0)) }
            for start in stride(from: 0, to: views.count, by: 2) {
                let part = views[start..<min(start + 2, views.count)]
                pages.append(["url": BuyBasket.steam + "appid=753", "pieces": part.reduce(0) { $0 + $1.onSale }, "cards": part.reduce(0) { $0 + $1.total }, "cost": part.reduce(0) { $0 + $1.cost }, "keys": part.map(key)])
            }
            return ["ok": true, "ready": true, "missing": [String](), "currency": "EUR", "pages": pages]
        default: throw ApiError.server(code: 404, text: "not found")
        }
        return ["ok": true]
    }

    // MARK: games that lost their 100 %: row, kind, achievements back then, days ago
    private let lost: [(row: Int, kind: String, before: Int, days: Int)] = [(7, "new", 18, 1), (1, "new", 31, 4), (0, "gone", 40, 9), (6, "new", 40, 30)]
    private var lostFree: Set<Int> = [], lostMuted: Set<Int> = []

    private func perfect() -> JSON {
        let now = Int(Date().timeIntervalSince1970)
        let games: [JSON] = lost.map { x in
            let r = rows[x.row], at = now - x.days * 86_400
            let back = r.ach == r.achTotal ? now - 20 * 86_400 : 0, free = lostFree.contains(r.appid) ? now : 0
            return ["appid": r.appid, "name": r.name, "kind": x.kind, "before": x.before, "total": r.achTotal, "unlocked": r.ach, "at": at,
                    "back": back, "free": free, "muted": lostMuted.contains(r.appid)]
        }
        let done = rows.filter { $0.ach == $0.achTotal }.count, open = lost.filter { rows[$0.row].ach < rows[$0.row].achTotal }.count
        return ["on": true, "perfect": done, "open": open, "good": now - 3600, "busy": false, "error": "", "again": "wait", "wait_days": 14, "games": games]
    }

    // MARK: the trading cards: one every 30 seconds, which are minutes by the demo clock
    private var cardsAt: Date?, cardsDone = 0
    private var deal: [Int] { [0, 0, 1, 2, 2, 2, 3, 3, 3, 3] } // rows, one for each card
    private var cardsNow: Int { min(deal.count, cardsDone + (cardsAt.map { Int(Date().timeIntervalSince($0) / 30) } ?? 0)) }

    private func cards() -> JSON {
        let came = cardsNow
        if came == deal.count, cardsAt != nil { cardsDone = came; cardsAt = nil } // the last one is there
        let on = cardsAt != nil, left = Array(deal.dropFirst(came)), now = Int(Date().timeIntervalSince1970)
        let next = 30 - Int(Date().timeIntervalSince(cardsAt ?? Date())) % 30
        let open: [JSON] = Array(Set(left)).sorted().enumerated().map { n, i in
            let first = on && n == 0
            return ["appid": rows[i].appid, "name": rows[i].name, "drops": left.filter { $0 == i }.count, "hours": rows[i].hours,
                    "state": first ? "running" : "waiting", "warm": NSNull(), "next": first ? next as Any : NSNull()]
        }
        let arrived: [JSON] = deal.prefix(came).enumerated().map { n, i in
            ["at": now - (came - 1 - n) * 30, "appid": rows[i].appid, "name": rows[i].name, "card": "\(rows[i].name) #\(n + 1)", "left": deal.dropFirst(n + 1).filter { $0 == i }.count]
        }
        let watch: JSON = ["on": true, "do": "start", "at": now - 3 * 3600, "next": now + 9 * 3600, "games": on ? 0 : open.count, "drops": on ? 0 : left.count,
                           "why": on || left.isEmpty ? "" : "play", "min": 1, "which": "all"]
        let minutes = left.count * 30 - (on ? 30 - next : 0)
        return ["on": on, "stopping": false, "paused": false, "loading": false, "loaded": true, "error": "", "ready": true, "mode": "sweep", "hold": true, "held": on,
                "games": open, "count": open.count, "drops": left.count, "minutes": left.isEmpty ? NSNull() : minutes as Any, "pace": 30, "arrived": came, "today": came,
                "came": Array(arrived.reversed()), "watch": watch]
    }

    // MARK: the friends: invented people, and so are their hours

    /// `minutes`: one number for each game of the demo, -1 = this friend does not own it.
    private struct Pal { let id: String, name: String, state: String; var minutes: [Int] = [] }
    private static let pals = [
        Pal(id: "toast", name: "Captain Toast", state: "ok", minutes: [5400, 300, 0, 4100, -1, 2600, 90, 1200, -1, 700, 60, 45]),
        Pal(id: "gertrude", name: "Aunt Gertrude", state: "ok", minutes: [30, 2900, 1500, -1, 3300, -1, 45, 0, 20, -1, 880, 610]),
        Pal(id: "owl", name: "Night Owl", state: "ok", minutes: [-1, 120, 75, 900, 40, 15, -1, 310, 0, 55, -1, 5]),
        Pal(id: "bob", name: "Bob from Accounting", state: "no_hours"), Pal(id: "ghost", name: "Sir Hides-a-Lot", state: "private"),
    ]
    // MARK: the game night (v3.6.7): the same invented friends, and what the shop would say about the games

    /// `i`: its place among the games of the demo, -1 = only the friends in `owners` have it. `kinds` as on the PC, "share" = one copy is enough.
    private struct NightDemo { let i: Int, kinds: Set<String>, reviews: Int, price: Int; var cut = 0, appid = 0, name = "", owners: Set<String> = [] }
    private static let nightGames = [
        NightDemo(i: 0, kinds: ["online", "coop"], reviews: 94, price: 1499, cut: 25), NightDemo(i: 1, kinds: ["online", "coop", "share"], reviews: 88, price: 1999),
        NightDemo(i: 3, kinds: ["online", "coop", "couch", "share"], reviews: 91, price: 1299), NightDemo(i: 5, kinds: ["online", "versus"], reviews: 79, price: 0),
        NightDemo(i: 7, kinds: ["online", "versus", "lan"], reviews: 72, price: 999, cut: 50), NightDemo(i: 9, kinds: ["online", "coop"], reviews: 85, price: 2499),
        NightDemo(i: 11, kinds: ["couch", "versus", "share"], reviews: 97, price: 499),
        NightDemo(i: -1, kinds: ["online", "coop", "versus"], reviews: 93, price: 1950, cut: 40, appid: 900000301, name: "Moose on a Bus", owners: ["toast", "gertrude", "owl"]),
        NightDemo(i: -1, kinds: ["online", "versus"], reviews: 81, price: 0, appid: 900000302, name: "Duck Diplomacy", owners: ["toast", "owl"]),
    ]
    private var nightAt: Date? // "Read again" was tapped; the invented reading takes four seconds
    private var nights: [(name: String, ids: [String])] = [("Sofa", ["toast", "gertrude", "owl"]), ("Lunch break", ["gertrude", "bob"])]

    private func night(_ q: (String) -> String, with asked: String?) -> JSON {
        func one(_ name: String, _ all: [String]) -> String { all.contains(q(name)) ? q(name) : all[0] }
        let kind = one("kind", NightAsk.kinds), show = one("show", NightAsk.shows), played = one("played", NightAsk.plays), sort = one("sort", NightAsk.sorts)
        let pals = Demo.pals, with = asked.map { $0.components(separatedBy: ",") } ?? ["toast", "gertrude"]
        let group = pals.filter { with.contains($0.id) && $0.state != "private" }
        struct Pick { let game: NightDemo, state: String, minutes: Int, name: String, json: JSON }
        var fit: [Pick] = []
        for g in Demo.nightGames where !group.isEmpty && (kind == NightAsk.any || g.kinds.contains(kind)) {
            let own = g.i >= 0, free = g.price == 0, name = own ? rows[g.i].name : g.name
            func time(_ p: Pal) -> Int { own ? (g.i < p.minutes.count ? p.minutes[g.i] : 0) : (g.owners.contains(p.id) ? 240 : -1) }
            let missing: [String] = (own ? [] : [""]) + group.filter { time($0) < 0 }.map(\.name)
            let state = missing.isEmpty || free ? "all" : g.kinds.contains("share") ? "share" : missing.count == 1 ? "buy" : ""
            let times: [Int] = group.map { max(0, time($0)) } + [own ? Int(rows[g.i].hours * 60) : 0]
            guard !state.isEmpty, played == NightAsk.any || times.allSatisfy({ played == "new" ? $0 == 0 : $0 > 0 }) else { continue }
            let sum = times.reduce(0, +)
            var j: JSON = ["appid": own ? rows[g.i].appid : g.appid, "name": name, "state": state, "missing": missing, "free": free, "minutes": sum, "reviews": g.reviews]
            j["price"] = missing.isEmpty || free ? "" : String(format: "%d,%02d€", g.price / 100, g.price % 100); j["cut"] = missing.isEmpty ? 0 : g.cut
            fit.append(Pick(game: g, state: state, minutes: sum, name: name, json: j))
        }
        var games = fit.filter { show == NightAsk.any || $0.state == show }.filter { q("q").isEmpty || $0.name.localizedCaseInsensitiveContains(q("q")) }
        func cost(_ p: Pick) -> Int { p.state == "buy" ? p.game.price : 0 }
        switch sort {
        case "fresh": games.sort { $0.minutes < $1.minutes }
        case "liked": games.sort { $0.game.reviews > $1.game.reviews }
        case "name": games.sort { $0.name < $1.name }
        case "price": games.sort { cost($0) < cost($1) }
        default: games.sort { $0.minutes > $1.minutes }
        }
        let all = pals.count + 1, done = nightAt.map { Int(Date().timeIntervalSince($0) / 0.8) } ?? all, from = min(max(0, Int(q("offset")) ?? 0), games.count)
        var out: JSON = ["ok": true, "kind": kind, "show": show, "played": played, "sort": sort, "most": 20, "left": 0, "now": Int(Date().timeIntervalSince1970), "me": "ok", "total": games.count, "offset": from]
        out["people"] = pals.map { p -> JSON in ["id": p.id, "name": p.name, "state": p.state, "chosen": with.contains(p.id)] }
        out["groups"] = nights.map { g -> JSON in ["name": g.name, "ids": g.ids] }
        out["counts"] = Dictionary(uniqueKeysWithValues: NightAsk.states.map { s in (s, fit.filter { $0.state == s }.count) }) as JSON
        out["reading"] = ["running": done < all, "step": done < pals.count ? "people" : "store", "done": min(done, all), "total": all, "error": ""] as JSON
        out["items"] = games[from...].prefix(max(0, Int(q("limit")) ?? 50)).map(\.json)
        if q("roll") == "1", let g = games.randomElement() { out["drawn"] = g.json }
        if q("text") == "1" { out["text"] = ([t("ng_title") + ": " + group.map(\.name).joined(separator: ", ")] + games.map { "• " + $0.name }).joined(separator: "\n") }
        return out
    }

    private var friendsAt: Date? // "Read again" was tapped; the invented reading takes four seconds

    private func friends(_ q: (String) -> String) -> JSON {
        let recent = q("by") == "recent", both = q("played") == "1", at = Int(Date().timeIntervalSince1970) - 1800
        let pals = Demo.pals, open = pals.filter { $0.state == "ok" }
        func time(_ p: Pal, _ i: Int) -> Int { recent ? p.minutes[i] / 3 : p.minutes[i] }
        func mine(_ i: Int) -> Int { Int(rows[i].hours * (recent ? 30 : 60)) }
        let view = [FriendAsk.games, FriendAsk.together].contains(q("view")) ? q("view") : FriendAsk.friends
        var out: JSON = ["ok": true, "view": view, "by": recent ? "recent" : "total", "played": both, "now": at + 1800]
        var items: [JSON] = []
        switch view {
        case FriendAsk.friends:
            func person(_ id: String, _ name: String, _ times: [Int], _ half: Int) -> JSON {
                let sum = times.reduce(0, +)
                return ["id": id, "name": name, "me": name.isEmpty, "state": "ok", "at": at, "minutes": sum, "recent": sum / half, "games": times.count, "shared": name.isEmpty ? 0 : times.count]
            }
            func value(_ j: JSON) -> Int { J.i(j[recent ? "recent" : "minutes"]) }
            let me = person("me", "", rows.map { Int($0.hours * 60) }, 2)
            var all: [JSON] = open.map { p in person(p.id, p.name, p.minutes.filter { $0 >= 0 }, 3) }
            all.append(me)
            all.sort { value($0) > value($1) }
            for i in all.indices { all[i]["place"] = i + 1; all[i]["ahead"] = value(all[i]) - value(me) }
            if let i = all.firstIndex(where: { J.b($0["me"]) }) {
                out["me"] = all[i]
                if i > 0 { out["above"] = all[i - 1] }
                if i + 1 < all.count { out["below"] = all[i + 1] }
            }
            out["counted"] = all.count
            items = all
            for p in pals where p.state != "ok" { items.append(["id": p.id, "name": p.name, "me": false, "state": p.state, "at": at, "place": 0]) }
        case FriendAsk.games:
            for i in rows.indices {
                let who = open.filter { $0.minutes[i] >= 0 }
                guard let best = who.max(by: { $0.minutes[i] < $1.minutes[i] }) else { continue }
                let own = mine(i), top = time(best, i)
                if both, own == 0 || top == 0 { continue }
                items.append(["appid": rows[i].appid, "name": rows[i].name, "mine": own, "place": own > 0 ? 1 + who.filter { time($0, i) > own }.count : 0,
                              "owners": who.count + 1, "best": top > 0 ? best.name : "", "best_minutes": top])
            }
            items.sort { max(J.i($0["mine"]), J.i($0["best_minutes"])) > max(J.i($1["mine"]), J.i($1["best_minutes"])) }
        default:
            func more(_ j: JSON) -> Int { J.i(j["mine"]) - J.i(j["theirs"]) }
            if let pal = pals.first(where: { $0.id == q("with") }) {
                out["friend"] = ["id": pal.id, "name": pal.name, "state": pal.state, "at": at] as JSON
                if pal.state == "ok" {
                    for i in rows.indices where pal.minutes[i] >= 0 && !(both && (mine(i) == 0 || time(pal, i) == 0)) {
                        items.append(["appid": rows[i].appid, "name": rows[i].name, "mine": mine(i), "theirs": time(pal, i)])
                    }
                }
            }
            items.sort { max(J.i($0["mine"]), J.i($0["theirs"])) > max(J.i($1["mine"]), J.i($1["theirs"])) }
            out["common"] = items.count; out["more"] = items.filter { more($0) > 0 }.count; out["less"] = items.filter { more($0) < 0 }.count
            if q("show") == "ahead" { items = items.filter { more($0) > 0 } } else if q("show") == "behind" { items = items.filter { more($0) < 0 } }
        }
        if !q("q").isEmpty { items = items.filter { J.s($0["name"]).localizedCaseInsensitiveContains(q("q")) } }
        let done = friendsAt.map { Int(Date().timeIntervalSince($0) / 0.8) } ?? pals.count, from = min(max(0, Int(q("offset")) ?? 0), items.count)
        out["reading"] = ["running": done < pals.count, "done": min(done, pals.count), "total": pals.count, "error": "", "at": at, "open": open.count, "closed": pals.count - open.count] as JSON
        out["total"] = items.count; out["offset"] = from; out["items"] = Array(items[from...].prefix(max(0, Int(q("limit")) ?? 50)))
        return out
    }

    // what the games have cost (v3.3.0): invented prices, and nobody has bought anything
    private var paidAt: Date? // "Read" was tapped; the invented reading takes three seconds

    private func bought(_ name: String, _ appid: Int, days: Int, cents: Int, kind: String = "buy", of: String = "", guess: Bool = false, back: Bool = false, known: Bool = true) -> JSON {
        let today = Int(Date().timeIntervalSince1970) / 86_400 * 86_400
        let game = kind == "buy" ? rows.first { $0.appid == appid } : nil, counts = game != nil && of.isEmpty && !back
        let hours = game?.hours ?? 0
        var j: JSON = ["appid": game?.appid ?? 0, "name": name, "of": of, "at": today - days * 86_400, "kind": kind, "cents": cents, "currency": "EUR"]
        j["guess"] = guess; j["back"] = back; j["extra"] = !of.isEmpty; j["known"] = known; j["hours"] = hours
        j["per_hour"] = counts ? Double(cents) / 100 / max(1, hours) : -1.0
        j["until"] = days < 14 && counts && hours < 2 ? today + (14 - days) * 86_400 : 0
        return j
    }

    private func paid(_ q: (String) -> String) -> JSON {
        let prices = [1999, 499, 1249, 749]
        let games = rows.sorted { $0.hours < $1.hours } // the newest is the least played
        var all: [JSON] = games.indices.map { bought(games[$0].name, games[$0].appid, days: 5 + $0 * 97, cents: prices[$0 % 4], guess: $0 % 4 == 2) }
        all.append(bought("\(rows[1].name) - Soundtrack", rows[1].appid, days: 60, cents: 399, of: rows[1].name))
        all.append(bought("Goat Bundle", 0, days: 210, cents: 899, known: false))
        all.append(bought(rows[2].name, 0, days: 340, cents: 999, kind: "gift"))
        all.append(bought("Rubber Duck DLC", 0, days: 420, cents: 299, back: true))
        all.sort { J.i($0["at"]) > J.i($1["at"]) }
        let counted = all.filter { !J.b($0["back"]) }, priced = all.filter { J.d($0["per_hour"]) >= 0 }
        func sum(_ list: [JSON]) -> Int { list.reduce(0) { $0 + J.i($1["cents"]) } }
        let years = Dictionary(grouping: counted) { Calendar(identifier: .gregorian).component(.year, from: Date(timeIntervalSince1970: TimeInterval(J.i($0["at"])))) }
        let hours: Double = priced.reduce(0) { $0 + J.d($1["hours"]) }
        var shown = all
        if q("show") == PaidAsk.refund { shown = shown.filter { J.i($0["until"]) > 0 } } else if q("show") == PaidAsk.unknown { shown = shown.filter { !J.b($0["known"]) } }
        if !q("q").isEmpty { shown = shown.filter { J.s($0["name"]).localizedCaseInsensitiveContains(q("q")) } }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count), now = Date()
        var out: JSON = ["ok": true, "at": Int((paidAt ?? now.addingTimeInterval(-3600)).timeIntervalSince1970), "running": paidAt.map { now.timeIntervalSince($0) < 3 } ?? false, "error": "", "now": Int(now.timeIntervalSince1970)]
        out["currency"] = "EUR"; out["spent"] = sum(counted); out["refunded"] = 299; out["games"] = priced.count; out["unknown"] = 1
        out["refundable"] = all.filter { J.i($0["until"]) > 0 }.count; out["per_hour"] = Double(sum(priced)) / 100 / max(1, hours)
        out["years"] = years.keys.sorted(by: >).map { ["year": $0, "cents": sum(years[$0] ?? [])] as JSON }
        out["total"] = shown.count; out["offset"] = from; out["items"] = Array(shown[from...].prefix(max(0, Int(q("limit")) ?? 50)))
        return out
    }

    // the wishlist (v3.3.3): invented games at invented prices
    private var wishAt: Date? // "Check now" was tapped; the invented look takes three seconds
    private var wishBook = [900000102: Wish(most: 1500, currency: "EUR"), 900000103: Wish(cut: 50), 900000105: Wish(mute: true)]
    private lazy var wished: [JSON] = {
        // price, normal price, lowest ever, days until the sale ends
        let games: [(String, Int, Int, Int, Int)] = [("Moonlit Harbor", 499, 1999, 499, 3), ("Copper Skies", 1499, 2999, 1199, 6), ("Rook & Raven", 2499, 2499, 1249, 0),
                                                    ("Tiny Volcano", 899, 999, 599, 1), ("Paper Lanterns", 1299, 1299, 649, 0), ("Orbit Bakery", 3999, 3999, 0, 0)]
        func euro(_ cents: Int) -> String { String(format: "%d,%02d€", cents / 100, cents % 100) }
        return games.enumerated().map { i, g in
            var j: JSON = ["appid": 900000101 + i, "name": g.0, "price": g.1, "text": euro(g.1), "was": g.1 < g.2 ? euro(g.2) : "", "cut": 100 - g.1 * 100 / g.2, "free": false]
            j["until"] = g.4 > 0 ? began + g.4 * 86_400 : 0; j["currency"] = "EUR"; j["lowest"] = g.3; j["low_kind"] = g.3 > 0 ? "ever" : ""
            j["low_at"] = g.3 > 0 ? began - (40 + i * 60) * 86_400 : 0; j["low_since"] = 0
            return j
        }
    }()

    private func wishWhy(_ j: JSON, _ w: Wish) -> String {
        let price = J.i(j["price"]), cut = J.i(j["cut"])
        if w.mute { return "" }
        if w.isEmpty { return cut >= 50 ? "rule" : "" }
        if w.most > 0, price <= w.most { return "wish" }
        if w.cut > 0, w.cut <= cut { return "cut" }
        return w.low && cut > 0 && price <= J.i(j["lowest"]) ? "low" : ""
    }

    private func wishes(_ q: (String) -> String) -> JSON {
        let all: [JSON] = wished.map { row in
            let w = wishBook[J.i(row["appid"])] ?? Wish()
            var j = row
            j["why"] = wishWhy(row, w); j["most"] = w.most; j["most_in"] = w.currency; j["wish_cut"] = w.cut; j["wish_low"] = w.low; j["mute"] = w.mute
            return j
        }
        let sale = all.filter { J.i($0["cut"]) > 0 }, fits = all.filter { !J.s($0["why"]).isEmpty }, own = all.filter { wishBook[J.i($0["appid"])]?.isEmpty == false }
        var shown = all
        switch q("show") {
        case WishAsk.sale: shown = sale
        case WishAsk.fits: shown = fits
        case WishAsk.own: shown = own
        default: break
        }
        if !q("q").isEmpty { shown = shown.filter { J.s($0["name"]).localizedCaseInsensitiveContains(q("q")) } }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count), now = Date()
        var out: JSON = ["ok": true, "at": Int((wishAt ?? now.addingTimeInterval(-1800)).timeIntervalSince1970), "running": wishAt.map { now.timeIntervalSince($0) < 3 } ?? false, "error": "", "now": Int(now.timeIntervalSince1970)]
        out["currency"] = "EUR"; out["games"] = all.count; out["sale"] = sale.count; out["fits"] = fits.count; out["own"] = own.count
        out["total"] = shown.count; out["offset"] = from; out["items"] = Array(shown[from...].prefix(max(0, Int(q("limit")) ?? 50)))
        return out
    }

    // the Steam level (v3.3.5): an invented one, and the cheapest steps over the same shelf
    private var levelAt: Date? // Steam was asked; the invented answer takes three seconds
    private struct DemoStep { let shelf: Int, number: Int, cost: Int, pieces: Int }

    private func level(_ q: (String) -> String) -> JSON {
        shopTick() // a reading that is over ends here, too
        let level = 58, have = 20_100, asked = Int(q("goal")) ?? 0, goal = asked > 0 ? min(asked, LevelPage.top) : LevelPage.nextTen(level), need = max(0, points(goal) - have + 99) / 100
        var steps: [DemoStep] = []
        for (i, s) in shelf.enumerated() where offered(s) {
            for n in 1...(s.top - s.level) {
                let missing = (0..<s.total).filter { n > s.owned($0) }
                if missing.contains(where: { !s.sold($0) }) { break }
                steps.append(DemoStep(shelf: i, number: n, cost: missing.reduce(0) { $0 + s.cents + $1 * 2 }, pieces: missing.count))
            }
        }
        steps = Array(steps.sorted { ($0.cost, $0.number, $0.shelf) < ($1.cost, $1.number, $1.shelf) }.prefix(need))
        var order: [Int] = []
        for s in steps where !order.contains(s.shelf) { order.append(s.shelf) }
        let lines: [JSON] = order.map { i in
            let s = shelf[i], own = steps.filter { $0.shelf == i }
            return ["key": key(s), "appid": rows[s.row].appid, "name": rows[s.row].name, "foil": false, "level": s.level, "more": own.count, "cost": own.reduce(0) { $0 + $1.cost }, "pieces": own.reduce(0) { $0 + $1.pieces }, "current": true]
        }
        let after = have + 100 * steps.count, now = Date(), from = min(max(0, Int(q("offset")) ?? 0), lines.count), dark = shelf.filter { !$0.foil && (!$0.priced || $0.opened > 0) }.count
        var out: JSON = ["ok": true, "at": max(began - 2400, Int(levelAt?.timeIntervalSince1970 ?? 0)), "now": Int(now.timeIntervalSince1970), "running": levelAt.map { now.timeIntervalSince($0) < 3 } ?? false, "error": ""]
        out["level"] = level; out["xp"] = have; out["into"] = have - points(level); out["span"] = points(level + 1) - points(level); out["gained"] = 1500; out["days"] = 24; out["on"] = ""
        out["goal"] = goal; out["need_xp"] = max(0, points(goal) - have); out["need"] = need; out["steps"] = steps.count; out["free"] = 0; out["cost"] = steps.reduce(0) { $0 + $1.cost }; out["pieces"] = steps.reduce(0) { $0 + $1.pieces }
        out["short"] = need - steps.count; out["reaches"] = reach(after, from: level); out["held"] = false; out["unpriced"] = dark; out["opened"] = shelf.filter { $0.opened > 0 }.count
        out["out"] = (need > steps.count ? ["foil": shelf.filter(\.foil).count] : [:]) as JSON
        out["friends"] = 5 * goal; out["showcases"] = goal / 10; out["booster"] = goal / 10 * 20
        out["badges"] = 91; out["cards_xp"] = 9200; out["foil_xp"] = 700; out["other_xp"] = have - 9900; out["rare"] = rows[3].name; out["rare_people"] = 412
        out["login"] = true; out["job"] = shopJob; out["done"] = shopJob.isEmpty ? 0 : Int(now.timeIntervalSince(shopAt) / 0.7); out["of"] = shopJob == "prices" ? shopKeys.count : 0
        out["wait"] = 0; out["trouble"] = ""; out["cards_at"] = Int(now.timeIntervalSince1970) - 1800; out["currency"] = "EUR"
        out["total"] = lines.count; out["offset"] = from; out["items"] = Array(lines[from...].prefix(max(0, Int(q("limit")) ?? 50)))
        return out
    }

    // the Steam check (v3.3.7): eight invented answers; a new look takes half a second for each
    private var checkAt: Date?
    private var checkOne = ""
    private struct Asked { let id: String, group: String, uses: String, state: String, ms: Int }

    private func steamCheck() -> JSON {
        let all = [Asked(id: "price", group: "public", uses: "wp_title", state: "ok", ms: 210), Asked(id: "search", group: "public", uses: "sec_free", state: "ok", ms: 11_400),
                   Asked(id: "market", group: "public", uses: "buy_title", state: "changed", ms: 180), Asked(id: "library", group: "key", uses: "sec_library", state: "ok", ms: 640),
                   Asked(id: "level", group: "key", uses: "sl_title", state: "ok", ms: 150), Asked(id: "friends", group: "key", uses: "fc_title", state: "ok", ms: 170),
                   Asked(id: "history", group: "login", uses: "pay_title", state: "down", ms: 90), Asked(id: "badges", group: "login", uses: "cards_open", state: "ok", ms: 480)]
        let todo = all.filter { checkOne.isEmpty || $0.id == checkOne }, now = Date(), step = checkAt.map { max(0, Int(now.timeIntervalSince($0) / 0.5)) } ?? todo.count, running = step < todo.count
        let at = running ? began - 3600 : checkAt.map { Int($0.timeIntervalSince1970) } ?? began - 3600
        func tech(_ a: Asked) -> String { a.state == "down" ? "HTTP 503 · \(a.ms) ms" : "HTTP 200 · \(a.group == "login" || a.id == "market" ? "page" : "json") · 14 kB · \(a.ms) ms" }
        var report = [t("ck_title")]
        for group in ["public", "key", "login"] {
            report += ["", t("ck_g_\(group)")]
            for a in all where a.group == group {
                let mark = a.state == "ok" ? "✓" : a.state == "changed" ? "✗" : "!"
                report.append("  \(mark) \(t("ck_p_\(a.id)")) [\(a.id)]: \(t("ck_s_\(a.state)")) (\(tech(a)))")
            }
        }
        let items: [JSON] = all.map { a in
            let fine = a.state == "ok"
            var out: JSON = ["id": a.id, "group": a.group, "name": t("ck_p_\(a.id)"), "uses": t(a.uses), "state": a.state, "text": t("ck_s_\(a.state)"), "why": fine ? "" : t("ck_w_\(a.state)")]
            out["tech"] = tech(a); out["n"] = 0; out["slow"] = a.ms > 10_000; out["at"] = at; out["since"] = at; out["good"] = fine ? at : began - 90_000
            return out
        }
        var out: JSON = ["ok": true, "at": at, "now": Int(now.timeIntervalSince1970), "running": running, "asking": running ? t("ck_p_\(todo[step].id)") : "", "n": running ? step + 1 : 0, "of": running ? todo.count : 0]
        out["on"] = true; out["hours"] = 24; out["good"] = all.filter { $0.state == "ok" }.count; out["changed"] = 1; out["trouble"] = 1; out["skipped"] = 0
        out["groups"] = ["public": t("ck_g_public"), "key": t("ck_g_key"), "login": t("ck_g_login")] as JSON; out["items"] = items; out["report"] = report.joined(separator: "\n")
        return out
    }

    // the savegame backups (v3.3.4): invented games, and nothing is ever written
    private var saveAt: Date? // a backup was asked for; the invented one takes three seconds
    private var saveLast: JSON?
    private lazy var saveCopies: [Int: [JSON]] = {
        let games: [[(String, Int)]] = [[("auto", 1), ("auto", 26), ("manual", 90), ("auto", 170)], [("auto", 50), ("before-restore", 52)], [("manual", 400)], [("auto", 700), ("auto", 720)]]
        var out: [Int: [JSON]] = [:]
        for (i, all) in games.enumerated() {
            out[900000101 + i] = all.enumerated().map { n, c in ["at": began - c.1 * 3600 - 1800, "tag": c.0, "files": 3 + i * 4, "size": 1_840_000 * (i + 1) - n * 21_000] }
        }
        return out
    }()

    private func backUp(_ appid: Int) throws {
        guard let old = saveCopies[appid], var copy = old.first else { throw ApiError.server(code: 400, text: "unknown game") }
        if let saveAt, Date().timeIntervalSince(saveAt) < 3 { throw ApiError.server(code: 409, text: "busy") }
        saveAt = Date(); copy["at"] = Int(Date().timeIntervalSince1970); copy["tag"] = "manual"
        saveCopies[appid] = [copy] + old
        saveLast = ["at": copy["at"] ?? 0, "done": 1, "same": saveCopies.count - 1, "none": 0, "size": copy["size"] ?? 0, "bad": 0]
    }

    private func saves(_ q: (String) -> String) -> JSON {
        var all: [JSON] = saveCopies.map { appid, own in
            var j: JSON = ["appid": appid, "name": wished.first { J.i($0["appid"]) == appid }?["name"] ?? "", "last": own.first?["at"] ?? 0, "n": own.count, "copies": own]
            j["auto"] = own.filter { J.s($0["tag"]) == "auto" }.count; j["size"] = own.reduce(0) { $0 + J.i($1["size"]) }
            return j
        }
        all.sort { J.i($0["last"]) > J.i($1["last"]) }
        let auto = all.filter { J.i($0["auto"]) > 0 }, hand = all.filter { J.i($0["auto"]) < J.i($0["n"]) }
        var shown = q("show") == SaveAsk.auto ? auto : q("show") == SaveAsk.hand ? hand : all
        if !q("q").isEmpty { shown = shown.filter { J.s($0["name"]).localizedCaseInsensitiveContains(q("q")) } }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count), now = Date()
        var out: JSON = ["ok": true, "on": true, "watch": true, "loaded": true, "running": saveAt.map { now.timeIntervalSince($0) < 3 } ?? false, "error": "", "now": Int(now.timeIntervalSince1970), "playing": 0]
        out["last"] = saveLast ?? ["at": began - 5400, "done": 1, "same": 0, "none": 0, "size": 1_840_000, "bad": 0] as JSON
        out["games"] = all.count; out["auto"] = auto.count; out["hand"] = hand.count; out["size"] = all.reduce(0) { $0 + J.i($1["size"]) }
        out["total"] = shown.count; out["offset"] = from; out["items"] = Array(shown[from...].prefix(max(0, Int(q("limit")) ?? 50)))
        return out
    }

    // the screenshots (v3.3.8): invented games with three drawn pictures, and nothing is ever copied
    private struct Album { var game: String, name: String, hours: [Int], saved: Int, kept: Int }
    private static let shotSize = 2_050_000 // bytes of an invented screenshot
    /// Three small landscapes of a few hundred bytes, drawn for the demo.
    private static let shotPics = [
        "iVBORw0KGgoAAAANSUhEUgAAAMgAAABwAgMAAAAmr9cVAAAADFBMVEX/7Kr6xHh4SGBKLE7TmhcGAAACMklEQVR42u2XQW7cMAxFPwlprwL2fXgEFXBOmS56hLlPN7NOA7iLsTUS9e2xgQbIwgbiQcZ6FPk/TSXyhrOX4kIu5EL+KzK//z6L/MLf2zlkBnA/h3wuPyeQ+7LTCeRWbkeRuWx1GPms7t/K/XtV0fW+fBGSAADypbvYaUQSAgAs9yNIiEsV6TCSYI/c7CgihoTUCPYKCUBAaEppkEA9EZOmlAb5wSVOmBCNRhb7c/OlPJbI24YvAQMpBRDbtDLVsjyu7CzxiHXdIVSWJxL7eKGYw5HUx0vu0yPWelw3SeCIVPW2pfhIBRn6eINTziPWxzPeSur2NpKXi6QuicS7tMosqosee4kdntTvbHRQSNW86qMkrqw9ZVSfa+glrn8TWxAmjrEORVgVI+IIH4F5RXIvjh8EQxFUu4jCurfuQe0jGp/FpdO1j5icpVVmw4q4ty6wvABZF2pfqRg9I2CLBEoipl7idaKviLFB3F8xluaPJOvEZnouSP/YxPbPSutMGcL+8drkFYflgNxF6seSJfNjuEGsdTi+PvdrB6IBmF4ig1dxVy0A0GrB2Hwc+YOkhM+HkakpiR7o5Eiiw2VN4qf5wyLX9hBkWotUGpmYM5YileffmROtLFKukjcn5mcquuFF+8VanJShxBzPNM8y+lhfRaNbTgtCu3eg9DL5qQ3Pb9vHI3TL7OfeLuusmy21rvViRt1pXDEAo/WdvPN6jDyF93nn+mBPZb7+sbqQCzl6/QOAiWgUxBijywAAAABJRU5ErkJggg==",
        "iVBORw0KGgoAAAANSUhEUgAAAMgAAABwAgMAAAAmr9cVAAAADFBMVEX///B+vutcllg0YkYzmOpCAAACLklEQVR42u1YQW7jMAwkCemuBeT/8AlaIPvK7iPyn7303BZID2vLEjlW5EOLHhwgDhJpqOEMJarlP3T2JXRBLsj3Qf69nIW83+nvScgr0eMk5L6+5yGPdaUTkI/6mIa81qWmIffm+ZPcfzQZXfvliyD8/yP9vFy0eU5CUpPRJCTUxzSEsWA6Sl/RBE4jSEKphDiCRKWbG09+4daXxd8BWH16T6wMQETpxz0vYh1AfhGUOB1DWL3EaHFpeWWQimfW+eJsKWgP9e4r4OWY7ZDo44VqznHxBycxYNZvMcZVHEbHRQGp2EgVkn28bJSzEPXxFJeSmLUV8DKRxJBIuEobZlFM9OglNvAkdmWFBwU3xSs2SsLK6i6jWK7BS9x+Y10hSBxFFUphUwyIw/gILBukeHHsXsxVUHERD3rTXoPiIx50jVrp4iMmY2nDLG8Qs+sCbgG8TRSfKSvuZrpKICBiwt1sO9EFRAy4m8VYiz8C1rD9lwoBzY513CvVmZLDuL12vGI+aJAdpB3mwuXphUG64Yxsd5DWgahEoMVaSLYq8rNrjDQTlu5j5nJVw5dpyK1LCTZ00JLg4bKR+K22WZTWHgC5bUkKjAzMWWqSgvk7c6LWSYJVsubEslORAy/6H7bkuB5KyPECedajD9VVVLjkbYXA6s0QvZ780Ib91354ITkye1/bsC5yWFLbXCtmlEHhshLRAm6wg+2xYAovj8HrDY3y1H8Frr8rL8gFISL6BGEBZfd0w01ZAAAAAElFTkSuQmCC",
        "iVBORw0KGgoAAAANSUhEUgAAAMgAAABwAgMAAAAmr9cVAAAADFBMVEXs7NI6Pm4mKE4YGjQmT3oWAAACSUlEQVR42u2XPW7kMAyFX4gtAp9iysAH2my5R/FRjK0GqXwEHmUOYCBqdhHAwmiLjGWKpPxTBEhhA+P5kT7q8ZGyPU9vOHoQTuRENo77z99HkV/41x1D7gBux5CPx+sAcnusdADp8mkvcs9L7UY+xPlbVf8mMjr3yxchl2LqNxL2LM47ERIZfd0Ww0XO3Ic8i1S2EZ5nXfYiKQAArmjype/HBhKnz8hv++sSPpUdKGVihINIBOIaEj1dSLyCvPsWhzqS2GSavMVJ6hqdVKwykrqTRoY5oQrC0DVIri0LMtl4MRfHR4KNF9S7RnhRUnSxiUSl7sFJRUfKyGjjjco5jbCNx34rkVqbHV0qEikRwe9SoWwiFX2yFis8kF6ZnU9yPDHpKMF3lhcbSWuN1mL5LfED8cxhr0MRZ8cccxLc5hlmZLDm6L04ZkPJRExe98oeJBuRnVRkp5ONGFRJhbJxRtSui54uIM0TyWaa2NMF8MMCciIGa7G8opMTMbrXWkxTbv7JUR28a/qQETvMiddv6Wxu12NcfwoodDUv4gZZReQw9dTDt1gicvgFaLYfT2QFmg7AdRORm68HAOq2EKGrLd72PI/l8P1u5FqkVHuQk0hTGOcE/9MphHpZHge5zkmSG9kpTpuTJF+/KU7T5Unku6SL0/SLFKrUovxhTo76jDgV712dTUacvpLJtQVMFYOkhZKmDlQrw/JrOdyCasVe1laqe6q21DxXm9nQSuNSB6DtbCevbI/Wl/CaVo6/3uhTOv+KnsiJ7D3+A3tP+dgQcmEzAAAAAElFTkSuQmCC",
    ]
    private var shotAt: Date? // copying was asked for; the invented one takes three seconds
    private var shotLast: JSON?
    private lazy var albums: [Album] = {
        func name(_ i: Int) -> String { J.s(wished[i]["name"]) }
        return [Album(game: "900000102", name: name(1), hours: (0..<17).map { 2 + $0 * 7 + $0 % 3 }, saved: 15, kept: 0), Album(game: "900000104", name: name(3), hours: [30, 31, 120, 121, 700], saved: 5, kept: 2),
                Album(game: "13900000000000000001", name: "Pixel Attic", hours: [400, 2200, 2210], saved: 3, kept: 0), Album(game: "900000101", name: name(0), hours: [5000, 5010], saved: 0, kept: 0)] // a game that is not from Steam has such a long number
    }()

    private func copyShots() throws {
        if let shotAt, Date().timeIntervalSince(shotAt) < 3 { throw ApiError.server(code: 409, text: "busy") }
        let open = albums.reduce(0) { $0 + $1.hours.count - $1.saved }, now = Date()
        shotAt = now; shotLast = ["at": Int(now.timeIntervalSince1970), "done": open, "size": open * Self.shotSize, "bad": 0]
        for i in albums.indices { albums[i].saved = albums[i].hours.count }
    }

    private func shots(_ q: (String) -> String) -> JSON {
        if !q("game").isEmpty { return album(q("game"), Int(q("offset")) ?? 0) }
        let open = albums.filter { $0.saved < $0.hours.count }, copied = albums.filter { $0.saved + $0.kept > 0 }
        var shown = q("show") == ShotAsk.open ? open : q("show") == ShotAsk.saved ? copied : albums
        if !q("q").isEmpty { shown = shown.filter { $0.name.localizedCaseInsensitiveContains(q("q")) } }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count), now = Date(), count = albums.reduce(0) { $0 + $1.hours.count }
        let rows: [JSON] = shown.map { a in
            ["game": a.game, "name": a.name, "last": began - a.hours[0] * 3600 - 600, "n": a.hours.count, "saved": a.saved, "kept": a.kept, "size": a.hours.count * Self.shotSize]
        }
        var out: JSON = ["ok": true, "on": true, "loaded": true, "running": shotAt.map { now.timeIntervalSince($0) < 3 } ?? false, "error": "", "now": Int(now.timeIntervalSince1970), "pics": true]
        out["last"] = shotLast ?? ["at": began - 5400, "done": 2, "size": 4_100_000, "bad": 0] as JSON
        out["games"] = albums.count; out["open"] = open.count; out["copied"] = copied.count
        out["shots"] = count; out["saved"] = albums.reduce(0) { $0 + $1.saved }; out["size"] = count * Self.shotSize
        out["total"] = shown.count; out["offset"] = from; out["items"] = Array(rows[from...].prefix(max(0, Int(q("limit")) ?? 50)))
        return out
    }

    private func album(_ game: String, _ offset: Int) -> JSON {
        let place = albums.firstIndex { $0.game == game }, all = place.map { albums[$0].hours } ?? [], from = min(max(0, offset), all.count)
        let items: [JSON] = all.enumerated().dropFirst(from).prefix(12).map { i, hours in
            let at = began - hours * 3600 - 600, copied = i >= all.count - (place.map { albums[$0].saved } ?? 0)
            return ["at": at, "size": Self.shotSize, "w": 1920, "h": 1080, "saved": copied, "up": i == 1, "pic": Self.shotPics[(i + (place ?? 0)) % Self.shotPics.count]]
        }
        return ["ok": true, "game": game, "name": place.map { albums[$0].name } ?? "", "pics": true, "total": all.count, "offset": from, "items": items]
    }

    // room on full drives (v3.4.0): two invented drives, and nothing is ever uninstalled
    private struct Own { var id: Int, name: String, gb: Double, drive: Int, days: Int, hours: Double, keep = "", saved = 0 } // days since the last play, 0 = lately, -1 = never, -2 = idled since
    private var roomAt: Date? // a look was asked for; the invented one takes three seconds
    private var never: Set<Int> = [13]
    private static func gb(_ n: Double) -> Int { Int(n * 1_073_741_824) }
    private lazy var owned: [Own] = {
        func name(_ i: Int) -> String { J.s(wished[i]["name"]) }
        return [Own(id: 1, name: name(0), gb: 86.3, drive: 1, days: 1480, hours: 3.2, saved: 1475), Own(id: 2, name: name(4), gb: 41.9, drive: 1, days: -1, hours: 0), Own(id: 3, name: name(2), gb: 63.5, drive: 1, days: 820, hours: 11.4),
                Own(id: 4, name: "Pixel Attic", gb: 28.7, drive: 1, days: -2, hours: 6.1), Own(id: 5, name: name(1), gb: 112.8, drive: 1, days: 0, hours: 64.2, keep: "recent", saved: 1), Own(id: 6, name: name(3), gb: 54, drive: 1, days: 610, hours: 148, keep: "hours", saved: 600),
                Own(id: 7, name: "Lantern Keep", gb: 19.2, drive: 1, days: -1, hours: 0, keep: "fresh"), Own(id: 8, name: name(5), gb: 0.4, drive: 1, days: 2100, hours: 1.5, keep: "small"), Own(id: 9, name: "Steam Linux Runtime", gb: 0.7, drive: 1, days: -1, hours: 0, keep: "tool"),
                Own(id: 12, name: "Glacier Post", gb: 38.6, drive: 0, days: 930, hours: 2.4), Own(id: 13, name: "Velvet Circuit", gb: 72.1, drive: 0, days: 1210, hours: 9.8), Own(id: 14, name: "Harbor Radio", gb: 24.5, drive: 0, days: 9, hours: 33, keep: "recent", saved: 9)]
    }()

    private func room(_ q: (String) -> String) -> JSON {
        let drives: [(name: String, total: Double, free: Double)] = [("C:", 953, 212.4), ("D:", 1863, 31.7)], goal = 150.0, left = 4.6, missing = goal - drives[1].free
        var gain = left, picked = Set<Int>()
        for g in owned where g.drive == 1 && g.keep.isEmpty && !never.contains(g.id) && gain < missing { picked.insert(g.id); gain += g.gb } // as many as it takes
        func why(_ g: Own) -> String { never.contains(g.id) ? "never" : g.keep }
        func rank(_ g: Own) -> Int { picked.contains(g.id) ? 0 : why(g).isEmpty ? 1 : 2 }
        let here = owned.filter { q("drive").isEmpty || drives[$0.drive].name == q("drive") }.sorted { (rank($0), -$0.gb) < (rank($1), -$1.gb) }
        func of(_ show: String) -> [Own] { here.filter { show == RoomAsk.all || rank($0) == 0 || (show == RoomAsk.could && rank($0) == 1) } }
        let show = RoomAsk.shows.contains(q("show")) ? q("show") : RoomAsk.picks
        var shown = of(show)
        if !q("q").isEmpty { shown = shown.filter { $0.name.localizedCaseInsensitiveContains(q("q")) } }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count), now = Date()
        let rows: [JSON] = shown[from...].prefix(max(0, Int(q("limit")) ?? 50)).map { g in
            var j: JSON = ["appid": 900000200 + g.id, "name": g.name, "size": Self.gb(g.gb), "drive": drives[g.drive].name, "minutes": Int(g.hours * 60), "lately": g.days == 0, "idled": g.days == -2]
            j["played"] = g.days > 0 ? began - g.days * 86_400 : 0; j["pick"] = picked.contains(g.id); j["keep"] = why(g); j["backup"] = g.saved > 0 ? began - g.saved * 86_400 : 0
            return j
        }
        let places: [JSON] = drives.enumerated().map { i, drive in
            let own = owned.filter { $0.drive == i }, gone = own.filter { picked.contains($0.id) }
            var j: JSON = ["name": drive.name, "total": Self.gb(drive.total), "free": Self.gb(drive.free), "low": i == 1, "goal": Self.gb(goal), "picks": gone.count, "games": own.count]
            j["need"] = i == 1 ? Self.gb(missing) : 0; j["left"] = i == 1 ? Self.gb(left) : 0; j["gain"] = gone.reduce(0) { $0 + Self.gb($1.gb) }; j["size"] = own.reduce(0) { $0 + Self.gb($1.gb) }
            return j
        }
        var out: JSON = ["ok": true, "on": true, "loaded": true, "running": roomAt.map { now.timeIntervalSince($0) < 3 } ?? false, "error": "", "now": Int(now.timeIntervalSince1970), "at": began, "show": show, "drive": q("drive")]
        out["counts"] = [RoomAsk.picks: of(RoomAsk.picks).count, RoomAsk.could: of(RoomAsk.could).count, RoomAsk.all: here.count] as JSON
        out["drives"] = places; out["total"] = shown.count; out["offset"] = from; out["items"] = rows
        return out
    }

    private func keepRoom(_ body: JSON) throws {
        let id = J.i(body["appid"]) - 900000200
        guard owned.contains(where: { $0.id == id }), let on = body["on"] as? Bool else { throw ApiError.server(code: 400, text: "unknown game") }
        if on { never.insert(id) } else { never.remove(id) }
    }

    // the pile of shame (v3.4.4): the invented games with invented playthrough times; the idling of the demo does not count here either
    private struct Waits {
        var i: Int, appid: Int, name: String, state: String, hand: Bool, own: Int, need: Int, last: Int, have: Int, ach: Int
        var left: Int { !PileAsk.open.contains(state) ? 0 : need == 0 ? -1 : max(0, need - own) }
        var share: Int { left > 0 ? own * 100 / (own + left) : left == 0 ? 100 : -1 }
    }
    private var pileAt: Date?
    private var pileMarks: [Int: String] = [:]
    private lazy var pileOwn: [Int] = rows.enumerated().map { i, r in
        let all = Int(r.hours * 60)
        return i % 3 == 0 ? all : all * (45 - i % 10 * 3) / 100
    }

    private func pile(_ q: (String) -> String) -> JSON {
        let needs = [14, 22, 1, 30, 12, 0, 25, 9, 8, 5, 40, 18]
        var all: [Waits] = []
        for (i, r) in rows.enumerated() where !r.hidden {
            let own: Int = pileOwn[i], need: Int = needs[i % 12] * 60, hand = pileMarks[r.appid]
            let ago: Int = i % 2 == 0 ? 1 + i : 90 + 31 * i
            let auto: String = own < 15 ? "new" : need > 0 && own >= need ? PileAsk.done : i % 2 == 0 ? "going" : PileAsk.stalled
            all.append(Waits(i: i, appid: r.appid, name: r.name, state: hand ?? auto, hand: hand != nil, own: own, need: need, last: own < 15 ? 0 : began - 86_400 * ago, have: r.ach, ach: max(0, r.achTotal)))
        }
        all.sort { $0.name.lowercased() < $1.name.lowercased() }
        let next = all.filter { PileAsk.open.contains($0.state) }.sorted { a, b in
            if (a.left < 0) != (b.left < 0) { return b.left < 0 }
            return a.share != b.share ? a.share > b.share : a.left != b.left ? a.left < b.left : a.i < b.i
        }
        var lists: [String: [Waits]] = [PileAsk.next: next, PileAsk.all: all]
        for state in PileAsk.states { lists[state] = all.filter { $0.state == state } }
        let left: Int = next.reduce(0) { $0 + max(0, $1.left) }, done: Int = all.filter { $0.state == PileAsk.done || $0.state == "full" }.count, whole: Int = next.count + done
        let show = PileAsk.shows.contains(q("show")) ? q("show") : PileAsk.next
        var shown = lists[show] ?? []
        if !q("q").isEmpty { shown = shown.filter { $0.name.localizedCaseInsensitiveContains(q("q")) } }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count)
        let month = String(DiaryRow.days.string(from: Date(timeIntervalSince1970: TimeInterval(began - 30 * 86_400))).prefix(10))
        var out: JSON = ["ok": true, "loaded": true, "running": pileAt.map { Date().timeIntervalSince($0) < 3 } ?? false, "failed": false, "now": Int(Date().timeIntervalSince1970), "looked": began, "beat": "", "show": show, "order": "near"]
        out["counts"] = lists.mapValues(\.count) as JSON
        out["share"] = whole == 0 ? 0 : done * 100 / whole
        out["pile"] = ["games": next.count, "left": left, "unknown": next.filter { $0.left < 0 }.count, "pace": 390, "source": "diary", "until": left * 604_800 / 390] as JSON
        out["trend"] = ["since": month, "games": next.count - 15] as JSON
        out["total"] = shown.count; out["offset"] = from
        out["items"] = shown[from...].prefix(max(0, Int(q("limit")) ?? 50)).map { w -> JSON in
            var j: JSON = ["appid": w.appid, "name": w.name, "state": w.state, "hand": w.hand, "own": w.own, "need": w.need, "guess": false]
            j["left"] = w.left; j["share"] = w.share; j["last"] = w.last; j["lately"] = w.last > began - 14 * 86_400; j["hidden"] = false; j["have"] = w.have; j["ach"] = w.ach
            return j
        }
        return out
    }

    private func markPile(_ body: JSON) throws {
        let appid = J.i(body["appid"])
        guard rows.contains(where: { $0.appid == appid && !$0.hidden }), let state = body["state"] as? String, state.isEmpty || PileAsk.marks.contains(state) else { throw ApiError.server(code: 400, text: "unknown game") }
        pileMarks[appid] = state.isEmpty ? nil : state
    }

    // Steam's downloads (v3.4.6): they wait as long as something is idled here; "make way" lets them come, and then the idling goes on
    private struct Load {
        var i: Int, need: Int, have: Int, install = false, paused = false
    }
    private static let speed = 88_000_000
    private var loads = [Load(i: 3, need: 6_200_000_000, have: 2_700_000_000), Load(i: 8, need: 2_900_000_000, have: 0, install: true), Load(i: 5, need: 1_300_000_000, have: 400_000_000, paused: true)]
    private lazy var loaded: [JSON] = [(0, 14_800), (7, 900), (2, 5_300), (10, 38_000), (4, 120), (9, 7_700), (1, 21_500), (11, 60)].enumerated().map { n, x -> JSON in
        let seen: Bool = n != 5, at: Int = began - 7200 - n * 200_000
        return ["appid": rows[x.0].appid, "name": rows[x.0].name, "at": at, "size": x.1 * 1_000_000, "install": n % 3 == 0, "secs": seen ? 9 + x.1 / 88 : 0, "speed": seen ? Demo.speed : 0]
    }
    private var wayAt: Date?
    private var free: Bool { wayAt != nil || (!playtimeOn && !achievementsOn && cardsAt == nil) }

    private func load(_ seconds: Double) {
        var more = free ? Int(min(60, max(0, seconds)) * Double(Demo.speed)) : 0
        while more > 0, let n = loads.firstIndex(where: { !$0.paused }) {
            let part = min(more, loads[n].need - loads[n].have)
            loads[n].have += part; more -= part
            guard loads[n].have >= loads[n].need else { break }
            let x = loads.remove(at: n)
            loaded.insert(["appid": rows[x.i].appid, "name": rows[x.i].name, "at": Int(Date().timeIntervalSince1970), "size": x.need, "install": x.install, "secs": x.need / Demo.speed, "speed": Demo.speed], at: 0)
        }
        if !loads.contains(where: { !$0.paused }) { wayAt = nil }
    }

    private func downloads(_ q: (String) -> String) -> JSON {
        let open = loads.filter { !rows[$0.i].hidden }, first = loads.first { !$0.paused }?.i, now = Int(Date().timeIntervalSince1970)
        let left: Int = open.filter { !$0.paused }.reduce(0) { $0 + $1.need - $1.have }, speed: Int = free && first != nil ? Demo.speed : 0
        let hidden = Set(rows.filter(\.hidden).map(\.appid)), done = loaded.filter { !hidden.contains(J.i($0["appid"])) }
        let big = done.max { J.i($0["size"]) < J.i($1["size"]) }
        let shown = q("q").isEmpty ? done : done.filter { J.s($0["name"]).localizedCaseInsensitiveContains(q("q")) }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count)
        var out: JSON = ["ok": true, "on": true, "loaded": true, "error": "", "now": now, "looked": now, "unit": "bytes", "way": wayAt != nil, "allow": NSNull(), "hours": NSNull(), "limit": 0]
        out["until"] = wayAt.map { Int($0.timeIntervalSince1970) + 7200 } ?? 0
        out["open"] = open.map { x -> JSON in
            let state: String = x.paused ? LoadItem.paused : !free ? LoadItem.held : x.i == first ? LoadItem.running : LoadItem.waiting
            return ["appid": rows[x.i].appid, "name": rows[x.i].name, "state": state, "need": x.need, "have": x.have, "share": x.have * 100 / x.need, "install": x.install, "planned": 0]
        }
        out["sums"] = ["games": open.count, "need": open.reduce(0) { $0 + $1.need }, "have": open.reduce(0) { $0 + $1.have }, "speed": speed, "seconds": speed > 0 ? left / speed : -1] as JSON
        out["all"] = ["games": done.count, "size": done.reduce(0) { $0 + J.i($1["size"]) }, "name": J.s(big?["name"]), "big": J.i(big?["size"])] as JSON
        out["total"] = shown.count; out["offset"] = from; out["items"] = Array(shown[from...].prefix(max(0, Int(q("limit")) ?? 50)))
        return out
    }

    // the play diary (v3.4.1): five invented games, one of them runs right now
    private struct Played { var game: Int, start: Int, end: Int; var seconds: Int { end - start } }
    private var diaryAt: Date?

    private func diary(_ q: (String) -> String) -> JSON {
        let now = Int(Date().timeIntervalSince1970), since = began - 96 * 86_400, calendar = Calendar.current
        let played: [Played] = (0..<139).map { n in
            let start: Int = began - 1500 - n * 59_400, length: Int = 1200 + n * n * 137 % 97 * 90
            return Played(game: (n * 7 + 3) % 5, start: start, end: n == 0 ? now : start + length)
        }
        func midnight(_ back: Int) -> Int { Int((calendar.date(byAdding: .day, value: -back, to: calendar.startOfDay(for: Date())) ?? Date()).timeIntervalSince1970) }
        func iso(_ at: Int) -> String { String(DiaryRow.days.string(from: Date(timeIntervalSince1970: TimeInterval(at))).prefix(10)) }
        let show = DiaryAsk.shows.contains(q("show")) ? q("show") : DiaryAsk.games, period = DiaryAsk.periods.contains(q("period")) ? q("period") : DiaryAsk.week
        let days = [DiaryAsk.today: 1, DiaryAsk.week: 7, DiaryAsk.month: 30, DiaryAsk.year: 365][period]
        let begin = days.map { midnight($0 - 1) } ?? 0, earlier = days.map { midnight($0 * 2 - 1) } ?? 0
        let found = played.filter { $0.start >= begin }
        func sum(_ all: [Played]) -> Int { all.reduce(0) { $0 + $1.seconds } }
        func total(_ i: Int) -> Int { Int(rows[i].hours * 60) }
        func idled(_ i: Int) -> Int { i % 3 == 0 ? 0 : total(i) * (55 + i * 3) / 100 }
        let byGame = Dictionary(grouping: found, by: \.game).sorted { sum($0.value) > sum($1.value) }, byDay = Dictionary(grouping: found) { iso($0.start) }.sorted { $0.key > $1.key }
        let owned = rows.indices.filter { rows[$0].hours > 0 }.sorted { total($0) - idled($0) > total($1) - idled($1) }
        var lists: [String: [JSON]] = [:]
        lists[DiaryAsk.games] = byGame.map { i, own in
            var j: JSON = ["appid": rows[i].appid, "name": rows[i].name, "seconds": sum(own), "sessions": own.count, "own": total(i) - idled(i)]
            j["longest"] = own.map(\.seconds).max() ?? 0; j["end"] = own.map(\.end).max() ?? 0
            return j
        }
        lists[DiaryAsk.days] = byDay.map { day, own in
            var names: [String] = []
            for x in own where !names.contains(rows[x.game].name) { names.append(rows[x.game].name) }
            return ["day": day, "name": names.joined(separator: ", "), "seconds": sum(own)]
        }
        lists[DiaryAsk.sessions] = found.map { ["appid": rows[$0.game].appid, "name": rows[$0.game].name, "start": $0.start, "end": $0.end, "seconds": $0.seconds] }
        lists[DiaryAsk.library] = owned.map { ["appid": rows[$0].appid, "name": rows[$0].name, "total_min": total($0), "idled": idled($0), "own": total($0) - idled($0)] }
        var shown = lists[show] ?? []
        if !q("q").isEmpty { shown = shown.filter { J.s($0["name"]).localizedCaseInsensitiveContains(q("q")) } }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count)
        var out: JSON = ["ok": true, "on": true, "watch": true, "loaded": true, "running": diaryAt.map { Date().timeIntervalSince($0) < 3 } ?? false, "failed": false, "now": now, "since": since, "idle_since": since, "show": show, "period": period]
        out["playing"] = [["appid": rows[played[0].game].appid, "name": rows[played[0].game].name, "start": played[0].start] as JSON]
        out["sum"] = ["seconds": sum(found), "sessions": found.count, "days": byDay.count, "longest": found.map(\.seconds).max() ?? 0,
                      "before": days == nil || earlier < since ? -1 : sum(played.filter { $0.start >= earlier && $0.start < begin })] as JSON
        out["counts"] = lists.mapValues(\.count) as JSON
        out["library"] = ["total": owned.reduce(0) { $0 + total($1) }, "idled": owned.reduce(0) { $0 + idled($1) }] as JSON
        out["total"] = shown.count; out["offset"] = from; out["items"] = Array(shown[from...].prefix(max(0, Int(q("limit")) ?? 50)))
        return out
    }

    /// How many players have the achievement number `n` of `of`: the last ones of a game are the rare ones.
    private func rarity(_ n: Int, _ of: Int) -> Double {
        let left = 1 - Double(n) / Double(of)
        return max(0.3, 90 * left * left)
    }

    // games that can no longer be bought (v3.4.7), all of them invented; days 0 = nobody knows since when
    private struct Vanished { var i: Int, name: String, state: String, days: Int, minutes: Int, wish = false }
    private static let vanished = [
        Vanished(i: 6, name: "Wishful Thinking Deluxe", state: "unsold", days: 2, minutes: 0, wish: true), Vanished(i: 0, name: "Racing Licence Expired", state: "unsold", days: 5, minutes: 2400),
        Vanished(i: 1, name: "Server Shutdown Simulator", state: "page", days: 12, minutes: 780), Vanished(i: 7, name: "Lawyers Made Peace", state: GoneAsk.back, days: 20, minutes: 0),
        Vanished(i: 2, name: "Forbidden Garden Gnomes", state: "region", days: 40, minutes: 95), Vanished(i: 4, name: "Cancelled Pinball", state: "page", days: 0, minutes: 0),
        Vanished(i: 3, name: "Movie Tie-In: The Game", state: "unsold", days: 0, minutes: 310), Vanished(i: 5, name: "Somebody Else's Music", state: "unsold", days: 0, minutes: 1530),
    ]
    private var goneAt: Date?

    private func gone(_ q: (String) -> String) -> JSON {
        let all = Self.vanished.filter { $0.state != GoneAsk.back }
        var lists: [String: [Vanished]] = [GoneAsk.all: all, GoneAsk.news: Self.vanished.filter { $0.days > 0 }]
        for state in GoneAsk.states { lists[state] = all.filter { $0.state == state } }
        let show = GoneAsk.shows.contains(q("show")) ? q("show") : GoneAsk.all
        var shown = lists[show] ?? []
        if !q("q").isEmpty { shown = shown.filter { $0.name.localizedCaseInsensitiveContains(q("q")) } }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count), since = goneAt.map { Date().timeIntervalSince($0) } ?? 99, asked = 214
        var out: JSON = ["ok": true, "at": max(began - 3600, Int(goneAt?.timeIntervalSince1970 ?? 0)), "now": Int(Date().timeIntervalSince1970), "running": since < 3, "error": "", "show": show, "asked": asked, "waiting": 1]
        out["done"] = since < 3 ? Int(Double(asked) * since / 3) : 0; out["todo"] = since < 3 ? asked : 0
        out["counts"] = lists.mapValues(\.count) as JSON; out["total"] = shown.count; out["offset"] = from
        out["items"] = shown[from...].prefix(max(0, Int(q("limit")) ?? 50)).map { g -> JSON in
            var j: JSON = ["appid": 900000300 + g.i, "name": g.name, "state": g.state, "minutes": g.minutes, "wish": g.wish]
            j["since"] = g.days > 0 ? began - g.days * 86_400 : 0; j["seen"] = began - 60 * 86_400
            return j
        }
        return out
    }

    // the DLCs of invented games (v3.4.9); price and full in cents, days until the sale ends, news = noticed so many days ago
    private struct Extra { var i: Int, game: Int, name: String, state = "paid", price = 0, full = 0, ends = 0, news = 0 }
    private struct ExtraGame { var name: String, have: Int, all: Int }
    private static let extraGames = [ExtraGame(name: "Horse Armour Tycoon", have: 1, all: 5), ExtraGame(name: "Train Simulator 1887", have: 2, all: 6), ExtraGame(name: "Day One Patch: The Game", have: 0, all: 1), ExtraGame(name: "Complete Edition (Really)", have: 4, all: 4)]
    private static let extras = [
        Extra(i: 1, game: 0, name: "Slightly Shinier Horse Armour", price: 49, full: 249, ends: 6), Extra(i: 2, game: 1, name: "The Ticket Inspector", price: 499, full: 1999, ends: 6),
        Extra(i: 3, game: 1, name: "Leaves on the Line", price: 749, full: 1499, ends: 3, news: 4), Extra(i: 4, game: 0, name: "A Saddle for the Saddle", price: 199, full: 199),
        Extra(i: 5, game: 1, name: "Announcements Nobody Understands", state: "free", news: 9), Extra(i: 6, game: 0, name: "Horse Not Included", price: 999, full: 999), Extra(i: 7, game: 0, name: "Hay (Seasonal)", price: 299, full: 299),
        Extra(i: 8, game: 1, name: "Replacement Bus Service", price: 1299, full: 1299), Extra(i: 9, game: 2, name: "The Ending", price: 1499, full: 1499, news: 1), Extra(i: 10, game: 1, name: "Delayed Until Further Notice", state: "soon"),
    ]
    private var addonsAt: Date?

    private func addons(_ q: (String) -> String) -> JSON {
        func cents(_ v: Int) -> String { v > 0 ? String(format: "%.2f €", locale: Locale(identifier: L10n.known), Double(v) / 100) : "" }
        func sum(_ rows: [Extra], _ what: KeyPath<Extra, Int>) -> Int { rows.reduce(0) { $0 + $1[keyPath: what] } }
        let extras = Self.extras, games = Self.extraGames, only = (Int(q("game")) ?? 0) - 900000400, words = q("q")
        let lists: [String: [Extra]] = [AddonAsk.all: extras, AddonAsk.sale: extras.filter { $0.full > $0.price }, AddonAsk.free: extras.filter { $0.state == "free" }, AddonAsk.news: extras.filter { $0.news > 0 }.sorted { $0.news < $1.news }]
        let show = AddonAsk.shows.contains(q("show")) ? q("show") : AddonAsk.all
        func fits(_ name: String) -> Bool { words.isEmpty || name.localizedCaseInsensitiveContains(words) }
        var shown: [JSON] = []
        if show == AddonAsk.games {
            for (i, g) in games.enumerated() where fits(g.name) {
                let mine = extras.filter { $0.game == i && $0.state != "soon" }, now = sum(mine, \.price), full = sum(mine, \.full)
                shown.append(["appid": 900000400 + i, "name": g.name, "have": g.have, "all": g.all, "left": mine.count, "percent": 100 * g.have / g.all, "price": cents(now), "full": full > now ? cents(full) : ""])
            }
        } else {
            for x in lists[show] ?? [] where (!games.indices.contains(only) || x.game == only) && fits(games[x.game].name + ": " + x.name) {
                let game = games[x.game].name, off = x.full > x.price
                var j: JSON = ["appid": 900000500 + x.i, "name": game + ": " + x.name, "title": x.name, "game": game, "state": x.state, "price": cents(x.price), "full": off ? cents(x.full) : "", "released": 0]
                j["cut"] = off ? 100 * (x.full - x.price) / x.full : 0; j["ends"] = off ? began + x.ends * 86_400 : 0; j["at"] = show == AddonAsk.news ? began - x.news * 86_400 : 0
                shown.append(j)
            }
        }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count), since = addonsAt.map { Date().timeIntervalSince($0) } ?? 99, todo = 214
        var out: JSON = ["ok": true, "at": max(began - 3600, Int(addonsAt?.timeIntervalSince1970 ?? 0)), "now": Int(Date().timeIntervalSince1970), "running": since < 3, "error": "", "show": show, "asked": 48, "known": true]
        out["done"] = since < 3 ? Int(Double(todo) * since / 3) : 0; out["todo"] = since < 3 ? todo : 0
        out["left"] = Set(extras.filter { $0.state != "soon" }.map(\.game)).count; out["cost"] = cents(sum(extras, \.price)); out["full"] = cents(sum(extras, \.full))
        var counts: JSON = [AddonAsk.games: games.count]
        for (key, rows) in lists { counts[key] = rows.count }
        out["counts"] = counts; out["total"] = shown.count; out["offset"] = from
        out["items"] = Array(shown[from...].prefix(max(0, Int(q("limit")) ?? 50)))
        return out
    }

    // the own notes about the invented games (v3.5.5); the state is the one of the pile of shame
    private lazy var notes: [Int: JotterRow] = {
        var out: [Int: JotterRow] = [:]
        func add(_ i: Int, _ key: String, _ rating: Int, _ pin: Bool, _ days: Int) {
            var r = JotterRow(appid: rows[i].appid, name: "")
            r.text = key.isEmpty ? "" : t(key); r.rating = rating; r.pin = pin; r.at = began - days * 86_400
            out[r.appid] = r
        }
        add(1, "jo_demo_1", 80, true, 1); add(9, "jo_demo_2", 0, false, 3); add(2, "jo_demo_3", 95, false, 9); add(4, "", 30, false, 20)
        return out
    }()

    private func jotted() -> [JotterRow] {
        let known = (pile { $0 == "show" ? PileAsk.all : "" })["items"] as? [JSON] ?? []
        var states: [Int: JSON] = [:]
        for s in known { states[J.i(s["appid"])] = s }
        let all: [JotterRow] = rows.filter { !$0.hidden }.map { r in
            var n = notes[r.appid] ?? JotterRow(appid: r.appid, name: "")
            n.name = r.name; n.minutes = Int(r.hours * 60); n.state = J.s(states[r.appid]?["state"]); n.hand = J.b(states[r.appid]?["hand"])
            return n
        }
        return all.sorted { a, b in
            if a.pin != b.pin { return a.pin }
            let x = a.isEmpty ? 0 : a.at, y = b.isEmpty ? 0 : b.at
            return x != y ? x > y : a.name.lowercased() < b.name.lowercased()
        }
    }

    private func jotter(_ q: (String) -> String) -> JSON {
        let all = jotted(), rated = all.filter { $0.rating > 0 }
        let lists: [String: [JotterRow]] = [JotterAsk.noted: all.filter { !$0.text.isEmpty }, JotterAsk.pinned: all.filter(\.pin), JotterAsk.rated: rated,
                                            JotterAsk.open: all.filter { $0.rating == 0 && ($0.state == PileAsk.done || $0.state == "full") }, JotterAsk.all: all]
        let show = JotterAsk.shows.contains(q("show")) ? q("show") : JotterAsk.noted, word = q("q")
        var shown = lists[show] ?? []
        if !word.isEmpty { shown = shown.filter { $0.name.localizedCaseInsensitiveContains(word) || $0.text.localizedCaseInsensitiveContains(word) } }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count)
        var out: JSON = ["ok": true, "loaded": true, "show": show, "scale": "stars", "max": 2000, "total": shown.count, "offset": from]
        out["average"] = rated.isEmpty ? 0 : rated.reduce(0) { $0 + $1.rating } / rated.count
        out["counts"] = lists.mapValues(\.count) as JSON
        out["items"] = shown[from...].prefix(max(0, Int(q("limit")) ?? 50)).map(\.json)
        return out
    }

    private func jot(_ body: JSON) throws {
        guard var r = jotted().first(where: { $0.appid == J.i(body["appid"]) }) else { throw ApiError.server(code: 400, text: "unknown game") }
        if body["state"] != nil { try markPile(body) }
        guard body["text"] != nil || body["rating"] != nil || body["pin"] != nil else { return }
        if let text = body["text"] as? String { r.text = text }
        if body["rating"] != nil { r.rating = J.i(body["rating"]) }
        if body["pin"] != nil { r.pin = J.b(body["pin"]) }
        r.at = max(Int(Date().timeIntervalSince1970), r.at + 1)
        notes[r.appid] = r
    }

    // how many people are playing the invented games (v3.5.2); n -1 = Steam does not count it
    private struct Crowd {
        var i: Int, n: Int, usual: Int, peak: Int, mood = ""
        var state: String { n < 0 ? PlayersAsk.unknown : n == 0 ? "empty" : n == 1 ? "alone" : n < 20 ? "tiny" : n < 10_000 ? "alive" : "crowd" }
    }
    private static let crowds = [
        Crowd(i: 0, n: 48211, usual: 12900, peak: 51870, mood: "wake"), Crowd(i: 1, n: 3412, usual: 3520, peak: 9120), Crowd(i: 6, n: 2048, usual: 1990, peak: 4310), Crowd(i: 7, n: 1306, usual: 1240, peak: 1822),
        Crowd(i: 3, n: 212, usual: 198, peak: 3390), Crowd(i: 2, n: 87, usual: 640, peak: 2105, mood: "fall"), Crowd(i: 9, n: 14, usual: 11, peak: 63), Crowd(i: 5, n: 6, usual: 7, peak: 41),
        Crowd(i: 4, n: 1, usual: 1, peak: 9), Crowd(i: 8, n: 0, usual: 0, peak: 3), Crowd(i: 11, n: 0, usual: 2, peak: 12), Crowd(i: 10, n: -1, usual: -1, peak: 0),
    ]
    private var playersAt: Date?

    private func players(_ q: (String) -> String) -> JSON {
        let all = Self.crowds
        var lists: [String: [Crowd]] = [PlayersAsk.all: all, PlayersAsk.news: all.filter { !$0.mood.isEmpty }]
        for state in PlayersAsk.states { lists[state] = all.filter { $0.state == state } }
        for mood in PlayersAsk.moods { lists[mood] = all.filter { $0.mood == mood } }
        let show = PlayersAsk.shows.contains(q("show")) ? q("show") : PlayersAsk.all
        var shown = lists[show] ?? []
        if !q("q").isEmpty { shown = shown.filter { rows[$0.i].name.localizedCaseInsensitiveContains(q("q")) } }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count), since = playersAt.map { Date().timeIntervalSince($0) } ?? 99, at = max(began - 3600, Int(playersAt?.timeIntervalSince1970 ?? 0))
        var out: JSON = ["ok": true, "at": at, "now": Int(Date().timeIntervalSince1970), "running": since < 3, "error": "", "show": show, "players": all.reduce(0) { $0 + max(0, $1.n) }, "waiting": 1]
        out["done"] = since < 3 ? Int(Double(all.count) * since / 3) : 0; out["todo"] = since < 3 ? all.count : 0
        out["counts"] = lists.mapValues(\.count) as JSON; out["total"] = shown.count; out["offset"] = from
        out["items"] = shown[from...].prefix(max(0, Int(q("limit")) ?? 50)).map { c -> JSON in
            let g = rows[c.i]
            var j: JSON = ["appid": g.appid, "name": g.name, "state": show == PlayersAsk.news ? c.mood : c.state, "n": c.n, "usual": c.usual]
            if show == PlayersAsk.news { j["at"] = began - (c.i + 1) * 7200; return j }
            j["mood"] = c.mood; j["peak"] = c.peak; j["peak_at"] = c.peak > 0 ? began - 20 * 86_400 : 0; j["at"] = at; j["minutes"] = Int(g.hours * 60)
            return j
        }
        return out
    }

    // Steam's launch options (v3.5.0), of invented games; planned nil = nothing waits, "" = they will be removed
    private struct Started { var i: Int, name: String, text: String, minutes: Int, planned: String? = nil, hints: [String] = [] }
    private static let started = [
        Started(i: 0, name: "Barely Legal Racing", text: "-novid -nojoy +fps_max 144", minutes: 4100), Started(i: 1, name: "Dungeon Tax Office", text: "-windowed -noborder -windowed", minutes: 920, hints: ["twice"]),
        Started(i: 2, name: "Endless Loading Screen", text: "PROTON_LOG=1 %command% -skipintro", minutes: 61_000), Started(i: 3, name: "Goat Accountant", text: "", minutes: 400, planned: "-nosplash"),
        Started(i: 4, name: "Intro Skipping Simulator", text: "-exec \"autoexec.cfg", minutes: 75, hints: ["quote"]), Started(i: 5, name: "Lag Compensation", text: "+connect 192.0.2.7 +password ••••", minutes: 2300),
        Started(i: 6, name: "Penguin Overclocker", text: "gamemoderun mangohud", minutes: 310, hints: ["command"]), Started(i: 7, name: "Space Bureaucrat 2", text: "-dx11", minutes: 15_000, planned: ""),
    ]
    private var launchAt: Date?

    private func launch(_ q: (String) -> String) -> JSON {
        let lists: [String: [Started]] = [LaunchAsk.with: Self.started, LaunchAsk.waiting: Self.started.filter { $0.planned != nil }, LaunchAsk.odd: Self.started.filter { !$0.hints.isEmpty }]
        let show = LaunchAsk.shows.contains(q("show")) ? q("show") : LaunchAsk.with
        var shown = lists[show] ?? []
        if !q("q").isEmpty { shown = shown.filter { $0.name.localizedCaseInsensitiveContains(q("q")) } }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count), running = launchAt.map { Date().timeIntervalSince($0) < 1.5 } ?? false
        var out: JSON = ["ok": true, "at": max(began - 3600, Int(launchAt?.timeIntervalSince1970 ?? 0)), "now": Int(Date().timeIntervalSince1970), "running": running, "error": "", "show": show, "auto": true, "games": 214]
        out["using"] = Self.started.filter { !$0.text.isEmpty }.count; out["counts"] = lists.mapValues(\.count) as JSON; out["total"] = shown.count; out["offset"] = from
        out["items"] = shown[from...].prefix(max(0, Int(q("limit")) ?? 50)).map { g -> JSON in
            var j: JSON = ["appid": 900000600 + g.i, "name": g.name, "text": g.text, "minutes": g.minutes, "hints": g.hints]
            j["planned"] = g.planned.map { $0 as Any } ?? NSNull()
            return j
        }
        return out
    }

    // the Steam Cloud (v3.5.3) of invented games; size in KB, copied = so many days ago, -1 = never, changed = something is new since then
    private struct Stored { var i: Int, name: String, files: Int, size: Int, copied = -1, changed = false, here = false, gone = false }
    private static let stored = [
        Stored(i: 0, name: "Hoarder's Backpack", files: 412, size: 268_400), Stored(i: 1, name: "Train Simulator 1887", files: 96, size: 41_800, copied: 2, here: true),
        Stored(i: 2, name: "Quick Save, Regret Later", files: 1200, size: 22_600, copied: 5, changed: true, here: true), Stored(i: 3, name: "Endless Loading Screen", files: 3, size: 5120, copied: 2),
        Stored(i: 4, name: "Goat Accountant", files: 18, size: 940), Stored(i: 5, name: "Dungeon Tax Office", files: 7, size: 310, copied: 2, here: true),
        Stored(i: 6, name: "One Setting, Forty Megabytes", files: 1, size: 2), Stored(i: 7, name: "Cancelled Before Launch", files: 24, size: 1800, copied: 31, gone: true),
    ]
    private var cloudAt: Date?, cloudCopy: Date?, cloudGames: [Int] = [], cloudDone: [Int: Int] = [:]
    /// How long the demo "copies" one game.
    static let cloudPace = 0.7

    private func cloud(_ q: (String) -> String) -> JSON {
        let since = cloudCopy.map { Date().timeIntervalSince($0) } ?? 0, copying = cloudCopy != nil && since < Self.cloudPace * Double(cloudGames.count)
        if !copying, let start = cloudCopy {
            for i in cloudGames { cloudDone[i] = Int(start.timeIntervalSince1970) }
            cloudCopy = nil
        }
        let done = cloudDone
        func fresh(_ g: Stored) -> Bool { g.gone || done[g.i] != nil || g.copied >= 0 && !g.changed }
        func room(_ kb: Int) -> String { kb >= 1024 ? String(format: "%.1f MB", locale: Locale(identifier: L10n.known), Double(kb) / 1024) : "\(kb) KB" }
        let here = Self.stored.filter { !$0.gone }
        let lists: [String: [Stored]] = [CloudAsk.all: here, CloudAsk.open: here.filter { !fresh($0) }, CloudAsk.absent: here.filter { !$0.here }, CloudAsk.gone: Self.stored.filter(\.gone)]
        let show = CloudAsk.shows.contains(q("show")) ? q("show") : CloudAsk.all, at = copying ? min(cloudGames.count - 1, Int(since / Self.cloudPace)) : 0
        var shown = lists[show] ?? []
        if !q("q").isEmpty { shown = shown.filter { $0.name.localizedCaseInsensitiveContains(q("q")) } }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count), looking = cloudAt.map { Date().timeIntervalSince($0) < 1.5 } ?? false
        var out: JSON = ["ok": true, "at": max(began - 3600, Int(cloudAt?.timeIntervalSince1970 ?? 0)), "now": Int(Date().timeIntervalSince1970), "running": copying || looking, "copying": copying, "error": "", "show": show, "auto": true]
        out["done"] = at; out["todo"] = copying ? cloudGames.count : 0; out["game"] = copying ? Self.stored[cloudGames[at]].name : ""
        out["games"] = here.count; out["files"] = here.reduce(0) { $0 + $1.files }; out["size"] = room(here.reduce(0) { $0 + $1.size }); out["copied"] = here.filter(fresh).count
        out["counts"] = lists.mapValues(\.count) as JSON; out["total"] = shown.count; out["offset"] = from
        out["items"] = shown[from...].prefix(max(0, Int(q("limit")) ?? 50)).map { g -> JSON in
            let day = done[g.i] ?? (g.copied < 0 ? 0 : began - g.copied * 86_400)
            return ["appid": 900000700 + g.i, "name": g.name, "files": g.files, "size": room(g.size), "copied": day, "fresh": fresh(g), "gone": g.gone, "installed": g.here]
        }
        return out
    }

    /// Copies one game or everything that has no current copy; on paper only.
    private func cloudSave(_ appid: Int) {
        let done = cloudDone
        cloudGames = Self.stored.filter { g in !g.gone && (appid > 0 ? g.i == appid - 900000700 : done[g.i] == nil && (g.copied < 0 || g.changed)) }.map(\.i)
        cloudAt = Date().addingTimeInterval(-2); cloudCopy = Date()
    }

    // the mods from the Workshop (v3.5.9), all invented; days = changed so long ago, size in KB, copied = so many days ago, -1 = never, old = a newer version is on the PC since
    private struct Mod { var i: Int, name: String, game: String, state: String, days: Int, size: Int, copied = -1, old = false, since = false, here = true }
    private static let mods = [
        Mod(i: 0, name: "Realistic Paperwork", game: "Dungeon Tax Office", state: "gone", days: 2, size: 1800, copied: 3), Mod(i: 1, name: "Goats, but Louder", game: "Goat Accountant", state: "gone", days: 41, size: 7400, copied: 60, here: false),
        Mod(i: 2, name: "HD Loading Bar", game: "Endless Loading Screen", state: "waits", days: 1, size: 412_000, copied: 40, old: true, since: true), Mod(i: 3, name: "Even Slower Trains", game: "Train Simulator 1887", state: "fresh", days: 3, size: 22_600, since: true),
        Mod(i: 4, name: "Dark Mode for Ledgers", game: "Goat Accountant", state: "ok", days: 90, size: 2, copied: 60), Mod(i: 5, name: "Coffee Machine Overhaul", game: "Dungeon Tax Office", state: "ok", days: 200, size: 96_400, copied: 60),
        Mod(i: 6, name: "Backpack for Your Backpack", game: "Hoarder's Backpack", state: "ok", days: 700, size: 5120), Mod(i: 7, name: "Undo Button (Cursed)", game: "Quick Save, Regret Later", state: "left", days: 300, size: 640, copied: 120, here: false),
    ]
    private var modsAt: Date?, modsCopy: Date?, modsTodo: [Int] = [], modsDone: [Int: Int] = [:]
    /// How long the demo "copies" one mod.
    static let modsPace = 0.7

    private func mods(_ q: (String) -> String) -> JSON {
        let since = modsCopy.map { Date().timeIntervalSince($0) } ?? 0, copying = modsCopy != nil && since < Self.modsPace * Double(modsTodo.count)
        if !copying, let start = modsCopy {
            for i in modsTodo { modsDone[i] = Int(start.timeIntervalSince1970) }
            modsCopy = nil
        }
        let done = modsDone
        func copy(_ x: Mod) -> String { done[x.i] != nil ? "good" : x.copied < 0 ? "none" : x.old ? "old" : "good" }
        func room(_ kb: Int) -> String { kb >= 1024 ? String(format: "%.1f MB", locale: Locale(identifier: L10n.known), Double(kb) / 1024) : "\(kb) KB" }
        let all = Self.mods.filter { $0.state != ModAsk.left }, here = Self.mods.filter(\.here)
        var lists: [String: [Mod]] = [ModAsk.all: all, ModAsk.since: all.filter(\.since), ModAsk.open: here.filter { copy($0) != "good" }]
        for key in [ModAsk.gone, ModAsk.waits, ModAsk.fresh, ModAsk.left] { lists[key] = Self.mods.filter { $0.state == key } }
        let show = ModAsk.shows.contains(q("show")) ? q("show") : ModAsk.all, at = copying ? min(modsTodo.count - 1, Int(since / Self.modsPace)) : 0
        var shown = lists[show] ?? []
        if !q("q").isEmpty { shown = shown.filter { "\($0.name) \($0.game)".localizedCaseInsensitiveContains(q("q")) } }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count), looking = modsAt.map { Date().timeIntervalSince($0) < 1.5 } ?? false
        var out: JSON = ["ok": true, "at": max(began - 3600, Int(modsAt?.timeIntervalSince1970 ?? 0)), "now": Int(Date().timeIntervalSince1970), "running": copying || looking, "copying": copying, "error": "", "show": show, "auto": false]
        out["done"] = at; out["todo"] = copying ? modsTodo.count : 0; out["mod"] = copying ? Self.mods[modsTodo[at]].name : ""
        out["mods"] = here.count; out["games"] = Set(here.map(\.game)).count; out["size"] = room(here.reduce(0) { $0 + $1.size }); out["gone"] = lists[ModAsk.gone]?.count ?? 0; out["copied"] = here.filter { copy($0) == "good" }.count
        out["counts"] = lists.mapValues(\.count) as JSON; out["total"] = shown.count; out["offset"] = from
        out["items"] = shown[from...].prefix(max(0, Int(q("limit")) ?? 50)).map { x -> JSON in
            let day = done[x.i] ?? (x.copied < 0 ? 0 : began - x.copied * 86_400), moved = began - x.days * 86_400
            var row: JSON = ["item": "\(900000800 + x.i)", "appid": 0, "name": x.name, "game": x.game, "state": x.state, "sure": true, "changed": moved, "gone_at": x.state == ModAsk.gone ? moved : 0]
            row["size"] = room(x.size); row["here"] = x.here; row["copy"] = copy(x); row["copied"] = day; row["since"] = x.since
            return row
        }
        return out
    }

    /// Copies one mod or every one without a current copy; on paper only.
    private func modsSave(_ item: String) {
        let done = modsDone
        modsTodo = Self.mods.filter { x in x.here && (item.isEmpty ? done[x.i] == nil && (x.copied < 0 || x.old) : "\(900000800 + x.i)" == item) }.map(\.i)
        modsAt = Date().addingTimeInterval(-2); modsCopy = Date()
    }

    // games from other shops (v3.5.6): three of them are the games of this demo, the rest is invented
    private var shopsAt: Date?
    private lazy var elsewhere: [OtherRow] = {
        let steam = rows.filter { !$0.hidden }, epic = "Epic Games", gog = "GOG", amazon = "Amazon Games"
        let list = [OtherRow("Airship Tax Return", [epic]), OtherRow("Free Every Thursday", [epic, gog]), OtherRow("Good Old Goat", [gog], here: true, minutes: 1260),
                    OtherRow(steam[0].name, [epic], here: true, minutes: 45, appid: steam[0].appid), OtherRow(steam[2].name + " Ultimate Edition", [gog], appid: steam[2].appid, sure: false),
                    OtherRow(steam[4].name, [epic, amazon], appid: steam[4].appid), OtherRow("Prime Example", [amazon]), OtherRow("Wishful Thinking Deluxe", [gog], wish: 900000306)]
        return list.sorted { $0.name.lowercased() < $1.name.lowercased() }
    }()

    private func otherShops(_ q: (String) -> String) -> JSON {
        let hidden = Set(rows.filter(\.hidden).map(\.appid)), all = elsewhere.filter { !hidden.contains($0.appid) }
        let lists: [String: [OtherRow]] = [OtherAsk.all: all, OtherAsk.steam: all.filter { $0.appid > 0 }, OtherAsk.wish: all.filter { $0.wish > 0 }, OtherAsk.only: all.filter { $0.appid == 0 },
                                           OtherAsk.twice: all.filter { $0.shops.count > 1 }, OtherAsk.here: all.filter(\.here)]
        let show = OtherAsk.shows.contains(q("show")) ? q("show") : OtherAsk.all, word = q("q")
        var shown = lists[show] ?? []
        if !word.isEmpty { shown = shown.filter { $0.name.localizedCaseInsensitiveContains(word) } }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count), since = shopsAt.map { Date().timeIntervalSince($0) } ?? 99
        var out: JSON = ["ok": true, "at": max(began - 3600, Int(shopsAt?.timeIntervalSince1970 ?? 0)), "now": Int(Date().timeIntervalSince1970), "running": since < 1.5, "error": "", "show": show]
        out["launchers"] = [("Epic Games Launcher", "Epic Games"), ("GOG Galaxy", "GOG"), ("Heroic Games Launcher", ""), ("Amazon Games", "Amazon Games")].map { name, shop -> JSON in
            let n = all.filter { $0.shops.contains(shop) }.count
            return ["name": name, "state": n > 0 ? "ok" : "missing", "games": n]
        }
        out["counts"] = lists.mapValues(\.count) as JSON; out["total"] = shown.count; out["offset"] = from
        out["items"] = shown[from...].prefix(max(0, Int(q("limit")) ?? 50)).map { g -> JSON in
            ["name": g.name, "shops": g.shops, "here": g.here, "minutes": g.minutes, "appid": g.appid, "wish": g.wish, "sure": g.sure]
        }
        return out
    }

    // programs that start with the games (v3.5.8), all invented; the numbers are games of this demo
    private lazy var helperGames: [Int] = rows.filter { !$0.hidden }.map(\.appid)
    private var helpers = [Companion("a1a1a1", "Clip Hoarder", "running", "all"), Companion("b2b2b2", "Goat Voice Chat", "running", "but", end: "leave"), Companion("c3c3c3", "Mod Juggler", "failed", "only", trouble: "missing"),
                           Companion("d4d4d4", "Pizza Timer", "off", "only", wait: 30, end: "force"), Companion("e5e5e5", "Save Game Backup", "ready", "all", after: true, wait: 10)]

    private func companions() -> JSON {
        func seen(_ places: [Int]) -> [String] { places.compactMap { n in rows.first { $0.appid == helperGames[n] && !$0.hidden }?.name } }
        let mine = ["b2b2b2": seen([1]), "c3c3c3": seen([2, 3]), "d4d4d4": seen([0])]
        let list = helpers.map { x -> JSON in
            ["id": x.id, "name": x.name, "on": x.on, "state": x.state, "trouble": x.trouble, "scope": x.scope, "games": mine[x.id] ?? [String](), "more": 0, "when": x.after ? "stop" : "start", "wait": x.wait, "end": x.end]
        }
        let events: [(Int, String, String)] = [(600, "Mod Juggler", "missing"), (601, "Goat Voice Chat", "started"), (602, "Clip Hoarder", "started"), (9000, "Save Game Backup", "started"), (9010, "Clip Hoarder", "closed")]
        let past = seen([0]).first.map { game in events.map { ago, name, what -> JSON in ["at": began - ago, "name": name, "game": game, "what": what] } } ?? []
        return ["ok": true, "loaded": true, "now": Int(Date().timeIntervalSince1970), "auto": true, "watch": true, "items": list, "past": past]
    }

    private func companionSet(_ id: String, _ on: Bool) {
        guard let i = helpers.firstIndex(where: { $0.id == id }) else { return }
        helpers[i].on = on; helpers[i].trouble = ""
        if helpers[i].state != "running" { helpers[i].state = on ? "ready" : "off" }
    }

    // the trophy cabinet (v3.4.3): the same invented achievements as on the pages of the games
    private struct Won { var game: Int, n: Int, percent: Double; var points: Double { 100 / percent } }
    private static let trophyNames = ["Nobody Asked for This", "Read the Manual", "Slept Through the Tutorial", "One More Turn, Honest", "Fell off the Map", "Paid the Bill", "Hugged the Final Boss", "Still Loading", "Beat It with a Banana", "Lost Every Sock", "Found the Exit", "Touched Grass", "Broke the Fourth Wall"]
    private var trophyAt: Date?

    private func trophies(_ q: (String) -> String) -> JSON {
        let own = q("own") == "1", had = rows.indices.filter { rows[$0].ach > 0 && !rows[$0].hidden }, games = had.filter { !own || $0 % 3 != 1 }
        var won: [Won] = []
        for i in games { for n in 0..<rows[i].ach { won.append(Won(game: i, n: n, percent: rarity(n, rows[i].achTotal))) } }
        won.sort { ($0.percent, $0.game) < ($1.percent, $1.game) }
        func json(_ x: Won) -> JSON {
            let title = Self.trophyNames[(x.game * 5 + x.n) % Self.trophyNames.count], game = rows[x.game]
            return ["id": "\(game.appid)/0/\(x.n)", "appid": game.appid, "name": title + " · " + game.name, "title": title, "game": game.name, "text": "Demo", "percent": x.percent]
        }
        func points(_ all: [Won]) -> Double { all.reduce(0) { $0 + $1.points } }
        let only = Int(q("game")) ?? 0, asked = won.filter { only == 0 || rows[$0.game].appid == only }
        let byGame = Dictionary(grouping: won, by: \.game).sorted { points($0.value) > points($1.value) }
        var lists: [String: [JSON]] = [:]
        lists[TrophyAsk.rarest] = asked.map(json)
        lists[TrophyAsk.games] = byGame.map { i, all in
            var j: JSON = ["appid": rows[i].appid, "name": rows[i].name, "unlocked": all.count, "of": rows[i].achTotal, "points": Int(points(all).rounded())]
            j["rare"] = all.filter { $0.percent <= 5 }.count; j["rarest"] = all.map(\.percent).min() ?? -1
            return j
        }
        lists[TrophyAsk.news] = asked.filter { $0.n == rows[$0.game].ach - 1 }.sorted { $0.game < $1.game }.map { x in
            var j = json(x); j["at"] = began - 7200 - x.game * 90_000
            return j
        }
        let show = TrophyAsk.shows.contains(q("show")) ? q("show") : TrophyAsk.rarest
        var shown = lists[show] ?? []
        if !q("q").isEmpty { shown = shown.filter { J.s($0["name"]).localizedCaseInsensitiveContains(q("q")) } }
        let from = min(max(0, Int(q("offset")) ?? 0), shown.count), since = trophyAt.map { Date().timeIntervalSince($0) } ?? 99, limits = [1, 5, 10, 25, 100]
        var steps: [JSON] = [], below = -1.0
        for to in limits { steps.append(["to": to, "n": won.filter { $0.percent > below && $0.percent <= Double(to) }.count]); below = Double(to) }
        var out: JSON = ["ok": true, "at": max(began - 3600, Int(trophyAt?.timeIntervalSince1970 ?? 0)), "now": Int(Date().timeIntervalSince1970), "running": since < 3, "error": "", "show": show, "own": own, "game": only]
        out["done"] = since < 3 ? Int(Double(had.count) * since / 3) : 0; out["todo"] = since < 3 ? had.count : 0
        out["unlocked"] = won.count; out["points"] = Int(points(won).rounded()); out["perfect"] = games.filter { rows[$0].ach == rows[$0].achTotal }.count; out["left_out"] = had.count - games.count
        out["steps"] = steps; out["counts"] = lists.mapValues(\.count) as JSON
        out["total"] = shown.count; out["offset"] = from; out["items"] = Array(shown[from...].prefix(max(0, Int(q("limit")) ?? 50)))
        return out
    }

    // their achievements (v3.2.6), made up from the same hours: who played longer has more
    private var friendAchAt: Date?
    private static let own = Pal(id: "me", name: "", state: "ok")

    private func has(_ p: Pal, _ i: Int, _ a: Int) -> Bool {
        if p.id == "me" { return a < rows[i].ach }
        guard p.minutes[i] > 0, rows[i].achTotal > 0 else { return false }
        let luck = (a * 37 + i * 11 + p.id.count * 29) % 100
        return luck < min(100, 8 + p.minutes[i] / 40)
    }
    private func count(_ p: Pal, _ i: Int) -> Int { (0..<max(0, rows[i].achTotal)).filter { has(p, i, $0) }.count }

    private func feats(_ p: Pal, _ played: [Int]) -> JSON {
        let begun = played.filter { count(p, $0) > 0 }
        let shares: [Double] = begun.map { 100 * Double(count(p, $0)) / Double(rows[$0].achTotal) }
        let average: Double = shares.isEmpty ? 0 : shares.reduce(0, +) / Double(shares.count)
        let unlocked: Int = begun.reduce(0) { $0 + count(p, $1) }
        return ["id": p.id, "name": p.name, "me": p.id == "me", "state": "ok", "unlocked": unlocked, "perfect": begun.filter { count(p, $0) == rows[$0].achTotal }.count,
                "average": average, "started": begun.count, "shared": p.minutes.filter { $0 >= 0 }.count]
    }

    private func friendAch(_ q: (String) -> String) -> JSON {
        let by = ["perfect", "average"].contains(q("by")) ? q("by") : "unlocked", both = q("played") == "1", at = Int(Date().timeIntervalSince1970) - 1500
        let pals = Demo.pals, own = Demo.own, good = pals.filter { $0.state == "ok" }, played = rows.indices.filter { rows[$0].achTotal > 0 }
        let view = [FriendAsk.games, FriendAsk.together, AchAsk.game].contains(q("view")) ? q("view") : FriendAsk.friends
        var out: JSON = ["ok": true, "view": view, "by": by, "played": both, "now": at + 1500]
        var items: [JSON] = []
        switch view {
        case FriendAsk.friends:
            let me = feats(own, played), mine = J.d(me[by])
            var all: [JSON] = good.map { feats($0, played) }
            all.append(me)
            all.sort { J.d($0[by]) > J.d($1[by]) }
            for i in all.indices { all[i]["place"] = i + 1; all[i]["ahead"] = J.d(all[i][by]) - mine }
            if let i = all.firstIndex(where: { J.b($0["me"]) }) {
                out["me"] = all[i]
                if i > 0 { out["above"] = all[i - 1] }
                if i + 1 < all.count { out["below"] = all[i + 1] }
            }
            out["counted"] = all.count
            items = all
            for p in pals where p.state != "ok" { items.append(["id": p.id, "name": p.name, "me": false, "state": "private", "place": 0]) }
        case FriendAsk.games:
            for i in played {
                let who = good.filter { $0.minutes[i] >= 0 }
                guard let best = who.max(by: { count($0, i) < count($1, i) }) else { continue }
                let mine = count(own, i), top = count(best, i)
                if both, mine == 0 || top == 0 { continue }
                let place = mine > 0 ? 1 + who.filter { count($0, i) > mine }.count : 0
                items.append(["appid": rows[i].appid, "name": rows[i].name, "total_ach": rows[i].achTotal, "mine": mine, "place": place, "owners": who.count + 1,
                              "best": top > 0 ? best.name : "", "best_count": top, "best_id": top > 0 ? best.id : ""])
            }
            items.sort { max(J.i($0["mine"]), J.i($0["best_count"])) > max(J.i($1["mine"]), J.i($1["best_count"])) }
        case FriendAsk.together:
            func more(_ j: JSON) -> Int { J.i(j["mine"]) - J.i(j["theirs"]) }
            if let pal = pals.first(where: { $0.id == q("with") }) {
                out["friend"] = ["id": pal.id, "name": pal.name, "state": pal.state == "ok" ? "ok" : "private", "at": at] as JSON
                if pal.state == "ok" {
                    for i in played where pal.minutes[i] >= 0 {
                        let mine = count(own, i), theirs = count(pal, i)
                        if both, mine == 0 || theirs == 0 { continue }
                        items.append(["appid": rows[i].appid, "name": rows[i].name, "total_ach": rows[i].achTotal, "mine": mine, "theirs": theirs])
                    }
                }
            }
            items.sort { max(J.i($0["mine"]), J.i($0["theirs"])) > max(J.i($1["mine"]), J.i($1["theirs"])) }
            out["common"] = items.count; out["more"] = items.filter { more($0) > 0 }.count; out["less"] = items.filter { more($0) < 0 }.count
            if q("show") == "ahead" { items = items.filter { more($0) > 0 } } else if q("show") == "behind" { items = items.filter { more($0) < 0 } }
        default:
            items = oneGame(q, played, good, at, &out)
        }
        if !q("q").isEmpty { items = items.filter { J.s($0["name"]).localizedCaseInsensitiveContains(q("q")) } }
        let done = friendAchAt.map { Int(Date().timeIntervalSince($0) / 0.8) } ?? pals.count, from = min(max(0, Int(q("offset")) ?? 0), items.count)
        out["reading"] = ["running": done < pals.count, "done": min(done, pals.count), "total": pals.count, "error": "", "at": at, "open": good.count, "closed": pals.count - good.count] as JSON
        out["total"] = items.count; out["offset"] = from; out["items"] = Array(items[from...].prefix(max(0, Int(q("limit")) ?? 50)))
        return out
    }

    /// Every achievement of one game beside one friend.
    private func oneGame(_ q: (String) -> String, _ played: [Int], _ good: [Pal], _ now: Int, _ out: inout JSON) -> [JSON] {
        out["loading"] = false; out["error"] = ""; out["mine_closed"] = false; out["theirs_closed"] = false
        guard let i = played.first(where: { "\(rows[$0].appid)" == q("appid") }) else { return [] }
        let owners = good.filter { $0.minutes[i] >= 0 }.sorted { count($0, i) > count($1, i) }, own = Demo.own, total = rows[i].achTotal
        out["appid"] = rows[i].appid; out["name"] = rows[i].name
        out["friends"] = owners.map { ["id": $0.id, "name": $0.name, "unlocked": count($0, i)] as JSON }
        guard let pal = owners.first(where: { $0.id == q("with") }) ?? owners.first else { return [] }
        out["friend"] = ["id": pal.id, "name": pal.name, "state": "ok", "at": 0] as JSON
        out["all"] = total; out["mine"] = count(own, i); out["theirs"] = count(pal, i); out["both"] = (0..<total).filter { has(own, i, $0) && has(pal, i, $0) }.count
        var items: [JSON] = []
        for a in 0..<total {
            let mine = has(own, i, a), theirs = has(pal, i, a), group = mine ? (theirs ? "both" : "mine") : theirs ? "theirs" : "nobody"
            if !["", "all", group].contains(q("has")) { continue }
            let secret = a % 9 == 8 && !mine, percent = rarity(a, total)
            let since = theirs ? (a % 7 == 6 ? 0 : now - (a + 3) * 172_800) : -1
            items.append(["name": "\(rows[i].name) #\(a + 1)", "text": secret ? "" : "Demo", "secret": secret, "percent": percent, "mine": mine ? now - (a + 1) * 86_400 : -1, "theirs": since])
        }
        return items
    }

    private var shown = false           // on request, until the run is over

    /// Hidden from the friends as long as something idles.
    private func invisible() -> JSON {
        let runs = playtimeOn || achievementsOn
        if !runs { shown = false }
        let hidden = runs && !shown
        return ["on": true, "phase": hidden ? "hidden" : "idle", "status": hidden ? "invisible" : "", "before": hidden ? "online" : "", "sure": hidden,
                "why": "", "skip": shown, "since": hidden ? Int(Date().timeIntervalSince1970) - 5400 : 0, "left": 0]
    }

    /// 60 W for 14 hours a day since 40 days.
    private func cost() -> JSON {
        let perDay = 0.06 * 14, days: [(String, Double)] = [("today", 0.5), ("week", 6.5), ("month", 20), ("year", 40), ("all", 40)]
        var periods = JSON()
        for (key, n) in days { periods[key] = ["cost": n * perDay * 0.373, "kwh": n * perDay, "seconds": Int(n * 50_400), "game_seconds": Int(n * 705_600)] as JSON }
        return ["currency": "EUR", "main": "month", "typical": true, "since": Int(Date().timeIntervalSince1970) - 40 * 86_400, "watts": 60, "price": 0.373,
                "extra_watts": NSNull(), "around": 0.06 * 24 * 30 * 0.373, "per_thousand": 1.6, "periods": periods]
    }

    // MARK: news of the games (invented as well; the same ones as on Android)
    private typealias DemoPost = (row: Int, days: Int, kind: String, title: String, blocks: [[String]])
    private static let stories: [DemoPost] = [
        (0, 1, "patch", "Update 1.4: The potatoes strike back", [["p", "The harvest was too easy. We have talked to the potatoes."], ["h", "Changes"], ["li", "Potatoes now need a day off after 14 hours of growing."], ["li", "The tractor no longer drives through the bank."], ["li", "The bank no longer drives through the tractor."]]),
        (1, 2, "patch", "Hotfix 2.0.7", [["li", "Deadlines no longer move while you look at them."], ["li", "The dragon hands in its tax return on time."]]),
        (4, 3, "news", "The missing sock has been found", [["p", "After 412 days of searching, a player found the second sock behind the dryer. It does not fit."], ["q", "I have no more goals in life. (The player)"]]),
        (3, 5, "news", "Oat milk comes to the deep sea", [["p", "From next week on, all submarines serve oat milk. The sharks were asked and said nothing."]]),
        (2, 8, "patch", "Version 0.9: Goats can now divide", [["p", "Until now the goats could only add and eat."], ["li", "New: long division, short temper."], ["li", "Fixed: receipts were eaten before they were booked."]]),
        (5, 12, "news", "The big race takes place in 2031", [["p", "Our snails have started. We will keep you informed about every centimetre."]]),
        (7, 20, "patch", "Patch 3.3.3", [["li", "The traffic light turns green now. Sometimes."], ["li", "Removed the horn. You know why."]]),
        (6, 33, "news", "Office hours over the holidays", [["p", "The tax office stays closed. The interest does not."]]),
        (10, 47, "patch", "Service Pack 1", [["li", "Row 1,048,577 is no longer a boss fight."], ["li", "The final boss accepts CSV files."]]),
    ]
    private lazy var readPosts: Set<Int> = Set(Self.stories.indices.filter { Self.stories[$0].days > 7 })
    private var stars: Set<Int> = [Demo.firstId]

    private func post(_ n: Int) -> JSON {
        let p = Self.stories[n], r = rows[p.row]
        return ["appid": r.appid, "game": r.name, "id": "demo\(n)", "title": p.title, "date": began - p.days * 86_400, "kind": p.kind, "source": "Demo",
                "text": p.blocks[0][1], "url": "", "read": readPosts.contains(n), "star": stars.contains(r.appid)]
    }

    private func posts(_ appid: Int, _ view: String, _ words: String, _ unread: Bool, _ starred: Bool, _ offset: Int, _ limit: Int) -> JSON {
        let found = Self.stories.indices.filter { n in
            let p = Self.stories[n], r = rows[p.row]
            if appid != 0 && r.appid != appid { return false }
            if !view.isEmpty && view != "all" && p.kind != view { return false }
            if unread && readPosts.contains(n) || starred && !stars.contains(r.appid) { return false }
            return words.isEmpty || p.title.localizedCaseInsensitiveContains(words) || r.name.localizedCaseInsensitiveContains(words) || words == "\(r.appid)"
        }
        let items = found.dropFirst(max(0, offset)).prefix(max(0, limit)).map(post)
        return ["ok": true, "total": found.count, "offset": offset, "unread": Self.stories.count - readPosts.count, "press": false, "items": Array(items), "games": rows.count, "read": rows.count,
                "running": false, "done": 0, "all": 0, "last": Int(Date().timeIntervalSince1970), "error": "", "star": stars.contains(appid), "on": true, "open_reads": true]
    }

    private func storyNumber(_ id: String) throws -> Int {
        guard id.hasPrefix("demo"), let n = Int(id.dropFirst(4)), Self.stories.indices.contains(n) else { throw ApiError.server(code: 404, text: "not found") }
        return n
    }

    private func wholePost(_ id: String) throws -> JSON {
        let n = try storyNumber(id)
        return post(n).merging(["ok": true, "blocks": Self.stories[n].blocks, "cut": false, "translated": false, "open_reads": true]) { $1 }
    }

    private func markPost(_ body: JSON) throws -> JSON {
        switch J.s(body["do"]) {
        case "read" where J.b(body["all"]): readPosts = Set(Self.stories.indices)
        case "read": readPosts.insert(try storyNumber(J.s(body["id"])))
        case "unread": readPosts.remove(try storyNumber(J.s(body["id"])))
        case "star": if J.b(body["on"], true) { stars.insert(J.i(body["appid"])) } else { stars.remove(J.i(body["appid"])) }
        default: break
        }
        return ["ok": true]
    }

    /// A made-up year that always looks the same: 200 nights with a break in spring.
    private func review(_ wanted: Int) -> JSON {
        let calendar = Calendar(identifier: .gregorian), now = Date(), this = calendar.component(.year, from: now)
        let year = wanted == this - 1 ? wanted : this
        func iso(_ d: Date) -> String { let c = calendar.dateComponents([.year, .month, .day], from: d); return String(format: "%04d-%02d-%02d", c.year ?? 0, c.month ?? 0, c.day ?? 0) }
        let first = calendar.date(from: DateComponents(year: year, month: 1, day: 1, hour: 12)) ?? now
        let end = year == this ? now : calendar.date(from: DateComponents(year: year, month: 12, day: 31, hour: 12)) ?? now
        var days: [String: Int] = [:], total = 0, best = ("", 0), date = first, n = 0
        while date <= end {
            if n % 13 != 4, !(80..<101).contains(n) {
                let s = (20 + (n * 7) % 61) * 3600, key = iso(date)
                days[key] = s; total += s
                if s > best.1 { best = (key, s) }
            }
            n += 1; date = calendar.date(byAdding: .day, value: 1, to: date) ?? .distantFuture
        }
        let month = year == this ? calendar.component(.month, from: now) : 12, weight = [9, 9, 8, 8, 7, 6, 4, 2, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 5, 6, 7, 8, 9, 9]
        let months: [Int] = (0..<12).map { $0 < month ? 9 + ($0 * 17) % 31 : 0 }, unlocked = months.reduce(0, +)
        let top: [JSON] = rows.sorted { $0.hours > $1.hours }.prefix(10).enumerated().map { i, r in ["appid": r.appid, "name": r.name, "seconds": total / (5 + 2 * i)] }
        let bestDay: JSON? = best.1 > 0 ? ["day": best.0, "seconds": best.1] : nil
        let replay: JSON = ["state": "ready", "page": "https://store.steampowered.com/replay/\(year)", "seconds": total + 1_260_000, "sessions": 1204, "games": rows.count + 21,
                            "new_games": 7, "achievements": unlocked + 40, "streak": 96, "months": months.map { $0 * 36_000 }, "top": Array(top.prefix(5))]
        return ["ok": true, "year": year, "years": [this, this - 1],
                "options": ["names": true, "humor": true, "animate": true, "steam": true, "compare": true] as JSON,
                "since": iso(first), "until": iso(end), "from_log": false, "seconds": total, "clock": total / 4, "factor": 4, "runs": 412, "games": rows.count, "most": 4,
                "longest": 61_200, "days": days, "best_day": bestDay.map { $0 as Any } ?? NSNull(), "hours": weight.map { total * $0 / 119 }, "top": top,
                "unlocked": unlocked, "unlocked_games": 11, "unlock_months": months, "unlock_day": ["day": iso(first), "count": 6] as JSON,
                "unlock_read": 12, "unlock_total": 12, "free": 31, "replay": replay]
    }

    private func row(_ appid: Int) throws -> Int {
        guard let i = rows.firstIndex(where: { $0.appid == appid }) else { throw ApiError.server(code: 404, text: "not found") }
        return i
    }

    /// Two players to catch up with: the first one stopped, the second one goes on with six hours a day.
    private func chase(_ mine: Double) -> JSON {
        func player(_ name: String, _ gap: Double, _ same: JSON) -> JSON {
            let cases: [JSON] = [["case": "still", "kind": "reached", "days": gap / 24], same, ["case": "nonstop", "kind": "keeps"]]
            return ["name": name, "hours": mine + gap, "gap": gap, "cases": cases]
        }
        let players = [player("Player 1", 2400, ["case": "same", "kind": "unknown"]), player("Player 2", 720, ["case": "same", "kind": "reached", "days": 40.0])]
        return ["pace": 24.0, "players": players]
    }

    private func game(_ appid: Int) throws -> JSON {
        let i = try row(appid), r = rows[i], set = Set(running())
        var play = json(i, set), ach = json(i, set)
        if set.contains(i) { play["run"] = ["elapsed": 5400, "remaining": Int((r.target - r.hours) * 3600), "unlocked_now": 0] as JSON }
        ach["mode"] = "achievements"; ach["state"] = r.ach >= r.achTotal ? "done" : "open"; ach["protected"] = 0
        var out: JSON = ["ok": true, "appid": appid, "name": r.name, "kind": "game", "hours": r.hours, "recent_hours": r.hours / 2, "playtime": play,
                         "price": ["currency": "EUR", "free": false, "regular": 19.99, "current": 9.99, "lowest": 4.99, "chosen": 9.99,
                                   "per_hour": 9.99 / max(1, r.hours), "target_hours": r.target] as JSON,
                         "beat": ["main": 12.0, "extra": 20.0, "full": 35.0] as JSON, "proton": ["tier": "gold", "reports": 42] as JSON,
                         "chase": chase(r.hours), "hidden": r.hidden]
        if r.achTotal > 0 { out["achievements"] = ach }
        return out
    }

    private func achievements(_ appid: Int) throws -> JSON {
        let r = rows[try row(appid)], now = Int(Date().timeIntervalSince1970)
        let items: [JSON] = (0..<max(0, r.achTotal)).map { i in
            let open = i >= r.ach
            return ["name": "DEMO_\(i)", "display": "\(r.name) #\(i + 1)", "desc": "Demo", "hidden": false, "icon": "", "icon_locked": "",
                    "unlocked": !open, "time": open ? 0 : now - (i + 1) * 86_400, "percent": rarity(i, r.achTotal)]
        }
        return ["ok": true, "error": "", "items": items]
    }

    /// The demo only knows the example sentences and the names of its games; the understanding itself is the work of a PC.
    private func voice(_ said: String) -> JSON {
        if said.isEmpty { return ["ok": true, "hints": rows.map(\.name)] }
        func plain(_ s: String) -> [String] { s.lowercased().split { !$0.isLetter && !$0.isNumber }.map(String.init) }
        func rest(_ key: String) -> [String] { plain(L10n.text(key).replacingOccurrences(of: "%1$s", with: " ")) }
        let words = plain(said), all = words.joined(separator: " "), on = running().map { rows[$0].appid }
        func same(_ key: String) -> Bool { all == rest(key).joined(separator: " ") }
        func has(_ key: String) -> Bool { let r = rest(key); return !r.isEmpty && r.allSatisfy { words.contains($0) || ($0.count > 3 || $0.unicodeScalars.contains { $0.value > 0x2E80 }) && all.contains($0) } }
        func answer(_ kind: String, _ sure: Bool, _ more: JSON = [:]) -> JSON {
            ["ok": true, "heard": said, "kind": kind, "sure": sure, "note": "", "games": [JSON]()].merging(more) { $1 }
        }
        if same("vo_ex_all") { return answer("stop_all", true) }
        if same("vo_ex_part") { return answer("start", true, ["part": "playtime"]) }
        if same("vo_ex_status") { return answer("status", true) }
        let full = rows.filter { all.contains(plain($0.name).joined(separator: " ")) }
        if full.isEmpty, let n = said.split(whereSeparator: { !("0"..."9").contains($0) }).compactMap({ Int($0) }).first(where: { (1...32).contains($0) }) {
            return answer("slots", true, ["value": n])
        }
        let hits = full.isEmpty ? rows.filter { plain($0.name).contains { $0.count > 3 && all.contains($0) } } : full
        if hits.isEmpty { return answer("unknown", false) }
        let kind = has("vo_ex_stop") ? "game_stop" : has("vo_ex_open") ? "open" : "game_start"
        return answer(kind, full.count == 1, ["games": hits.prefix(5).map { r -> JSON in
            ["appid": r.appid, "name": r.name, "state": on.contains(r.appid) ? "running" : r.hours >= r.target ? "done" : ""]
        }])
    }

    private func act(_ name: String, _ body: JSON) throws -> JSON {
        switch name {
        case "playtime_start", "playtime_stop": playtimeOn = name.hasSuffix("start")
        case "achievements_start", "achievements_stop":
            // the same rule as on a real PC: never without an explicit confirmation
            if name.hasSuffix("start") && !J.b(body["confirm"]) { throw ApiError.server(code: 400, text: "confirm required") }
            achievementsOn = name.hasSuffix("start")
        case "free_start", "free_stop": freeOn = name.hasSuffix("start")
        case "set_playtime_slots": slots = min(32, max(1, J.i(body["value"], slots)))
        case "game_toggle":
            let want = J.s(body["want"])
            for i in rows.indices where rows[i].appid == J.i(body["appid"]) { rows[i].picked = want.isEmpty ? !rows[i].picked : want == "start" }
            if want == "start" { playtimeOn = true }
        case "game_hide", "game_unhide":
            let hide = name == "game_hide", all = !hide && J.b(body["all"])
            for i in rows.indices where all || rows[i].appid == J.i(body["appid"]) { rows[i].hidden = hide }
        case "stop_all": playtimeOn = false; achievementsOn = false; freeOn = false; boomSince = nil; cardsDone = cardsNow; cardsAt = nil; wayAt = nil
        case "library_reload", "cards_load", "perfect_look": break
        case "perfect_again":
            // the same rule as on a real PC: never without an explicit confirmation
            if !J.b(body["confirm"]) { throw ApiError.server(code: 400, text: "confirm required") }
            lostFree.formUnion(lost.map { rows[$0.row].appid }.filter { body["appid"] == nil || $0 == J.i(body["appid"]) })
        case "perfect_mute":
            if J.b(body["value"]) { lostMuted.insert(J.i(body["appid"])) } else { lostMuted.remove(J.i(body["appid"])) }
        case "inv_show", "inv_hide": shown = name == "inv_show"
        case "friends_load": friendsAt = Date()
        case "friends_stop": friendsAt = nil
        case "friend_ach_load": friendAchAt = Date()
        case "friend_ach_stop": friendAchAt = nil
        case "night_load": nightAt = Date()
        case "night_stop": nightAt = nil
        case "night_save":
            let title = J.s(body["name"]).trimmingCharacters(in: .whitespaces), with = J.s(body["with"])
            guard !title.isEmpty, !with.isEmpty else { throw ApiError.server(code: 400, text: t("ng_pick_one")) }
            nights.removeAll { $0.name.lowercased() == title.lowercased() }
            nights.insert((title, with.components(separatedBy: ",")), at: 0)
        case "night_forget": nights.removeAll { $0.name.lowercased() == J.s(body["name"]).lowercased() }
        case "paid_look": paidAt = Date()
        case "wish_look": wishAt = Date()
        case "saves_look", "shots_look": break
        case "shots_save": try copyShots()
        case "room_look": roomAt = Date()
        case "room_keep": try keepRoom(body)
        case "diary_look": diaryAt = Date()
        case "trophy_look": trophyAt = Date()
        case "trophy_stop": trophyAt = nil
        case "gone_look": goneAt = Date()
        case "gone_stop": goneAt = nil
        case "addon_look": addonsAt = Date()
        case "addon_stop": addonsAt = nil
        case "launch_look": launchAt = Date()
        case "players_look": playersAt = Date()
        case "jot_set": try jot(body)
        case "shops_look": shopsAt = Date()
        case "shops_stop": shopsAt = nil
        case "comp_set": companionSet(J.s(body["id"]), J.b(body["on"]))
        case "mods_look": modsAt = Date()
        case "mods_save": modsSave(J.s(body["item"]))
        case "mods_stop": modsAt = nil; modsCopy = nil
        case "players_stop": playersAt = nil
        case "cloud_look": cloudAt = Date()
        case "cloud_save": cloudSave(J.i(body["appid"]))
        case "cloud_stop": cloudAt = nil; cloudCopy = nil
        case "pile_look": pileAt = Date()
        case "pile_mark": try markPile(body)
        case "down_look": break
        case "down_way":
            guard let on = body["on"] as? Bool else { throw ApiError.server(code: 400, text: "on is missing") }
            wayAt = on ? Date() : nil
        case "saves_all": try backUp(900000101)
        case "saves_one": try backUp(J.i(body["appid"]))
        case "level_look": levelAt = Date()
        case "check_look": checkAt = Date(); checkOne = J.s(body["probe"])
        case "check_stop": checkAt = nil
        case "level_prices": shopJob = "prices"; shopAt = Date(); shopKeys = Set(shelf.filter { !$0.foil && (!$0.priced || $0.opened > 0) }.map(key))
        case "level_stop": shopJob = ""
        case "wish_set":
            let appid = J.i(body["appid"])
            guard wished.contains(where: { J.i($0["appid"]) == appid }) else { throw ApiError.server(code: 400, text: "unknown game") }
            wishBook[appid] = Wish(most: J.i(body["most"]), currency: "EUR", cut: J.i(body["cut"]), low: J.b(body["low"]), mute: J.b(body["mute"]))
        case "cards_start": if cardsAt == nil { cardsAt = Date() }
        case "cards_stop": cardsDone = cardsNow; cardsAt = nil
        case "boom_arm":
            let token = UUID().uuidString
            boomKey = (token, Date())
            return ["ok": true, "token": token, "seconds": 120, "open": 600, "count": rows.count, "need_mb": rows.count * 45, "ram_free_mb": 9_200, "ram_total_mb": 16_384]
        case "boom_start":
            // the same rule as on a real PC: only with the key, and only after the timer
            guard let key = boomKey, key.token == J.s(body["token"]), Date().timeIntervalSince(key.since) >= 120 else { throw ApiError.server(code: 409, text: t("boom_wait", "2:00")) }
            boomKey = nil; boomSince = Date()
        case "boom_cancel": boomKey = nil
        case "sale_hold", "sale_go_on", "sale_stop", "sale_pace":
            guard sale() != nil else { throw ApiError.server(code: 400, text: t("sp_sale") + ": –") }
            if name == "sale_stop" { saleDone = Demo.saleTotal } else if name != "sale_pace" { saleHeld = name == "sale_hold" } else {
                let wanted = J.d(body["seconds"])
                guard (2...3600).contains(wanted) else { throw ApiError.server(code: 400, text: "seconds: 2 to 3600") }
                salePause = wanted
            }
        case "boom_stop": boomSince = nil
        case "boom_seen": break
        default: throw ApiError.server(code: 400, text: "unknown action")
        }
        lines.append("\(Demo.clock.string(from: Date()))  DEMO \(name)")
        if lines.count > 300 { lines.removeFirst(); dropped += 1 }
        return ["ok": true, "message": t("ios_demo_done")]
    }
}

/// The messenger of the demo: the invented devices seal and open real letters, they only have little to say.
private final class DemoOffice {
    private struct Device { let sign = ChatLetters.newSeed(), letter = ChatLetters.newSeed(), since = Int(Date().timeIntervalSince1970); var said = 0 }
    private static let lines = [
        "pc": ["32 games are running. The electricity meter says hello.", "I am a computer. I have time.", "Beep."],
        "tablet": ["There is flour on me again.", "Nobody calls. Good.", "Is the potato farmer finished yet?"],
        "old": ["I am still between the cushions. Send snacks.", "It is dark in here.", "Battery at 1 %. Tell my story."],
    ]
    private var devices = DemoOffice.lines.mapValues { _ in Device() }
    private var mine: ChatCard?, box: [JSON] = [], count = 0

    func answer(_ what: String, _ body: JSON, _ phones: [JSON]) throws -> JSON {
        switch what {
        case "hello":
            mine = try? ChatCard(checking: body["card"])
        case "people": break
        case "box": return ["ok": true, "letters": box]
        case "got":
            let done = Set(body["q"] as? [Int] ?? [])
            box.removeAll { done.contains(J.i($0["q"])) }
            return ["ok": true]
        default:
            let who = J.s(body["to"])
            guard let mine, let me = devices[who], let lines = Self.lines[who] else { return ["ok": true, "refused": "unknown"] }
            guard let c = try? ChatLetters.unseal(me.sign, [me.letter], from: mine.s, J.s(body["l"])) else { return ["ok": true, "refused": "letter"] }
            if c.k == "sync", c.on == true { // they all agree at once
                var yes = c
                yes.m = [who: (try? ChatLetters.signPublic(me.sign)) ?? ""]; yes.to = []
                put(who, yes)
            }
            guard c.k == "text", let id = c.i else { return ["ok": true, "refused": ""] }
            devices[who]?.said += 1
            put(who, ChatContent(k: "read", c: c.c, ids: [id]))
            put(who, ChatContent(k: "text", c: c.c, i: SiaCrypto.sha256Hex(Data((id + who).utf8)).prefix(16).lowercased(), x: lines[me.said % lines.count], sec: c.sec, burn: c.burn,
                                 t: Int(Date().timeIntervalSince1970)))
            return ["ok": true, "refused": ""]
        }
        let rows = [["id": "pc", "name": t("ios_demo_pc"), "kind": "pc"]] + phones.dropFirst().map { ["id": J.s($0["id"]), "name": J.s($0["name"]), "kind": "phone"] }
        return ["ok": true, "me": "me", "days": 14, "write": true, "card": mine.map { $0.json as Any } ?? NSNull(), "people": rows.map { row -> JSON in
            var out: JSON = row
            if let d = devices[row["id"] ?? ""] { out["card"] = (try? ChatLetters.makeCard(d.sign, d.letter, d.since))?.json }
            return out
        }]
    }

    private func put(_ who: String, _ content: ChatContent) {
        guard let mine, let d = devices[who], let letter = try? ChatLetters.seal(d.sign, to: mine, content) else { return }
        count += 1
        box.append(["q": count, "from": who, "l": letter])
    }
}
