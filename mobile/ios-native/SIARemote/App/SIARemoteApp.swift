import SwiftUI
import UserNotifications

@main
struct SIARemoteApp: App {
    @State private var model = AppModel()
    @Environment(\.scenePhase) private var phase

    init() {
        L10n.setUp()
        Background.register()
        UNUserNotificationCenter.current().delegate = NotificationDelegate.shared
    }

    var body: some Scene {
        WindowGroup {
            RootView()
                .environment(model)
                .onAppear { model.start() }
        }
        .onChange(of: phase) { _, p in
            if p == .background && model.pcs.contains(where: { $0.notify }) { Background.schedule() }
        }
    }
}

/// Shows notifications also while the app is open.
final class NotificationDelegate: NSObject, UNUserNotificationCenterDelegate, @unchecked Sendable {
    static let shared = NotificationDelegate()
    func userNotificationCenter(_ center: UNUserNotificationCenter, willPresent notification: UNNotification,
                                withCompletionHandler completionHandler: @escaping (UNNotificationPresentationOptions) -> Void) {
        completionHandler([.banner, .sound])
    }
}

struct RootView: View {
    @Environment(AppModel.self) private var model

    var body: some View {
        let p = model.prefs
        let design = Design(p)
        ZStack(alignment: .bottom) {
            Backdrop(style: p.background, speed: p.backgroundSpeed, accent: design.accent,
                     art: model.status?.active.first?.headerURL)
            if model.openId != nil {
                RemoteView().transition(.move(edge: .trailing).combined(with: .opacity))
            } else {
                PCListView().transition(.move(edge: .leading).combined(with: .opacity))
            }
            if let toast = model.toast {
                Toast(text: toast).padding(.bottom, 96).zIndex(10)
            }
        }
        .animation(.spring(duration: 0.45), value: model.openId)
        .environment(\.design, design)
        .tint(design.accent)
        .preferredColorScheme(p.scheme == "light" ? .light : (p.scheme == "system" ? nil : .dark))
    }
}
