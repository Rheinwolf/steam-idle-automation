import Foundation

// Room on full drives: `GET /api/v1/room` (PC v3.4.0+). Names, sizes and dates only: no folder comes to the phone, and nothing is uninstalled from here.

/// What the page wants to see. `show`: picks = what makes the room, could = everything that might go, all = every installed game. `drive` "" = all of them.
struct RoomAsk: Hashable {
    static let picks = "picks", could = "could", all = "all", shows = [picks, could, all]
    var show = RoomAsk.picks, drive = "", words = ""

    func query(offset: Int, limit: Int) -> String {
        WishAsk(show: show, words: words).query(offset: offset, limit: limit) + (drive.isEmpty ? "" : "&drive=" + (drive.addingPercentEncoding(withAllowedCharacters: .alphanumerics) ?? ""))
    }
}

/// One drive. `low`: below the limit set at the PC, `need`: bytes missing up to `goal`, `left`: folders without a game, `picks` games would bring `gain`.
struct RoomDrive: Equatable {
    var name = "", total = 0, free = 0, low = false, goal = 0, need = 0, left = 0, picks = 0, gain = 0
    init(_ j: JSON) {
        name = J.s(j["name"]); total = J.i(j["total"]); free = J.i(j["free"]); low = J.b(j["low"])
        goal = J.i(j["goal"]); need = J.i(j["need"]); left = J.i(j["left"]); picks = J.i(j["picks"]); gain = J.i(j["gain"])
    }
    /// Bytes that are still missing with everything suggested gone.
    var short: Int { max(0, need - left - gain) }

    /// What the suggestions come to, worded as at the PC.
    var text: String {
        var out = [t("rm_drive", name.hasSuffix(":") ? String(name.dropLast()) : name, sizeText(free), sizeText(total))]
        guard need > 0 else { return (out + [t("rm_fine", sizeText(goal))]).joined(separator: " · ") }
        out.append(t("rm_need", sizeText(need), sizeText(goal)))
        if left > 0 { out.append(t("rm_left", sizeText(left))) }
        if picks > 0 { out.append(t("rm_picks", picks.formatted(), sizeText(gain))) }
        if short > 0 { out.append(t("rm_short", sizeText(short))) }
        return out.joined(separator: " · ")
    }
}

/// One installed game. `minutes` -1 = unknown, `backup` -1 = unknown and 0 = none, `keep`: why it stays, "" = it might go.
struct RoomRow: Equatable, Identifiable {
    static let keeps: Set<String> = ["tool", "running", "updating", "never", "recent", "fresh", "hours", "small"]
    var appid = 0, name = "", size = 0, drive = "", played = 0, minutes = -1, lately = false, idled = false, pick = false, keep = "", backup = -1
    var id: String { "\(drive)/\(appid)" }
    init(_ j: JSON) {
        appid = J.i(j["appid"]); name = J.s(j["name"]); size = J.i(j["size"]); drive = J.s(j["drive"]); played = J.i(j["played"])
        if j["minutes"] != nil { minutes = J.i(j["minutes"]) }
        if j["backup"] != nil { backup = J.i(j["backup"]) }
        lately = J.b(j["lately"]); idled = J.b(j["idled"]); pick = J.b(j["pick"])
        let why = J.s(j["keep"]); keep = why.isEmpty || RoomRow.keeps.contains(why) ? why : "never"
    }
    /// The person said so, and may take it back.
    var never: Bool { keep == "never" }
}

/// One answer: the drives, the counts and one part of the list. `on`: the PC warns by itself, `loaded`: it has read Steam's folders.
struct RoomPage: Equatable {
    var on = false, loaded = false, running = false, error = "", drives: [RoomDrive] = [], counts: [String: Int] = [:], total = 0, offset = 0, items: [RoomRow] = []
    init(_ j: JSON) {
        on = J.b(j["on"]); loaded = J.b(j["loaded"]); running = J.b(j["running"])
        let e = J.s(j["error"]); error = ["", "nosteam", "stopped"].contains(e) ? e : "failed"
        drives = (j["drives"] as? [JSON] ?? []).map(RoomDrive.init)
        let n = j["counts"] as? JSON ?? [:]
        for show in RoomAsk.shows { counts[show] = J.i(n[show]) }
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(RoomRow.init)
    }
    /// The PC is still at it: ask again soon.
    var busy: Bool { running || (!loaded && error.isEmpty) }
}
