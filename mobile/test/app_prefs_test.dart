import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_remote/api/app_prefs.dart';

void main() {
  const ids = ['a', 'b', 'c'];

  test('automatic: the only PC opens directly, several show the overview', () {
    expect(const AppPrefs().startPc(['a']), 'a');
    expect(const AppPrefs().startPc(ids), isNull);
    expect(const AppPrefs(hidden: {'b', 'c'}).startPc(ids), 'a'); // only one shown
    expect(const AppPrefs().startPc([]), isNull);
  });

  test('overview, last used and a chosen PC', () {
    expect(const AppPrefs(start: 'overview').startPc(['a']), isNull);
    expect(const AppPrefs(start: 'last', lastOpen: 'b').startPc(ids), 'b');
    expect(const AppPrefs(start: 'last', lastOpen: 'gone').startPc(ids), isNull);
    expect(const AppPrefs(start: 'c').startPc(ids), 'c');
    expect(const AppPrefs(start: 'gone').startPc(['a']), 'a'); // forgotten PC: fall back
  });

  test('saved and read back', () {
    final p = AppPrefs.fromJson(const AppPrefs(start: 'b', hidden: {'c', 'a'}, lastOpen: 'b').toJson());
    expect((p.start, p.lastOpen), ('b', 'b'));
    expect(p.hidden, {'a', 'c'});
    expect(AppPrefs.fromJson(const {}).start, 'auto');
  });
}
