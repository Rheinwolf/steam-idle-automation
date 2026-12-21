import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/accounts_card.dart';
import 'package:steam_idle_preview/core/account_switch.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/l10n.dart';
import 'package:steam_idle_preview/theme.dart';

const a = '76561198000000001', b = '76561198000000002', c = '76561198000000003';

class FakeLogin implements AutoLogin {
  Map<String, Object?> values = {'AutoLoginUser': 'login_a', 'RememberPassword': 1};
  int user = int.parse(a) - kSteamId64Base;
  int fail = 0;

  @override
  Future<Map<String, Object?>> read() async => Map.of(values);

  @override
  Future<void> write(Map<String, Object?> v) async {
    if (fail > 0) {
      fail--;
      throw const FileSystemException('no access');
    }
    values = Map.of(v);
  }

  @override
  Future<int?> signedIn() async => user;
}

/// A Steam that rewrites its list on exit, like the real one.
class FakeClient extends SteamClient {
  FakeClient(super.steam) {
    autoLogin = login;
  }
  final FakeLogin login = FakeLogin();
  final List<String> calls = [];
  bool isRunning = true, stubborn = false, found = true;
  int? nextUser;

  @override
  Future<bool> running() async => isRunning;
  @override
  Future<bool> available() async => found;
  @override
  Future<void> close() async {
    calls.add('close');
    if (stubborn) return;
    isRunning = false;
    login.user = 0;
    final f = File(loginusersFile(steam));
    f.writeAsStringSync(f.readAsStringSync().replaceAll('1700000300', '1700000999'));
  }

  @override
  Future<void> kill() async {
    calls.add('kill');
    isRunning = false;
  }

  @override
  Future<void> start({bool silent = true}) async {
    calls.add(silent ? 'start silent' : 'start');
    isRunning = true;
    login.user = nextUser ??
        readAccounts(steam).firstWhere((x) => x.login == login.values['AutoLoginUser']).accountId;
  }
}

void main() {
  final shared =
      jsonDecode(File('../tests/fixtures/shared/account_switch.json').readAsStringSync()) as Map<String, dynamic>;
  final users = (shared['select'] as List).first['text'] as String;
  late Directory tmp;
  late String steam, data;
  late ProfileStore store;
  late FakeClient client;

  String latin(String s) => latin1.decode(utf8.encode(s));
  String path(String name) => '$data${Platform.pathSeparator}$name';
  Object? get(String name) => jsonDecode(File(path(name)).readAsStringSync());
  Map<String, dynamic> config() => get('config.json')! as Map<String, dynamic>;
  void put(String name, Object value) => File(path(name)).writeAsStringSync(jsonEncode(value));

  setUp(() {
    tmp = Directory.systemTemp.createTempSync('sia_acc');
    steam = '${tmp.path}${Platform.pathSeparator}Steam';
    data = '${tmp.path}${Platform.pathSeparator}data';
    Directory(data).createSync();
    File(loginusersFile(steam))
      ..parent.createSync(recursive: true)
      ..writeAsStringSync(users);
    put('config.json', {'steam_id': a, 'api_key': 'KEY-A', 'language': 'de', 'hours_per_game': 5});
    put('done.json', [1, 2]);
    store = ProfileStore(data);
    client = FakeClient(steam);
  });
  tearDown(() => tmp.deleteSync(recursive: true));

  Future<AccOutcome> switchTo(String target,
          {String old = a, List<String> modes = const [], Map<String, dynamic> options = const {}}) =>
      AccountSwitcher(steam, data, AccOptions.defaults.patched(options), client: client, sleep: (_) async {})
          .switchTo(target, old: old, modes: modes);

  Future<void> untouched() async {
    expect(File(loginusersFile(steam)).readAsStringSync().replaceAll('1700000999', '1700000300'), users);
    expect(client.login.values['AutoLoginUser'], 'login_a');
    expect(get('done.json'), [1, 2]);
    expect(config()['steam_id'], a);
    expect(store.busy, isFalse);
  }

  test('same file edits, keys and limits as the Python app', () {
    for (final x in shared['select'] as List) {
      expect(selectAccount(latin(x['text']), x['steam_id'], goOnline: x['go_online']), latin(x['result']),
          reason: x['name']);
    }
    expect([
      for (final x in parseAccounts(latin(users)))
        [x.steamId, x.login, x.persona, x.saved, x.mostRecent, x.timestamp],
    ], shared['accounts']);
    expect(kAccPartKeys, shared['part_keys']);
    expect(kAccPartFiles, shared['part_files']);
    expect(kAccLoginKeys, shared['login_keys']);
    expect({for (final e in kAccLimits.entries) e.key: [e.value.$1, e.value.$2, e.value.$3]}, shared['limits']);
    expect(AccOptions.defaults.toConfig(), shared['defaults']);
    // the second case holds types only a hand-edited file has; Python checks those on its own
    expect(AccOptions.fromConfig(shared['options'][0]['raw']).toConfig(), shared['options'][0]['clean']);
    expect(AccOptions.fromConfig(shared['options'][1]['raw']).number('account_shutdown_seconds'), 10);
    for (final bad in ['', '"users"', '"users" {', '"users" { } }', '{ }', '"other" { }', '"users" { } "', '"users" { } "a\\']) {
      expect(() => parseAccounts(bad), throwsFormatException, reason: bad);
    }
    expect(readAccounts('${tmp.path}/nowhere'), isEmpty);
    expect(readAccounts(null), isEmpty);
  });

  test('reads the output of reg.exe and registry.vdf', () async {
    const out = '\r\nHKEY_CURRENT_USER\\Software\\Valve\\Steam\r\n    AutoLoginUser    REG_SZ    login_a\r\n\r\n';
    expect(WindowsAutoLogin.parseQuery(out, 'AutoLoginUser'), 'login_a');
    expect(WindowsAutoLogin.parseQuery('    AutoLoginUser    REG_SZ    \r\n\r\n', 'AutoLoginUser'), '');
    expect(WindowsAutoLogin.parseQuery('    ActiveUser    REG_DWORD    0x25e4b01\r\n', 'ActiveUser'), '0x25e4b01');
    expect(int.tryParse('0x25e4b01'), 0x25e4b01);
    expect(WindowsAutoLogin.parseQuery('ERROR', 'ActiveUser'), isNull);

    final reg = File('${tmp.path}/.steam/registry.vdf')..parent.createSync();
    reg.writeAsStringSync('"Registry" { "HKCU" { "Software" { "Valve" { "Steam" {\n"AutoLoginUser" "login_a"\n} } } } }');
    expect(registryVdf('${tmp.path}/.steam/steam', home: tmp.path, os: 'linux'), reg.path);
    final login = VdfAutoLogin(reg.path);
    await login.write({'AutoLoginUser': 'login_b', 'RememberPassword': 1});
    expect(await login.read(), {'AutoLoginUser': 'login_b', 'RememberPassword': '1'});
  });

  test('switches in order and back again', () async {
    final out = await switchTo(b, modes: ['cards']);
    expect(out.code, 'ok', reason: out.detail);
    expect(out.steps, kAccSteps);
    expect(client.calls, ['close', 'start silent']);
    expect(client.login.values, {'AutoLoginUser': 'login_b', 'RememberPassword': 1});
    expect(readAccounts(steam).first.steamId, b);
    expect(get('done.json'), isEmpty);
    expect(config()['api_key'], '');
    expect(config()['hours_per_game'], 5);
    expect(await store.lastModes(a), ['cards']);
    expect(File('${out.backup}/loginusers.vdf').readAsStringSync(), contains('1700000999'));

    put('done.json', [9]);
    expect((await switchTo(a, old: b)).code, 'ok');
    expect(get('done.json'), [1, 2]);
    expect(config()['api_key'], 'KEY-A');
    await store.swap(a, b);
    expect(get('done.json'), [9]);
  });

  test('refuses before Steam closes', () async {
    expect((await switchTo(c)).code, 'no_saved_login');
    expect((await switchTo('76561198000000009')).code, 'unknown_account');
    client.found = false;
    expect((await switchTo(b)).code, 'steam_not_found');
    expect(client.calls, isEmpty);
    await untouched();
  });

  test('errors put everything back', () async {
    client.stubborn = true;
    expect((await switchTo(b)).code, 'still_running');
    expect(client.calls, isNot(contains('kill')));
    await untouched();
    client.stubborn = false;
    client.login.fail = 1;
    expect((await switchTo(b)).code, 'write_failed');
    await untouched();
    expect(client.isRunning, isTrue);
    client.login.fail = 2;
    expect((await switchTo(b)).code, 'restore_failed');
  });

  test('says who really signed in', () async {
    client.nextUser = int.parse(c) - kSteamId64Base;
    expect((await switchTo(b)).code, 'other_signed_in');
    client.nextUser = 0;
    expect((await switchTo(a, old: b)).code, 'unconfirmed');
    expect((await switchTo(b, options: {'account_start_steam': false})).code, 'not_started');
  });

  test('a crash is finished on the next start', () async {
    await store.swap(a, b);
    await store.swap(b, a);
    File('${store.root}/pending.json')
        .writeAsStringSync(jsonEncode({'old': a, 'new': b, 'parts': kAccParts, 'stored': true}));
    expect(await store.recover(), isTrue);
    expect(await store.active(), b);
    expect(get('done.json'), isEmpty);
    expect(await store.recover(), isFalse);
    for (final bad in ['..', '../x', '', '$a/x', '$a\n']) {
      await expectLater(store.swap(b, bad), throwsFormatException);
    }
  });

  test('the Mini-Browser login follows, other accounts move with the data folder', () async {
    final cookie = File(path('steam_login_profile/cookie'))
      ..createSync(recursive: true)
      ..writeAsStringSync('a');
    await store.swap(a, b);
    expect(cookie.existsSync(), isFalse);
    final target = '${tmp.path}${Platform.pathSeparator}new';
    await ConfigStore.migrateDataFiles(target, data);
    expect(await ProfileStore(target).active(), b);
    expect(File('$target/accounts/$a/done.json').existsSync(), isTrue);
    expect(Directory('$target/accounts/$a/steam_login_profile').existsSync(), isFalse);
    await store.swap(b, a);
    expect(cookie.readAsStringSync(), 'a');
  });

  testWidgets('card: list, buttons and options', (tester) async {
    L10n.setLanguage('en');
    addTearDown(() => L10n.setLanguage('de'));
    var options = AccOptions.defaults;
    final switched = <(String, bool)>[];
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SingleChildScrollView(
          child: StatefulBuilder(
            builder: (_, setState) => AccountsCard(
              palette: AppPalette.of(AppStylePreset.values.first),
              options: options,
              onOptions: (patch) => setState(() => options = options.patched(patch)),
              load: () async => (parseAccounts(latin(users)), a),
              onSwitch: (x, {required listsOnly}) => switched.add((x.steamId, listsOnly)),
              onOpenBackups: () {},
            ),
          ),
        ),
      ),
    ));
    await tester.pump();
    expect(find.textContaining('login_b'), findsNothing); // sign-in names are private
    FilledButton button(String id) => tester.widget(find.byKey(ValueKey('account_switch_$id')));
    expect(button(c).onPressed, isNull);
    expect(find.byKey(const ValueKey('account_lists_$a')), findsNothing);
    await tester.tap(find.byKey(const ValueKey('account_switch_$b')));
    await tester.tap(find.byKey(const ValueKey('account_lists_$c')));
    expect(switched, [(b, false), (c, true)]);

    Future<void> tap(String key) async {
      await tester.ensureVisible(find.byKey(ValueKey(key)));
      await tester.tap(find.byKey(ValueKey(key)));
      await tester.pump();
    }

    await tap('account_advanced');
    await tap('account_show_login');
    await tap('account_allow_unsaved');
    await tap('account_part_free');
    expect(find.textContaining('login_b'), findsOneWidget);
    expect(button(c).onPressed, isNotNull);
    expect(options.parts, ['lists', 'targets', 'library']);
    final field = find.byKey(const ValueKey('account_login_seconds'));
    await tester.ensureVisible(field);
    await tester.enterText(field, '5000');
    await tester.testTextInput.receiveAction(TextInputAction.done);
    await tester.pump();
    expect(options.number('account_login_seconds'), 900);
    expect(find.widgetWithText(TextField, '900'), findsOneWidget);
  });
}
