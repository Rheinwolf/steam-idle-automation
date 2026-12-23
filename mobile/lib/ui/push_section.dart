import 'dart:async';
import 'dart:io';

import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';
import 'package:steam_idle_preview/core/phone_push.dart' show kPushAppStore, kPushPlayStore, kPushServer;
import 'package:url_launcher/url_launcher.dart';

import '../app_state.dart';
import '../l10n/l10n.dart';
import 'theme.dart';
import 'widgets.dart';

/// v4.3.1: messages that arrive even when this app is closed; the PC sends them through the free app "ntfy".
class PushSection extends StatefulWidget {
  const PushSection({super.key, required this.s, this.open, this.isIos});
  final AppState s;
  final Future<void> Function(String url)? open; // tests
  final bool? isIos;

  @override
  State<PushSection> createState() => _PushSectionState();
}

class _PushSectionState extends State<PushSection> {
  bool _busy = false;
  Timer? _again;
  AppState get s => widget.s;

  @override
  void initState() {
    super.initState();
    unawaited(s.loadPush());
  }

  @override
  void dispose() {
    _again?.cancel();
    super.dispose();
  }

  Future<void> _do(String action) async {
    if (_busy) return;
    setState(() => _busy = true);
    await s.pushAction(action);
    if (!mounted) return;
    setState(() => _busy = false);
    _again?.cancel();
    _again = Timer(const Duration(seconds: 3), () => unawaited(s.loadPush())); // by then the test went out
  }

  Future<void> _open(String url) async {
    try {
      final open = widget.open ?? (u) async => launchUrl(Uri.parse(u), mode: LaunchMode.externalApplication);
      await open(url);
    } on Object {
      s.messages.add('push_get'); // ntfy is not installed yet
    }
  }

  Future<void> _copy(String topic) async {
    await Clipboard.setData(ClipboardData(text: topic));
    s.messages.add('push_copied');
  }

  @override
  Widget build(BuildContext context) {
    final p = s.push, ios = widget.isIos ?? Platform.isIOS;
    if (p == null) return Section(title: t('push_title'), tag: '…', children: const []);
    return Section(title: t('push_title'), tag: '', children: [
      Note(t('push_hint')),
      Row(children: [
        Expanded(child: Text(t('push_enable'))),
        Switch(
          key: const ValueKey('push_enabled'),
          value: p.enabled,
          onChanged: _busy ? null : (v) => _do(v ? 'push_on' : 'push_off'),
        ),
      ]),
      if (p.enabled) ...[
        for (var i = 1; i <= 3; i++) Note(t('push_step$i')),
        const SizedBox(height: 8),
        if (p.topic.isEmpty)
          Note(t('push_plain'), color: Sia.warn)
        else ...[
          Note(t('push_topic')),
          SelectableText(p.topic, style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 16)),
          if (p.server != kPushServer) SelectableText(p.server),
        ],
        const SizedBox(height: 8),
        Wrap(spacing: 8, runSpacing: 4, children: [
          OutlinedButton(
              key: const ValueKey('push_get'),
              onPressed: () => _open(ios ? kPushAppStore : kPushPlayStore),
              child: Text(t('push_get'))),
          if (p.topic.isNotEmpty)
            OutlinedButton(
                key: const ValueKey('push_copy'), onPressed: () => _copy(p.topic), child: Text(t('push_copy'))),
          if (p.subscribe.startsWith('ntfy://') && !ios)
            OutlinedButton(
                key: const ValueKey('push_open'), onPressed: () => _open(p.subscribe), child: Text(t('push_open'))),
          FilledButton(
              key: const ValueKey('push_test'), onPressed: _busy ? null : () => _do('push_test'), child: Text(t('push_test'))),
        ]),
        const SizedBox(height: 8),
        Note(p.state, color: p.error.isEmpty ? Sia.muted : Sia.bad),
      ],
    ]);
  }
}
