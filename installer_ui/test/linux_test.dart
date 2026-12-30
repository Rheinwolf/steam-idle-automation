import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:sia_setup/backend.dart';
import 'package:sia_setup/backend_linux.dart';

void main() {
  test('status lines of setup.sh', () {
    final a = parseStatusLine('python|1.5.9|/home/a/.local/share/steam-idle-automation|1|0|52428800|930|1|en,de')!;
    final b0 = parseStatusLine('python|1.5.9|/x|1|0|1|2|0|en')!;
    expect(a.kind, AppKind.python);
    expect(a.installedVersion, '1.5.9');
    expect(a.running, isTrue);
    expect(a.live, isTrue);
    expect(b0.live, isFalse);
    expect(a.desktopShortcut, isFalse);
    expect(a.expectedFiles, 930);
    expect(a.languages, {'en', 'de'});
    final b = parseStatusLine('python||/home/a/x|0|0|1|2|0|en')!;
    expect(b.installed, isFalse);
    expect(b.location, isNull);
    expect(b.target, '/home/a/x');
    expect(parseStatusLine('Steam Idle Automation'), isNull);
    expect(parseStatusLine('flutter|2.2.8|/x|0|0|1|2|0|en'), isNull); // gone since v2.3.2
    expect(parseStatusLine('other|1|/x|0|0|1|2|0|en'), isNull);
  });

  test('copied files and the system name', () {
    expect(parseCopiedFile("'/tmp/a b/x' -> '/home/a b/x'"), '/home/a b/x');
    expect(parseCopiedFile('Installed Steam Idle Automation'), isNull);
    expect(shortLinuxPath('/home/a/app/data/icudtl.dat'), 'data/icudtl.dat');
    expect(linuxName('NAME="Ubuntu"\nPRETTY_NAME="Ubuntu 24.04.3 LTS"\n'), 'Ubuntu 24.04.3 LTS');
    expect(linuxName('ID=arch\n'), 'Linux');
  });

  test('one program is installed through setup.sh, with phases, files and exit code', () async {
    final dir = Directory.systemTemp.createTempSync('sia');
    addTearDown(() => dir.deleteSync(recursive: true));
    File('${dir.path}/setup.sh').writeAsStringSync('''
[ "\$*" = "--engine python --desktop --languages en,de" ] || exit 9
echo "@phase close"
echo "@phase copy"
echo "'a' -> '/x/data/one'"
echo "'b' -> '/x/data/two'"
echo "@phase register"
exit \${SIA_RC:-0}
''');
    final backend = LinuxBackend(SetupInfo(version: '0.3.8', arch: 'x64', osName: 'L', german: false, payload: dir.path, languages: 'de'));
    final app = AppState(kind: AppKind.python, expectedFiles: 2);
    final events = await backend.install(app, desktopIcon: true).toList();
    final phases = <Phase>[];
    for (final e in events) {
      if (phases.isEmpty || phases.last != e.phase) phases.add(e.phase);
    }
    expect(phases, [Phase.prepare, Phase.close, Phase.copy, Phase.register, Phase.done]);
    expect(events.last.files, 2);
    expect(events.map((e) => e.file), contains('data/two'));
    final failed = await backend.install(app, desktopIcon: false).toList();
    expect(failed.last.phase, Phase.failed);
    expect(failed.last.exitCode, 9);
  }, skip: Platform.isLinux ? false : 'needs bash');
}
