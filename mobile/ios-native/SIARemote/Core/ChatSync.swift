import Foundation

/// The same settings on every device (v2.9.5 the messenger, v2.9.7 the rest). One device starts, every other one is asked once, and from then on a
/// change on one of them reaches all of them. Between a PC and its own phones it is on from the start (v3.1.5, `trustSync`). The same rules as `chat_sync.py` on the PC and `ChatSync.kt` on Android, described in
/// docs/REMOTE_API.md, "The same settings everywhere"; all three play `chat_sync_play.json`. Values are texts ("1", "60", "name"),
/// because three languages have to compare them in the same way; one that nobody here knows is kept and passed on.
/// Names with an underscore ("log_lines") are the settings beyond the messenger, see `wide`.
struct ChatCircle: Codable, Equatable, Sendable {
    enum Part: Int, Codable, Sendable { case waits, takesPart, left }

    /// `due`: gets a letter with the next round. `told`: has had one. `groups`: lets others change its groups.
    /// `lag`: the newest value here when it was last told for being behind. Once is enough: a version that throws a value away
    /// would be behind for ever, and the two would never stop writing. Optional like `wide`, for what an older version has stored.
    struct Pal: Codable, Equatable, Sendable { var s: String, part = Part.waits, due = true, told = false, groups = false, lag: Int? = nil }

    /// A value and when it was changed. The later one wins, and at the same second the larger text.
    struct Value: Codable, Equatable, Comparable, Sendable {
        var text: String, at: Int
        static func < (a: Value, b: Value) -> Bool { (a.at, a.text) < (b.at, b.text) }
    }

    /// What a device says about its circle, as far as it makes sense. `members`: id and signing key.
    struct Offer: Codable, Equatable, Sendable {
        var since: Int, values: [String: Value], members: [String: String], groups: Bool, to: [String]

        init(_ c: ChatContent) {
            func made(_ s: String, _ size: ClosedRange<Int>, _ more: String) -> Bool { size.contains(s.utf8.count) && s.utf8.allSatisfy { (97...122).contains($0) || more.utf8.contains($0) } }
            func name(_ s: String) -> Bool { let parts = s.split(separator: "_", omittingEmptySubsequences: false); return parts.count <= 2 && parts.allSatisfy { made(String($0), 1...16, "") } }
            since = c.since.flatMap { ChatCircle.whole($0) ? $0 : nil } ?? 0
            values = [:]
            for (k, x) in (c.v ?? [:]).sorted(by: { $0.key < $1.key }) where values.count < ChatCircle.maxValues && name(k) && made(x, 0...16, "0123456789_-") {
                if let at = c.w?[k], ChatCircle.whole(at) { values[k] = Value(text: x, at: at) }
            }
            members = c.m ?? [:]; groups = c.g == true; to = c.to ?? []
        }
    }
    struct Ask: Codable, Equatable, Sendable { var s: String, offer: Offer }

    static let maxPals = 32, maxValues = 72
    static func whole(_ x: Int) -> Bool { (0..<(1 << 40)).contains(x) }

    var on = false
    /// When the user last said no.
    var off = 0
    var since = 0, last = 0
    var pals: [String: Pal] = [:]
    /// Offers that wait for the user, with the key their device had.
    var asks: [String: Ask] = [:]
    var values: [String: Value] = [:]
    /// What was set here the last time.
    var mine: [String: String] = [:]
    /// These stay this phone's own.
    var skip: Set<String> = []
    var groups = true
    /// Whether the settings beyond the messenger take part, nil = not asked yet: who said yes when there was only the messenger (v2.9.5).
    var wide: Bool?
    /// What had been set here before `trustSync` agreed, until the user has seen it.
    var was: [String: String]?

    /// This phone goes its own way with `key`.
    func keeps(_ key: String) -> Bool { skip.contains(key) || key.contains("_") && wide != true }
    /// The others share more than the messenger, and nobody has decided here yet.
    var offersMore: Bool { on && wide == nil && values.keys.contains { $0.contains("_") } }

    /// What has to be set here, because another device changed it.
    var wanted: [String: String] {
        guard on else { return [:] }
        var out: [String: String] = [:]
        for (k, x) in mine where !keeps(k) { if let v = values[k], v.text != x { out[k] = v.text } }
        return out
    }

    fileprivate mutating func due(but: [String] = []) { for (who, p) in pals where p.part == .takesPart && !but.contains(who) { pals[who]?.due = true } }
    /// What the circle has no value for yet starts with the one from here.
    fileprivate mutating func stamp(_ now: Int) { for (k, x) in mine where values[k] == nil && !keeps(k) { values[k] = Value(text: x, at: now) } }
}

extension ChatState {
    private(set) var circle: ChatCircle {
        get { sync ?? ChatCircle() }
        set { sync = newValue }
    }

    private func key(_ who: String) -> String? { people[who]?.card.s }
    /// Belongs to the circle and still shows the key it had then.
    private func knows(_ who: String) -> Bool { circle.on && circle.pals[who] != nil && circle.pals[who]?.s == key(who) }
    private func takesPart(_ who: String) -> Bool { knows(who) && circle.pals[who]?.part == .takesPart }

    /// Devices that want to have the same settings and wait for a yes or no here.
    var asking: [String] { circle.asks.filter { people[$0.key]?.gone == false && key($0.key) == $0.value.s }.keys.sorted() }

    /// Everybody else by name, and whether they take part.
    var circleRows: [(who: String, part: ChatCircle.Part)] {
        people.filter { !$0.value.gone }.keys.sorted { (title($0).lowercased(), $0) < (title($1).lowercased(), $1) }.map { ($0, knows($0) ? circle.pals[$0]!.part : .left) }
    }

    /// The one who made a group can change it, and a device with the same settings can ask it to.
    func canChange(_ id: String) -> Bool {
        guard id.hasPrefix(Self.group), let c = chats[id], !c.out else { return false }
        return c.owner == me || circle.groups && takesPart(c.owner) && circle.pals[c.owner]?.groups == true && others(id).contains(c.owner)
    }
    /// `who` may change the groups that were made here.
    func listens(to who: String) -> Bool { circle.groups && takesPart(who) }

    mutating func post(_ who: [String], _ content: ChatContent, quiet: Bool, now: Int) {
        var c = content
        c.t = now
        out = Array((out + who.map { Out(n: ChatClient.newId(), to: $0, content: c, quiet: quiet) }).suffix(ChatClient.maxOut))
    }

    /// What is set here right now. What differs from the last time was changed by the user.
    mutating func own(_ set: [String: String], skip: Set<String>, groups: Bool, now: Int) {
        var c = circle, moved = groups != c.groups
        c.skip = skip; c.groups = groups
        for (k, x) in set {
            let before = c.mine[k], old = c.values[k]
            c.mine[k] = x
            if c.on, !c.keeps(k), old == nil || x != before && x != old?.text { c.values[k] = .init(text: x, at: max(now, (old?.at ?? 0) + 1)); moved = true }
        }
        if moved { c.due() }
        circle = c
    }

    /// These values are set here now. They came through another PC and keep their time, so that two circles never argue.
    mutating func follow(_ set: [String: ChatCircle.Value]) {
        var c = circle, moved = false
        for (k, x) in set {
            c.mine[k] = x.text
            if c.on, !c.keeps(k), c.values[k].map({ $0 < x }) ?? true { c.values[k] = x; moved = true }
        }
        if moved { c.due() }
        circle = c
    }

    /// Everybody is asked. If somebody has asked here already, this is the yes.
    mutating func startSync(now: Int) {
        if circle.on { return }
        if let who = asking.first { return joinSync(who, now: now) }
        var c = circle
        c.on = true; c.since = now; c.last = now; c.values = [:]; c.pals = [:]; c.asks = [:]; c.wide = true
        c.stamp(now)
        circle = c
        for who in people.keys.sorted() { inviteSync(who) }
    }

    mutating func inviteSync(_ who: String) {
        guard circle.on, canWrite(who), let s = key(who) else { return }
        circle.pals[who] = .init(s: s)
        circle.due()
    }

    /// Yes to the offer of `who`, and with it to everybody who is in its circle.
    mutating func joinSync(_ who: String, now: Int) {
        guard let ask = circle.asks[who] else { return }
        var c = circle
        c.asks[who] = nil
        guard key(who) == ask.s else { circle = c; return }
        if !c.on { c.on = true; c.since = ask.offer.since; c.last = now; c.values = [:]; c.pals = [:]; c.wide = true }
        c.pals[who] = .init(s: ask.s)
        circle = c
        heard(who, ask.offer, now)
        settle(now)
        circle.stamp(now)
        circle.due()
    }

    /// Whether the settings beyond the messenger take part as well. What the others have already counts here too.
    mutating func widenSync(_ yes: Bool, now: Int) {
        guard circle.on else { return }
        circle.wide = yes
        if yes { circle.stamp(now); circle.due() }
    }

    /// The yes to the own PC that nobody has to give. Not after a no, and it is kept what was set here.
    mutating func trustSync(_ who: String, now: Int) {
        guard !circle.on, circle.off == 0, asking.contains(who) else { return }
        let was = circle.mine
        joinSync(who, now: now)
        circle.was = was
    }

    /// The user knows that `trustSync` agreed.
    mutating func seenSync() { circle.was = nil }

    mutating func refuseSync(_ who: String, now: Int) {
        if !circle.on { return stopSync(now: now) }
        guard circle.asks[who] != nil else { return }
        circle.asks[who] = nil
        no([who], now)
    }

    /// This phone goes its own way again. Everything stays as it is set right now.
    mutating func stopSync(now: Int) {
        let c = circle
        let them = Set(c.pals.filter { $0.value.part != .left }.keys).union(c.asks.keys).union(c.asks.values.flatMap(\.offer.members.keys)).sorted()
        unsent(them)
        no(them, now)
        circle = ChatCircle(off: now, mine: c.mine, skip: c.skip, groups: c.groups)
    }

    private mutating func no(_ who: [String], _ now: Int) { post(who.filter(canWrite), ChatContent(k: "sync", on: false), quiet: true, now: now) }

    /// It shows another key: it is asked and has to ask like a new device.
    mutating func forgetSync(_ who: String) { circle.pals[who] = nil; circle.asks[who] = nil }

    /// Paired once more this phone has another number, and the others have to hear of it.
    mutating func movedSync(_ id: String) { forgetSync(id); circle.due() }

    mutating func hearSync(_ who: String, _ c: ChatContent, now: Int) {
        guard c.on == true else {
            circle.asks[who] = nil
            if knows(who) { circle.pals[who]?.part = .left; circle.pals[who]?.due = false }
            return
        }
        if knows(who) { heard(who, .init(c), now); settle(now); return }
        guard let s = key(who), let at = c.t, ChatCircle.whole(at), at > circle.off, circle.asks[who] != nil || circle.asks.count < ChatCircle.maxPals else { return }
        circle.asks[who] = .init(s: s, offer: .init(c))
    }

    /// The answer for one device counts for all in its circle.
    private mutating func settle(_ now: Int) {
        while let who = asking.first(where: knows), let ask = circle.asks[who] {
            circle.asks[who] = nil
            heard(who, ask.offer, now)
        }
    }

    private mutating func heard(_ who: String, _ o: ChatCircle.Offer, _ now: Int) {
        var c = circle, moved = false
        guard let pal = c.pals[who] else { return }
        var due = !pal.told, lag = pal.lag
        if o.since < c.since { // an older circle: its values count
            c.since = o.since; c.values = o.values; moved = true
            c.stamp(now)
            due = due || c.values.count > o.values.count
        } else if o.since > c.since { due = true // it is new and takes over ours
        } else {
            for (k, x) in o.values.sorted(by: { $0.key < $1.key }) where c.values[k].map({ $0 < x }) ?? (c.values.count < ChatCircle.maxValues) { c.values[k] = x; moved = true }
            let newest = c.values.values.map(\.at).max() ?? 0
            if newest != lag ?? 0, c.values.contains(where: { k, x in o.values[k].map { $0 < x } ?? true }) { due = true; lag = newest }
        }
        c.pals[who] = .init(s: pal.s, part: .takesPart, due: due, told: pal.told, groups: o.groups, lag: lag)
        for (w, s) in o.members.sorted(by: { $0.key < $1.key }) where w != me {
            if c.pals[w].map({ $0.s != s && key(w) == s }) ?? (c.pals.count < ChatCircle.maxPals) { c.pals[w] = .init(s: s); moved = true }
        }
        if moved { c.due(but: o.to + [who]) }
        circle = c
    }

    /// Puts the letters of this round on their way.
    mutating func spread(now: Int) {
        guard circle.on, mayWrite else { return }
        if now - circle.last > days * ChatClient.day { circle.due() } // letters may have expired meanwhile
        if abs(now - circle.last) >= 3600 { circle.last = now }
        let c = circle
        let to = c.pals.filter { w, p in p.due && (p.part == .takesPart || p.part == .waits && !p.told) && knows(w) && canWrite(w) }.keys.sorted()
        if to.isEmpty { return }
        var members = c.pals.filter { w, p in p.part != .left && people[w]?.gone != true }.mapValues(\.s)
        members[me] = mine
        let letter = ChatContent(k: "sync", m: members, on: true, since: c.since, v: c.values.mapValues(\.text), w: c.values.mapValues(\.at), g: c.groups, to: to)
        unsent(to)
        for quiet in [true, false] { post(to.filter { (c.pals[$0]?.part == .takesPart) == quiet }, letter, quiet: quiet, now: now) } // only the question itself rings
        for w in to { circle.pals[w]?.due = false; circle.pals[w]?.told = true }
    }

    /// An older letter that has not left yet is not needed any more.
    private mutating func unsent(_ who: [String]) { out.removeAll { $0.content.k == "sync" && who.contains($0.to) } }
}
