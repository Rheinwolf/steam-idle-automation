import 'package:material_ui/material_ui.dart';
import 'package:flutter/services.dart';
import 'package:mobile_scanner/mobile_scanner.dart';

import '../api/pairing.dart';
import '../app_state.dart';
import '../l10n/l10n.dart';
import 'theme.dart';
import 'widgets.dart';

class PairPage extends StatefulWidget {
  const PairPage({super.key, required this.state});
  final AppState state;

  @override
  State<PairPage> createState() => _PairPageState();
}

class _PairPageState extends State<PairPage> {
  final _link = TextEditingController();
  final _host = TextEditingController();
  final _port = TextEditingController(text: '${Pairing.defaultPort}');
  final _code = TextEditingController();

  @override
  void initState() {
    super.initState();
    widget.state.pairError = '';
  }

  Future<void> _pair(PairTarget? target) async {
    final st = widget.state;
    var ok = await st.pair(target);
    if (!ok && st.pairConfirmFp.isNotEmpty && st.pairConfirmTarget != null && mounted) {
      // Typed address of an encrypted PC: compare the fingerprint with the PC's screen.
      final next = st.pairConfirmTarget!;
      final same = await showDialog<bool>(
        context: context,
        builder: (c) => AlertDialog(
          title: Text(t('fp_title')),
          content: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(t('fp_text')),
            const SizedBox(height: 12),
            SelectableText(Pairing.prettyFingerprint(st.pairConfirmFp),
                style: const TextStyle(fontFamily: 'monospace', fontSize: 16, fontWeight: FontWeight.w700, color: Sia.accent)),
          ]),
          actions: [
            TextButton(onPressed: () => Navigator.pop(c, false), child: Text(t('cancel'))),
            FilledButton(onPressed: () => Navigator.pop(c, true), child: Text(t('fp_ok'))),
          ],
        ),
      );
      st.pairConfirmFp = '';
      if (same == true) ok = await st.pair(next);
    }
    if (ok && mounted) Navigator.of(context).popUntil((r) => r.isFirst);
  }

  Future<void> _scan() async {
    final code = await Navigator.of(context).push<String>(MaterialPageRoute(builder: (_) => const _ScanPage()));
    if (code == null || !mounted) return;
    _link.text = code;
    await _pair(Pairing.parse(code));
  }

  void _connect() {
    final port = _port.text.trim().isEmpty ? '${Pairing.defaultPort}' : _port.text.trim();
    _pair(_link.text.trim().isNotEmpty ? Pairing.parse(_link.text, _code.text) : Pairing.parse('${_host.text.trim()}:$port', _code.text));
  }

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
      listenable: widget.state,
      builder: (context, _) {
        final busy = widget.state.pairBusy;
        final err = widget.state.pairError;
        return Scaffold(
          appBar: AppBar(title: Text(t('pair_title'))),
          body: ListView(padding: const EdgeInsets.all(20), children: [
            SizedBox(
              height: 56,
              child: FilledButton.icon(onPressed: busy ? null : _scan, icon: const Icon(Icons.qr_code_scanner), label: Text(t('pair_scan'))),
            ),
            const SizedBox(height: 20),
            Text(t('pair_or_manual'), style: const TextStyle(color: Sia.muted)),
            const SizedBox(height: 10),
            TextField(controller: _link, enabled: !busy, keyboardType: TextInputType.url, autocorrect: false,
                decoration: InputDecoration(labelText: t('pair_link'), border: const OutlineInputBorder())),
            const SizedBox(height: 12),
            Row(children: [
              Expanded(flex: 2, child: TextField(controller: _host, enabled: !busy, keyboardType: TextInputType.url, autocorrect: false,
                  decoration: InputDecoration(labelText: t('pair_host'), border: const OutlineInputBorder()))),
              const SizedBox(width: 8),
              Expanded(child: TextField(controller: _port, enabled: !busy, keyboardType: TextInputType.number,
                  inputFormatters: [FilteringTextInputFormatter.digitsOnly, LengthLimitingTextInputFormatter(5)],
                  decoration: InputDecoration(labelText: t('pair_port'), border: const OutlineInputBorder()))),
            ]),
            const SizedBox(height: 12),
            TextField(controller: _code, enabled: !busy, autocorrect: false, textCapitalization: TextCapitalization.characters,
                decoration: InputDecoration(labelText: t('pair_code'), hintText: 'K7QM-3XRP', border: const OutlineInputBorder()),
                onSubmitted: (_) => _connect()),
            const SizedBox(height: 16),
            SizedBox(
              height: 52,
              child: FilledButton(
                onPressed: busy ? null : _connect,
                child: busy
                    ? Row(mainAxisSize: MainAxisSize.min, children: [
                        const SizedBox(width: 18, height: 18, child: CircularProgressIndicator(strokeWidth: 2)),
                        const SizedBox(width: 10),
                        Text(t('pair_checking')),
                      ])
                    : Text(t('pair_connect')),
              ),
            ),
            if (err.isNotEmpty)
              Padding(
                padding: const EdgeInsets.only(top: 14),
                child: Text(err.startsWith('=') ? t('err_server', [err.substring(1)]) : msgText(err),
                    textAlign: TextAlign.center, style: const TextStyle(color: Sia.bad)),
              ),
            const SizedBox(height: 20),
            Note(t('pair_tailscale')),
          ]),
        );
      },
    );
  }
}

/// Full-screen camera that returns the first QR code it sees.
class _ScanPage extends StatefulWidget {
  const _ScanPage();
  @override
  State<_ScanPage> createState() => _ScanPageState();
}

class _ScanPageState extends State<_ScanPage> {
  bool _done = false;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(t('pair_scan'))),
      body: MobileScanner(
        controller: MobileScannerController(formats: const [BarcodeFormat.qrCode]),
        errorBuilder: (context, error) => Center(
          child: Padding(padding: const EdgeInsets.all(24), child: Text(t('err_scan'), textAlign: TextAlign.center)),
        ),
        onDetect: (capture) {
          final v = capture.barcodes.map((b) => b.rawValue).whereType<String>().firstOrNull;
          if (v == null || _done) return;
          _done = true;
          Navigator.of(context).pop(v);
        },
      ),
    );
  }
}
