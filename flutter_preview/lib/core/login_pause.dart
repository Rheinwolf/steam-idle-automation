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
