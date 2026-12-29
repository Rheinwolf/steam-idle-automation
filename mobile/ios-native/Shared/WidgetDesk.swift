import Foundation
import ImageIO
import UniformTypeIdentifiers
import WidgetKit

/// What the app tells its widgets, so that they can ask the PCs by themselves (v3.1.3). It only ever goes this way:
/// the widgets never write about a PC, because the app's own list is the one that counts.
struct WidgetShare: Codable, Equatable {
    var pcs: [PC] = []
    /// The PC a widget shows unless it was given another one.
    var main = ""
    var road = "auto", covers = true, accent = "steam"
    /// When the user was last seen in the demo, nil = it is not open.
    var demo: Date?
    /// The dialect the app speaks (v3.6.9), nil or "" = the language of the phone.
    var dialect: String?

    init(pcs: [PC], prefs: AppPrefs, demo: Date?) {
        dialect = L10n.dialect
        self.pcs = pcs.map { pc in
            var pc = pc // what changes all the time is nobody's business here
            pc.lastSeq = -1; pc.lastOkMs = 0; pc.offlineAlerted = false; pc.told = ""
            return pc
        }
        main = prefs.lastOpen; road = prefs.road; covers = prefs.showCovers; accent = prefs.accent; self.demo = demo
    }

    /// The same rule as in the app: the demo and the real PCs never show up together, and a forgotten demo ends after an hour.
    func inView(_ now: Date = Date()) -> [PC] { Store.inView(pcs, demo: demo.map { now.timeIntervalSince($0) < 3600 } ?? false) }
    func pc(_ id: String?, _ now: Date = Date()) -> PC? {
        let list = inView(now)
        return list.first { $0.id == id } ?? list.first { $0.id == main } ?? list.first
    }

    /// Worth painting the widgets anew: anything but the clock of the demo.
    func looksLike(_ other: WidgetShare) -> Bool {
        var a = self, b = other
        a.demo = a.demo == nil ? nil : .distantPast; b.demo = b.demo == nil ? nil : .distantPast
        return a == b
    }
}

/// Where the app and its widgets hand things to each other, and where the PCs are asked for the widgets.
enum WidgetDesk {
    static let kind = "progress"
    static func reload() { WidgetCenter.shared.reloadTimelines(ofKind: kind) }

    // MARK: - what the app shares

    private static let lock = NSLock()
    nonisolated(unsafe) private static var shared: WidgetShare?

    /// PCs, settings or the demo have changed. Only the app does this.
    static func share(_ store: Store) {
        guard !SharedBox.inWidget else { return }
        let new = WidgetShare(pcs: store.loadPCs(), prefs: store.loadPrefs(), demo: store.demoSince)
        lock.lock()
        let old = shared
        var stored = old == new
        if !stored, let data = try? JSONEncoder().encode(new), SharedBox.putSecret("share", data) { shared = new; stored = true }
        lock.unlock()
        if stored, old.map({ !new.looksLike($0) }) ?? true { reload() }
    }

    static func share() -> WidgetShare? {
        let share = SharedBox.secret("share").flatMap { try? JSONDecoder().decode(WidgetShare.self, from: $0) }
        if SharedBox.inWidget, let share, (share.dialect ?? "") != L10n.dialect { L10n.dialect = share.dialect ?? "" }
        return share
    }

    /// The widget could read what the app wrote. Now the app knows as well.
    static func greet() {
        if SharedBox.get("hello") == nil { SharedBox.put("hello", Data("\"hello\"".utf8)) }
    }

    // MARK: - the numbers

    private static func place(_ pc: String) -> String { "news-" + SiaCrypto.sha256Hex(Data(pc.utf8)).prefix(16) }
    static func news(_ pc: String) -> WidgetNews? { SharedBox.get(place(pc)).flatMap { try? JSONDecoder().decode(WidgetNews.self, from: $0) } }
    static func save(_ pc: String, _ news: WidgetNews) { if let data = try? JSONEncoder().encode(news) { SharedBox.put(place(pc), data) } }

    /// The app has fresh numbers anyway. true: they were worth handing on.
    static func tell(_ pc: PC, _ status: Status, now: Date = Date()) -> Bool {
        let new = WidgetNews(status, now: now)
        if let old = news(pc.id), !new.turned(old) {
            let age = now.timeIntervalSince(old.tried)
            // while the app is open the numbers move all the time; more often than this nobody looks
            if age >= 0, age < (new.sameFace(old) ? 900 : 60) { return false }
        }
        save(pc.id, new)
        reload()
        return true
    }

    /// Unlocking achievements cannot be undone and the app asks before it starts, so a widget only ever stops that.
    static let acts: Set<String> = ["playtime_start", "playtime_stop", "achievements_stop", "free_start", "free_stop"]

    /// Two widgets for the same PC share one question.
    private actor Line {
        private var open: [String: Task<WidgetNews, Never>] = [:]
        func ask(_ pc: PC, _ seconds: Int) async -> WidgetNews {
            if let same = open[pc.id] { return await same.value }
            let mine = Task { await WidgetDesk.ask(pc, seconds: seconds) }
            open[pc.id] = mine
            let news = await mine.value
            open[pc.id] = nil
            return news
        }
    }
    private static let line = Line()

    /// For the widget's own clock: the numbers it has, or new ones when those are older than `every` minutes.
    static func look(_ pc: PC, every: Int, asleep: Bool = false, now: Date = Date()) async -> WidgetNews? {
        let old = news(pc.id)
        if pc.id == Demo.id { return old } // it lives in the app; here a second one would tell another story
        guard WidgetNews.due(old, every: every, asleep: asleep, now: now) else { return old }
        return await line.ask(pc, 18) // iOS gives a widget little time
    }

    /// Asks the PC, after a command if there is one. It never fails: what went wrong stands in the news.
    static func ask(_ pc: PC, _ act: String = "", seconds: Int = 25) async -> WidgetNews {
        let api = API(pc: pc) { work in if !SharedBox.inWidget { Store.shared.update(pc.id, work) } }
        var new: WidgetNews
        do {
            if pc.gone { throw ApiError.signedOut }
            if !act.isEmpty {
                try await api.action(act)
                try? await Task.sleep(for: .seconds(1)) // the PC needs a moment to begin
            }
            let answer = Task { try await api.status() }
            let clock = Task { try await Task.sleep(for: .seconds(seconds)); answer.cancel() }
            defer { clock.cancel() }
            let status = try await answer.value
            new = WidgetNews(status, now: Date())
            // the Live Activity and Control Center belong to the main PC
            if !SharedBox.inWidget, (try? Remote.pc())?.id == pc.id { await Remote.news?(pc, status) }
        } catch {
            new = WidgetNews.without(news(pc.id), WidgetNews.trouble(error), now: Date())
        }
        save(pc.id, new)
        return new
    }
}

/// Pictures of one game from Steam, best one first. Old and very new games lack some of them.
enum SteamArt {
    private static func url(_ appid: Int, _ file: String) -> URL? {
        appid > 0 && !Demo.isDemo(appid) ? URL(string: "https://cdn.cloudflare.steamstatic.com/steam/apps/\(appid)/\(file)") : nil
    }
    static func portrait(_ appid: Int) -> [URL] { ["library_600x900.jpg", "header.jpg"].compactMap { url(appid, $0) } }
    static func wide(_ appid: Int) -> [URL] { ["library_hero.jpg", "header.jpg"].compactMap { url(appid, $0) } }
    static func small(_ appid: Int) -> [URL] { ["capsule_184x69.jpg", "header.jpg"].compactMap { url(appid, $0) } }
}

/// Small copies of the covers, because a widget may not hold big pictures.
enum Covers {
    static func fetch(_ ids: [Int]) async {
        await withTaskGroup(of: Void.self) { group in
            for id in ids where !FileManager.default.fileExists(atPath: SharedBox.picture(id).path) { group.addTask { await one(id) } }
        }
    }

    private static func one(_ id: Int) async {
        for url in SteamArt.portrait(id) {
            guard let (data, answer) = try? await URLSession.shared.data(for: URLRequest(url: url, timeoutInterval: 6)),
                  (answer as? HTTPURLResponse)?.statusCode == 200, let small = shrink(data) else { continue }
            try? small.write(to: SharedBox.picture(id), options: .atomic)
            return
        }
    }

    static func shrink(_ data: Data, to side: Int = 300) -> Data? {
        let options: [CFString: Any] = [kCGImageSourceCreateThumbnailFromImageAlways: true, kCGImageSourceThumbnailMaxPixelSize: side,
                                        kCGImageSourceCreateThumbnailWithTransform: true]
        guard let source = CGImageSourceCreateWithData(data as CFData, nil),
              let image = CGImageSourceCreateThumbnailAtIndex(source, 0, options as CFDictionary) else { return nil }
        let out = NSMutableData()
        guard let target = CGImageDestinationCreateWithData(out, UTType.jpeg.identifier as CFString, 1, nil) else { return nil }
        CGImageDestinationAddImage(target, image, [kCGImageDestinationLossyCompressionQuality: 0.8] as CFDictionary)
        return CGImageDestinationFinalize(target) ? out as Data : nil
    }
}
