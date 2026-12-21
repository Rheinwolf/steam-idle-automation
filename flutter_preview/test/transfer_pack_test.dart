import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/master_key.dart';
import 'package:steam_idle_preview/core/transfer_pack.dart';

/// v3.7.9: transfer package (Argon2id + AES-256-GCM), same format as the Python app.
void main() {
  final shared = '${Directory.current.path}/../tests/fixtures/shared';
  const fast = {'m': 1024, 't': 1, 'p': 1}; // tests only; real packages use 64 MiB, 3 passes, 4 lanes
  const password = 'correct horse battery staple';

  test('round trip, header and wrong password', () {
    final content = {'secrets': {'api_key': 'K' * 32}, 'files': <String, String>{}, 'app': 'test'};
    final pack = TransferPack.seal(content, password, kdf: fast);
    expect(pack['format'], 'sia-transfer');
    expect((pack['kdf'] as Map)['name'], 'argon2id');
    expect(jsonEncode(pack).contains('KKKK'), isFalse);
    expect(TransferPack.open(pack, password)['secrets'], {'api_key': 'K' * 32});
    expect(() => TransferPack.open(pack, '${password}!'),
        throwsA(isA<TransferError>().having((e) => e.code, 'code', 'password')));
    final lowered = jsonDecode(jsonEncode(pack)) as Map<String, dynamic>;
    (lowered['kdf'] as Map)['m'] = 512; // header is authenticated
    expect(() => TransferPack.open(lowered, password), throwsA(isA<TransferError>()));
    expect(() => TransferPack.open({'format': 'x'}, password),
        throwsA(isA<TransferError>().having((e) => e.code, 'code', 'format')));
    expect(() => TransferPack.seal(content, 'short'), throwsA(isA<TransferError>().having((e) => e.code, 'code', 'short')));
  });

  test('default parameters are strong', () {
    expect(TransferPack.defaultKdf, {'m': 65536, 't': 3, 'p': 4});
  });

  test('shared vectors: packages of both apps open here', () {
    final data = jsonDecode(File('$shared/transfer_vectors.json').readAsStringSync()) as Map<String, dynamic>;
    for (final v in data['packs'] as List) {
      final c = TransferPack.open(v['pack'], data['password'] as String);
      expect(jsonEncode(c['secrets']), jsonEncode((v['content'] as Map)['secrets']), reason: '${v['by']}');
    }
  });

  test('content holds only secrets, restore writes only known files', () {
    final src = Directory.systemTemp.createTempSync('sia_tp_src'), dst = Directory.systemTemp.createTempSync('sia_tp_dst');
    File('${src.path}/remote_tls_cert.pem').writeAsStringSync('CERT');
    File('${src.path}/config.json').writeAsStringSync('{}');
    final c = TransferPack.buildContent({'api_key': ' k ', 'steam_id': '7656', 'itad_key': ''}, src.path, 'flutter test');
    expect(c['secrets'], {'api_key': 'k'});
    expect((c['files'] as Map).keys, ['remote_tls_cert.pem']);
    (c['files'] as Map)['../evil.txt'] = 'x';
    expect(TransferPack.restoreFiles(c, dst.path), ['remote_tls_cert.pem']);
    expect(File('${dst.path}/remote_tls_cert.pem').readAsStringSync(), 'CERT');
    expect(File('${dst.parent.path}/evil.txt').existsSync(), isFalse);
  });

  test('master key: file vault, same key after a restart, wrong kid refused', () {
    final before = MasterKey.keyDir();
    final dir = Directory.systemTemp.createTempSync('sia_mk');
    try {
      MasterKey.setKeyDir(dir.path);
      MasterKey.setVaults({});
      final key = MasterKey.key();
      expect(key, isNotNull);
      if (!Platform.isWindows) expect(MasterKey.vaultName, 'file');
      final entry = jsonDecode(File(MasterKey.keyFile()).readAsStringSync()) as Map<String, dynamic>;
      expect(entry['kid'], MasterKey.kidOf(key!));
      MasterKey.reset();
      expect(MasterKey.key(), key);
      entry['kid'] = '0' * 16;
      File(MasterKey.keyFile()).writeAsStringSync(jsonEncode(entry));
      MasterKey.reset();
      expect(MasterKey.key(), isNull);
      expect(MasterKey.lastError, contains('does not match'));
    } finally {
      MasterKey.setVaults(null);
      MasterKey.setKeyDir(before);
    }
  });
}
