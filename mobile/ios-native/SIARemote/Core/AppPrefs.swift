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
    /// `on`, `home` (live only on the direct way) or `off` (every `refreshSeconds`).
    var realtime = "on"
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
    /// Which hours the page of the total is about: `all`, `paid` or `known` (v3.1.4; before that it was kept outside of here)
    var rankView = "all"
    static let rankViews = ["all", "paid", "known"]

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
    /// The newest reached goal that was looked at on this phone, for each PC (v3.0.7).
    var partySeen: [String: Int] = [:]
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
    var notifyVersion = true  // a new version of the program is finished (v4.0.2)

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
    /// And beyond the messenger, by topic (v2.9.7).
    var chatSyncMore = Set(AppPrefs.topics)
    /// The topics there were when this was saved: who shares everything also shares one that came with an update.
    var chatSyncKnown = Set(AppPrefs.topics)

    // ---- voice commands (v3.1.1), see Voice.swift ----
    var voiceButton = true
    /// `always` · `soon` · `unsure`
    var voiceAsk = "always"
    /// `app` or one of `Voice.languages`
    var voiceLang = "app"
    /// Listens as soon as the page opens.
    var voiceAuto = true
    /// The voice stays on the iPhone if it can recognise this language by itself.
    var voiceLocal = false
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
        realtime = ["on", "home", "off"].contains(v(.realtime, d.realtime)) ? v(.realtime, d.realtime) : "on"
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
        let old = UserDefaults.standard
        rankView = v(.rankView, old.string(forKey: "rank_view") ?? (old.bool(forKey: "rank_paid") ? "paid" : "all")); if !Self.rankViews.contains(rankView) { rankView = "all" }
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
        netSeen = v(.netSeen, d.netSeen); partySeen = v(.partySeen, d.partySeen); netRead = v(.netRead, d.netRead); netIpAsk = v(.netIpAsk, d.netIpAsk); netIpShare = v(.netIpShare, d.netIpShare)
        liveButton = v(.liveButton, d.liveButton); liveClock = v(.liveClock, d.liveClock)
        notifyGameFinished = v(.notifyGameFinished, d.notifyGameFinished); notifyModuleFinished = v(.notifyModuleFinished, d.notifyModuleFinished)
        notifyStopped = v(.notifyStopped, d.notifyStopped); notifyStandby = v(.notifyStandby, d.notifyStandby)
        notifyFreeClaimed = v(.notifyFreeClaimed, d.notifyFreeClaimed); notifyStarted = v(.notifyStarted, d.notifyStarted)
        notifyNews = v(.notifyNews, d.notifyNews)
        notifyVersion = v(.notifyVersion, d.notifyVersion)
        chatNote = v(.chatNote, d.chatNote); if !Self.chatNotes.contains(chatNote) { chatNote = "name" }
        chatReceipts = v(.chatReceipts, d.chatReceipts); chatSecret = v(.chatSecret, d.chatSecret); chatShade = v(.chatShade, d.chatShade)
        chatBurn = v(.chatBurn, d.chatBurn); if !ChatClient.burns.contains(chatBurn) { chatBurn = 0 }
        chatKeyDays = v(.chatKeyDays, d.chatKeyDays); if !ChatClient.keyChoices.contains(chatKeyDays) { chatKeyDays = 7 }
        chatKeepDays = v(.chatKeepDays, d.chatKeepDays); if !Self.chatKeeps.contains(chatKeepDays) { chatKeepDays = 0 }
        chatSyncWhat = v(.chatSyncWhat, d.chatSyncWhat).intersection(Self.chatShared)
        chatSyncMore = v(.chatSyncMore, d.chatSyncMore).intersection(Self.topics)
        let known = v(.chatSyncKnown, d.chatSyncKnown.subtracting(["voice"])).intersection(Self.topics) // until v3.0.3 nobody noted them
        if chatSyncMore.isSuperset(of: known) { chatSyncMore.formUnion(d.chatSyncKnown.subtracting(known)) }
        voiceButton = v(.voiceButton, d.voiceButton); voiceAuto = v(.voiceAuto, d.voiceAuto); voiceLocal = v(.voiceLocal, d.voiceLocal)
        voiceAsk = v(.voiceAsk, d.voiceAsk); if !Voice.asks.contains(voiceAsk) { voiceAsk = "always" }
        voiceLang = v(.voiceLang, d.voiceLang); if !Voice.languages.contains(where: { $0.app == voiceLang }) { voiceLang = "app" }
    }

    /// Puts every design setting back to the recommended value. What belongs to this phone stays, and so does all that other devices can share.
    mutating func resetDesign() {
        let old = self
        self = AppPrefs()
        (start, overview, hidden, lastOpen, pingId) = (old.start, old.overview, old.hidden, old.lastOpen, old.pingId)
        partySeen = old.partySeen
        (netSeen, netRead, nameFrom, nameOwn, nameSettings) = (old.netSeen, old.netRead, old.nameFrom, old.nameOwn, old.nameSettings)
        (chatSyncWhat, chatSyncMore) = (old.chatSyncWhat, old.chatSyncMore)
        for (name, text) in old.shared { _ = take(name, text) }
    }

    /// One setting that all devices can have in common: its name in the letters, its text, and how another text is set.
    private struct Common {
        var name: String, get: (AppPrefs) -> String, set: (inout AppPrefs, String) -> Bool

        static func flag(_ name: String, _ key: WritableKeyPath<AppPrefs, Bool>) -> Common {
            Common(name: name, get: { $0[keyPath: key] ? "1" : "0" }, set: { p, text in
                guard text == "1" || text == "0" else { return false }
                p[keyPath: key] = text == "1"
                return true
            })
        }
        static func pick<V: CustomStringConvertible>(_ name: String, _ key: WritableKeyPath<AppPrefs, V>, _ of: [V]) -> Common {
            Common(name: name, get: { $0[keyPath: key].description }, set: { p, text in
                guard let v = of.first(where: { $0.description == text }) else { return false }
                p[keyPath: key] = v
                return true
            })
        }
    }

    /// The same names and texts as in `Prefs.kt` and `chat_options.py` (v2.9.7). Before the underscore stands the topic the user can
    /// leave out. Never in here: design, colours and sizes, what belongs to this phone or to one PC, and anything secret.
    private static let common: [Common] = {
        var all: [Common] = [.pick("note", \.chatNote, chatNotes), .flag("receipts", \.chatReceipts), .flag("secret", \.chatSecret), .flag("shade", \.chatShade)]
        all += [.pick("burn", \.chatBurn, ChatClient.burns), .pick("keep", \.chatKeepDays, chatKeeps), .pick("keys", \.chatKeyDays, ChatClient.keyChoices)]
        all += [.flag("note_game", \.notifyGameFinished), .flag("note_done", \.notifyModuleFinished), .flag("note_stop", \.notifyStopped)]
        all += [.flag("note_standby", \.notifyStandby), .flag("note_free", \.notifyFreeClaimed), .flag("note_start", \.notifyStarted), .flag("note_news", \.notifyNews), .flag("note_version", \.notifyVersion)]
        all += [.flag("island_on", \.liveActivity), .flag("island_play", \.livePlaytime), .flag("island_ach", \.liveAchievements)]
        all += [.flag("island_free", \.liveFree), .flag("island_stop", \.liveButton), .flag("island_clock", \.liveClock)]
        all += [.pick("road_way", \.road, ["auto", "home", "only"])]
        all += [.pick("log_lines", \.logLines, logChoices), .pick("log_source", \.logSource, ["file", "app"]), .pick("log_every", \.logEvery, logPaces)]
        all += [.pick("log_replay", \.termReplay, ["once", "always"]), .pick("log_speed", \.termSpeed, [60, 150, 400, 0])]
        all += [.pick("ping_count", \.pingCount, [1, 3, 5, 10]), .flag("ping_jokes", \.pingJokes), .flag("ping_both", \.pingBoth)]
        all += [.pick("ping_dir", \.pingDir, ["both", "up", "down"]), .pick("ping_period", \.pingPeriod, ["day", "week", "all"])]
        all += [.flag("net_ask", \.netIpAsk), .flag("net_share", \.netIpShare), .flag("news_others", \.logOthers), .flag("news_tests", \.logTests)]
        all += [.pick("app_live", \.realtime, ["on", "home", "off"])]
        all += [.pick("app_refresh", \.refreshSeconds, Array(1...60)), .flag("app_confirm", \.confirmStop), .pick("app_rank", \.rankView, rankViews), .flag("app_tell", \.updateTell), .flag("app_maker", \.nameMaker)]
        all += [.flag("voice_button", \.voiceButton), .pick("voice_ask", \.voiceAsk, Voice.asks), .flag("voice_auto", \.voiceAuto), .flag("voice_local", \.voiceLocal)]
        all.append(Common(name: "voice_lang", get: { $0.voiceLang.lowercased() }, set: { p, text in // no capitals on the way
            guard let lang = (["app"] + Voice.languages.map(\.app)).first(where: { $0.lowercased() == text }) else { return false }
            p.voiceLang = lang
            return true
        }))
        return all
    }()
    /// What stands before the underscore, in the order of the settings.
    static let topics = ["note", "island", "road", "log", "ping", "net", "news", "app", "voice"]

    /// The settings as they travel to the other devices, see `ChatCircle`.
    var shared: [String: String] { Self.common.reduce(into: [:]) { $0[$1.name] = $1.get(self) } }
    /// What stays this phone's own.
    var kept: Set<String> {
        Set(Self.chatShared).subtracting(chatSyncWhat).union(Self.common.map(\.name).filter { name in name.contains("_") && !chatSyncMore.contains { name.hasPrefix($0 + "_") } })
    }

    /// Sets a value another device has set. false: only a newer version, or another kind of device, knows what that is.
    mutating func take(_ name: String, _ text: String) -> Bool { Self.common.first { $0.name == name }?.set(&self, text) ?? false }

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
