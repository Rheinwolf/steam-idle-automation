import CryptoKit
import Foundation

/// Where the messenger of every PC lies: one file per PC, sealed with AES-256-GCM. The key is in the Keychain and never leaves
/// this phone, and the files do not go into a backup. Screen and background check share the same `ChatClient`, otherwise they
/// would overwrite each other's letters.
@MainActor
final class ChatVault {
    static let shared = ChatVault()
    /// The safe does not open right now, e.g. before the phone was unlocked once. Then nothing may be made anew.
    struct Shut: Error {}

    private let folder: URL
    private let fetchKey: () throws -> SymmetricKey
    private var open: [String: ChatClient] = [:]

    init(folder: URL? = nil, key: (() throws -> SymmetricKey)? = nil) {
        self.folder = folder ?? URL.applicationSupportDirectory.appending(path: "chat", directoryHint: .isDirectory)
        fetchKey = key ?? Self.key
    }

    func chat(_ id: String) throws -> ChatClient {
        if let there = open[id] { return there }
        if id == Demo.id {      // invented people: no key, no file, and the demo also works where there is no Keychain
            let demo = ChatClient(nil)
            tune(demo, Store.shared.loadPrefs())
            open[id] = demo
            return demo
        }
        let key = try fetchKey(), file = file(id)
        var state: ChatState?
        if FileManager.default.fileExists(atPath: file.path) {
            guard let sealed = try? Data(contentsOf: file) else { throw Shut() }
            // a file that does not open belongs to another key: this phone starts anew, and the others are told about its new number
            if let box = try? AES.GCM.SealedBox(combined: sealed), let plain = try? AES.GCM.open(box, using: key, authenticating: Data(id.utf8)) {
                state = try? JSONDecoder().decode(ChatState.self, from: plain)
            }
        }
        weak var who: ChatClient?
        let made = ChatClient(state, keep: { [weak self] state in
            guard let self, let who, self.open[id] === who else { return } // forgotten meanwhile
            try self.save(id, state, key)
        })
        who = made
        tune(made, Store.shared.loadPrefs())
        open[id] = made
        return made
    }

    func tune(_ p: AppPrefs) { open.values.forEach { tune($0, p) } }
    private func tune(_ c: ChatClient, _ p: AppPrefs) {
        c.receipts = p.chatReceipts; c.keyDays = p.chatKeyDays; c.keepDays = p.chatKeepDays
        c.own(p.shared, skip: Set(AppPrefs.chatShared).subtracting(p.chatSyncWhat), groups: p.chatSyncWhat.contains("groups"))
    }

    /// Set by `follow` until the app shows them.
    var fresh: AppPrefs?

    /// Sets here what another device has changed (v2.9.5), after a round with the PC `id`. The settings count for the whole phone,
    /// so its other PCs hear of it too.
    func follow(_ id: String) {
        guard let from = open[id]?.state.circle, !from.wanted.isEmpty else { return }
        var p = Store.shared.loadPrefs(), took: [String: ChatCircle.Value] = [:]
        for (name, text) in from.wanted where p.take(name, text) { took[name] = from.values[name] }
        if took.isEmpty { return }
        if id != Demo.id { for pc in Store.shared.loadPCs() { _ = try? chat(pc.id) } }
        open.values.forEach { $0.follow(took) }
        Store.shared.savePrefs(p)
        tune(p)
        fresh = p
    }

    func forget(_ id: String) {
        open[id] = nil
        try? FileManager.default.removeItem(at: file(id))
    }

    private func file(_ id: String) -> URL { folder.appending(path: id.filter { $0.isLetter || $0.isNumber }) }

    private func save(_ id: String, _ state: ChatState, _ key: SymmetricKey) throws {
        var place = folder
        if !FileManager.default.fileExists(atPath: folder.path) {
            try FileManager.default.createDirectory(at: folder, withIntermediateDirectories: true)
            var values = URLResourceValues()
            values.isExcludedFromBackup = true
            try place.setResourceValues(values)
        }
        guard let sealed = try AES.GCM.seal(JSONEncoder().encode(state), using: key, authenticating: Data(id.utf8)).combined else { throw Shut() }
        try sealed.write(to: file(id), options: [.atomic, .completeFileProtectionUntilFirstUserAuthentication])
    }

    /// Made once. Only when the Keychain says clearly that there is none; a locked one would cost all chats.
    private static func key() throws -> SymmetricKey {
        let account = "chat_v1"
        let q: [String: Any] = [kSecClass as String: kSecClassGenericPassword, kSecAttrService as String: Keychain.service, kSecAttrAccount as String: account,
                                kSecReturnData as String: true, kSecMatchLimit as String: kSecMatchLimitOne]
        var out: AnyObject?
        switch SecItemCopyMatching(q as CFDictionary, &out) {
        case errSecSuccess:
            guard let data = out as? Data, data.count == 32 else { throw Shut() }
            return SymmetricKey(data: data)
        case errSecItemNotFound:
            let key = SymmetricKey(size: .bits256)
            guard Keychain.write(account, key.withUnsafeBytes { Data($0) }) else { throw Shut() }
            return key
        default: throw Shut()
        }
    }
}

/// The post office is the PC: docs/REMOTE_API.md, "Messenger".
struct ChatLine: ChatPost {
    let api: API
    func hello(_ card: ChatCard) async throws -> [String: Any] { try await api.chat("POST", "hello", ["card": card.json]) }
    func people() async throws -> [String: Any] { try await api.chat("GET", "people") }
    func send(to: String, n: String, letter: String, quiet: Bool) async throws -> String {
        J.s(try await api.chat("POST", "send", ["to": to, "n": n, "l": letter, "quiet": quiet])["refused"])
    }
    func box() async throws -> [BoxLetter] {
        J.ml(try await api.chat("GET", "box")["letters"]).map { BoxLetter(q: J.i($0["q"]), from: J.s($0["from"]), letter: J.s($0["l"])) }
    }
    func got(_ numbers: [Int]) async throws { _ = try await api.chat("POST", "got", ["q": numbers]) }
}

/// The notification about one chat; `chat` is empty when it does not say which.
struct ChatNote: Equatable, Sendable {
    var chat: String, title: String, text: String

    /// A device asks for the same settings.
    static func ask(_ s: ChatState, _ who: String, _ note: String) -> ChatNote { ChatNote(chat: "", title: t("ch_title"), text: note == "some" ? t("ch_note_one") : t("ch_sync_ask", s.title(who))) }

    /// As much as the user wants to have on the lock screen. A secret message never shows its text.
    static func of(_ s: ChatState, _ news: [NewMsg], _ note: String) -> [ChatNote] {
        if news.isEmpty || note == "off" { return [] }
        func many(_ n: Int) -> String { n > 1 ? t("ch_note_many", n) : t("ch_note_one") }
        if note == "some" { return [ChatNote(chat: "", title: t("ch_title"), text: many(news.count))] }
        return Dictionary(grouping: news, by: \.chat).filter { s.chats[$0.key] != nil }.sorted { $0.value.last!.msg.t < $1.value.last!.msg.t }.map { chat, all in
            let msg = all.last!.msg
            let from = [s.title(msg.from), chat == msg.from ? "" : s.title(chat)].filter { !$0.isEmpty }.joined(separator: " · ")
            if note == "full", !msg.secret { return ChatNote(chat: chat, title: from, text: String(msg.text.prefix(200))) }
            return ChatNote(chat: chat, title: t("ch_title"), text: all.count > 1 ? "\(from): \(many(all.count))" : t("ch_note_from", from))
        }
    }
}
