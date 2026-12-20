import Cocoa
import FlutterMacOS

class MainFlutterWindow: NSWindow {
  override func awakeFromNib() {
    let flutterViewController = FlutterViewController()
    let windowFrame = self.frame
    self.contentViewController = flutterViewController
    self.setFrame(windowFrame, display: true)

    RegisterGeneratedPlugins(registry: flutterViewController)

    // "Steam Idle Automation v3.6.9 (Flutter/Dart)", like the Windows and Linux windows.
    let version = Bundle.main.infoDictionary?["CFBundleShortVersionString"] as? String ?? ""
    self.title = version.isEmpty ? "Steam Idle Automation (Flutter/Dart)"
                                 : "Steam Idle Automation v\(version) (Flutter/Dart)"
    self.setContentSize(NSSize(width: 1360, height: 840))
    self.center()

    super.awakeFromNib()
  }
}
