import Foundation
import Security

/// The phone's safe (Keychain): paired PCs and the app's settings, readable after the first unlock
/// (so the background check works). Pairings of the earlier Flutter app are taken over once.
enum Keychain {
    static let service = "io.github.rheinwolf.steamidle.remote.native"
    /// Where flutter_secure_storage kept them (the Flutter app until 1.3.7).
    static let flutterService = "flutter_secure_storage_service"

    /// `group`: the name under which the app and its widgets share an entry, nil = this program's own.
    private static func entry(_ account: String, _ service: String, _ group: String?) -> [String: Any] {
        var q: [String: Any] = [kSecClass as String: kSecClassGenericPassword, kSecAttrService as String: service, kSecAttrAccount as String: account]
        if let group { q[kSecAttrAccessGroup as String] = group }
        return q
    }

    static func read(_ account: String, service: String = service, group: String? = nil) -> Data? {
        var q = entry(account, service, group)
        q[kSecReturnData as String] = true; q[kSecMatchLimit as String] = kSecMatchLimitOne
        var out: AnyObject?
        return SecItemCopyMatching(q as CFDictionary, &out) == errSecSuccess ? out as? Data : nil
    }

    @discardableResult
    static func write(_ account: String, _ data: Data, service: String = service, group: String? = nil) -> Bool {
        let q = entry(account, service, group)
        let attrs: [String: Any] = [kSecValueData as String: data,
                                    kSecAttrAccessible as String: kSecAttrAccessibleAfterFirstUnlockThisDeviceOnly]
        if SecItemUpdate(q as CFDictionary, attrs as CFDictionary) == errSecSuccess { return true }
        var add = q; attrs.forEach { add[$0.key] = $0.value }
        return SecItemAdd(add as CFDictionary, nil) == errSecSuccess
    }
}

final class Store: @unchecked Sendable {
    static let shared = Store()
    private let lock = NSLock()
    private static let pcsKey = "pcs_v1", prefsKey = "prefs_v1"

    /// What the safe holds. Only the app itself opens it, so this copy is always right.
    private var pcs: [PC]?

    private func read() -> [PC] {
        if let d = Keychain.read(Self.pcsKey), let list = try? JSONDecoder().decode([PC].self, from: d) { return list }
        // first start after the Flutter app: take its pairings over
        if let d = Keychain.read(Self.pcsKey, service: Keychain.flutterService), let list = try? JSONDecoder().decode([PC].self, from: d) { return list }
        return []
    }

    func loadPCs() -> [PC] { change { _ in } }

    /// The only way to write: screen, background check and Shortcuts may all learn something at the same moment.
    /// Every PC gets its own key of this phone here, exactly once.
    @discardableResult
    func change(_ work: (inout [PC]) -> Void) -> [PC] {
        let (list, changed) = write(work)
        if changed { WidgetDesk.share(self) }
        return list
    }

    private func write(_ work: (inout [PC]) -> Void) -> ([PC], Bool) {
        lock.lock(); defer { lock.unlock() }
        let before = pcs ?? read()
        var list = before
        work(&list)
        for i in list.indices where list[i].key.isEmpty { list[i].key = SiaCrypto.newKey() }
        if list != before, let d = try? JSONEncoder().encode(list) { Keychain.write(Self.pcsKey, d) }
        if list != before || !list.isEmpty { pcs = list } // an empty answer may only mean that the phone is still locked
        return (list, list != before)
    }

    @discardableResult
    func update(_ id: String, _ change: (inout PC) -> Void) -> [PC] {
        self.change { list in for i in list.indices where list[i].id == id { change(&list[i]) } }
    }

    // MARK: - the demo (v2.9.9), the same rules as in Store.kt

    /// When the user was last seen in the demo, nil = it is not open. Never written down: a restart of the app always ends it.
    private var demoAt: Date?

    /// The PCs that count right now. While the demo lies open nobody hears of the real ones, and otherwise they hear nothing of the demo.
    static func inView(_ pcs: [PC], demo: Bool) -> [PC] {
        let real = pcs.filter { $0.id != Demo.id }
        return demo || real.isEmpty ? pcs.filter { $0.id == Demo.id } : real
    }
    func inView() -> [PC] {
        let all = loadPCs()
        lock.lock(); defer { lock.unlock() }
        return Self.inView(all, demo: demoAt != nil)
    }

    /// The demo was opened, seen again or left. The real PCs were not asked meanwhile, so their offline alarm starts afresh.
    func demo(_ open: Bool, now: Date = Date()) {
        lock.lock()
        let left = demoAt != nil && !open
        demoAt = open ? now : nil
        lock.unlock()
        if left { change { list in for i in list.indices { Self.afresh(&list[i], now) } } }
        if left || open { WidgetDesk.share(self) }
    }
    /// Since when nobody has looked into the open demo, nil = it is not open.
    var demoSince: Date? { lock.lock(); defer { lock.unlock() }; return demoAt }
    static func afresh(_ pc: inout PC, _ now: Date) {
        if pc.id != Demo.id, pc.lastOkMs > 0, !pc.offlineAlerted { pc.lastOkMs = Int(now.timeIntervalSince1970 * 1000) }
    }

    /// The app went out of sight long ago with the demo open: the real PCs must not stay silent for ever because of that.
    func endForgottenDemo(now: Date = Date()) {
        lock.lock()
        let forgotten = demoAt.map { now.timeIntervalSince($0) > 3600 } ?? false
        lock.unlock()
        if forgotten { demo(false, now: now) }
    }

    func loadPrefs() -> AppPrefs {
        lock.lock(); defer { lock.unlock() }
        if let d = Keychain.read(Self.prefsKey), let p = try? JSONDecoder().decode(AppPrefs.self, from: d) { return p }
        if let d = Keychain.read(Self.prefsKey, service: Keychain.flutterService),
           let p = try? JSONDecoder().decode(AppPrefs.self, from: d) { return p }
        return AppPrefs()
    }

    func savePrefs(_ p: AppPrefs) {
        lock.lock()
        if let d = try? JSONEncoder().encode(p) { Keychain.write(Self.prefsKey, d) }
        lock.unlock()
        WidgetDesk.share(self)
    }
}
