import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/key_redeem.dart';

void main() {
  test('extractKeys finds 3-, 4- and 5-block keys once, ignores noise', () {
    const text = 'Your key: abcde-fghij-klmno\nBundle: 12345-ABCDE-67890-FGHIJ-KLMNO, again ABCDE-FGHIJ-KLMNO '
        'not a key: ABCD-EFGHI-JKLMN or XABCDE-FGHIJ-KLMNO';
    expect(KeyRedeem.extractKeys(text), ['ABCDE-FGHIJ-KLMNO', '12345-ABCDE-67890-FGHIJ-KLMNO']);
  });

  test('mask hides everything but the first block', () {
    expect(KeyRedeem.mask('ABCDE-FGHIJ-KLMNO'), 'ABCDE-*****-*****');
  });

  test('interpret maps Steam answers', () {
    final ok = KeyRedeem.interpret('K', 200,
        jsonEncode({'success': 1, 'purchase_receipt_info': {'line_items': [{'packageid': 42, 'line_item_description': 'Game'}]}}));
    expect(ok.state, KeyState.redeemed);
    expect(ok.title, 'Game');
    expect(KeyRedeem.interpret('K', 200, jsonEncode({'success': 2, 'purchase_result_details': 9})).state, KeyState.owned);
    expect(KeyRedeem.interpret('K', 200, jsonEncode({'success': 2, 'purchase_result_details': 53})).state, KeyState.rateLimit);
    expect(KeyRedeem.interpret('K', 200, '<html>login</html>').state, KeyState.auth);
    expect(KeyRedeem.interpret('K', 403, '').state, KeyState.auth);
    expect(KeyRedeem.interpret('K', 500, '').state, KeyState.failed);
  });

  test('redeemAll stops at the rate limit and leaves the rest waiting', () async {
    final sent = <String>[];
    final res = await KeyRedeem.redeemAll(['A', 'B', 'C', 'D'], (k) async {
      sent.add(k);
      return KeyResult(k, k == 'B' ? KeyState.rateLimit : KeyState.redeemed);
    }, pause: Duration.zero);
    expect(sent, ['A', 'B']);
    expect(res.map((r) => r.state), [KeyState.redeemed, KeyState.rateLimit, KeyState.waiting, KeyState.waiting]);
    expect(KeyRedeem.summary(res)[KeyState.waiting], 2);
  });

  test('appendHistory stores masked keys only and skips waiting', () async {
    final dir = await Directory.systemTemp.createTemp('keys');
    addTearDown(() => dir.delete(recursive: true));
    await KeyRedeem.appendHistory(dir.path, [
      KeyResult('ABCDE-FGHIJ-KLMNO', KeyState.redeemed, code: 0, packages: const [(42, 'Game')]),
      KeyResult('ZZZZZ-YYYYY-XXXXX', KeyState.waiting),
    ]);
    final raw = await File('${dir.path}/${KeyRedeem.historyFile}').readAsString();
    expect(raw.contains('FGHIJ'), isFalse);
    final rows = jsonDecode(raw) as List;
    expect(rows.length, 1);
    expect(rows.first['key'], 'ABCDE-*****-*****');
    expect(rows.first['state'], 'redeemed');
  });
}
