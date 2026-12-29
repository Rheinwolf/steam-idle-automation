import Foundation

// Steam's downloads: `GET /api/v1/downloads` (PC v3.4.6+), what loads, what waits and why, and what was loaded. Names and sizes only, no folder comes to the phone.

/// One game that is not up to date, sizes in bytes. `share` in percent, -1 = Steam has not said yet how much it will be. `install`: new, not an update. `planned`: Steam wants to load it then, 0 = as soon as it can.
struct LoadItem: Equatable, Identifiable {
    static let running = "running", held = "held", waiting = "waiting", paused = "paused", states = [running, "unpacking", held, waiting, paused]
    var appid = 0, name = "", state = LoadItem.waiting, need = 0, have = 0, share = -1, install = false, planned = 0
    var id: Int { appid }
    init(_ j: JSON) {
        appid = J.i(j["appid"]); name = J.s(j["name"]); need = J.i(j["need"]); have = J.i(j["have"]); install = J.b(j["install"]); planned = J.i(j["planned"])
        if LoadItem.states.contains(J.s(j["state"])) { state = J.s(j["state"]) }
        if j["share"] != nil { share = J.i(j["share"]) }
    }
}

/// One finished download. `secs` and `speed` (bytes a second) are 0 when nobody watched it.
struct LoadDone: Equatable, Identifiable {
    var appid = 0, name = "", at = 0, size = 0, install = false, secs = 0, speed = 0
    var id: String { "\(appid)/\(at)" }
    init(_ j: JSON) {
        appid = J.i(j["appid"]); name = J.s(j["name"]); at = J.i(j["at"]); size = J.i(j["size"]); install = J.b(j["install"]); secs = J.i(j["secs"]); speed = J.i(j["speed"])
    }
}

/// One answer: what is open, Steam's own rules and one part of what was loaded. `way`: idling makes way until `until` at the latest. `allow`: Steam may load while a game runs.
/// `hours`: updates only between these two, empty = always. `limit`: bytes a second at most, 0 = no limit. `seconds`: -1 = nobody knows.
struct LoadPage: Equatable {
    var on = false, loaded = false, bits = false, error = "", way = false, until = 0, allow = false, hours: [Int] = [], limit = 0, open: [LoadItem] = []
    var games = 0, need = 0, have = 0, speed = 0, seconds = -1, allGames = 0, allSize = 0, bigName = "", bigSize = 0, total = 0, offset = 0, items: [LoadDone] = []
    init(_ j: JSON) {
        on = J.b(j["on"]); loaded = J.b(j["loaded"]); bits = J.s(j["unit"]) == "bits"; way = J.b(j["way"]); until = J.i(j["until"]); allow = J.b(j["allow"]); limit = J.i(j["limit"])
        let said = J.s(j["error"])
        error = said.isEmpty || said == "nosteam" ? said : "failed"
        if let two = j["hours"] as? [Any], two.count == 2 { hours = two.map { J.i($0) } }
        open = (j["open"] as? [JSON] ?? []).map(LoadItem.init)
        let sums = j["sums"] as? JSON ?? [:], all = j["all"] as? JSON ?? [:]
        games = J.i(sums["games"]); need = J.i(sums["need"]); have = J.i(sums["have"]); speed = J.i(sums["speed"])
        if sums["seconds"] != nil { seconds = J.i(sums["seconds"]) }
        allGames = J.i(all["games"]); allSize = J.i(all["size"]); bigName = J.s(all["name"]); bigSize = J.i(all["big"])
        total = J.i(j["total"]); offset = J.i(j["offset"]); items = (j["items"] as? [JSON] ?? []).map(LoadDone.init)
    }
    /// Making way could help: something waits, and nothing loads yet.
    var waits: Bool { open.contains { $0.state == LoadItem.held || $0.state == LoadItem.waiting } }
    /// How soon the page asks again, in seconds: at once until the PC has looked, often while something is open.
    var soon: Int { on && !loaded && error.isEmpty ? 2 : on && (way || open.contains { $0.state != LoadItem.paused }) ? 5 : 30 }
}

/// "35.2 MB/s" or "281 Mbit/s", as chosen at the PC.
func speedText(_ bytes: Int, bits: Bool) -> String {
    guard bits else { return sizeText(bytes) + "/s" }
    let v = Double(bytes) * 8 / 1_000_000
    return v.formatted(.number.precision(.fractionLength(v >= 10 ? 0 : 1))) + " Mbit/s"
}
