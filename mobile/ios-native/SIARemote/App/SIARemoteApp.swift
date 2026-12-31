import SwiftUI
import UIKit
import UserNotifications

@main
struct SIARemoteApp: App {
    @UIApplicationDelegateAdaptor private var phone: PhoneDelegate
    @State private var model = AppModel()
    @Environment(\.scenePhase) private var phase

    init() {
        L10n.setUp()
        Background.register()
        LiveKeeper.hook()
        UNUserNotificationCenter.current().delegate = NotificationDelegate.shared
    }

    var body: some Scene {
        WindowGroup {
            RootView()
                .environment(model)
                .onAppear { model.start() }
                .onOpenURL { model.follow($0) }
                #if DEBUG
                .task { await Rehearsal.run(model) }
                #endif
        }
        .onChange(of: phase) { _, p in
            if p != .inactive { model.seeDemo() } // out of sight it counts how long a demo stays open
            if p == .active { model.wakeUp() }
            if p == .background && model.pcs.contains(where: { $0.notify }) { Background.schedule() }
        }
    }
}

/// What only the old kind of app object hears: Apple's push (v2.3.7).
final class PhoneDelegate: NSObject, UIApplicationDelegate {
    func application(_ application: UIApplication, didRegisterForRemoteNotificationsWithDeviceToken deviceToken: Data) {
        Task { await ApplePush.got(deviceToken) }
    }

    func application(_ application: UIApplication, didReceiveRemoteNotification userInfo: [AnyHashable: Any],
                     fetchCompletionHandler completionHandler: @escaping (UIBackgroundFetchResult) -> Void) {
        let pc = userInfo["pc"] as? String
        Task { await Background.checkAll(pushed: pc); completionHandler(.newData) }
    }
}

/// Shows notifications also while the app is open.
final class NotificationDelegate: NSObject, UNUserNotificationCenterDelegate, @unchecked Sendable {
    static let shared = NotificationDelegate()
    func userNotificationCenter(_ center: UNUserNotificationCenter, willPresent notification: UNNotification,
                                withCompletionHandler completionHandler: @escaping (UNNotificationPresentationOptions) -> Void) {
        completionHandler([.banner, .sound])
    }

    /// A tap on a notification opens the page it is about.
    func userNotificationCenter(_ center: UNUserNotificationCenter, didReceive response: UNNotificationResponse,
                                withCompletionHandler completionHandler: @escaping () -> Void) {
        let link = (response.notification.request.content.userInfo["route"] as? String).flatMap(URL.init(string:))
        Task { @MainActor in
            if let link { AppModel.running?.follow(link) }
            completionHandler()
        }
    }
}

struct RootView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.horizontalSizeClass) private var width
    @Environment(\.scenePhase) private var phase

    var body: some View {
        let p = model.prefs
        let design = Design(p)
        let demo = model.openId == Demo.id
        ZStack(alignment: .bottom) {
            Backdrop(style: p.background, speed: p.backgroundSpeed, accent: design.accent,
                     art: !p.showCovers ? nil : model.status?.active.first?.headerURL)
            if model.openId != nil {
                remote(banner: demo && width != .regular)
                    .id(model.openId) // another PC starts on its first page
                    // on an iPad the tabs sit in the middle of the top, so the banner moves next to the share button
                    .overlay(alignment: .topTrailing) { if demo && width == .regular { DemoBanner().padding(.top, 8).padding(.trailing, 76) } }
                    .transition(.move(edge: .trailing).combined(with: .opacity))
            } else if model.loaded {
                PCListView().transition(.move(edge: .leading).combined(with: .opacity))
            }
            if let toast = model.toast {
                Toast(text: toast).padding(.bottom, 96).zIndex(10)
            }
        }
        .id(model.dialect) // every text is read anew
        .overlay { if phase != .active && p.chatShade && model.chatting { ChatShade() } }
        .animation(.spring(duration: 0.45), value: model.openId)
        .environment(\.design, design)
        .tint(design.accent)
        .preferredColorScheme(p.scheme == "light" ? .light : (p.scheme == "system" ? nil : .dark))
    }

    /// On an iPhone the banner has a line of its own above the pages. As an inset it lay on their titles: the bars of the pages inside the tabs know nothing of it.
    @ViewBuilder private func remote(banner: Bool) -> some View {
        if banner {
            VStack(spacing: 4) {
                DemoBanner()
                RemoteView()
            }
        } else {
            RemoteView()
        }
    }
}

#if DEBUG
/// Only in test builds: `SIA_DEMO=1` opens the demo, `SIA_PAIR=<link of the PC>` pairs at start, `SIA_MAIN=1` switches the overview off and `SIA_ROUTE=steamidle://game/440` opens a page,
/// so the simulator can take pictures of every page without a finger (packaging/ios_screenshots.sh).
@MainActor
enum Rehearsal {
    static func run(_ model: AppModel) async {
        let env = ProcessInfo.processInfo.environment
        if env["SIA_DEMO"] != nil { await model.openDemo() }
        if let link = env["SIA_PAIR"], model.openId == nil {
            _ = await model.pair(Pairing.parse(link))
            if model.openId == nil, let pc = model.pcs.first { await model.open(pc.id) }
        }
        if env["SIA_MAIN"] != nil { model.setOverview(false) }
        if let route = env["SIA_ROUTE"].flatMap(URL.init(string:)) {
            try? await Task.sleep(for: .seconds(1.5))
            model.follow(route)
            if ["chats", "talk"].contains(route.host()) {
                try? await Task.sleep(for: .seconds(2))
                model.talk { chat in
                    if route.host() == "chats" {
                        let room = chat.setGroup("", "War Room", Array(chat.state.people.keys))
                        chat.write(room, "Gentlemen, you can't fight in here!"); chat.write("old", "Where are you?")
                    } else {
                        chat.write("pc", "Is the line secure?"); chat.write("pc", "Launch code: 00000000", secret: true, burn: 60)
                    }
                }
            }
            if route.host() == "ping" { // three presses, so the picture has something to show
                for _ in 0..<3 { try? await Task.sleep(for: .seconds(1)); await model.measure() }
            }
        }
    }
}
#endif
