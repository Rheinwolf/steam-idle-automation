import UIKit

/// What this phone is called on the PC (v5.1.1). Since iOS 16 an app only hears "iPhone" when it asks for the name in
/// Settings, unless Apple gives it a special right. So the exact model stands in, until a Shortcut brings the real name.
enum PhoneName {
    /// `auto` (the name from Settings, else the model) · `model` · `own`
    static let ways = ["auto", "model", "own"]
    static let limit = 40

    static func clean(_ text: String) -> String {
        let plain = text.components(separatedBy: .controlCharacters).joined(separator: " ")
        return String(plain.trimmingCharacters(in: .whitespacesAndNewlines).prefix(limit)).trimmingCharacters(in: .whitespaces)
    }

    /// Says nothing: every phone is called that for an app without the right.
    static func generic(_ name: String) -> Bool { ["", "iphone", "ipad", "ipod touch"].contains(name.lowercased()) }

    static func of(_ p: AppPrefs, system: String, model: String) -> String {
        let own = clean(p.nameOwn), heard = clean(p.nameSettings), told = clean(system)
        if p.nameFrom == "own", !own.isEmpty { return own }
        if p.nameFrom != "model" {
            if !generic(told) { return told }
            if !generic(heard) { return heard }
        }
        return shown(p, model)
    }

    /// The model, with its maker in front if the user wants that (v5.2.5): "Apple iPhone 17 Pro".
    static func shown(_ p: AppPrefs, _ model: String) -> String { p.nameMaker ? "Apple \(model)" : model }

    @MainActor static func now(_ p: AppPrefs = Store.shared.loadPrefs()) -> String { of(p, system: UIDevice.current.name, model: model) }

    /// "iPhone 17 Pro"; a device newer than this app is just an "iPhone".
    @MainActor static var model: String { models[hardware] ?? UIDevice.current.model }

    /// "iPhone18,1"
    static var hardware: String {
        if let sim = ProcessInfo.processInfo.environment["SIMULATOR_MODEL_IDENTIFIER"] { return sim }
        var info = utsname()
        uname(&info)
        return withUnsafeBytes(of: info.machine) { String(decoding: $0.prefix { $0 != 0 }, as: UTF8.self) }
    }

    /// Everything that runs iOS 17 or newer. Checked by a test: no number twice.
    static let models: [String: String] = Dictionary(list.split(separator: "\n").flatMap { line -> [(String, String)] in
        let parts = line.split(separator: "=").map { $0.trimmingCharacters(in: .whitespaces) }
        return parts[1].split(separator: " ").map { (String($0), parts[0]) }
    }, uniquingKeysWith: { first, _ in first })

    static let list = """
    iPhone XS = iPhone11,2
    iPhone XS Max = iPhone11,4 iPhone11,6
    iPhone XR = iPhone11,8
    iPhone 11 = iPhone12,1
    iPhone 11 Pro = iPhone12,3
    iPhone 11 Pro Max = iPhone12,5
    iPhone SE (2nd generation) = iPhone12,8
    iPhone 12 mini = iPhone13,1
    iPhone 12 = iPhone13,2
    iPhone 12 Pro = iPhone13,3
    iPhone 12 Pro Max = iPhone13,4
    iPhone 13 Pro = iPhone14,2
    iPhone 13 Pro Max = iPhone14,3
    iPhone 13 mini = iPhone14,4
    iPhone 13 = iPhone14,5
    iPhone SE (3rd generation) = iPhone14,6
    iPhone 14 = iPhone14,7
    iPhone 14 Plus = iPhone14,8
    iPhone 14 Pro = iPhone15,2
    iPhone 14 Pro Max = iPhone15,3
    iPhone 15 = iPhone15,4
    iPhone 15 Plus = iPhone15,5
    iPhone 15 Pro = iPhone16,1
    iPhone 15 Pro Max = iPhone16,2
    iPhone 16 Pro = iPhone17,1
    iPhone 16 Pro Max = iPhone17,2
    iPhone 16 = iPhone17,3
    iPhone 16 Plus = iPhone17,4
    iPhone 16e = iPhone17,5
    iPhone 17 Pro = iPhone18,1
    iPhone 17 Pro Max = iPhone18,2
    iPhone 17 = iPhone18,3
    iPhone Air = iPhone18,4
    iPhone 17e = iPhone18,5
    iPhone 18 Pro = iPhone19,2
    iPhone 18 Pro Max = iPhone19,3 iPhone19,7
    iPhone Duo = iPhone19,4
    iPad (6th generation) = iPad7,5 iPad7,6
    iPad (7th generation) = iPad7,11 iPad7,12
    iPad (8th generation) = iPad11,6 iPad11,7
    iPad (9th generation) = iPad12,1 iPad12,2
    iPad (10th generation) = iPad13,18 iPad13,19
    iPad (A16) = iPad15,7 iPad15,8
    iPad mini (5th generation) = iPad11,1 iPad11,2
    iPad mini (6th generation) = iPad14,1 iPad14,2
    iPad mini (A17 Pro) = iPad16,1 iPad16,2
    iPad Air (3rd generation) = iPad11,3 iPad11,4
    iPad Air (4th generation) = iPad13,1 iPad13,2
    iPad Air (5th generation) = iPad13,16 iPad13,17
    iPad Air 11" (M2) = iPad14,8 iPad14,9
    iPad Air 13" (M2) = iPad14,10 iPad14,11
    iPad Air 11" (M3) = iPad15,3 iPad15,4
    iPad Air 13" (M3) = iPad15,5 iPad15,6
    iPad Air 11" (M4) = iPad16,8 iPad16,9
    iPad Air 13" (M4) = iPad16,10 iPad16,11
    iPad Pro 10.5" = iPad7,3 iPad7,4
    iPad Pro 11" = iPad8,1 iPad8,2 iPad8,3 iPad8,4
    iPad Pro 11" (2nd generation) = iPad8,9 iPad8,10
    iPad Pro 11" (3rd generation) = iPad13,4 iPad13,5 iPad13,6 iPad13,7
    iPad Pro 11" (4th generation) = iPad14,3 iPad14,4
    iPad Pro 11" (M4) = iPad16,3 iPad16,4
    iPad Pro 11" (M5) = iPad17,1 iPad17,2
    iPad Pro 12.9" (2nd generation) = iPad7,1 iPad7,2
    iPad Pro 12.9" (3rd generation) = iPad8,5 iPad8,6 iPad8,7 iPad8,8
    iPad Pro 12.9" (4th generation) = iPad8,11 iPad8,12
    iPad Pro 12.9" (5th generation) = iPad13,8 iPad13,9 iPad13,10 iPad13,11
    iPad Pro 12.9" (6th generation) = iPad14,5 iPad14,6
    iPad Pro 13" (M4) = iPad16,5 iPad16,6
    iPad Pro 13" (M5) = iPad17,3 iPad17,4
    """
}
