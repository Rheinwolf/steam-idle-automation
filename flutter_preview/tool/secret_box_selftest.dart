// Windows-only self test of the DPAPI code (run by CI on a Windows runner:
// `dart run tool/secret_box_selftest.dart [file]`). Exit code 0 = ok.
// With a file (written by the Python self test) it also opens the value Python
// sealed and writes one of its own for Python to open: both apps share config.json.
import 'dart:convert';
import 'dart:io';

// ignore: avoid_relative_lib_imports
import '../lib/core/secret_box.dart';

void main(List<String> args) {
  if (!Platform.isWindows) {
    stdout.writeln('skipped (not Windows)');
    return;
  }
  if (!SecretBox.available) throw StateError('DPAPI not available');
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
    data['dart'] = SecretBox.seal('sealed-by-dart');
    f.writeAsStringSync(jsonEncode(data));
  }
  stdout.writeln('secret box ok');
}
