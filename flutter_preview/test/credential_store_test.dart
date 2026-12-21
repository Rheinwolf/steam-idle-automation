import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/credential_store.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

class _FakeStore implements CredentialBackend {
  final items = <String, Uint8List>{};
  @override
  Uint8List? read(String target) => items[target];
  @override
  bool write(String target, Uint8List blob) {
    items[target] = Uint8List.fromList(blob);
    return true;
  }

  @override
  bool delete(String target) => items.remove(target) != null;
}

void main() {
  late _FakeStore fake;
  late Directory tmp;
  setUp(() {
    fake = _FakeStore();
    CredentialStore.setBackend(fake);
    tmp = Directory.systemTemp.createTempSync('sia_cred');
  });
  tearDown(() {
    CredentialStore.setBackend(null);
    CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
    tmp.deleteSync(recursive: true);
  });

  test('encode / decode, same blob as the Python app', () {
    final blob = CredentialStore.encode('abc', '765%7C%7Cey.x');
    expect(CredentialStore.decode(blob), ('abc', '765%7C%7Cey.x'));
    expect(jsonDecode(utf8.decode(blob))['steamLoginSecure'], '765%7C%7Cey.x');
    expect(CredentialStore.decode(Uint8List.fromList([1, 2, 3])), ('', ''));
  });

  test('savePatch keeps cookies out of config.json, load brings them back', () async {
    await ConfigStore.savePatch({'free_sessionid': 'sid1', 'free_steam_login_secure': 'sec1'}, customDir: tmp.path);
    final raw = jsonDecode(File('${tmp.path}/config.json').readAsStringSync());
    expect(raw['free_sessionid'], '');
    expect(raw['free_steam_login_secure'], '');
    final st = await ConfigStore.loadReadOnly(overrideDir: tmp.path);
    expect(st.config.freeSessionId, 'sid1');
    expect(st.config.freeSteamLoginSecure, 'sec1');
  });

  test('plain-text cookies of an older config.json are moved', () async {
    File('${tmp.path}/config.json')
        .writeAsStringSync(jsonEncode({'free_sessionid': 'old', 'free_steam_login_secure': 'oldsec'}));
    final st = await ConfigStore.loadReadOnly(overrideDir: tmp.path);
    expect(st.config.freeSessionId, 'old');
    final raw = jsonDecode(File('${tmp.path}/config.json').readAsStringSync());
    expect(raw['free_sessionid'], '');
    expect(CredentialStore.loadCookies(), ('old', 'oldsec'));
  });

  test('empty cookies delete the entry, oversized ones are refused', () async {
    CredentialStore.saveCookies('a', 'b');
    await ConfigStore.savePatch({'free_sessionid': '', 'free_steam_login_secure': ''}, customDir: tmp.path);
    expect(fake.items, isEmpty);
    expect(CredentialStore.saveCookies('s', 'x' * 3000), isFalse);
  });
}
