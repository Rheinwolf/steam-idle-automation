import Foundation

/// Every setting of the iPhone app (Tobias' rule: many detailed options, nothing forced, the
/// defaults are only marked "recommended"). Stored as JSON in the Keychain next to the PCs.
/// Unknown or missing keys fall back to the recommended value, so older/newer apps agree.
struct AppPrefs: Codable, Equatable {
    // ---- start screen (v1.2.2) ----
    /// `auto`, `overview`, `last` or the id of one PC.
    var start = "auto"
    /// Off (v2.2.4): no list of PCs and no arrow to it, the app always shows a PC (`start`, else the last one).
    var overview = true
    var hidden: [String] = []
    var lastOpen = ""
    /// How the PCs are reached (v2.1.6): `auto` · `home` (only directly) · `only` (only through the mailbox)
    var road = "auto"

    // ---- the name of this phone on the PC (v2.7.3, PhoneName.swift) ----
    /// `auto` · `model` · `own`; `nameSettings` is the name from Settings, brought by a Shortcut
    var nameFrom = "auto"
    var nameOwn = ""
    var nameSettings = ""
    /// "Apple" in front of the model (v2.8.7)
    var nameMaker = false

    // ---- design: basic ----
    /// `auto` (Liquid Glass on iOS 26, frosted glass before) · `glass` · `material` · `solid`
    var look = "auto"
    /// `regular` · `clear`
    var glassVariant = "regular"
    var tintByStatus = true
    /// `steam` · `purple` · `green` · `orange` · `pink` · `teal`
    var accent = "steam"
    /// `aurora` · `gradient` · `art` · `plain`
    var background = "aurora"
    /// `dark` · `light` · `system`
    var scheme = "dark"
    var haptics = true
    /// 0.3 (gentle) to 1 (strong)
    var hapticStrength = 1.0

    // ---- design: advanced ----
    var interactiveGlass = true
    var cornerRadius = 22.0
    var cardSpacing = 14.0
    var morphing = true
    var tabBarMinimize = true
    var statusAccessory = true
    var backgroundSpeed = 1.0
    var showCovers = true
    /// `ring` · `bar`
    var progressStyle = "ring"

    // ---- behaviour ----
    var refreshSeconds = 3
    /// Lines of the log to load (v2.7.4: `logChoices`, 0 = everything), from the `file` or only what the `app` shows
    var logLines = 500
    var logSource = "file"
    /// New lines: 0 = live, every so many seconds or -1 = by hand
    var logEvery = 0
    static let logChoices = [100, 200, 500, 1000, 2000, 5000, 0], logPaces = [0, 3, 5, 15, -1]
    var logFontSize = 11.5
    /// The log as a terminal (v2.4.8): it runs through `once` per visit to the PC or `always` when it opens,
    /// `termSpeed` lines per second (60 · 150 · 400, 0 = at once), in `green` · `amber` · `white` · `app`
    var termReplay = "once"
    var termSpeed = 150
    var termColor = "green"
    var termWrap = true
    var confirmStop = false

    // ---- ping and change log (v2.2.6) ----
    /// Round trips per press: 1 · 3 · 5 · 10
    var pingCount = 1
    var pingJokes = true
    var logOthers = false
    var logTests = false
    /// v2.5.2: say when there is a newer version of this app
    var updateTell = true
    /// v2.3.3: the PC measures too; the history shows `both` · `up` · `down` of a `day` · `week` · `all`
    var pingBoth = true
    var pingDir = "both"
    var pingPeriod = "week"
    /// Random name of this phone in the PC's history, "" until the first ping.
    var pingId = ""

    // ---- lock screen and Dynamic Island (v2.0.5) ----
    var liveActivity = true
    var livePlaytime = true
    var liveAchievements = true
    var liveFree = false
    /// The stop button and the running clock of the next game.
    var liveButton = true
    var liveClock = true

    /// The last outage of each PC whose report was seen on this phone (v2.5.1).
    var netSeen: [String: Int] = [:]
    /// The last outage of each PC that was marked as read here (v2.8.5).
    var netRead: [String: Int] = [:]
    /// Ask Cloudflare which address the internet sees; tell the PC which addresses this phone has.
    var netIpAsk = true
    var netIpShare = true

    // ---- notifications: which events become a notification ----
    var notifyGameFinished = true
    var notifyModuleFinished = true
    var notifyStopped = true
    var notifyStandby = true
    var notifyFreeClaimed = true
    var notifyStarted = false
    var notifyNews = true  // ready-made messages of the PC: Steam events, prices, …

    // ---- messenger (v2.5.8) ----
    /// On the lock screen: `off` · `some` (that there is something) · `name` (who writes) · `full` (the text too, never of a secret one)
    var chatNote = "name"
    /// The others see what was read.
    var chatReceipts = true
    var chatSecret = false
    /// Seconds after opening, 0 = never.
    var chatBurn = 0
    var chatKeyDays = 7
    var chatKeepDays = 0
    /// Nothing to see in the app switcher.
    var chatShade = true
    /// What this phone has in common with the devices that share their messenger settings (v2.9.5).
    var chatSyncWhat = Set(AppPrefs.chatShared)
    static let chatShared = ["note", "receipts", "secret", "burn", "keep", "keys", "shade", "groups"]
    static let chatNotes = ["off", "some", "name", "full"], chatKeeps = [0, 1, 7, 30, 90, 365]

    static let recommended = AppPrefs()

    init() {}

    init(from decoder: Decoder) throws {
        let c = try decoder.container(keyedBy: CodingKeys.self)
        let d = AppPrefs()
        func v<T: Decodable>(_ k: CodingKeys, _ def: T) -> T { (try? c.decode(T.self, forKey: k)) ?? def }
        start = v(.start, d.start); if start.isEmpty { start = "auto" }
        overview = v(.overview, d.overview)
        hidden = v(.hidden, d.hidden); lastOpen = v(.lastOpen, d.lastOpen)
        road = v(.road, d.road); if !["home", "only"].contains(road) { road = "auto" }
        nameFrom = v(.nameFrom, d.nameFrom); if !PhoneName.ways.contains(nameFrom) { nameFrom = "auto" }
        nameOwn = PhoneName.clean(v(.nameOwn, d.nameOwn)); nameSettings = PhoneName.clean(v(.nameSettings, d.nameSettings)); nameMaker = v(.nameMaker, d.nameMaker)
        look = v(.look, d.look); glassVariant = v(.glassVariant, d.glassVariant); tintByStatus = v(.tintByStatus, d.tintByStatus)
        accent = v(.accent, d.accent); background = v(.background, d.background); scheme = v(.scheme, d.scheme)
        haptics = v(.haptics, d.haptics); interactiveGlass = v(.interactiveGlass, d.interactiveGlass)
        cornerRadius = min(32, max(8, v(.cornerRadius, d.cornerRadius))); cardSpacing = min(28, max(6, v(.cardSpacing, d.cardSpacing)))
        morphing = v(.morphing, d.morphing); tabBarMinimize = v(.tabBarMinimize, d.tabBarMinimize)
        statusAccessory = v(.statusAccessory, d.statusAccessory)
        backgroundSpeed = min(3, max(0.25, v(.backgroundSpeed, d.backgroundSpeed)))
        showCovers = v(.showCovers, d.showCovers); progressStyle = v(.progressStyle, d.progressStyle)
        refreshSeconds = min(60, max(1, v(.refreshSeconds, d.refreshSeconds)))
        let wanted = v(.logLines, d.logLines) // until v2.7.3 any number from 20 to 1000
        logLines = wanted <= 0 ? 0 : Self.logChoices.first { $0 >= wanted } ?? 5000
        logSource = v(.logSource, d.logSource) == "app" ? "app" : "file"
        logEvery = v(.logEvery, d.logEvery); if !Self.logPaces.contains(logEvery) { logEvery = 0 }
        logFontSize = min(18, max(8, v(.logFontSize, d.logFontSize)))
        termReplay = v(.termReplay, d.termReplay) == "always" ? "always" : "once"
        termSpeed = v(.termSpeed, d.termSpeed); if ![0, 60, 400].contains(termSpeed) { termSpeed = 150 }
        termColor = v(.termColor, d.termColor); if !["amber", "white", "app"].contains(termColor) { termColor = "green" }
        termWrap = v(.termWrap, d.termWrap)
        confirmStop = v(.confirmStop, d.confirmStop)
        hapticStrength = min(1, max(0.3, v(.hapticStrength, d.hapticStrength)))
        pingCount = v(.pingCount, d.pingCount); if ![1, 3, 5, 10].contains(pingCount) { pingCount = 1 }
        pingJokes = v(.pingJokes, d.pingJokes); logOthers = v(.logOthers, d.logOthers); logTests = v(.logTests, d.logTests)
        updateTell = v(.updateTell, d.updateTell)
        pingBoth = v(.pingBoth, d.pingBoth)
        pingDir = v(.pingDir, d.pingDir); if !["up", "down"].contains(pingDir) { pingDir = "both" }
        pingPeriod = v(.pingPeriod, d.pingPeriod); if !["day", "all"].contains(pingPeriod) { pingPeriod = "week" }
        pingId = v(.pingId, d.pingId); if pingId.range(of: "^[a-z0-9]{4,16}$", options: .regularExpression) == nil { pingId = "" }
        liveActivity = v(.liveActivity, d.liveActivity); livePlaytime = v(.livePlaytime, d.livePlaytime)
        liveAchievements = v(.liveAchievements, d.liveAchievements); liveFree = v(.liveFree, d.liveFree)
        netSeen = v(.netSeen, d.netSeen); netRead = v(.netRead, d.netRead); netIpAsk = v(.netIpAsk, d.netIpAsk); netIpShare = v(.netIpShare, d.netIpShare)
        liveButton = v(.liveButton, d.liveButton); liveClock = v(.liveClock, d.liveClock)
        notifyGameFinished = v(.notifyGameFinished, d.notifyGameFinished); notifyModuleFinished = v(.notifyModuleFinished, d.notifyModuleFinished)
        notifyStopped = v(.notifyStopped, d.notifyStopped); notifyStandby = v(.notifyStandby, d.notifyStandby)
        notifyFreeClaimed = v(.notifyFreeClaimed, d.notifyFreeClaimed); notifyStarted = v(.notifyStarted, d.notifyStarted)
        notifyNews = v(.notifyNews, d.notifyNews)
        chatNote = v(.chatNote, d.chatNote); if !Self.chatNotes.contains(chatNote) { chatNote = "name" }
        chatReceipts = v(.chatReceipts, d.chatReceipts); chatSecret = v(.chatSecret, d.chatSecret); chatShade = v(.chatShade, d.chatShade)
        chatBurn = v(.chatBurn, d.chatBurn); if !ChatClient.burns.contains(chatBurn) { chatBurn = 0 }
        chatKeyDays = v(.chatKeyDays, d.chatKeyDays); if !ChatClient.keyChoices.contains(chatKeyDays) { chatKeyDays = 7 }
        chatKeepDays = v(.chatKeepDays, d.chatKeepDays); if !Self.chatKeeps.contains(chatKeepDays) { chatKeepDays = 0 }
        chatSyncWhat = v(.chatSyncWhat, d.chatSyncWhat).intersection(Self.chatShared)
    }

    /// Puts every design setting back to the recommended value (start screen, PCs, the way to them, the name of the phone and the messenger stay).
    mutating func resetDesign() {
        let keep = (start, overview, hidden, lastOpen, road), log = (pingCount, pingJokes, logOthers, logTests, updateTell), history = (pingBoth, pingDir, pingPeriod, pingId), seen = (netSeen, netRead, netIpAsk, netIpShare), name = (nameFrom, nameOwn, nameSettings, nameMaker), lines = (logLines, logSource, logEvery)
        let chat = (chatNote, chatReceipts, chatSecret, chatBurn, chatKeyDays, chatKeepDays, chatShade, chatSyncWhat)
        self = AppPrefs()
        (start, overview, hidden, lastOpen, road) = keep
        (pingCount, pingJokes, logOthers, logTests, updateTell) = log
        (pingBoth, pingDir, pingPeriod, pingId) = history
        (netSeen, netRead, netIpAsk, netIpShare) = seen
        (logLines, logSource, logEvery) = lines
        (nameFrom, nameOwn, nameSettings, nameMaker) = name
        (chatNote, chatReceipts, chatSecret, chatBurn, chatKeyDays, chatKeepDays, chatShade, chatSyncWhat) = chat
    }

    /// The messenger settings as they travel to the other devices, see `ChatCircle`.
    var shared: [String: String] {
        func x(_ on: Bool) -> String { on ? "1" : "0" }
        return ["note": chatNote, "receipts": x(chatReceipts), "secret": x(chatSecret), "burn": "\(chatBurn)", "keep": "\(chatKeepDays)", "keys": "\(chatKeyDays)", "shade": x(chatShade)]
    }

    /// Sets a value another device has set. false: only a newer version knows what that is.
    mutating func take(_ name: String, _ text: String) -> Bool {
        func one(_ of: [Int]) -> Int? { of.first { "\($0)" == text } }
        let on: Bool? = text == "1" ? true : text == "0" ? false : nil
        switch name {
        case "note": guard Self.chatNotes.contains(text) else { return false }; chatNote = text
        case "receipts": guard let on else { return false }; chatReceipts = on
        case "secret": guard let on else { return false }; chatSecret = on
        case "shade": guard let on else { return false }; chatShade = on
        case "burn": guard let n = one(ChatClient.burns) else { return false }; chatBurn = n
        case "keep": guard let n = one(Self.chatKeeps) else { return false }; chatKeepDays = n
        case "keys": guard let n = one(ChatClient.keyChoices) else { return false }; chatKeyDays = n
        default: return false
        }
        return true
    }

    /// With the shared values of `other`, except those that `self` changed since `old`.
    func sharing(_ other: AppPrefs, since old: AppPrefs) -> AppPrefs {
        var p = self
        let mine = shared, before = old.shared
        for (name, text) in other.shared where mine[name] == before[name] { _ = p.take(name, text) }
        return p
    }

    /// The PC to open when the app starts, nil = the overview. [ids] = all paired PCs in order.
    func startPC(_ ids: [String]) -> String? {
        let shown = ids.filter { !hidden.contains($0) }
        if !overview { return ids.contains(start) ? start : (ids.contains(lastOpen) ? lastOpen : shown.first ?? ids.first) }
        switch start {
        case "overview": return nil
        case "last": return ids.contains(lastOpen) ? lastOpen : (shown.count == 1 ? shown[0] : nil)
        case "auto": return shown.count == 1 ? shown[0] : (ids.count == 1 ? ids[0] : nil)
        default: return ids.contains(start) ? start : (shown.count == 1 ? shown[0] : nil)
        }
    }

    /// Switches the overview. Without it there has to be a main PC: the one chosen before, else the open one.
    mutating func setOverview(_ on: Bool, _ ids: [String], open: String?) {
        overview = on
        if !on && start != "last" && !ids.contains(start) { start = open ?? startPC(ids) ?? "last" }
    }
}
