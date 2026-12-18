import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/column_filter.dart';

void main() {
  test('text ignores case and word order, ! hides', () {
    expect(cellMatches('portal', 'Portal 2'), isTrue);
    expect(cellMatches('life half', 'Half-Life 2'), isTrue);
    expect(cellMatches('portal 3', 'Portal 2'), isFalse);
    expect(cellMatches('portal !demo', 'Portal Demo'), isFalse);
    expect(cellMatches('!demo', 'Cool Game'), isTrue);
  });

  test('numbers, ranges and either-or', () {
    expect(cellMatches('>20', '21.5h / 26h'), isTrue);
    expect(cellMatches('>20', '19.9h / 26h'), isFalse);
    expect(cellMatches('<=45', '45 %'), isTrue);
    expect(cellMatches('=1234', '1,234'), isTrue);
    expect(cellMatches('5..10', '🏆 7/12'), isTrue);
    expect(cellMatches('10..5', '7/12'), isTrue);
    expect(cellMatches('>5', '—'), isFalse);
    expect(cellMatches('!>5', '3 h'), isTrue);
    expect(cellMatches('läuft | wartet', '⏳ Wartet'), isTrue);
    expect(cellMatches('läuft | fertig', '⏳ Wartet'), isFalse);
  });

  test('a row needs every filled-in box', () {
    final row = {'name': 'Portal 2', 'time': '3.5h / 26h'};
    expect(rowMatches({'name': 'portal', 'time': '>3'}, row), isTrue);
    expect(rowMatches({'name': 'portal', 'time': '>4'}, row), isFalse);
    expect(rowMatches({'name': '', 'time': ' '}, row), isTrue);
    expect(filtersActive({'name': ' '}), isFalse);
  });
}
