import 'community_login.dart';

/// Free Packages waits for a new Steam sign-in; everything else keeps running (v4.4.3).
///
/// Goes on as soon as a working login is there, no matter where it came from: the sign-in window,
/// the settings or a later quiet renewal. `true`: signed in again, `false`: stopped.
Future<bool> waitForLogin({
  required String dead,
  required bool Function() running,
  required String Function() current,
  required Future<bool> Function() accept,
  required Future<bool> Function() renew,
  required Future<bool> Function() online,
  Duration look = const Duration(seconds: 2),
  Duration renewEvery = const Duration(hours: 1),
}) async {
  var refused = dead;
  final sinceRenewal = Stopwatch()..start();
  while (running()) {
    final secure = current();
    if (secure.isNotEmpty && secure != refused) {
      if (await accept()) return running();
      if (await online()) refused = secure; // without internet it is asked again
    }
    if (sinceRenewal.elapsed >= renewEvery) {
      sinceRenewal.reset();
      if (await online() && await renew()) return running();
    }
    await Future<void>.delayed(look);
  }
  return false;
}

/// How long this `steamLoginSecure` still counts; `null` when it does not say.
Duration? loginTimeLeft(String secure, {DateTime? now}) {
  final ends = CommunityLogin.claims(CommunityLogin.split(secure).$2)['exp'];
  if (ends is! num) return null;
  return DateTime.fromMillisecondsSinceEpoch((ends * 1000).toInt()).difference(now ?? DateTime.now());
}

/// Says when to renew quietly, so that in the normal case nothing ever has to pause.
class EarlyRenewal {
  static const Duration early = Duration(hours: 3); // Steam's web login lasts about a day
  static const Duration retry = Duration(minutes: 30);
  static const Duration lateRetry = Duration(hours: 6); // it ran out and there is no saved sign-in

  String _tried = '';
  DateTime? _at;

  bool due(String secure, {DateTime? now}) {
    final at = now ?? DateTime.now();
    final left = loginTimeLeft(secure, now: at);
    if (left == null || left > early) return false;
    final pause = left > Duration.zero ? retry : lateRetry;
    if (secure == _tried && _at != null && at.difference(_at!).abs() < pause) return false;
    _tried = secure;
    _at = at;
    return true;
  }
}
