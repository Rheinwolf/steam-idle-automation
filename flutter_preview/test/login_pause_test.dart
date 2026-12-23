import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/login_pause.dart';
import 'package:steam_idle_preview/core/steam_login.dart';

/// An expired sign-in only pauses Free Packages (v4.4.3), twin of tests/test_login_pause.py.
void main() {
  var login = 'dead', running = true, looks = 0;
  final asked = <String>[];

  Future<bool> wait({
    bool Function()? accept,
    bool renew = false,
    bool online = true,
    void Function(int n)? onLook,
    Duration renewEvery = const Duration(hours: 1),
  }) =>
      waitForLogin(
        dead: 'dead',
        running: () {
          looks++;
          onLook?.call(looks);
          return running && looks < 400;
        },
        current: () => login,
        accept: () async {
          asked.add(login);
          return accept?.call() ?? true;
        },
        renew: () async => renew,
        online: () async => online,
        look: const Duration(milliseconds: 1),
        renewEvery: renewEvery,
      );

  setUp(() {
    login = 'dead';
    running = true;
    looks = 0;
    asked.clear();
  });

  test('goes on with the new login', () async {
    expect(await wait(onLook: (n) => login = n >= 3 ? 'fresh' : 'dead'), isTrue);
    expect(asked, ['fresh']);
  });

  test('a refused one is asked once, without internet again', () async {
    login = 'wrong';
    expect(await wait(accept: () => false), isFalse);
    expect(asked, ['wrong']);
    looks = 0;
    asked.clear();
    expect(await wait(accept: () => asked.length >= 3, online: false), isTrue);
  });

  test('the quiet renewal is tried again later', () async {
    expect(await wait(renew: true, renewEvery: const Duration(milliseconds: 10)), isTrue);
    expect(asked, isEmpty);
  });

  test('stop ends it', () async {
    expect(await wait(onLook: (n) => running = n < 3), isFalse);
  });

  test('knows whether Steam remembers the sign-in', () {
    final cookie = {'name': 'steamRefresh_steam', 'domain': 'login.steampowered.com', 'session': false};
    expect(SteamMiniBrowserLogin.isRemembered([cookie]), isTrue);
    expect(SteamMiniBrowserLogin.isRemembered([
      {...cookie, 'session': true}
    ]), isFalse);
    expect(SteamMiniBrowserLogin.isRemembered(const []), isFalse);
    expect(SteamMiniBrowserLogin.refreshUrl, startsWith('https://login.steampowered.com/jwt/refresh?redir=https%3A'));
  });
}
