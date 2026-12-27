import Foundation
import Observation

/// Somebody one can write to. `new`: the device shows another key than before, nothing goes there until the user agrees.
struct ChatPerson: Codable, Equatable, Sendable {
    var name: String, kind: String, card: ChatCard, checked = false, new: ChatCard? = nil, gone = false
    var canGet: Bool { !gone && new == nil }
}

/// One message. `secret` = covered until tapped, `burn` = seconds until it destroys itself once it is open, `end` = when that is.
/// `to` and `read` only for my own: whom it went to and who has read it.
struct ChatMsg: Codable, Equatable, Identifiable, Sendable {
    var id: String, from: String, t: Int, text: String, secret = false, burn = 0
    var open = false, end = 0, to: [String] = [], read: [String] = []
}

/// `members` (group only): the id of everybody in it with the key `s` they had. `out`: I am not in it any more.
struct ChatTalk: Codable, Equatable, Sendable {
    var name = "", owner = "", members: [String: String] = [:], rev = 0, out = false, unread = 0, burn = 0, msgs: [ChatMsg] = []
}

/// Everything this phone knows about the messenger of one PC, as it lies in the Keychain-sealed file.
struct ChatState: Codable, Equatable, Sendable {
    struct Key: Codable, Equatable, Sendable { var seed: String, t: Int }
    /// On its way out; `n` stays the same when it has to be sent again.
    struct Out: Codable, Equatable, Sendable { var n: String, to: String, content: ChatContent, quiet: Bool }
    struct Held: Codable, Equatable, Sendable { var from: String, letter: String }
    struct Early: Codable, Equatable, Sendable { var from: String, content: ChatContent }

    static let group = "g:"
    /// The program itself, among the devices that write.
    static let pc = "pc"
    var v = 1, seed: String, keys: [Key], told = 0, me = "", days = 30, mayWrite = true
    var people: [String: ChatPerson] = [:], chats: [String: ChatTalk] = [:]
    var out: [Out] = [], early: [Early] = [], held: [Held] = [], seen: [String: Int] = [:]
    /// Not there in a file from before v2.9.5; see `circle`.
    var sync: ChatCircle?

    init(now: Int) { seed = ChatLetters.newSeed(); keys = [Key(seed: ChatLetters.newSeed(), t: now)] }

    var mine: String { (try? ChatLetters.signPublic(seed)) ?? "" }
    func canWrite(_ who: String) -> Bool { people[who]?.canGet == true }
    /// Whom a message in this chat goes to.
    func others(_ id: String) -> [String] {
        guard id.hasPrefix(Self.group) else { return canWrite(id) ? [id] : [] }
        guard let chat = chats[id], !chat.out else { return [] }
        return chat.members.filter { $0.key != me && canWrite($0.key) && people[$0.key]?.card.s == $0.value }.keys.sorted()
    }
    func title(_ id: String) -> String { (id.hasPrefix(Self.group) ? chats[id]?.name : people[id]?.name) ?? "" }
    /// All chats and everybody one could write to, the newest talk first.
    var order: [String] {
        Set(chats.keys).union(people.filter { !$0.value.gone }.keys).map { ($0, chats[$0]?.msgs.last?.t ?? 0, title($0).lowercased()) }
            .sorted { ($1.1, $0.2, $0.0) < ($0.1, $1.2, $1.0) }.map(\.0)
    }
    var unread: Int { chats.values.reduce(0) { $0 + $1.unread } }
    /// The message has not left this phone yet.
    func waiting(_ msg: String) -> Bool { out.contains { $0.content.k == "text" && $0.content.i == msg } }
    /// When the next message destroys itself, 0 = none is burning.
    var nextBurn: Int { chats.values.flatMap { $0.msgs.map(\.end).filter { $0 > 0 } }.min() ?? 0 }
}

/// A letter that waits for this phone at the PC.
struct BoxLetter: Sendable { var q: Int, from: String, letter: String }

/// The way to the post office, the PC. Every call may fail: then it is tried again later.
@MainActor protocol ChatPost {
    func hello(_ card: ChatCard) async throws -> [String: Any]
    func people() async throws -> [String: Any]
    /// "" = taken, else why not
    func send(to: String, n: String, letter: String, quiet: Bool) async throws -> String
    func box() async throws -> [BoxLetter]
    func got(_ numbers: [Int]) async throws
}

/// A message that just came in, with the chat it belongs to.
struct NewMsg: Equatable, Sendable { var chat: String, msg: ChatMsg }

/// One device of the messenger: its keys, who it knows, its chats. The same rules as `chat_client.py` on the PC and `Chat.kt`
/// on Android. The PC only carries sealed letters; what a chat is called, who is in a group and what is written there are
/// known to the devices in it and to nobody else.
@MainActor @Observable
final class ChatClient {
    nonisolated static let day = 86400, maxText = 4000, maxName = 160, maxGroup = 17
    nonisolated static let burns = [0, 10, 60, 3600, 86400], keyChoices = [1, 7, 30]
    private static let maxEarly = 50, seenDays = 70
    nonisolated static let maxOut = 500

    private(set) var state: ChatState
    /// From the settings: say when a message was read, new letter key every so many days, delete after so many days (0 = never).
    @ObservationIgnored var receipts = true
    @ObservationIgnored var keyDays = 7
    @ObservationIgnored var keepDays = 0
    /// Agree to the settings of the own PC without a question, see `trustSync`.
    @ObservationIgnored var trusts = false
    @ObservationIgnored private let keep: (ChatState) throws -> Void
    @ObservationIgnored private let clock: () -> Int
    @ObservationIgnored private var busy: Task<[NewMsg], Error>?

    init(_ state: ChatState? = nil, clock: @escaping () -> Int = { Int(Date().timeIntervalSince1970) }, keep: @escaping (ChatState) throws -> Void = { _ in }) {
        self.clock = clock; self.keep = keep
        self.state = state.flatMap { $0.v == 1 && !$0.keys.isEmpty ? $0 : nil } ?? ChatState(now: clock())
    }

    private func user(_ work: (inout ChatState) -> Void) { work(&state); try? keep(state) }

    // MARK: - what the user does

    /// The user agrees to the new key of a device. It counts as not compared again.
    func accept(_ who: String) {
        guard let card = state.people[who]?.new else { return }
        user { s in
            s.people[who]?.card = card; s.people[who]?.new = nil; s.people[who]?.checked = false
            for (id, c) in s.chats where c.owner == s.me && c.members[who] != nil { s.chats[id]?.members[who] = card.s }
            s.forgetSync(who)
        }
    }

    /// The user has compared the numbers.
    func check(_ who: String, _ yes: Bool = true) { user { $0.people[who]?.checked = yes } }
    func number(_ who: String) -> String { state.people[who].map { ChatLetters.number(state.mine, ($0.new ?? $0.card).s) } ?? "" }

    @discardableResult
    func write(_ id: String, _ text: String, secret: Bool = false, burn: Int = 0) -> Bool {
        let clean = Self.clean(text), to = state.others(id), now = clock()
        guard !clean.isEmpty, !to.isEmpty else { return false }
        let b = Self.burns.contains(burn) ? burn : 0
        let m = ChatMsg(id: Self.newId(), from: state.me, t: now, text: clean, secret: secret, burn: b, open: true, end: b > 0 ? now + b : 0, to: to)
        user { s in
            s.chats[id, default: ChatTalk()].msgs.append(m)
            post(&s, to, ChatContent(k: "text", c: Self.room(id), i: m.id, x: clean, sec: secret, burn: b), quiet: false)
        }
        return true
    }

    /// The chat is on the screen.
    func read(_ id: String) {
        guard let chat = state.chats[id] else { return }
        let fresh = chat.msgs.filter { $0.from != state.me && !$0.open && !$0.secret }
        guard chat.unread > 0 || !fresh.isEmpty else { return }
        user { s in
            s.chats[id]?.unread = 0
            for m in fresh { open(&s, id, m.id) }
            sayRead(&s, id, fresh)
        }
    }

    /// A secret message was tapped: only now it counts as read and its fuse burns.
    func uncover(_ id: String, _ msg: String) {
        guard let m = state.chats[id]?.msgs.first(where: { $0.id == msg && !$0.open }) else { return }
        user { s in open(&s, id, msg); sayRead(&s, id, [m]) }
    }

    /// Deletes a message here; one of my own at the others too.
    func takeBack(_ id: String, _ msg: String) {
        guard let m = state.chats[id]?.msgs.first(where: { $0.id == msg }) else { return }
        user { s in
            s.chats[id]?.msgs.removeAll { $0.id == msg }
            s.out.removeAll { $0.content.i == msg }
            if m.from == s.me { post(&s, m.to.filter(s.canWrite), ChatContent(k: "del", c: Self.room(id), ids: [msg]), quiet: true) }
        }
    }

    /// Deletes a chat on this phone only. A group is left.
    func forget(_ id: String) {
        guard let chat = state.chats[id] else { return }
        user { s in
            if id.hasPrefix(ChatState.group), !chat.out { post(&s, s.others(id), ChatContent(k: "leave", c: id), quiet: true) }
            s.chats[id] = nil
        }
    }

    /// Everything written and read, on this phone.
    func wipe() {
        user { s in
            for id in s.chats.keys { if id.hasPrefix(ChatState.group) { s.chats[id]?.msgs = []; s.chats[id]?.unread = 0 } else { s.chats[id] = nil } }
        }
    }

    /// With `id` = "" a new group. The one who made a group changes it, a device with the same settings asks it to.
    /// Newcomers do not see what was written before.
    @discardableResult
    func setGroup(_ id: String, _ name: String, _ members: [String]) -> String {
        if let chat = state.chats[id], chat.owner != state.me, state.canChange(id) {
            let label = Self.clean(name, Self.maxName)
            guard !label.isEmpty else { return "" }
            let hidden = chat.members.keys.filter { $0 != state.me && !state.canWrite($0) } // nobody could choose them here
            let ids = Array(Set(members).union(hidden).sorted().prefix(Self.maxGroup))
            user { post(&$0, [chat.owner], ChatContent(k: "gset", c: id, ids: ids, name: label), quiet: true) }
            return id
        }
        let label = Self.clean(name, Self.maxName), who = Array(Set(members).filter { state.canWrite($0) }.sorted().prefix(Self.maxGroup - 1)), old = state.chats[id]
        guard !label.isEmpty, !state.me.isEmpty, id.isEmpty ? !who.isEmpty : (old != nil && old?.owner == state.me && old?.out == false) else { return "" }
        let cid = id.isEmpty ? ChatState.group + Self.newId() : id
        user { s in
            let to = Set(s.others(cid)).union(who).sorted()
            var chat = s.chats[cid] ?? ChatTalk()
            chat.name = label; chat.owner = s.me; chat.rev += 1
            chat.members = [s.me: s.mine]
            for w in who { chat.members[w] = s.people[w]?.card.s }
            s.chats[cid] = chat
            post(&s, to, ChatContent(k: "group", c: cid, name: label, m: chat.members, rev: chat.rev), quiet: true)
        }
        return cid
    }

    // MARK: - the same settings on every device

    /// What is set here; `skip` and, without `groups`, the groups stay this phone's own. Written down only when it is new.
    func own(_ set: [String: String], skip: Set<String>, groups: Bool) {
        var s = state
        s.own(set, skip: skip, groups: groups, now: clock())
        if s.circle != state.circle { user { $0 = s } }
    }
    func follow(_ set: [String: ChatCircle.Value]) { user { $0.follow(set) } }
    func startSync() { let now = clock(); user { $0.startSync(now: now) } }
    func stopSync() { let now = clock(); user { $0.stopSync(now: now) } }
    func joinSync(_ who: String) { let now = clock(); user { $0.joinSync(who, now: now) } }
    func refuseSync(_ who: String) { let now = clock(); user { $0.refuseSync(who, now: now) } }
    func widenSync(_ yes: Bool) { let now = clock(); user { $0.widenSync(yes, now: now) } }
    func seenSync() { user { $0.seenSync() } }
    func inviteSync(_ who: String) { user { $0.inviteSync(who) } }

    /// Burnt and old messages go.
    func tidy() {
        let now = clock()
        func gone(_ m: ChatMsg) -> Bool { m.end > 0 && m.end <= now || keepDays > 0 && now - m.t > keepDays * Self.day }
        guard state.chats.values.contains(where: { $0.msgs.contains(where: gone) }) else { return }
        user { s in
            for (id, c) in s.chats where c.msgs.contains(where: gone) {
                let left = c.msgs.filter { !gone($0) }
                s.chats[id]?.msgs = left
                s.chats[id]?.unread = min(c.unread, left.filter { !$0.open }.count)
            }
        }
    }

    // MARK: - small helpers

    private static func room(_ id: String) -> String { id.hasPrefix(ChatState.group) ? id : "" }
    private func open(_ s: inout ChatState, _ id: String, _ msg: String) {
        guard let i = s.chats[id]?.msgs.firstIndex(where: { $0.id == msg }) else { return }
        s.chats[id]!.msgs[i].open = true
        if s.chats[id]!.msgs[i].burn > 0 { s.chats[id]!.msgs[i].end = clock() + s.chats[id]!.msgs[i].burn }
    }
    private func post(_ s: inout ChatState, _ who: [String], _ content: ChatContent, quiet: Bool) { s.post(who, content, quiet: quiet, now: clock()) }
    private func sayRead(_ s: inout ChatState, _ id: String, _ seen: [ChatMsg]) {
        guard receipts else { return }
        for (who, all) in Dictionary(grouping: seen, by: \.from) where s.canWrite(who) {
            for i in stride(from: 0, to: all.count, by: 100) { post(&s, [who], ChatContent(k: "read", c: Self.room(id), ids: all[i..<min(i + 100, all.count)].map(\.id)), quiet: true) }
        }
    }

    nonisolated static func newId() -> String { (0..<8).map { _ in let b = UInt8.random(in: 0...255); return (b < 16 ? "0" : "") + String(b, radix: 16) }.joined() }
    private static func isId(_ s: some StringProtocol) -> Bool { s.utf8.count == 16 && s.utf8.allSatisfy { (48...57).contains($0) || (97...102).contains($0) } }

    /// Without control characters, cut to `limit` bytes of UTF-8 between two characters.
    static func clean(_ text: String, _ limit: Int = maxText) -> String {
        var scalars = String.UnicodeScalarView()
        scalars.append(contentsOf: text.unicodeScalars.filter { $0.value >= 32 && $0.value != 127 || $0 == "\n" || $0 == "\t" })
        let out = String(scalars).trimmingCharacters(in: .whitespacesAndNewlines)
        var bytes = 0
        let cut = out.unicodeScalars.prefix { bytes += UTF8.width($0); return bytes <= limit }
        return String(String.UnicodeScalarView(cut))
    }

    // MARK: - one round

    /// Brings and fetches everything and returns what is new. Only one round at a time; who comes later waits for its own.
    func sync(_ post: some ChatPost) async throws -> [NewMsg] {
        while let busy { _ = try? await busy.value }
        let task = Task { try await self.round(post) }
        busy = task
        defer { busy = nil }
        return try await task.value
    }

    /// A letter is thrown away at the PC only once it is saved here.
    private func round(_ post: some ChatPost) async throws -> [NewMsg] {
        turnKeys()
        let key = state.keys[0]
        if state.told != key.t { try keep(state) } // the new private key has to be kept before anybody writes to it
        let card = try ChatLetters.makeCard(state.seed, key.seed, key.t)
        var answer = state.told == key.t ? try await post.people() : try await post.hello(card)
        let mine = answer["card"] as? [String: Any]
        if mine?["s"] as? String != card.s || mine?["t"] as? Int != card.t { answer = try await post.hello(card) } // the PC lost it, or has somebody else's
        state.told = key.t
        learn(answer)
        let news = try await fetch(post)
        if trusts { state.trustSync(ChatState.pc, now: clock()) }
        state.spread(now: clock())
        try await bring(post)
        tidy()
        let now = clock(), used = Set(state.chats.keys).union(state.chats.values.flatMap(\.members.keys))
        state.seen = state.seen.filter { now - $0.value < Self.seenDays * Self.day }
        state.people = state.people.filter { !$0.value.gone || used.contains($0.key) }
        try keep(state)
        return news
    }

    private func fetch(_ post: some ChatPost) async throws -> [NewMsg] {
        let held = state.held
        state.held = []
        var news = held.compactMap { open($0.from, $0.letter) }
        for _ in 0..<50 {
            let letters = try await post.box()
            if letters.isEmpty { break }
            news += letters.compactMap { open($0.from, $0.letter) }
            let early = state.early.suffix(Self.maxEarly)
            state.early = []
            news += early.filter { state.people[$0.from] != nil }.compactMap { put($0.from, $0.content) }
            try keep(state)
            try await post.got(letters.map(\.q))
        }
        return news
    }

    private func bring(_ post: some ChatPost) async throws {
        for o in state.out {
            let p = state.people[o.to]
            if let p, p.new != nil, !p.gone { continue } // waits until the user agrees to the new key
            guard state.out.contains(where: { $0.n == o.n }) else { continue } // taken back meanwhile
            var refused = "unknown"
            if let p, !p.gone {
                if let letter = try? ChatLetters.seal(state.seed, to: p.card, o.content) { refused = try await post.send(to: o.to, n: o.n, letter: letter, quiet: o.quiet) } else { refused = "letter" }
            }
            if refused == "full" { continue } // its box is full: later
            state.out.removeAll { $0.n == o.n }
            // Not taken, now or later. A message without any reader is a failed one.
            if !refused.isEmpty, o.content.k == "text" {
                for id in state.chats.keys { if let i = state.chats[id]?.msgs.firstIndex(where: { $0.id == o.content.i }) { state.chats[id]?.msgs[i].to.removeAll { $0 == o.to } } }
            }
        }
    }

    /// A new letter key every `keyDays`; an old one goes when no letter for it can be waiting any more.
    private func turnKeys() {
        let now = clock()
        var all = state.keys
        if now - all[0].t >= keyDays * Self.day { all.insert(.init(seed: ChatLetters.newSeed(), t: now), at: 0) }
        state.keys = all.enumerated().filter { i, _ in i == 0 || now - all[i - 1].t < (state.days + 1) * Self.day }.map(\.element)
    }

    /// Paired once more the PC knows this phone under a new number. Own messages stay own ones; the groups only know the old number.
    private func moved(_ id: String) {
        let old = state.me
        guard !old.isEmpty, old != id else { return }
        for (room, c) in state.chats {
            state.chats[room]?.out = c.out || room.hasPrefix(ChatState.group)
            for i in c.msgs.indices where c.msgs[i].from == old { state.chats[room]?.msgs[i].from = id }
        }
        state.movedSync(id)
    }

    private func learn(_ answer: [String: Any]) {
        let me = answer["me"] as? String ?? ""
        moved(me)
        state.me = me
        state.days = min(30, max(1, answer["days"] as? Int ?? 30))
        state.mayWrite = answer["write"] as? Bool ?? true
        var there = Set<String>()
        for row in answer["people"] as? [[String: Any]] ?? [] {
            guard let who = row["id"] as? String, !who.isEmpty, who != me else { continue }
            there.insert(who)
            let name = Self.clean(row["name"] as? String ?? "", Self.maxName)
            state.people[who]?.name = name
            state.people[who]?.gone = false
            guard let card = try? ChatCard(checking: row["card"]) else { continue } // has not opened its messenger yet
            if let old = state.people[who] {
                if card.s != old.card.s { state.people[who]?.new = card; continue }
                state.people[who]?.new = nil
                if card.t > old.card.t { state.people[who]?.card = card } // never back to an older key
            } else {
                state.people[who] = ChatPerson(name: name, kind: row["kind"] as? String ?? "phone", card: card)
            }
        }
        for who in state.people.keys where !there.contains(who) { state.people[who]?.gone = true }
        let people = state.people // read before: `state` may not be read while it changes
        state.out.removeAll { people[$0.to]?.gone ?? true }
    }

    // MARK: - letters that came in

    private func open(_ who: String, _ letter: String) -> NewMsg? {
        guard let p = state.people[who], !p.gone else { return nil }
        if p.new != nil { state.held = Array((state.held + [.init(from: who, letter: letter)]).suffix(Self.maxEarly)); return nil } // the user has to agree first
        guard let content = try? ChatLetters.unseal(state.seed, state.keys.map(\.seed), from: p.card.s, letter) else { return nil }
        return put(who, content)
    }

    private func put(_ who: String, _ c: ChatContent) -> NewMsg? {
        guard let s = state.people[who]?.card.s else { return nil }
        let room = c.c ?? ""
        if c.k == "group" { group(who, s, room, c); return nil }
        if c.k == "sync" { state.hearSync(who, c, now: clock()); return nil }
        if !room.isEmpty {
            guard room.hasPrefix(ChatState.group), let chat = state.chats[room] else { state.early.append(.init(from: who, content: c)); return nil } // before its group
            if chat.out || chat.members[who] != s { return nil } // not a member (any more)
        }
        let at = room.isEmpty ? who : room, ids = Set(c.ids ?? [])
        if c.k == "text" {
            let id = c.i ?? "", text = Self.clean(c.x ?? ""), now = clock()
            guard Self.isId(id), !text.isEmpty, state.seen[id] == nil else { return nil }
            let m = ChatMsg(id: id, from: who, t: min(now, max(c.t ?? now, now - 40 * Self.day)), text: text, secret: c.sec ?? false, burn: Self.burns.contains(c.burn ?? 0) ? c.burn ?? 0 : 0)
            state.seen[id] = now
            state.chats[at, default: ChatTalk()].msgs.append(m)
            state.chats[at]!.unread += 1
            return NewMsg(chat: at, msg: m)
        }
        guard var chat = state.chats[at] else { return nil }
        if c.k == "gset" { // a device with the same settings changes a group of mine
            if !room.isEmpty, chat.owner == state.me, state.listens(to: who) { setGroup(room, c.name ?? "", [who] + ids) }
            return nil
        }
        switch c.k {
        case "read": for i in chat.msgs.indices where ids.contains(chat.msgs[i].id) && chat.msgs[i].from == state.me && chat.msgs[i].to.contains(who) && !chat.msgs[i].read.contains(who) { chat.msgs[i].read.append(who) }
        case "del": // only what the sender wrote
            let gone = chat.msgs.filter { ids.contains($0.id) && $0.from == who }
            chat.msgs.removeAll { m in gone.contains { $0.id == m.id } }
            chat.unread = max(0, chat.unread - gone.filter { !$0.open }.count)
        case "leave" where !room.isEmpty: if who == chat.owner { chat.out = true } else { chat.members[who] = nil }
        default: return nil
        }
        state.chats[at] = chat
        return nil
    }

    private func group(_ who: String, _ s: String, _ id: String, _ c: ChatContent) {
        let name = Self.clean(c.name ?? "", Self.maxName)
        guard id.hasPrefix(ChatState.group), Self.isId(id.dropFirst(2)), let all = c.m, let rev = c.rev, !name.isEmpty, (1...Self.maxGroup).contains(all.count), all[who] == s else { return }
        let inside = all[state.me] == state.mine
        if let old = state.chats[id] { if old.owner != who || rev <= old.rev { return } } else if !inside { return }
        var chat = state.chats[id] ?? ChatTalk()
        chat.owner = who; chat.rev = rev; chat.name = name; chat.out = !inside; chat.members = all
        state.chats[id] = chat
    }
}
