import 'dart:async';

import 'package:flutter/foundation.dart';

import 'community_login.dart';
import 'l10n.dart';
import 'phone_login_texts.dart';
import 'qr_login.dart';

/// The Steam sign-in handed to the phone (v4.4.6). Twin of `phone_login.py`: the PC starts Steam's QR sign-in, the
/// phone app fetches the address of the code over the encrypted line and opens it in the Steam app.
const Map<String, Object> kPhoneLoginDefaults = {
  'phone_login': true,
  'phone_login_keep': true,
  'phone_login_notify': true,
  'phone_login_minutes': 5,
  'phone_login_name': '',
};

/// All `phone_login*` settings, checked.
Map<String, Object> phoneLoginOptions(Map<String, dynamic> raw) => {
      for (final MapEntry(:key, value: standard) in kPhoneLoginDefaults.entries)
        key: switch (standard) {
          bool() => raw[key] is bool ? raw[key] as bool : standard,
          int() => (num.tryParse('${raw[key] ?? standard}') ?? standard).clamp(1, 30).toInt(),
          _ => '${raw[key] ?? ''}'.trim().isEmpty ? '' : QrLogin.deviceName('${raw[key]}'),
        },
    };

/// German source text through the l10n table, with named placeholders.
String plT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kPlDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

typedef PhoneLoginRun = Future<QrResult> Function({
  required String name,
  required int minutes,
  required bool Function() cancelled,
  void Function(String phase, String url)? onEvent,
  String Function()? steamId,
});

class PhoneLogin extends ChangeNotifier {
  PhoneLogin({
    required this.folder,
    required this.save,
    required this.take,
    required this.login,
    required this.steamId,
    this.tell,
    this.log,
    this.waiting,
    this.blocked,
    this.run = QrLogin.run,
    this.t = plT,
  });

  final String Function() folder; // steam_login_profile
  final void Function(Map<String, Object> patch) save;
  final Future<void> Function(QrResult login) take;
  final (String, String) Function() login; // session id and store cookie in use
  final String Function() steamId;
  final void Function(String title, String text)? tell;
  final void Function(String text)? log;
  final bool Function()? waiting, blocked;
  final PhoneLoginRun run;
  final String Function(String key, [Map<String, Object?> args]) t;

  Map<String, Object> _o = phoneLoginOptions(const {});
  int _run = 0;
  String _phase = 'idle', _url = '', _text = '', _name = '';
  DateTime _until = DateTime(0);

  Map<String, Object> get options => _o;
  bool on(String key) => _o[key] == true;
  bool get busy => !const ['idle', 'done', 'failed'].contains(_phase);

  void setOptions(Map<String, dynamic> raw) {
    _o = phoneLoginOptions(raw);
    if (!on('phone_login')) stop();
    notifyListeners();
  }

  void patch(Map<String, Object> changes) {
    setOptions({..._o, ...changes});
    save(_o);
    if (!on('phone_login') || !on('phone_login_keep')) unawaited(QrLogin.drop(folder()));
  }

  /// For `status.free.login`: off | ok | none | needed | running.
  String state() {
    if (!on('phone_login')) return 'off';
    if (busy) return 'running';
    if (waiting?.call() ?? false) return 'needed';
    final (sid, secure) = login();
    final ends = QrLogin.tokenEnds(CommunityLogin.split(secure).$2);
    final alive = secure.isNotEmpty && (ends == 0 || ends * 1000 > DateTime.now().millisecondsSinceEpoch);
    return sid.isNotEmpty && alive ? 'ok' : 'none';
  }

  /// `GET /api/v1/steam_login`. The address of the code only ever travels over the encrypted line.
  Map<String, dynamic> answer(bool encrypted) => {
        'enabled': on('phone_login'),
        'encrypted': encrypted,
        'login': state(),
        'state': _phase,
        'url': encrypted && busy ? _url : '',
        'device': busy ? _name : QrLogin.deviceName('${_o['phone_login_name']}'),
        'seconds_left': busy ? _until.difference(DateTime.now()).inSeconds.clamp(0, 1 << 30) : 0,
        'text': encrypted ? _text : t('pl_plain'),
      };

  /// `null` = not an action of this module.
  Map<String, dynamic>? action(String name, bool encrypted) {
    if (name == 'steam_login_cancel') {
      stop();
      return {'ok': true, 'message': t('pl_cancelled')};
    }
    if (name != 'steam_login_start') return null;
    if (!on('phone_login')) return {'ok': false, 'error': t('pl_off')};
    if (!encrypted) return {'ok': false, 'error': t('pl_plain')};
    if (blocked?.call() ?? false) return {'ok': false, 'error': 'busy'};
    if (!busy) unawaited(_work(++_run));
    return {'ok': true};
  }

  Future<void> _work(int mine) async {
    final minutes = _o['phone_login_minutes'] as int;
    _phase = 'starting';
    _url = _text = '';
    _name = QrLogin.deviceName('${_o['phone_login_name']}');
    _until = DateTime.now().add(Duration(minutes: minutes));
    log?.call(t('pl_started'));
    notifyListeners();
    QrResult res;
    try {
      res = await run(
        name: _name,
        minutes: minutes,
        cancelled: () => mine != _run,
        steamId: steamId,
        onEvent: (phase, url) {
          if (mine != _run) return;
          _phase = phase;
          if (url.isNotEmpty || phase == 'finishing') _url = url;
          notifyListeners();
        },
      );
    } catch (_) {
      res = const QrResult(ok: false, reason: 'protocol'); // the phone must never wait for something that is gone
    }
    if (mine != _run) return;
    if (blocked?.call() ?? false) return stop();
    if (res.ok) {
      on('phone_login_keep') ? await QrLogin.save(folder(), res.token) : await QrLogin.drop(folder());
      if (res.community.isNotEmpty) CommunityLogin.remember(res.community);
      await take(res);
      if (mine != _run) return;
      _text = t('pl_ok', {'user': res.user});
    } else {
      const known = ['network', 'denied', 'timeout', 'rate_limited', 'verify', 'account'];
      final reason = res.reason == 'expired' ? 'timeout' : res.reason;
      _text = t('pl_err_${known.contains(reason) ? reason : 'protocol'}');
    }
    _phase = res.ok ? 'done' : 'failed';
    _url = '';
    log?.call(_text);
    notifyListeners();
  }

  /// Cancel: from the phone, before an account switch and when the program ends.
  void stop() {
    if (!busy) return;
    _run++;
    _phase = 'idle';
    _url = _text = '';
    log?.call(t('pl_cancelled'));
    notifyListeners();
  }

  /// Free Packages has just stopped for want of a login.
  void needed() {
    if (on('phone_login') && on('phone_login_notify')) tell?.call(t('pl_need_title'), t('pl_need_text'));
  }
}
