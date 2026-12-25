import Foundation
import Security

/// The phone's safe (Keychain): paired PCs and the app's settings, readable after the first unlock
/// (so the background check works). Pairings of the earlier Flutter app are taken over once.
enum Keychain {
    static let service = "io.github.rheinwolf.steamidle.remote.native"
    /// Where flutter_secure_storage kept them (the Flutter app until 3.8.0).
    static let flutterService = "flutter_secure_storage_service"

    static func read(_ account: String, service: String = service) -> Data? {
        let q: [String: Any] = [kSecClass as String: kSecClassGenericPassword, kSecAttrService as String: service,
                                kSecAttrAccount as String: account, kSecReturnData as String: true,
                                kSecMatchLimit as String: kSecMatchLimitOne]
        var out: AnyObject?
        return SecItemCopyMatching(q as CFDictionary, &out) == errSecSuccess ? out as? Data : nil
    }

    @discardableResult
    static func write(_ account: String, _ data: Data) -> Bool {
        let q: [String: Any] = [kSecClass as String: kSecClassGenericPassword, kSecAttrService as String: service,
                                kSecAttrAccount as String: account]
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
        lock.lock(); defer { lock.unlock() }
        let before = pcs ?? read()
        var list = before
        work(&list)
        for i in list.indices where list[i].key.isEmpty { list[i].key = SiaCrypto.newKey() }
        if list != before, let d = try? JSONEncoder().encode(list) { Keychain.write(Self.pcsKey, d) }
        if list != before || !list.isEmpty { pcs = list } // an empty answer may only mean that the phone is still locked
        return list
    }

    @discardableResult
    func update(_ id: String, _ change: (inout PC) -> Void) -> [PC] {
        self.change { list in for i in list.indices where list[i].id == id { change(&list[i]) } }
    }

    func loadPrefs() -> AppPrefs {
        lock.lock(); defer { lock.unlock() }
        if let d = Keychain.read(Self.prefsKey), let p = try? JSONDecoder().decode(AppPrefs.self, from: d) { return p }
        if let d = Keychain.read(Self.prefsKey, service: Keychain.flutterService),
           let p = try? JSONDecoder().decode(AppPrefs.self, from: d) { return p }
        return AppPrefs()
    }

    func savePrefs(_ p: AppPrefs) {
        lock.lock(); defer { lock.unlock() }
        if let d = try? JSONEncoder().encode(p) { Keychain.write(Self.prefsKey, d) }
    }
}
