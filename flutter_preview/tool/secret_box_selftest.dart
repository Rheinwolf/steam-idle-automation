// Self test of the sia1: secrets and the transfer package (run by CI next to
// packaging/secret_box_selftest.py: `dart run tool/secret_box_selftest.dart [file]`).
// Both programs use the master key in SIA_KEY_DIR; on Windows DPAPI guards it.
// With a file (written by the Python self test) it opens what Python sealed and
// writes its own values for Python to open: both apps share config.json.
import 'dart:convert';
import 'dart:io';

// ignore_for_file: avoid_relative_lib_imports
import '../lib/core/master_key.dart';
import '../lib/core/secret_box.dart';
import '../lib/core/transfer_pack.dart';

void main(List<String> args) {
  const password = 'selftest password 1234';
  if (!SecretBox.available) throw StateError('no master key: ${MasterKey.lastError}');
  if (Platform.isWindows && MasterKey.vaultName != 'dpapi') {
    throw StateError('Windows must guard the master key with DPAPI, got ${MasterKey.vaultName}');
  }
  const plain = 'ABCD2345-äöü-secret';
  final sealed = SecretBox.seal(plain);
  if (!sealed.startsWith(SecretBox.prefix)) throw StateError('not sealed: $sealed');
  if (sealed.contains(plain)) throw StateError('plain text visible');
  if (SecretBox.open(sealed) != (plain, true)) throw StateError('round trip failed');
  if (args.isNotEmpty) {
    final f = File(args.first);
    final data = jsonDecode(f.readAsStringSync()) as Map<String, dynamic>;
    final (fromPython, ok) = SecretBox.open(data['python']);
    if (!ok || fromPython != data['expect']) throw StateError('cannot open the value Python sealed');
    final legacy = '${data['legacy'] ?? ''}';
    if (legacy.isNotEmpty && SecretBox.open(legacy) != ('old-dpapi-value', true)) {
      throw StateError('cannot open the dpapi1: value Python wrote');
    }
    final pack = TransferPack.open(data['pack'], password);
    if (TransferPack.secretsOf(pack)['api_key'] != 'from-python') throw StateError('cannot open the Python package');
    data['dart'] = SecretBox.seal('sealed-by-dart äöü');
    data['dart_pack'] = TransferPack.seal({
      'secrets': {'api_key': 'from-dart'}
    }, password, kdf: {'m': 8192, 't': 1, 'p': 2});
    f.writeAsStringSync(jsonEncode(data));
  }
  stdout.writeln('secret box ok (${MasterKey.vaultName})');
}
