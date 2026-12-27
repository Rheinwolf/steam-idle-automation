import AVFoundation
import SwiftUI

/// Pair a PC: scan its QR code, paste the link, or type address + code.
struct PairView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    @Environment(\.dismiss) private var dismiss
    @State private var link = ""
    @State private var host = ""
    @State private var port = "8765"
    @State private var code = ""
    @State private var scanning = false

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: d.spacing) {
                    Button { scanning = true } label: {
                        Label(t("pair_scan"), systemImage: "qrcode.viewfinder").font(.headline).frame(maxWidth: .infinity).padding(.vertical, 6)
                    }
                    .siaProminentButton(d, tint: d.accent).controlSize(.large)

                    VStack(alignment: .leading, spacing: 12) {
                        Text(t("pair_or_manual")).font(.subheadline.weight(.semibold))
                        field(t("pair_link"), $link, keyboard: .URL)
                        HStack {
                            field(t("pair_host"), $host, keyboard: .URL)
                            field(t("pair_port"), $port, keyboard: .numberPad).frame(width: 90)
                        }
                        field(t("pair_code"), $code, keyboard: .asciiCapable)
                        Button {
                            Task { await connect() }
                        } label: {
                            HStack {
                                if model.pairBusy { ProgressView().padding(.trailing, 4) }
                                Text(model.pairBusy ? t("pair_checking") : t("pair_connect"))
                            }.frame(maxWidth: .infinity)
                        }
                        .siaButton(d, tint: d.accent).controlSize(.large)
                        .disabled(model.pairBusy)
                    }
                    .padding(16).siaCard(d)

                    if !model.pairError.isEmpty {
                        Label(model.pairError, systemImage: "exclamationmark.triangle.fill")
                            .font(.footnote).padding(12).frame(maxWidth: .infinity, alignment: .leading)
                            .siaCard(d, tint: Sia.bad, radius: 16)
                    }

                    Label(t("pair_tailscale"), systemImage: "network").font(.footnote).foregroundStyle(.secondary)
                        .padding(14).frame(maxWidth: .infinity, alignment: .leading).siaCard(d, radius: 16)
                }
                .padding()
            }
            .navigationTitle(t("pair_title"))
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .cancellationAction) { Button(t("cancel")) { dismiss() } }
            }
            .fullScreenCover(isPresented: $scanning) {
                QRScannerView { text in
                    scanning = false
                    link = text
                    Task { await connect() }
                }
            }
            .alert(t("fp_title"), isPresented: Binding(get: { model.pairConfirmTarget != nil },
                                                        set: { if !$0 { model.pairConfirmTarget = nil } })) {
                Button(t("fp_ok")) {
                    let target = model.pairConfirmTarget
                    Task { if await model.pair(target) { dismiss() } }
                }
                Button(t("cancel"), role: .cancel) { model.pairConfirmTarget = nil }
            } message: {
                Text(t("fp_text") + "\n\n" + Pairing.prettyFingerprint(model.pairConfirmFp))
            }
        }
        .presentationBackground(.ultraThinMaterial)
    }

    private func field(_ title: String, _ value: Binding<String>, keyboard: UIKeyboardType) -> some View {
        TextField(title, text: value)
            .keyboardType(keyboard).textInputAutocapitalization(.never).autocorrectionDisabled()
            .padding(12)
            .background(.white.opacity(0.07), in: RoundedRectangle(cornerRadius: 12, style: .continuous))
    }

    private func connect() async {
        let target: PairTarget?
        if !link.trimmingCharacters(in: .whitespaces).isEmpty {
            target = Pairing.parse(link)
        } else {
            let h = host.trimmingCharacters(in: .whitespaces)
            target = h.isEmpty ? nil : Pairing.parse("\(h):\(Int(port) ?? Pairing.defaultPort)", code: code)
        }
        if await model.pair(target) { dismiss() }
    }
}

/// Camera QR scanner (AVFoundation; works on every iPhone with iOS 17).
struct QRScannerView: View {
    var onCode: (String) -> Void
    @Environment(\.dismiss) private var dismiss
    @Environment(\.design) private var d
    @State private var blocked = false

    var body: some View {
        ZStack {
            ScannerRepresentable(onCode: onCode).ignoresSafeArea()
            if blocked { // without this it would only be a black screen (v3.1.4, like on Android)
                VStack(spacing: 16) {
                    Text(t("err_scan")).multilineTextAlignment(.center).foregroundStyle(.white)
                    if let url = URL(string: UIApplication.openSettingsURLString) { Link(t("allow"), destination: url).buttonStyle(.borderedProminent) }
                }
                .padding(32)
            } else {
                RoundedRectangle(cornerRadius: 28, style: .continuous)
                    .strokeBorder(.white.opacity(0.9), style: StrokeStyle(lineWidth: 4, dash: [24, 14]))
                    .frame(width: 250, height: 250)
            }
            VStack {
                Spacer()
                Button(t("cancel")) { dismiss() }
                    .siaButton(d).controlSize(.large).padding(.bottom, 40)
            }
        }
        .background(.black)
        .task { blocked = AVCaptureDevice.default(for: .video) == nil ? true : !(await AVCaptureDevice.requestAccess(for: .video)) } // asks only the first time
    }
}

private struct ScannerRepresentable: UIViewControllerRepresentable {
    var onCode: (String) -> Void
    func makeUIViewController(context: Context) -> ScannerController { ScannerController(onCode: onCode) }
    func updateUIViewController(_ vc: ScannerController, context: Context) {}
}

final class ScannerController: UIViewController, AVCaptureMetadataOutputObjectsDelegate {
    private let session = AVCaptureSession()
    private let onCode: (String) -> Void
    private var done = false

    init(onCode: @escaping (String) -> Void) { self.onCode = onCode; super.init(nibName: nil, bundle: nil) }
    required init?(coder: NSCoder) { fatalError() }

    override func viewDidLoad() {
        super.viewDidLoad()
        view.backgroundColor = .black
        guard let device = AVCaptureDevice.default(for: .video), let input = try? AVCaptureDeviceInput(device: device),
              session.canAddInput(input) else { return }
        session.addInput(input)
        let out = AVCaptureMetadataOutput()
        guard session.canAddOutput(out) else { return }
        session.addOutput(out)
        out.setMetadataObjectsDelegate(self, queue: .main)
        out.metadataObjectTypes = [.qr]
        let layer = AVCaptureVideoPreviewLayer(session: session)
        layer.videoGravity = .resizeAspectFill
        layer.frame = view.bounds
        view.layer.addSublayer(layer)
        let s = session
        DispatchQueue.global(qos: .userInitiated).async { s.startRunning() }
    }

    override func viewDidLayoutSubviews() {
        super.viewDidLayoutSubviews()
        view.layer.sublayers?.first?.frame = view.bounds
    }

    override func viewWillDisappear(_ animated: Bool) {
        super.viewWillDisappear(animated)
        let s = session
        DispatchQueue.global(qos: .userInitiated).async { s.stopRunning() }
    }

    func metadataOutput(_ output: AVCaptureMetadataOutput, didOutput objects: [AVMetadataObject], from connection: AVCaptureConnection) {
        guard !done, let text = (objects.first as? AVMetadataMachineReadableCodeObject)?.stringValue else { return }
        done = true
        UINotificationFeedbackGenerator().notificationOccurred(.success)
        onCode(text)
    }
}
