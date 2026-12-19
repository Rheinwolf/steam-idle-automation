// Windows-only self test of the Credential Manager code (run by CI on a
// Windows runner: `dart run tool/credstore_selftest.dart`). Exit code 0 = ok.
import 'dart:io';

// ignore: avoid_relative_lib_imports
import '../lib/core/credential_store.dart';

void main() {
  if (!Platform.isWindows) {
    stdout.writeln('skipped (not Windows)');
    return;
  }
  const target = 'SteamIdleAutomation/UnitTestDart';
  final b = WinCredBackend();
  final blob = CredentialStore.encode('sid', 'sec' * 200);
  try {
    if (!b.write(target, blob)) throw StateError('CredWriteW failed');
    final back = CredentialStore.decode(b.read(target));
    if (back.$1 != 'sid' || back.$2 != 'sec' * 200) throw StateError('read back mismatch: $back');
  } finally {
    b.delete(target);
  }
  if (b.read(target) != null) throw StateError('entry still there after CredDeleteW');
  stdout.writeln('credential store ok');
}
