import 'dart:async';

import 'package:material_ui/material_ui.dart';
import 'package:url_launcher/url_launcher.dart';

import '../api/models.dart';
import '../app_state.dart';
import '../l10n/l10n.dart';
import 'theme.dart';
import 'widgets.dart';

/// v4.4.6: signs the PC in to Steam. One tap here, one in the Steam app; the PC gets the login by itself.
class SteamLoginSection extends StatefulWidget {
  const SteamLoginSection({super.key, required this.s, this.open});
  final AppState s;
  final Future<bool> Function(String url)? open; // tests

  @override
  State<SteamLoginSection> createState() => _SteamLoginSectionState();
}

class _SteamLoginSectionState extends State<SteamLoginSection> {
  Timer? _timer;
  LoginInfo? _info;
  bool _mine = false, _wantOpen = false, _asking = false;
  AppState get s => widget.s;

  @override
  void dispose() {
    _timer?.cancel();
    super.dispose();
  }

  void _watch() => _timer ??= Timer.periodic(const Duration(seconds: 2), (_) => unawaited(_ask()));

  Future<void> _ask() async {
    if (_asking) return;
    _asking = true;
    final got = await s.steamLogin();
    _asking = false;
    if (!mounted || got == null) return;
    setState(() => _info = got);
    if (!got.busy) {
      _timer?.cancel();
      _timer = null;
      _wantOpen = false;
      if (got.state == 'done') unawaited(s.refresh());
    } else if (_wantOpen && got.url.isNotEmpty) {
      _wantOpen = false;
      await _open(got.url);
    }
  }

  Future<void> _start() async {
    setState(() {
      _mine = _wantOpen = true;
      _info = const LoginInfo(state: 'starting');
    });
    if (await s.steamLoginAction('steam_login_start')) {
      if (!mounted) return;
      _watch();
      await _ask();
    } else if (mounted) {
      setState(() {
        _info = null;
        _wantOpen = false;
      });
    }
  }

  Future<void> _cancel() async {
    _wantOpen = false;
    await s.steamLoginAction('steam_login_cancel');
    if (mounted) await _ask();
  }

  /// Only the Steam app may get the link: in a browser it would lead to nothing useful.
  Future<void> _open(String url) async {
    var ok = false;
    try {
      ok = await (widget.open ??
          (u) => launchUrl(Uri.parse(u), mode: LaunchMode.externalNonBrowserApplication))(url);
    } on Object {
      // not installed
    }
    if (!ok) s.messages.add('login_noapp');
  }

  @override
  Widget build(BuildContext context) {
    final login = s.status?.free.login ?? '';
    if (login.isEmpty || login == 'off') return const SizedBox.shrink();
    if (login == 'running') _watch(); // also when another phone started it
    final i = _info, name = s.current?.name ?? '';
    final busy = i?.busy ?? false;
    final again = !busy && _mine && i?.state == 'failed';
    if (!busy && s.current?.fp.isEmpty == true) {
      return login == 'needed' ? Note(t('login_plain'), color: Sia.warn) : const SizedBox.shrink();
    }
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 6),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, spacing: 6, children: [
        if (busy) ...[
          Text(t('login_title'), style: const TextStyle(fontWeight: FontWeight.w700)),
          Note(switch (i!.state) {
            'code' => t('login_wait'),
            'scanned' => t('login_scanned'),
            'offline' => t('login_offline'),
            'finishing' => t('login_finishing'),
            _ => t('login_starting'),
          }),
          if (i.url.isNotEmpty) ...[
            Note(t('login_check', [i.device]), color: Sia.warn),
            FilledButton(
                key: const ValueKey('login_open'),
                onPressed: () => _open(i.url),
                child: Text(t(_mine ? 'login_again' : 'login_open'))),
          ],
          if (i.state != 'finishing')
            OutlinedButton(key: const ValueKey('login_cancel'), onPressed: _cancel, child: Text(t('cancel'))),
        ] else ...[
          if (_mine && i?.state == 'done')
            Note(t('login_done', [name]), color: Sia.ok)
          else if (login != 'ok' && login != 'running')
            Note(t(login == 'needed' ? 'login_needed' : 'login_none', [name]), color: Sia.warn),
          if (again && i!.text.isNotEmpty) Note(i.text, color: Sia.bad),
          if (login == 'ok')
            TextButton(key: const ValueKey('login_start'), onPressed: _start, child: Text(t('login_renew')))
          else if (login != 'running')
            FilledButton(key: const ValueKey('login_start'), onPressed: _start, child: Text(t('login_open'))),
        ],
      ]),
    );
  }
}
