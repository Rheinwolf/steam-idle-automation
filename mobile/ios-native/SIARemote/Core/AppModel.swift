import CFNetwork
import Foundation
import Observation
import SwiftUI

enum Conn { case connecting, online, offline, auth, locked, tooNew, cert, out }

/// Everything the screens show, in one place (the "brain" behind the buttons).
@MainActor @Observable
final class AppModel {
    var pcs: [PC] = []
    var prefs = AppPrefs()
    var loaded = false
    var showHidden = false

    // the open PC
    /// With the demo in front, everything outside the app is about the demo too: notifications, widgets and Shortcuts.
    var openId: String? { didSet { seeDemo() } }
    func seeDemo() { store.demo(openId == Demo.id) }
    var status: Status?
    var ping: Ping?
    var push: PushInfo?
    var conn: Conn = .connecting
    /// Why the letter box did not help either (v2.1.6), "" = not asked.
    var roadError = ""
    let terminal = Terminal()
    @ObservationIgnored private var termFor: TermWish?
    /// Statistics and rank; loaded when a card needs them and kept while the PC is open.
    var details: Details?
    /// Where a widget, a Shortcut or a tap on the Live Activity wants to go.
    var wanted: Route?
    private var fails = 0

    /// The report about an outage, opened again by hand (v2.5.1).
    private var again: NetReport?
    /// What lies over the app right now: a finished report comes up by itself exactly once.
    var board: NetReport? {
        if let again { return again }
        guard let id = openId, let net = status?.net, net.board, let r = net.report, r.done, prefs.netSeen[id] != r.id, !isRead(r) else { return nil }
        return r
    }
    func showBoard(_ r: NetReport) { again = r }
    func isRead(_ r: NetReport) -> Bool { openId.map { prefs.netRead[$0] == r.id } ?? false }
    /// Gone from the first page, here at once and on the PC as soon as it hears of it (v2.8.5).
    func markRead(_ r: NetReport) {
        guard let pc = current else { return }
        again = nil
        var p = prefs; p.netRead[pc.id] = r.id; p.netSeen[pc.id] = r.id; setPrefs(p)
        Haptics.success(prefs)
        if ping?.canNet == true { Task { try? await api(pc).readNet(r.id) } }
    }
    func closeBoard() {
        guard let id = openId, let r = board else { return }
        again = nil
        var p = prefs; p.netSeen[id] = r.id; setPrefs(p)
    }

    /// A goal of the last two weeks whose picture was not looked at yet (v3.0.7).
    var freshGoal: Reached? { details?.party?.fresh(seen: openId.flatMap { prefs.partySeen[$0] } ?? 0) }
    func sawParty() {
        guard let id = openId, let goal = details?.party?.newest, goal.at > (prefs.partySeen[id] ?? 0) else { return }
        var p = prefs; p.partySeen[id] = goal.at; setPrefs(p)
    }

    // lists
    var list: GameList = .playtime
    var filter = "all"
    var query = ""
    var items: [Game] = []
    var total = 0
    var listLoading = false
    /// The last page did not come, or nothing was on it: the list does not ask again by itself.
    var listFailed = false
    private var listToken = 0
    private var queryTask: Task<Void, Never>?
    private var placed = false // the first list of this PC got its filter

    // ping (v2.2.6)
    var pings = PingLog()
    /// What the PC wrote down (v2.3.3), nil = not loaded.
    var pingHistory: PingHistory?
    /// Measurements the PC does not know yet, at most what fits into one call.
    @ObservationIgnored private var unsentPings: [JSON] = []
    /// Since when a round trip is on its way, nil = none.
    var pingSince: Date?

    /// Short message for a toast at the bottom (nil = none).
    var toast: String?
    private var toastTask: Task<Void, Never>?

    // pairing
    var pairBusy = false
    var pairError = ""
    var pairConfirmFp = ""
    var pairConfirmTarget: PairTarget?

    // messenger (v2.5.8)
    private(set) var chat: ChatClient?
    private(set) var chatError = ""
    /// It is on the screen: look for letters often.
    var chatting = false
    /// PC and chat that lie open in front of the user: no notification for those.
    static var looking = ""
    /// What was typed and not sent, only in memory.
    @ObservationIgnored var drafts: [String: String] = [:]

    private let store = Store.shared
    /// v3.6.9: "" = the language of the phone. Every page is built anew with it.
    var dialect = L10n.dialect { didSet { L10n.dialect = dialect; WidgetDesk.share(store) } }
    /// For Shortcuts and tapped notifications, which arrive from outside the views.
    static weak var running: AppModel?

    var current: PC? { pcs.first { $0.id == openId } }
    var shownPCs: [PC] { showHidden ? pcs : pcs.filter { !prefs.hidden.contains($0.id) } }
    var hiddenCount: Int { pcs.filter { prefs.hidden.contains($0.id) }.count }

    func start() {
        guard !loaded else { return }
        AppModel.running = self
        pcs = store.loadPCs()
        prefs = store.loadPrefs()
        loaded = true
        if pcs.contains(where: { $0.notify }) { watch() }
        openStart()
    }

    /// Shows the PC of the start screen at once, so the overview does not flash up before it.
    private func openStart() {
        guard let id = prefs.startPC(pcs.map(\.id)) else { return }
        openId = id
        Task { await open(id) }
    }

    /// The name of a PC; the same PC paired under two addresses also gets its address.
    func label(_ pc: PC) -> String { pcs.filter { $0.name == pc.name }.count > 1 ? "\(pc.name) (\(pc.host))" : pc.name }

    /// How the open PC is reached right now, nil while it does not answer.
    var reach: Reach? {
        guard conn == .online, let pc = current, pc.id != Demo.id else { return nil }
        return Roads.shared.last(pc).map { Reach.of(pc.host, far: $0) }
    }

    func setPrefs(_ new: AppPrefs) {
        let p = ChatVault.shared.fresh.map { new.sharing($0, since: prefs) } ?? new // another device may have changed something just now
        ChatVault.shared.fresh = nil
        if p.shared != prefs.shared || p.kept != prefs.kept || p.chatSyncWhat != prefs.chatSyncWhat { Task { await syncChat() } }
        if p.liveActivity != prefs.liveActivity { LiveKeeper.reset() }
        prefs = p
        Roads.shared.mode = p.road
        Live.mode = p.realtime
        store.savePrefs(p)
        ChatVault.shared.tune(p)
        pushLater()
    }
    /// The PC sends the pushes, so it has to know what this phone wants.
    private func pushLater() {
        pushSoon?.cancel()
        pushSoon = Task { try? await Task.sleep(for: .seconds(2)); if !Task.isCancelled { await ApplePush.sync(); await settle() } }
    }
    @ObservationIgnored private var pushSoon: Task<Void, Never>?

    private func api(_ pc: PC) -> API {
        API(pc: pc) { [weak self] work in
            Store.shared.update(pc.id, work)
            Task { @MainActor in self?.wakeUp() }
        }
    }

    // MARK: - open PC

    func open(_ id: String) async {
        guard pcs.contains(where: { $0.id == id }) else { return }
        openId = id
        if prefs.lastOpen != id { var p = prefs; p.lastOpen = id; setPrefs(p) }
        chat = try? ChatVault.shared.chat(id); chatError = ""; drafts = [:]
        pings = PingLog(); pingHistory = nil; unsentPings = []; again = nil; netBook = nil; told = nil; status = nil; ping = nil; push = nil; details = nil; fleet = nil; fleetError = ""; optionMenu = nil; optionPages = [:]; optionHits = nil; optionError = ""; setting = [:]; optionDrafts = [:]; terminal.reset(); conn = .connecting; roadError = ""; fails = 0
        list = .playtime; filter = "all"; query = ""; items = []; total = 0; placed = false
        newsTask?.cancel(); news = nil; newsAsk = NewsAsk(); newsShown = nil
        dropBasket(); buyGoal = ""; buyOrder = ""
        await refresh()
        await loadPing()
    }

    func close() { openId = nil }

    /// Opens the built-in demo PC (Core/Demo.swift). It stays in the list until it is removed there.
    func openDemo() async {
        if !pcs.contains(where: { $0.id == Demo.id }) { pcs = store.change { $0.append(Demo.pc()) } }
        await open(Demo.id)
    }

    /// A link from a widget, the Live Activity or a Shortcut: `steamidle://playtime`, `steamidle://game/440`.
    func follow(_ url: URL) {
        guard let route = Route(url: url) else { return start(url) }
        // a notification of the messenger says which PC it came from
        let from = URLComponents(url: url, resolvingAgainstBaseURL: false)?.queryItems?.first { $0.name == "pc" }?.value
        if let from, from != openId, pcs.contains(where: { $0.id == from }) { wanted = route; Task { await open(from) }; return }
        wanted = route
        if openId == nil, let id = pcs.first(where: { $0.id == prefs.lastOpen })?.id ?? pcs.first?.id { Task { await open(id) } }
    }

    /// `steamidle://home?pc=…`: a widget only wants its PC in front.
    private func start(_ url: URL) {
        guard url.scheme == "steamidle", url.host() == "home",
              let id = URLComponents(url: url, resolvingAgainstBaseURL: false)?.queryItems?.first(where: { $0.name == "pc" })?.value,
              id != openId, pcs.contains(where: { $0.id == id }) else { return }
        Task { await open(id) }
    }

    private func loadPing() async {
        guard let pc = current else { return }
        do { ping = try await api(pc).ping(); Task { await loadDetails(); await settle() } } catch ApiError.tooNew { conn = .tooNew } catch {}
    }

    /// The app was in the background: the check there may have learned something meanwhile.
    func wakeUp() { if loaded { pcs = store.loadPCs() } }

    /// Whenever the PC answers: does this phone have its own key, and is the way on the road still the same?
    private func settle() async {
        guard !settling, let pc = current, let p = ping, let s = status else { return }
        settling = true
        defer { settling = false }
        do { try await api(pc).settle(p, s) } catch ApiError.signedOut { out() } catch {} // next time
        if store.loadPCs().first(where: { $0.id == pc.id })?.relay != pc.relay { await ApplePush.sync() }
    }
    @ObservationIgnored private var settling = false

    private func out() { status = nil; conn = .out }

    // MARK: - the other phones, for an admin phone (v2.5.7)

    /// nil = not loaded
    var fleet: Fleet?
    var fleetError = ""

    func loadFleet() async {
        guard let pc = current else { return }
        do {
            let got = try await api(pc).phones()
            if openId == pc.id { fleet = got; fleetError = "" }
        } catch {
            guard openId == pc.id else { return }
            fleetError = Self.reason(error)
            if case ApiError.signedOut = error { out() }
        }
    }

    func manage(_ what: String, _ phone: Paired, _ more: JSON = [:]) async {
        guard let pc = current else { return }
        do {
            try await api(pc).manage(what, phone.id, more)
            if what == "remove" && phone.id != "shared" { show(t("fleet_removed", phone.name)) }
            Haptics.success(prefs)
        } catch {
            show(Self.reason(error)); Haptics.error(prefs)
        }
        await loadFleet()
    }

    /// Lets another phone in (v2.8.8).
    func invite(role: String, minutes: Int, count: Int) async {
        await inviting { self.fleet?.invite = try await $0.invite(role: role, minutes: minutes, count: count) }
    }

    func endInvite() async { await inviting { try await $0.manage("invite_end") } }

    // MARK: - the settings of the program (v2.9.8)

    var optionMenu: OptionMenu?
    var optionPages: [String: OptionPage] = [:]
    var optionHits: OptionHits?
    var optionError = ""
    /// What is on its way to the PC: shown at once, because the answer takes a moment through the mailbox.
    var setting: [String: OptionValue] = [:]
    /// v3.1.6: changed here, but not saved yet. The PC knows nothing of it before "Save".
    var optionDrafts: [String: OptionValue] = [:]
    @ObservationIgnored private var searched = ""
    /// The change before this one: they go out one after another, so that an older answer never comes last.
    @ObservationIgnored private var lastChange: Task<Void, Never>?
    /// Changes when this phone gets other rights: then the PC shows it other settings.
    var rights: String { "\(openId ?? "") \(status?.me?.id ?? "") \(status?.me?.role ?? "")" }

    /// true = no answer came through, so it is worth another try. A "no" of the PC stays one.
    private func options(_ work: (API) async throws -> Void) async -> Bool {
        guard let pc = current else { return false }
        do {
            try await work(api(pc))
            if openId == pc.id { optionError = "" }
            return false
        } catch {
            guard openId == pc.id, !Task.isCancelled else { return false }
            optionError = Self.reason(error)
            if case ApiError.signedOut = error { out() }
            return (error as? ApiError)?.passes ?? true
        }
    }

    /// v3.3.9: a page that says "trying again" does so, as long as it is open: after 3 seconds, then less and less often.
    static func untilAnswered(first: Double = 3, most: Double = 30, _ load: () async -> Bool) async {
        var wait = first
        while await load() {
            try? await Task.sleep(for: .seconds(wait))
            if Task.isCancelled { return }
            wait = min(wait * 2, most)
        }
    }
    func openOptionMenu() async { await Self.untilAnswered { await loadOptionMenu() } }
    func openOptions(_ key: String) async { await Self.untilAnswered { await loadOptions(key) } }

    @discardableResult func loadOptionMenu() async -> Bool { let id = openId; return await options { let got = try await $0.optionMenu(); if openId == id { optionMenu = got } } }
    @discardableResult func loadOptions(_ key: String) async -> Bool {
        let id = openId
        return await options { api in
            let waiting = optionDrafts
            var page: OptionPage?, open: [String] = []
            if !waiting.isEmpty {
                do {
                    let j = try await api.sendOptions(waiting, key, save: false)
                    page = OptionPage(j); open = j["open"] as? [String] ?? []
                } catch ApiError.server(let code, _) where code < 500 {} // the PC would not take them any more
            }
            if page == nil { page = try await api.optionPage(key) }
            guard openId == id else { return }
            optionPages[key] = page
            optionDrafts = Self.still(optionDrafts, sent: waiting, open: open)
        }
    }

    /// What waits after an answer: what the PC still calls open, and what was changed here in the meantime.
    nonisolated static func still(_ now: [String: OptionValue], sent: [String: OptionValue], open: [String]) -> [String: OptionValue] {
        now.filter { open.contains($0.key) || sent[$0.key] != $0.value }
    }

    /// What waits for "Save" once `key` is changed as well. Who picks another new plan starts from its beginning: what was changed in
    /// the new plan before it belongs to a plan that never came to be.
    nonisolated static func waiting(_ now: [String: OptionValue], _ key: String, _ value: OptionValue) -> [String: OptionValue] {
        var out = now
        if key == "plan_active", now[key]?.text.hasPrefix("new:") == true { out = out.filter { !$0.key.hasPrefix("plan.") } }
        out[key] = value
        return out
    }

    /// An empty search shows the menu again.
    func findOptions(_ words: String) async {
        let id = openId, words = words.trimmingCharacters(in: .whitespacesAndNewlines)
        searched = words
        if words.isEmpty { optionHits = nil; optionError = ""; return }
        _ = await options { let got = try await $0.findOptions(words); if openId == id && !Task.isCancelled { optionHits = got } }
    }

    /// Presses a button of the PC's settings page (v3.1.5). What comes back is something for the person.
    func pressOption(_ key: String) async -> String {
        guard let pc = current else { return "" }
        do {
            let j = try await api(pc).pressOption(key)
            guard openId == pc.id else { return "" }
            if j["sections"] != nil { let page = OptionPage(j); optionPages[page.key] = page }
            Haptics.success(prefs)
            return J.s(j["message"])
        } catch {
            guard openId == pc.id else { return "" }
            Haptics.error(prefs)
            if case ApiError.signedOut = error { out() }
            return Self.reason(error)
        }
    }

    /// The page of an option that waits for the Save button, nil for all others.
    private func waitsOn(_ key: String) -> String? {
        func has(_ all: [PcOption]) -> Bool { all.contains { $0.key == key && $0.save } }
        if let page = optionPages.values.first(where: { has($0.parts.flatMap(\.options)) }) { return page.key }
        return optionHits?.groups.first { has($0.options) }?.id
    }

    /// One after another, like the single changes.
    private func inTurn(_ work: @escaping @MainActor () async -> String) async -> String {
        let before = lastChange
        let mine = Task { () -> String in await before?.value; return await work() }
        lastChange = Task { _ = await mine.value }
        return await mine.value
    }

    /// Keeps the change here, and shows what the page would look like with it: other options appear or go.
    private func draft(_ group: String, _ key: String, _ value: OptionValue) async -> String {
        guard let pc = current else { return "" }
        optionDrafts = Self.waiting(optionDrafts, key, value)
        return await inTurn { [self] in
            let sent = optionDrafts
            guard openId == pc.id, sent[key] == value else { return "" } // changed again meanwhile: that one asks
            do {
                let j = try await api(pc).sendOptions(sent, group, save: false)
                guard openId == pc.id else { return "" }
                let page = OptionPage(j)
                optionPages[page.key] = page
                optionHits?.take(page)
                optionDrafts = Self.still(optionDrafts, sent: sent, open: j["open"] as? [String] ?? [])
                return ""
            } catch {
                guard openId == pc.id else { return "" }
                Haptics.error(prefs)
                if case ApiError.server(let code, _) = error, code < 500, optionDrafts[key] == value { optionDrafts[key] = nil } // the PC would not take it
                if case ApiError.signedOut = error { out() }
                return Self.reason(error)
            }
        }
    }

    /// The Save button (v3.1.6): all changes in one go. The PC then stops the games and begins again once.
    func saveOptions(_ group: String) async -> String {
        guard let pc = current else { return "" }
        let said = await inTurn { [self] in
            let sent = optionDrafts
            guard openId == pc.id, !sent.isEmpty else { return "" }
            do {
                let j = try await api(pc).sendOptions(sent, group, save: true)
                guard openId == pc.id else { return "" }
                let page = OptionPage(j)
                optionPages[page.key] = page
                optionDrafts = Self.still(optionDrafts, sent: sent, open: j["open"] as? [String] ?? [])
                Haptics.success(prefs)
                return J.s(j["message"])
            } catch {
                guard openId == pc.id else { return "" }
                Haptics.error(prefs)
                if case ApiError.signedOut = error { out() }
                return Self.reason(error)
            }
        }
        if !searched.isEmpty { await findOptions(searched) }
        return said
    }

    func dropOptions(_ group: String) async {
        optionDrafts = [:]
        if !group.isEmpty { await loadOptions(group) }
        if !searched.isEmpty { await findOptions(searched) }
    }

    /// Changes one setting on the PC. `ask` is a question that the PC wants answered first, `say` something for the person.
    func setOption(_ key: String, _ value: OptionValue, sure: Bool = false) async -> (ask: String, say: String) {
        guard let pc = current else { return ("", "") }
        if let group = waitsOn(key) { return ("", await draft(group, key, value)) }
        setting[key] = value
        let before = lastChange
        let work = Task { () -> (ask: String, say: String) in
            await before?.value
            do {
                let j = try await api(pc).setOption(key, value, sure: sure)
                guard openId == pc.id else { return ("", "") }
                if j["sections"] != nil {
                    let page = OptionPage(j)
                    optionPages[page.key] = page
                    optionHits?.take(page)
                    Haptics.success(prefs)
                }
                return (J.s(j["ask"]), J.s(j["message"]))
            } catch {
                guard openId == pc.id else { return ("", "") }
                Haptics.error(prefs)
                if case ApiError.signedOut = error { out() }
                return ("", Self.reason(error))
            }
        }
        lastChange = Task { _ = await work.value }
        let answer = await work.value
        if openId == pc.id && setting[key] == value { setting[key] = nil }
        return answer
    }

    private func inviting(_ work: (API) async throws -> Void) async {
        guard let pc = current else { return }
        do {
            try await work(api(pc))
            Haptics.success(prefs)
        } catch {
            show(Self.reason(error)); Haptics.error(prefs)
        }
        await loadFleet()
    }

    /// One poll of `GET /status` (every few seconds while the PC is on screen).
    func refresh() async {
        guard let pc = current else { return }
        if pc.gone { out(); return }
        do {
            let s = try await api(pc).status()
            guard openId == pc.id else { return }
            feel(s)
            status = s; conn = .online; roadError = ""; fails = 0
            Task { await LiveKeeper.news(pc, s, prefs: prefs) }
            Task { await tellAddresses() }
            if ping?.version != s.version { Task { await loadPing() } } // first contact, or the PC program was updated
            else if pc.own, let me = s.me, me.road != pc.road { Task { await settle() } }
            if !s.host.isEmpty && (s.host != pc.name || s.version != pc.version || s.app != pc.app || s.os != pc.os) {
                savePC(pc.id) { $0.name = s.host; $0.version = s.version; $0.app = s.app; $0.os = s.os }
            }
        } catch let e as ApiError {
            guard openId == pc.id else { return }
            switch e {
            case .signedOut: out()
            case .auth: conn = .auth
            case .locked: conn = .locked
            case .cert: conn = .cert
            case .tooNew: conn = .tooNew
            default:
                if case .road(let code) = e { roadError = code } else { roadError = "" }
                fails += 1
                if fails >= 2 || status == nil { conn = .offline }
            }
        } catch {}
    }

    /// A game that reached its goal while you are looking gets its own little drum roll.
    private func feel(_ new: Status) {
        if let old = status, new.playtime.done > old.playtime.done, new.playtime.total >= old.playtime.total { Haptics.goal(prefs) }
    }

    // MARK: - ping (v2.2.6)

    /// Sends one round trip after the other and notes how long each took.
    func measure() async {
        guard pingSince == nil, let pc = current else { return }
        defer { pingSince = nil }
        Haptics.tap(prefs)
        pings.begin()
        let client = api(pc)
        for n in 0..<prefs.pingCount {
            if n > 0 { try? await Task.sleep(for: .milliseconds(200)) }
            let start = Date()
            pingSince = start
            var shot = PingShot(ms: nil, reach: nil)
            do {
                let got = try await client.timedPing()
                shot = PingShot(ms: got.ms, reach: pc.id == Demo.id ? nil : Reach.of(pc.host, far: got.far))
                if openId == pc.id { unsentPings.append(["t": Int(start.timeIntervalSince1970 * 1000), "ms": got.ms]) }
            } catch ApiError.road(let code) {
                shot = PingShot(ms: nil, reach: .cloudflare, problem: code)
            } catch {}
            guard openId == pc.id else { return }
            pings.add(shot)
            if shot.ms == nil { return Haptics.error(prefs) }
        }
        if ping?.canPings == true { await sharePings(pc, client) }
        guard openId == pc.id else { return }
        Haptics.success(prefs)
        Task { await loadPings() } // the button is free meanwhile
    }

    /// Brings the measurements to the PC and lets it measure the other direction (v2.3.3): every mark goes straight back.
    private func sharePings(_ pc: PC, _ client: API) async {
        if prefs.pingId.isEmpty {
            var p = prefs; p.pingId = String((0..<8).map { _ in "abcdefghijklmnopqrstuvwxyz".randomElement()! }); setPrefs(p)
        }
        unsentPings = unsentPings.suffix(20)
        let me: JSON = ["phone": prefs.pingId, "name": PhoneName.now(prefs),
                        "way": pings.shots.last?.reach?.rawValue ?? ""]
        let rounds = prefs.pingBoth ? prefs.pingCount : 0
        var times: [Double] = []
        do {
            var got = try await client.sendPings(me.merging(["shots": unsentPings, "next": rounds > 0]) { $1 })
            guard openId == pc.id else { return }
            unsentPings = []
            for n in 0..<rounds {
                guard let mark = got["mark"] as? String, openId == pc.id else { break }
                pingSince = Date()
                got = try await client.sendPings(me.merging(["mark": mark, "next": n + 1 < rounds]) { $1 })
                if let ms = J.dn(got["ms"]) { times.append(ms) }
            }
        } catch {} // the phone's own number is there; what the PC missed goes along next time
        if openId == pc.id { pings.down = PingLog.average(times) }
    }

    func loadPings() async {
        let period = prefs.pingPeriod
        guard let pc = current, ping?.canPings == true,
              let got = try? await api(pc).pings(since: PingHistory.since(period)), openId == pc.id, prefs.pingPeriod == period else { return }
        pingHistory = got
    }

    // MARK: - internet and addresses (v2.8.5)

    /// What the PC says about it, nil = not loaded.
    var netBook: NetBook?
    var addresses: [Address]?
    var publicAddress: PublicAddress?
    /// What the open PC was told last, and when.
    @ObservationIgnored private var told: (mine: [Address], at: Date)?
    @ObservationIgnored private var telling = false

    func loadNet(_ limit: Int) async {
        guard let pc = current, ping?.canNet == true, let got = try? await api(pc).net(limit: limit), openId == pc.id else { return }
        netBook = got
    }

    /// Looks at this phone's own addresses, and at the public one when that is allowed. The demo leaves the internet alone.
    func lookAtAddresses() async {
        if openId == Demo.id {
            addresses = Demo.phoneAddresses; publicAddress = prefs.netIpAsk ? Demo.phonePublic : nil
            return
        }
        let mine = Addresses.mine()
        if mine != addresses { publicAddress = nil } // another network, so the old one is wrong
        addresses = mine
        if prefs.netIpAsk { publicAddress = await Addresses.publicOne() ?? publicAddress } else { publicAddress = nil }
    }

    /// Tells the PC which addresses this phone has: when they changed, else every quarter of an hour, or `now`.
    func tellAddresses(now: Bool = false) async {
        while telling { // a wish of the user waits for the one on its way, the clock comes back by itself
            guard now else { return }
            try? await Task.sleep(for: .milliseconds(200))
        }
        guard let pc = current, pc.id != Demo.id, pc.own, ping?.canNet == true, prefs.netIpShare || now else { return }
        telling = true
        defer { telling = false }
        let mine = prefs.netIpShare ? Addresses.mine() : []
        if !now, let told, told.mine == mine, told.at.timeIntervalSinceNow > -900 { return }
        if prefs.netIpShare, !now || addresses == nil { await lookAtAddresses() }
        guard openId == pc.id else { return }
        told = (mine, Date()) // when it does not arrive, the next time is soon enough
        try? await api(pc).sendAddresses(prefs.netIpShare ? Addresses.letter(mine, publicAddress) : Addresses.letter([], nil))
    }

    // MARK: - messenger (v2.5.8)

    /// The PC offers it, and knows this phone by its own key.
    var chatOn: Bool { ping?.canChat == true && current?.own == true }

    /// Something the user does in the messenger; what came of it goes out at once.
    func talk(_ work: (ChatClient) -> Void) {
        guard let chat else { return }
        work(chat)
        Task { await syncChat() }
    }

    /// This phone took part by itself, and nobody has read that yet.
    var syncNews: Bool { chatOn && chat?.state.circle.was != nil }

    /// This phone goes its own way again, with what was set here before it took part by itself.
    func undoSync() {
        guard let chat else { return }
        let was = chat.state.circle.was ?? [:]
        chat.stopSync()
        var p = prefs
        for (name, text) in was { _ = p.take(name, text) }
        setPrefs(p)
        Task { await syncChat() }
    }

    func syncChat() async {
        guard let pc = current else { return }
        if chat == nil { chat = try? ChatVault.shared.chat(pc.id) } // the phone was still locked
        guard chatOn, let chat else { return }
        do {
            let news = try await chat.sync(ChatLine(api: api(pc)))
            guard openId == pc.id else { return }
            chatError = ""
            ChatVault.shared.follow(pc.id)
            if let p = ChatVault.shared.fresh { 
                ChatVault.shared.fresh = nil
                let before = prefs
                prefs = prefs.sharing(p, since: prefs)
                Roads.shared.mode = prefs.road
                Live.mode = prefs.realtime
                if prefs.liveActivity != before.liveActivity { LiveKeeper.reset() }
                pushLater()
            }
            let note = ChatNote.of(chat.state, news.filter { Self.looking != "\(pc.id)|\($0.chat)" }, prefs.chatNote == "off" ? "off" : "name").last
            if let note { show(note.text); Haptics.success(prefs) }
        } catch ApiError.server(_, let text) {
            if openId == pc.id { chatError = text }
        } catch ApiError.signedOut { if openId == pc.id { out() } } catch {} // the letters wait; the banner says why the PC does not answer
    }

    /// Asks more often while the messenger is on the screen.
    func followChat() async {
        var waited = 99
        while !Task.isCancelled {
            if chatOn, waited >= (chatting ? (reach == .cloudflare && !detailsFollow ? 8 : 3) : 30), UIApplication.shared.applicationState == .active {
                await syncChat()
                waited = 0
            }
            try? await Task.sleep(for: .seconds(1))
            waited += 1
        }
    }

    /// This chat lies open in front of the user, or nil when it is put away.
    func look(_ id: String?) {
        guard let pc = openId, let id else { Self.looking = ""; return }
        Self.looking = "\(pc)|\(id)"
        Background.readChat(pc, id)
    }

    // MARK: - details (v2.0.5)

    func loadDetails() async {
        guard let pc = current, ping?.canDetails == true, let d = try? await api(pc).details(), openId == pc.id else { return }
        details = d
    }

    /// The PC asks Steam Ladder on a thread of its own, so the answer is in one of the next details.
    private(set) var askingLadder = false

    /// `onlyLoad`: the numbers as they are, without a new reading of the profile (PC v4.0.7).
    func askLadder(onlyLoad: Bool = false) async {
        guard let pc = current, !askingLadder else { return }
        askingLadder = true
        defer { askingLadder = false }
        do { _ = try await api(pc).action(onlyLoad ? "ladder_load" : "ladder_ask") } catch let e as ApiError { sorry(e); return } catch { return }
        Haptics.success(prefs)
        for _ in 0..<40 {
            try? await Task.sleep(for: .milliseconds(1500))
            await loadDetails()
            if openId != pc.id || details?.ladderAsk?.busy != true { return }
        }
    }

    /// The whole ranking as Steam Ladder named it (v4.0.7).
    func ladder(_ ask: LadderList, offset: Int, limit: Int) async -> LadderPage? {
        guard let pc = current, ping?.canLadder == true, let p = try? await api(pc).ladder(ask, offset: offset, limit: limit), openId == pc.id else { return nil }
        return p
    }

    /// The PC asks Steam about the games with 100 % on a thread of its own as well.
    private(set) var lookingPerfect = false

    func lookPerfect() async {
        guard let pc = current, !lookingPerfect else { return }
        lookingPerfect = true
        defer { lookingPerfect = false }
        do { _ = try await api(pc).action("perfect_look") } catch let e as ApiError { sorry(e); return } catch { return }
        Haptics.success(prefs)
        for _ in 0..<40 {
            try? await Task.sleep(for: .milliseconds(1500))
            await loadDetails()
            if openId != pc.id || details?.perfect?.busy != true { return }
        }
    }

    /// Steam needs a few seconds for a new status, so the details are read twice.
    func setInvisible(show: Bool) async {
        await action(show ? "inv_show" : "inv_hide")
        await loadDetails()
        try? await Task.sleep(for: .seconds(6))
        await loadDetails()
    }

    func actPerfect(_ name: String, _ extra: JSON) async {
        await action(name, extra)
        await loadDetails()
    }

    private var cardsPressed = Date.distantPast

    func actCards(_ name: String) async {
        await action(name)
        cardsPressed = .now
        await loadDetails()
    }

    /// While the page is open: the list once if there is none yet, then every 30 seconds, more often right after a tap.
    func followCards() async {
        if let pc = current, let c = details?.cards, c.ready, !c.loaded, !c.loading, !c.on, can("cards_load") {
            _ = try? await api(pc).action("cards_load")
            cardsPressed = .now
        }
        while !Task.isCancelled {
            let soon = details?.cards.map { $0.loading || $0.stopping } == true || Date.now.timeIntervalSince(cardsPressed) < 10
            try? await Task.sleep(for: .seconds(soon ? 2 : 30))
            if !Task.isCancelled, !detailsFollow { await loadDetails() }
        }
    }

    /// The open page gets every change of the details by itself (v3.7.1).
    @ObservationIgnored private(set) var detailsFollow = false

    /// Once a minute while a page is open; in between the hours count on by themselves.
    func followDetails() async {
        let pulse = Pulse()
        while !Task.isCancelled {
            await pulse.next { await loadDetails() }
            detailsFollow = pulse.follows
            await pulse.rest(60_000)
        }
    }

    // MARK: - news of the own games (v3.2.4)

    private(set) var newsAsk = NewsAsk()
    /// nil = nothing came yet.
    private(set) var news: NewsPage?
    private(set) var newsBusy = false
    private(set) var newsFailed = false
    @ObservationIgnored private var newsTask: Task<Void, Never>?
    /// What `news` answers; nil = another filter, its answer is on the way.
    @ObservationIgnored private var newsShown: NewsAsk?
    /// Every question has a number, so an old one that ends does not say that nothing runs any more.
    @ObservationIgnored private var newsTurn = 0

    /// The page comes up: another game or another filter starts anew, otherwise what is there stays until the answer comes.
    func showNews(_ ask: NewsAsk) {
        var same = ask
        same.words = newsAsk.words
        let typed = same == newsAsk && ask != newsAsk && news != nil, fresh = ask != newsAsk || news == nil
        if ask.appid != newsAsk.appid { news = nil }
        if ask != newsAsk { newsShown = nil }
        newsAsk = ask
        newsTask?.cancel()
        newsTask = Task {
            if typed { try? await Task.sleep(for: .milliseconds(350)) }
            if !Task.isCancelled { await fetchNews(0, fresh ? NewsAsk.page : shownNews) }
        }
    }

    private var shownNews: Int { min(100, max(NewsAsk.page, news?.items.count ?? 0)) }

    /// The same list again, as far as it was open.
    func loadNews() async { await fetchNews(0, shownNews) }

    func moreNews() {
        guard let n = news, newsShown == newsAsk, n.items.count < n.total, !newsBusy else { return }
        newsTask = Task { await fetchNews(n.items.count, NewsAsk.page) }
    }

    private func fetchNews(_ offset: Int, _ limit: Int) async {
        guard let pc = current else { return }
        let ask = newsAsk
        newsTurn += 1
        let turn = newsTurn
        newsBusy = true; newsFailed = false
        defer { if turn == newsTurn { newsBusy = false } }
        do {
            let page = try await api(pc).news(ask, offset: offset, limit: limit)
            guard ask == newsAsk, openId == pc.id, !Task.isCancelled else { return }
            news = offset > 0 ? page.after(news) : newsShown == ask ? page.again(news, ask) : page
            newsShown = ask
            newsFailed = offset > 0 && page.items.isEmpty
        } catch {
            guard ask == newsAsk, !Task.isCancelled else { return }
            newsFailed = true
            if let e = error as? ApiError { sorry(e) }
        }
    }

    func newsPost(_ appid: Int, _ id: String) async -> NewsText? {
        guard let pc = current else { return nil }
        do {
            let post = try await api(pc).newsPost(appid, id)
            return openId == pc.id ? post : nil
        } catch {
            if let e = error as? ApiError { sorry(e) }
            return nil
        }
    }

    /// The mark shows at once; the PC keeps it, so the window and the other phones see it too.
    func readNews(_ p: NewsPost, _ on: Bool = true) { news?.mark(p.id, on); markNews(on ? "read" : "unread", ["appid": p.appid, "id": p.id]) }
    func starNews(_ appid: Int, _ on: Bool) { news?.star(appid, on); markNews("star", ["appid": appid, "on": on]) }
    func readAllNews() { markNews("read", ["all": true]) { await self.loadNews() } }
    func lookForNews() { markNews("look") { try? await Task.sleep(for: .milliseconds(800)); await self.loadNews() } }

    private func markNews(_ what: String, _ more: JSON = [:], then: @escaping () async -> Void = {}) {
        guard let pc = current else { return }
        Task {
            do { try await api(pc).markNews(what, more); await then() } catch { if let e = error as? ApiError { sorry(e) } }
        }
    }

    func review(_ year: Int) async -> YearReview? {
        guard let pc = current, ping?.canReview == true, let r = try? await api(pc).review(year), openId == pc.id else { return nil }
        return r
    }

    /// The PC hands the comparison with friends to this phone (v3.2.1).
    var friendsOn: Bool { ping?.canFriends == true && status?.me?.friends == true }

    func friends(_ ask: FriendAsk, offset: Int, limit: Int, opened: Bool) async -> FriendPage? {
        guard let pc = current, friendsOn, let p = try? await api(pc).friends(ask, offset: offset, limit: limit, opened: opened), openId == pc.id else { return nil }
        return p
    }

    /// The same for the achievements, with a switch of its own on the PC (v3.2.6).
    var friendAchOn: Bool { ping?.canFriendAch == true && status?.me?.friendAch == true }

    func friendAch(_ ask: AchAsk, offset: Int, limit: Int, opened: Bool, again: Bool) async -> AchPage? {
        guard let pc = current, friendAchOn, let p = try? await api(pc).friendAch(ask, offset: offset, limit: limit, opened: opened, again: again), openId == pc.id else { return nil }
        return p
    }

    /// What several friends can play together, with a switch of its own on the PC (v3.6.7).
    var nightOn: Bool { ping?.canNight == true && status?.me?.night == true }

    func night(_ ask: NightAsk, offset: Int, limit: Int, opened: Bool = false, roll: Bool = false, text: Bool = false) async -> NightPage? {
        guard let pc = current, nightOn, let p = try? await api(pc).night(ask, offset: offset, limit: limit, opened: opened, roll: roll, text: text), openId == pc.id else { return nil }
        return p
    }

    /// `night_load`, `night_stop`, `night_save` or `night_forget`; the page itself shows what happens.
    func nightDo(_ action: String, _ body: JSON) async -> Bool { await roomAction(action, body) }

    /// What the games have cost, for the phones the PC allows it (v3.3.0).
    var paidOn: Bool { ping?.canPaid == true && status?.me?.paid == true }

    func paid(_ ask: PaidAsk, offset: Int, limit: Int) async -> PaidPage? {
        guard let pc = current, paidOn, let p = try? await api(pc).paid(ask, offset: offset, limit: limit), openId == pc.id else { return nil }
        return p
    }

    /// The wishlist with its prices, for the phones the PC allows it (v3.3.3).
    var wishesOn: Bool { ping?.canWishes == true && status?.me?.wishes == true }

    func wishes(_ ask: WishAsk, offset: Int, limit: Int) async -> WishPage? {
        guard let pc = current, wishesOn, let p = try? await api(pc).wishes(ask, offset: offset, limit: limit), openId == pc.id else { return nil }
        return p
    }

    func setWish(_ appid: Int, _ wish: Wish) async -> Bool {
        guard let pc = current else { return false }
        do { _ = try await api(pc).action("wish_set", wish.body(appid)) } catch let e as ApiError { sorry(e); return false } catch { return false }
        Haptics.success(prefs)
        return true
    }

    /// The savegame backups, for the phones the PC allows it (v3.3.4).
    var savesOn: Bool { ping?.canSaves == true && status?.me?.saves == true }

    func saves(_ ask: SaveAsk, offset: Int, limit: Int) async -> SavePage? {
        guard let pc = current, savesOn, let p = try? await api(pc).saves(ask, offset: offset, limit: limit), openId == pc.id else { return nil }
        return p
    }

    func backUpSaves(_ appid: Int) async -> Bool {
        guard let pc = current else { return false }
        do { _ = try await api(pc).action(appid > 0 ? "saves_one" : "saves_all", appid > 0 ? ["appid": appid] : [:]) } catch let e as ApiError { sorry(e); return false } catch { return false }
        Haptics.success(prefs)
        return true
    }

    /// The screenshots, for the phones the PC allows it (v3.3.8).
    var shotsOn: Bool { ping?.canShots == true && status?.me?.shots == true }

    func shots(_ ask: ShotAsk, offset: Int, limit: Int) async -> ShotPage? {
        guard let pc = current, shotsOn, let p = try? await api(pc).shots(ask, offset: offset, limit: limit), openId == pc.id else { return nil }
        return p
    }

    func shotsOf(_ game: String, offset: Int) async -> ShotAlbum? {
        guard let pc = current, shotsOn, let a = try? await api(pc).shotsOf(game, offset: offset), openId == pc.id else { return nil }
        return a
    }

    func copyShots() async -> Bool {
        guard let pc = current else { return false }
        do { _ = try await api(pc).action("shots_save", [:]) } catch let e as ApiError { sorry(e); return false } catch { return false }
        Haptics.success(prefs)
        return true
    }

    /// Room on full drives, for the phones the PC allows it (v3.4.0).
    var roomOn: Bool { ping?.canRoom == true && status?.me?.room == true }

    func room(_ ask: RoomAsk, offset: Int, limit: Int) async -> RoomPage? {
        guard let pc = current, roomOn, let p = try? await api(pc).room(ask, offset: offset, limit: limit), openId == pc.id else { return nil }
        return p
    }

    func lookAtRoom() async -> Bool { await roomAction("room_look", [:]) }
    func keepRoom(_ appid: Int, _ on: Bool) async -> Bool { await roomAction("room_keep", ["appid": appid, "on": on]) }

    private func roomAction(_ name: String, _ body: JSON) async -> Bool {
        guard let pc = current else { return false }
        do { _ = try await api(pc).action(name, body) } catch let e as ApiError { sorry(e); return false } catch { return false }
        Haptics.success(prefs)
        return true
    }

    /// The play diary, for the phones the PC allows it (v3.4.1).
    var diaryOn: Bool { ping?.canDiary == true && status?.me?.diary == true }

    func diary(_ ask: DiaryAsk, offset: Int, limit: Int) async -> DiaryPage? {
        guard let pc = current, diaryOn, let p = try? await api(pc).diary(ask, offset: offset, limit: limit), openId == pc.id else { return nil }
        return p
    }

    func lookAtDiary() async -> Bool { await roomAction("diary_look", [:]) }

    /// The rarest achievements, for the phones the PC allows it (v3.4.3).
    var trophiesOn: Bool { ping?.canTrophies == true && status?.me?.trophies == true }

    func trophies(_ ask: TrophyAsk, offset: Int, limit: Int, opened: Bool) async -> TrophyPage? {
        guard let pc = current, trophiesOn, let p = try? await api(pc).trophies(ask, offset: offset, limit: limit, opened: opened), openId == pc.id else { return nil }
        return p
    }

    /// `trophy_look` or `trophy_stop`; the page itself shows what happens.
    func trophyDo(_ action: String) async -> Bool { await roomAction(action, [:]) }

    /// The pile of shame, for the phones the PC allows it (v3.4.4).
    var pileOn: Bool { ping?.canPile == true && status?.me?.pile == true }

    func pile(_ ask: PileAsk, offset: Int, limit: Int) async -> PilePage? {
        guard let pc = current, pileOn, let p = try? await api(pc).pile(ask, offset: offset, limit: limit), openId == pc.id else { return nil }
        return p
    }

    func lookAtPile() async -> Bool { await roomAction("pile_look", [:]) }
    func markPile(_ appid: Int, _ state: String) async -> Bool { await roomAction("pile_mark", ["appid": appid, "state": state]) }

    /// Steam's downloads, for the phones the PC allows it (v3.4.6).
    var downloadsOn: Bool { ping?.canDownloads == true && status?.me?.downloads == true }

    func downloads(_ words: String, offset: Int, limit: Int) async -> LoadPage? {
        guard let pc = current, downloadsOn, let p = try? await api(pc).downloads(words, offset: offset, limit: limit), openId == pc.id else { return nil }
        return p
    }

    func lookAtDownloads() async -> Bool { await roomAction("down_look", [:]) }
    func makeWay(_ on: Bool) async -> Bool { await roomAction("down_way", ["on": on]) }

    /// The games that can no longer be bought, for the phones the PC allows it (v3.4.7).
    var goneOn: Bool { ping?.canGone == true && status?.me?.gone == true }

    func gone(_ ask: GoneAsk, offset: Int, limit: Int, opened: Bool) async -> GonePage? {
        guard let pc = current, goneOn, let p = try? await api(pc).gone(ask, offset: offset, limit: limit, opened: opened), openId == pc.id else { return nil }
        return p
    }

    /// `gone_look` or `gone_stop`; the page itself shows what happens.
    func goneDo(_ action: String) async -> Bool { await roomAction(action, [:]) }

    /// The DLCs of the own games, for the phones the PC allows it (v3.4.9).
    var addonsOn: Bool { ping?.canAddons == true && status?.me?.addons == true }

    func addons(_ ask: AddonAsk, offset: Int, limit: Int, opened: Bool) async -> AddonPage? {
        guard let pc = current, addonsOn, let p = try? await api(pc).addons(ask, offset: offset, limit: limit, opened: opened), openId == pc.id else { return nil }
        return p
    }

    /// `addon_look` or `addon_stop`; the page itself shows what happens.
    func addonDo(_ action: String) async -> Bool { await roomAction(action, [:]) }

    /// The own notes about the games, for the phones the PC allows it (v3.5.5).
    var jotterOn: Bool { ping?.canJotter == true && status?.me?.jotter == true }

    func jotter(_ ask: JotterAsk, offset: Int, limit: Int) async -> JotterPage? {
        guard let pc = current, jotterOn, let p = try? await api(pc).jotter(ask, offset: offset, limit: limit), openId == pc.id else { return nil }
        return p
    }

    /// What the person changed about one game, see `JotterRow.changes`.
    func jot(_ changes: JSON) async -> Bool { await roomAction("jot_set", changes) }

    /// The mods from the Steam Workshop, for the phones the PC allows it (v3.5.9).
    var modsOn: Bool { ping?.canMods == true && status?.me?.mods == true }

    func mods(_ ask: ModAsk, offset: Int, limit: Int, opened: Bool) async -> ModPage? {
        guard let pc = current, modsOn, let p = try? await api(pc).mods(ask, offset: offset, limit: limit, opened: opened), openId == pc.id else { return nil }
        return p
    }

    /// `mods_look`, `mods_save` (`item`: only this mod) or `mods_stop`; the page itself shows what happens.
    func modsDo(_ action: String, item: String = "") async -> Bool { await roomAction(action, item.isEmpty ? [:] : ["item": item]) }

    /// The games from other shops, for the phones the PC allows it (v3.5.6).
    var shopsOn: Bool { ping?.canShops == true && status?.me?.shops == true }

    func shops(_ ask: OtherAsk, offset: Int, limit: Int, opened: Bool) async -> OtherPage? {
        guard let pc = current, shopsOn, let p = try? await api(pc).shops(ask, offset: offset, limit: limit, opened: opened), openId == pc.id else { return nil }
        return p
    }

    /// `shops_look` or `shops_stop`; the page itself shows what happens.
    func shopsDo(_ action: String) async -> Bool { await roomAction(action, [:]) }

    /// The programs that start with the games, for the phones the PC allows it (v3.5.8).
    var companionsOn: Bool { ping?.canCompanions == true && status?.me?.companions == true }

    func companions() async -> CompanionPage? {
        guard let pc = current, companionsOn, let p = try? await api(pc).companions(), openId == pc.id else { return nil }
        return p
    }

    /// Switches one program on or off. A phone neither names a file nor starts anything.
    func companionSet(_ id: String, on: Bool) async -> Bool { await roomAction("comp_set", ["id": id, "on": on]) }

    /// How many people are playing the own games, for the phones the PC allows it (v3.5.2).
    var playersOn: Bool { ping?.canPlayers == true && status?.me?.players == true }

    func players(_ ask: PlayersAsk, offset: Int, limit: Int, opened: Bool) async -> PlayersPage? {
        guard let pc = current, playersOn, let p = try? await api(pc).players(ask, offset: offset, limit: limit, opened: opened), openId == pc.id else { return nil }
        return p
    }

    /// `players_look` or `players_stop`; the page itself shows what happens.
    func playersDo(_ action: String) async -> Bool { await roomAction(action, [:]) }

    /// Steam's launch options, only to read, for the phones the PC allows it (v3.5.0).
    var launchOn: Bool { ping?.canLaunch == true && status?.me?.launch == true }

    func launch(_ ask: LaunchAsk, offset: Int, limit: Int, opened: Bool) async -> LaunchPage? {
        guard let pc = current, launchOn, let p = try? await api(pc).launch(ask, offset: offset, limit: limit, opened: opened), openId == pc.id else { return nil }
        return p
    }

    func lookAtLaunch() async -> Bool { await roomAction("launch_look", [:]) }

    /// The savegames in the Steam Cloud, for the phones the PC allows it (v3.5.3).
    var cloudOn: Bool { ping?.canCloud == true && status?.me?.cloud == true }

    func cloud(_ ask: CloudAsk, offset: Int, limit: Int, opened: Bool) async -> CloudPage? {
        guard let pc = current, cloudOn, let p = try? await api(pc).cloud(ask, offset: offset, limit: limit, opened: opened), openId == pc.id else { return nil }
        return p
    }

    /// `cloud_look`, `cloud_save` (`appid`: only this game) or `cloud_stop`; the page itself shows what happens.
    func cloudDo(_ action: String, appid: Int = 0) async -> Bool { await roomAction(action, appid > 0 ? ["appid": appid] : [:]) }

    /// Whether Steam still answers the PC as expected, for the phones the PC allows it (v3.3.7).
    var checkOn: Bool { ping?.canCheck == true && status?.me?.check == true }

    func steamCheck() async -> CheckPage? {
        guard let pc = current, checkOn, let p = try? await api(pc).steamCheck(), openId == pc.id else { return nil }
        return p
    }

    /// `look` (all questions, or only `probe`) or `stop`; the page itself shows what happens.
    func checkDo(_ what: String, probe: String = "") async -> Bool {
        guard let pc = current else { return false }
        do { _ = try await api(pc).action("check_" + what, probe.isEmpty ? [:] : ["probe": probe]) } catch let e as ApiError { sorry(e); return false } catch { return false }
        Haptics.success(prefs)
        return true
    }

    /// The Steam level and the cheapest way to the next one, for the phones the PC allows it (v3.3.5).
    var levelOn: Bool { ping?.canLevel == true && status?.me?.level == true }

    func level(_ goal: Int, offset: Int, limit: Int, opened: Bool) async -> LevelPage? {
        guard let pc = current, levelOn, let p = try? await api(pc).level(goal, offset: offset, limit: limit, opened: opened), openId == pc.id else { return nil }
        return p
    }

    /// `look`, `prices` (for `goal`) or `stop`; the page itself shows what happens.
    func levelDo(_ what: String, goal: Int = 0) async -> Bool {
        guard let pc = current else { return false }
        do { _ = try await api(pc).action("level_" + what, goal > 0 ? ["goal": goal] : [:]) } catch let e as ApiError { sorry(e); return false } catch { return false }
        Haptics.success(prefs)
        return true
    }

    /// `friends_load` (everybody, or only `with`) or `friends_stop`, and the same with `friend_ach_`; the page itself shows what happens.
    func tellFriends(_ name: String, with: String) async -> Bool {
        guard let pc = current else { return false }
        do { _ = try await api(pc).action(name, with.isEmpty ? [:] : ["with": with]) } catch let e as ApiError { sorry(e); return false } catch { return false }
        Haptics.success(prefs)
        return true
    }

    func gameDetails(_ appid: Int) async -> GameDetails? {
        guard let pc = current, ping?.canDetails == true else { return nil }
        return try? await api(pc).game(appid)
    }

    func achievementList(_ appid: Int) async -> AchievementList? {
        guard let pc = current, ping?.canDetails == true else { return nil }
        return try? await api(pc).achievements(appid)
    }

    /// Opens a list with a filter already set (the numbers of the cards lead there).
    func showList(_ l: GameList, _ f: String) { list = l; filter = f; query = ""; items = []; placed = true; reloadList() }

    /// The PC offers it and this phone may do it. The PC checks that once more itself.
    func can(_ action: String) -> Bool { status?.me?.may(action) != false && ping?.can(action) ?? true }

    /// Hidden games (v3.2.2). Only a PC that says so can hide them: an old one that announces nothing cannot.
    var canHide: Bool { ping?.capabilities.contains("action:game_hide") == true && can("game_hide") }

    func hiddenGames() async -> [Game]? {
        guard let pc = current else { return nil }
        return try? await api(pc).hidden()
    }

    /// Hides a game or shows it again; without an id all of them.
    func hide(_ appid: Int?, _ on: Bool) async {
        await action(on ? "game_hide" : "game_unhide", appid.map { ["appid": $0] as JSON } ?? ["all": true])
    }

    func action(_ name: String, _ extra: JSON = [:], title: String = "") async {
        guard let pc = current else { return }
        do {
            let msg = try await api(pc).action(name, extra)
            show([title, msg.isEmpty ? t("sent") : msg].filter { !$0.isEmpty }.joined(separator: ": "))
            if name.hasSuffix("_start") { Haptics.started(prefs) } else if name.hasSuffix("_stop") { Haptics.stopped(prefs) } else { Haptics.success(prefs) }
        } catch let e as ApiError {
            sorry(e)
            if case .signedOut = e { return }
        } catch {}
        try? await Task.sleep(for: .milliseconds(600))
        await refresh()
        if !items.isEmpty { reloadList() }
    }

    // MARK: - missing trading cards (v3.2.7)

    /// Steam's pages the PC made; the first of them is not opened before the person said yes.
    private(set) var basket: BuyBasket?
    /// How many of them are open already.
    private(set) var basketAt = 0
    private(set) var basketBusy = false
    /// iOS is asked to open a page and has not answered yet.
    private(set) var basketOpening = false
    /// Sets whose page was opened: the list takes their ticks away, or a second tap would buy them twice.
    var basketThrough: [String] = []
    /// How this phone wants to see the list (v4.0.1), "" = as the options of the PC say.
    private(set) var buyGoal = ""
    private(set) var buyOrder = ""
    @ObservationIgnored private var basketTask: Task<Void, Never>?
    @ObservationIgnored private var basketRound = 0
    @ObservationIgnored private let patience = 10 // so many answers in a row may be missing
    var buyOn: Bool { ping?.canBuy == true }
    /// Everything but looking.
    var mayBuy: Bool { status?.me?.role != "read" }

    func buy(words: String = "", offset: Int = 0, limit: Int = 50, key: String = "", opened: Bool = false) async -> BuyList? {
        guard let pc = current, buyOn, let p = try? await api(pc).buy(words: words, offset: offset, limit: limit, key: key, opened: opened, goal: buyGoal, order: buyOrder), openId == pc.id else { return nil }
        return p
    }

    /// Other numbers or another order: what was put together for the old ones is void.
    func viewBuy(goal: String? = nil, order: String? = nil) {
        let goal = goal ?? buyGoal, order = order ?? buyOrder
        guard goal != buyGoal || order != buyOrder else { return }
        dropBasket(); buyGoal = goal; buyOrder = order
    }

    func buyDo(_ what: String, _ keys: [String]? = nil) async -> JSON? {
        guard let pc = current else { return nil }
        do {
            let said = try await api(pc).buyDo(what, keys, goal: buyGoal, order: buyOrder)
            return openId == pc.id ? said : nil
        } catch let e as ApiError {
            switch e {
            case .server(_, "nothing"): show(t("buy_nothing"))
            case .server(_, "login"): show(t("buy_err_login"))
            default: sorry(e)
            }
            return nil
        } catch { return nil }
    }

    /// The PC fills the basket with `keys`, nil = its suggestion. Prices that are too old are asked first.
    func fillBasket(_ keys: [String]?) {
        dropBasket()
        basketBusy = true
        let mine = basketRound
        basketTask = Task {
            await gather(keys)
            if basketRound == mine { basketBusy = false } // a newer one may be at work already
        }
    }

    private func gather(_ keys: [String]?) async {
        for round in 1...2 {
            guard let said = await buyDo("cart", keys), !Task.isCancelled else { return }
            let got = BuyBasket(said)
            if got.ready {
                if got.pages.isEmpty { show(t("buy_nothing")) } else { basket = got }
                return
            }
            guard round == 1, await buyDo("prices", got.missing) != nil else { return }
            var missed = 0
            while true {
                try? await Task.sleep(for: .milliseconds(reach == .cloudflare ? 6000 : 1500))
                if Task.isCancelled { return }
                guard let p = await buy(limit: 1) else {
                    missed += 1
                    if missed == patience { show(t("err_offline")); return } // the PC is gone: no waiting without an end
                    continue
                }
                missed = 0
                if p.busy { continue }
                if !p.error.isEmpty { show(t("buy_err_\(p.error)")); return }
                break
            }
        }
    }

    func dropBasket() { basketTask?.cancel(); basketTask = nil; basketRound += 1; basket = nil; basketAt = 0; basketBusy = false; basketOpening = false }

    /// The next of Steam's pages, for `go` to open; the PC notes that it was opened, so its sets are not suggested again at once.
    /// A page that did not open does not count.
    func openBasket(_ go: (URL, @escaping (Bool) -> Void) -> Void) {
        guard !basketOpening, let b = basket, b.pages.indices.contains(basketAt) else { return }
        if current?.id == Demo.id { return basketOpened(b) } // the demo's sets do not exist at Steam
        let mine = basketRound
        basketOpening = true
        go(b.pages[basketAt].url) { ok in
            Task { @MainActor in
                guard self.basketRound == mine else { return } // dropped meanwhile
                self.basketOpening = false
                if ok { self.show(t("buy_opened")); self.basketOpened(b) }
            }
        }
    }

    private func basketOpened(_ b: BuyBasket) {
        let page = b.pages[basketAt]
        basketThrough += b.through(basketAt)
        basketAt += 1
        if basketAt == b.pages.count { basket = nil; basketAt = 0 }
        Task { _ = await buyDo("opened", page.keys) }
    }

    /// Starts or stops one game. `want` says which, so an old picture on the phone never does the opposite.
    func toggle(_ appid: Int, _ want: String) async { await action("game_toggle", ["appid": appid, "want": want]) }

    private func sorry(_ e: ApiError) {
        switch e {
        case .server(_, let text): show(text); Haptics.error(prefs)
        case .signedOut: out()
        case .auth: conn = .auth
        case .cert: conn = .cert
        default: show(t("err_offline")); Haptics.error(prefs)
        }
    }

    // MARK: - voice commands (v3.1.1)

    /// The PC understands sentences, and this phone may do more than look.
    var voiceOn: Bool { ping?.canVoice == true && can("game_toggle") }
    var voiceHints: [String] { hints.pc == openId ? hints.names : [] }
    private var hints: (pc: String?, names: [String]) = (nil, [])

    func loadVoiceHints() async {
        guard let pc = current, voiceHints.isEmpty, let names = try? await api(pc).voiceHints() else { return }
        hints = (pc.id, names)
    }

    /// Asks the PC what the text means. Nothing happens there.
    func understand(_ text: String) async -> Heard? {
        guard let pc = current else { return nil }
        do {
            let got = try await api(pc).voice(String(text.prefix(200)), Voice.language(prefs))
            return openId == pc.id ? got : nil
        } catch let e as ApiError { if !Task.isCancelled { sorry(e) } } catch {}
        return nil
    }

    // MARK: - self-destruct mode (v2.6.6)

    /// Set while the timer runs and the red page lies over the app.
    private(set) var armed: Armed?

    /// v3.0.2: the PC lets no phone start it. The green page lies over the app.
    var spared = false

    func arm() async {
        guard let pc = current else { return }
        if status?.boom?.phone == false { spared = true; Haptics.success(prefs); return }
        do {
            let key = try await api(pc).arm()
            guard openId == pc.id else { return }
            armed = key
            Haptics.error(prefs) // the warning kind of buzz
        } catch let e as ApiError { sorry(e) } catch {}
    }

    func disarm(go: Bool = false) {
        guard let key = armed else { return }
        armed = nil
        if go { Task { await action("boom_start", ["token": key.token]) } }
        else if let pc = current { Task { _ = try? await api(pc).action("boom_cancel", ["token": key.token]) } }
    }

    // MARK: - push messages through ntfy (v1.8.8)

    func loadPush() async {
        guard let pc = current, let p = try? await api(pc).push(), openId == pc.id else { return }
        push = p
    }

    func pushAction(_ name: String) async {
        let id = openId
        await action(name)
        await loadPush()
        if name == "push_on", let pc = current, pc.id == id, pc.notify, push?.enabled == true {
            await setNotify(pc.id, false) // the same news would arrive twice
            show(t("push_twice"))
        } else if name == "push_off", let pc = current, pc.id == id, !pc.notify, push?.enabled == false {
            await setNotify(pc.id, true) // never leave the phone without any news by accident
            show(t("push_own_on"))
        }
    }

    // MARK: - Steam sign-in handed to this phone (v2.0.3)

    func steamLogin() async -> LoginInfo? {
        guard let pc = current, let got = try? await api(pc).steamLogin(), openId == pc.id else { return nil }
        return got
    }

    func steamLoginAction(_ name: String) async -> Bool {
        guard let pc = current else { return false }
        do {
            _ = try await api(pc).action(name)
            return true
        } catch ApiError.server(_, let text) { show(text) } catch { show(t("err_offline")) }
        Haptics.error(prefs)
        return false
    }

    func show(_ text: String) {
        toastTask?.cancel()
        withAnimation(.spring(duration: 0.35)) { toast = text }
        toastTask = Task {
            try? await Task.sleep(for: .seconds(3))
            if !Task.isCancelled { withAnimation(.spring(duration: 0.35)) { toast = nil } }
        }
    }

    // MARK: - lists

    func setList(_ l: GameList) { list = l; filter = status?.startFilter(l) ?? "all"; query = ""; items = []; placed = status != nil; reloadList() }

    /// The page with the lists comes up and shows nothing yet.
    func openLists() {
        if !placed, let s = status { filter = s.startFilter(list); placed = true }
        reloadList()
    }
    func setFilter(_ f: String) { filter = f; reloadList() }
    func setQuery(_ q: String) {
        query = q
        queryTask?.cancel()
        queryTask = Task { try? await Task.sleep(for: .milliseconds(350)); if !Task.isCancelled { reloadList() } }
    }
    func reloadList() { Task { await loadPage(0) } }
    func loadMore() { Task { await loadPage(items.count) } }

    private func loadPage(_ offset: Int) async {
        guard let pc = current else { return }
        listToken += 1
        let token = listToken
        let (l, f, q) = (list, filter, query)
        listLoading = true; listFailed = false
        do {
            let page = try await api(pc).games(l, filter: f, query: q.trimmingCharacters(in: .whitespaces), offset: offset)
            guard token == listToken else { return }
            items = offset == 0 ? page.items : items + page.items
            total = page.total
            listFailed = page.items.isEmpty
        } catch { if token == listToken { listFailed = true } }
        if token == listToken { listLoading = false }
    }

    /// The list again as it is now, however far somebody has scrolled (v3.7.1). Whatever else asks for it goes first.
    func freshList() async {
        guard let pc = current, !listLoading, !items.isEmpty else { return }
        let token = listToken, limit = min(200, max(50, items.count)), (l, f, q) = (list, filter, query)
        guard let page = try? await api(pc).games(l, filter: f, query: q.trimmingCharacters(in: .whitespaces), offset: 0, limit: limit),
              token == listToken, l == list, f == filter, q == query, openId == pc.id else { return }
        let new = Set(page.items.map(\.id))
        items = Array((page.items + items.dropFirst(limit).filter { !new.contains($0.id) }).prefix(page.total))
        total = page.total
    }

    /// The log tab comes up: runs through once per visit to the PC, or every time.
    func openLog() async {
        let other = termFor != TermWish(prefs) // changed in the settings meanwhile
        if terminal.phase == .failed || terminal.phase == .idle || prefs.termReplay == "always" || other {
            if terminal.broken, !other { await resumeLog() } else { await reloadLog() }
        }
    }

    /// Goes on at the line where the load broke off.
    func resumeLog() async {
        guard let pc = current, terminal.broken else { return }
        await terminal.resume(reason: Self.reason, fetch: logFetch(pc))
    }

    func reloadLog() async {
        guard let pc = current else { return }
        termFor = TermWish(prefs)
        await terminal.load(lines: prefs.logLines, speed: UIAccessibility.isReduceMotionEnabled ? 0 : prefs.termSpeed,
                            facts: { self.lineFacts(pc, $0) }, reason: Self.reason, fetch: logFetch(pc))
    }

    /// As long as the log is in front of the eyes: every new line in the moment the PC writes it.
    func followLog() async {
        while !Task.isCancelled {
            if let pc = current, terminal.phase == .live, prefs.logEvery >= 0 {
                // the mailbox has a daily limit, so there two questions per second at most: enough for 14 hours of looking
                let same = await terminal.live(every: prefs.logEvery, pause: { Self.isFar(pc) ? 0.5 : 0.25 },
                                               calm: UIAccessibility.isReduceMotionEnabled, fetch: logFetch(pc))
                if !same, !Task.isCancelled { Task { await reloadLog() } }
            } else if terminal.broken { // looked at again, or still: the line may be back
                Task { await resumeLog() }
                try? await Task.sleep(for: .seconds(10))
            }
            try? await Task.sleep(for: .milliseconds(300))
        }
    }

    private func logFetch(_ pc: PC) -> Terminal.Fetch {
        let api = api(pc), src = prefs.logSource
        return { try await api.logPage($0, after: $1, wait: $2, src: src) }
    }

    /// Lines and source of the log on the screen.
    private struct TermWish: Equatable { let lines: Int, source: String; init(_ p: AppPrefs) { lines = p.logLines; source = p.logSource } }

    private static func isFar(_ pc: PC) -> Bool { Roads.shared.last(pc) == true }

    /// How the log comes here: the way, what seals it, and where the lines come from.
    private func lineFacts(_ pc: PC, _ head: LogPage) -> [String] {
        let far = Self.isFar(pc)
        var facts = pc.id == Demo.id ? [t("ios_demo_banner")]
            : [t("term_way", Reach.of(pc.host, far: far).label), t("term_sealed", far ? "AES-256-GCM" : (pc.encrypted ? "TLS" : t("term_unsealed")))]
        if head.src == "file" { facts.append(t("term_file", String(format: "%.1f", Double(head.size) / 1e6))) }
        if head.src == "file", head.level == "important" { facts.append(t("term_important")) }
        if head.src == "app", prefs.logSource == "file" { facts.append(t("term_no_file")) }
        return facts
    }

    private static func reason(_ error: Error) -> String { (error as? ApiError)?.reason ?? t("offline_banner") }

    // MARK: - pairing and PC management

    /// The invitation tried last and the key made for it.
    @ObservationIgnored private var invited: (way: RelayWay, key: String)?

    /// Through the letter box, from anywhere (v2.7.2). The PC hands out no shared code this way: the phone has a key of its own at once.
    private func join(_ invite: RelayWay) async throws -> PC {
        let known = pcs.first { $0.relay?.url == invite.url && !$0.gone }
        // when the answer gets lost, the same phone asks again and not a second one
        let key = invited?.way == invite ? invited!.key : (known.map(\.key).flatMap { $0.isEmpty ? nil : $0 } ?? SiaCrypto.newKey())
        invited = (invite, key)
        let j = try await API.join(invite, key: key), at = J.m(j["pc"]), fp = J.s(at["fp"]), id = J.s(J.m(j["phone"])["id"])
        guard !id.isEmpty, !fp.isEmpty else { throw ApiError.server(code: 200, text: t("err_server", "?")) }
        let old = known ?? pcs.first { $0.fp == fp }, host = J.s(at["host"]), name = J.s(at["name"])
        var pc = old ?? PC(id: Self.newId(), host: "", port: Pairing.defaultPort, token: "", name: "PC")
        if !host.isEmpty { pc.host = host }
        if !name.isEmpty { pc.name = name }
        pc.port = J.i(at["port"], Pairing.defaultPort); pc.fp = fp; pc.key = key; pc.phone = id; pc.gone = false
        pc.relay = RelayWay(J.m(at["relay"])); pc.road = J.s(at["road"])
        return pc
    }

    private func keep(_ pc: PC) async {
        pcs = store.change { list in list = list.filter { $0.id != pc.id } + [pc] }
        if pc.notify { watch() }
        Haptics.success(prefs)
        await open(pc.id)
    }

    /// Is a VPN on? It often blocks the way to a PC in the same Wi-Fi.
    static var vpn: Bool {
        guard let all = CFNetworkCopySystemProxySettings()?.takeRetainedValue() as? JSON, let lines = all["__SCOPED__"] as? JSON else { return false }
        return lines.keys.contains { line in ["tap", "tun", "ppp", "ipsec", "utun"].contains { line.hasPrefix($0) } }
    }

    /// Why pairing did not work, in the user's words.
    static func pairProblem(_ e: ApiError, _ target: PairTarget, vpn: Bool) -> String {
        switch e {
        case .auth, .signedOut: return t("err_auth")
        case .locked: return t("err_locked")
        case .tooNew: return t("err_api")
        case .cert: return t("err_cert")
        case .server(410, _) where target.invite != nil: return t("err_invite")
        case .server(_, let text): return text
        case .road("gone"), .road("key"), .road("out"): return t("err_invite")
        case .road("limit"): return t("road_limit")
        case .road("offline"), .road("silent"): return t("road_offline")
        case .offline where vpn && Reach.of(target.host, far: false) == .home: return t("err_vpn")
        case .offline, .road: return t("err_offline")
        }
    }

    @discardableResult
    func pair(_ target: PairTarget?) async -> Bool {
        guard var target else { pairError = t("err_link"); return false }
        if pairBusy { return false } // a second tap in the same moment: one try is enough
        pairBusy = true; pairError = ""; pairConfirmFp = ""; pairConfirmTarget = nil
        defer { pairBusy = false }
        do {
            if let invite = target.invite {
                await keep(try await join(invite))
                invited = nil
                if prefs.road == "home" { var p = prefs; p.road = "auto"; setPrefs(p) } // "only directly" would lock out the way it just came in
                return true
            }
            if target.fp.isEmpty && target.https != false {
                // typed address: show the PC's certificate to compare with the PC's screen first
                do {
                    let (_, seen) = try await API.probe(host: target.host, port: target.port)
                    if !seen.isEmpty {
                        pairConfirmFp = seen
                        pairConfirmTarget = target.withFp(seen)
                        return false
                    }
                } catch {
                    if target.https == true { throw error }
                }
                target = target.plain()
            }
            let api = API(target: target)
            let p = try await api.ping()
            let s = try await api.status() // proves the code
            var secret = target.secret
            if !target.fp.isEmpty && secret.isEmpty { secret = (try? await api.pairingSecret()) ?? "" }
            var pc = pcs.first { $0.host == target.host && $0.port == target.port } ?? PC(id: Self.newId(), host: target.host, port: target.port, token: target.token)
            pc.token = target.token
            if pc.gone { pc.key = "" } // signed off once: it comes back as a new phone, with a new key
            pc.phone = ""; pc.gone = false; pc.relay = nil; pc.road = ""
            pc.name = !s.host.isEmpty ? s.host : (!p.name.isEmpty ? p.name : target.host)
            pc.app = p.app; pc.version = p.version; pc.lastSeq = -1; pc.fp = target.fp; pc.secret = secret
            await keep(pc)
            return true
        } catch let e as ApiError {
            pairError = Self.pairProblem(e, target, vpn: Self.vpn)
        } catch {
            pairError = t("err_offline")
        }
        Haptics.error(prefs)
        return false
    }

    func setNotify(_ id: String, _ on: Bool) async {
        savePC(id) { $0.notify = on }
        if on { await Background.requestPermission(); Background.schedule() }
        await ApplePush.sync()
    }

    /// Everything the notifications of this app need: the permission, the visits of iOS, Apple's push.
    private func watch() {
        Background.schedule()
        ApplePush.register()
        Task { await Background.requestPermission() }
    }

    /// The PC sends a test the way all news go; this app fetches it itself, because without push nobody rings here.
    func testNotify() async {
        await Background.checkAll() // so that the test is not taken for old news
        await action("notify_test")
        await Background.checkAll()
    }

    func setOfflineAlarm(_ id: String, on: Bool? = nil, minutes: Int? = nil) {
        savePC(id) { pc in
            if let on { pc.offlineAlarm = on }
            if let minutes { pc.offlineMinutes = minutes }
        }
    }

    func forget(_ id: String) {
        if let pc = pcs.first(where: { $0.id == id }) { Task {
            await ApplePush.tell(pc, [:])
            if pc.own && !pc.gone { try? await API(pc: pc).manage("leave") } // the PC need not keep a phone that is no longer there
        } }
        pcs = store.change { $0.removeAll { $0.id == id } }
        ChatVault.shared.forget(id)
        if openId == id { chat = nil }
        var p = prefs
        p.hidden.removeAll { $0 == id }
        if p.start == id { p.start = "auto" }
        p.netSeen[id] = nil; p.netRead[id] = nil; p.partySeen[id] = nil
        setPrefs(p)
        openId = nil
        if !p.overview { openStart() }
    }

    func setOverview(_ on: Bool) {
        var p = prefs
        p.setOverview(on, pcs.map(\.id), open: openId)
        setPrefs(p)
    }

    /// The settings were closed on the overview: if it was switched off there, go to the main PC.
    func leaveOverview() { if !prefs.overview && openId == nil { openStart() } }

    func setHidden(_ id: String, _ hidden: Bool) {
        var p = prefs
        p.hidden.removeAll { $0 == id }
        if hidden { p.hidden.append(id); p.hidden.sort() }
        setPrefs(p)
    }

    private func savePC(_ id: String, _ change: (inout PC) -> Void) { pcs = store.update(id, change) }

    static func newId() -> String {
        var g = SystemRandomNumberGenerator()
        return (0..<16).map { _ in String(format: "%02x", UInt8.random(in: 0...255, using: &g)) }.joined()
    }
}
