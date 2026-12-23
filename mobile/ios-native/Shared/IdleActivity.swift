import ActivityKit
import Foundation

/// The Live Activity on the lock screen and in the Dynamic Island.
struct IdleActivity: ActivityAttributes {
    struct ContentState: Codable, Hashable {
        var glance: Glance
        /// The user's choices from the settings.
        var button = true
        var clock = true
    }

    var pcId: String
    var accent: String
}
