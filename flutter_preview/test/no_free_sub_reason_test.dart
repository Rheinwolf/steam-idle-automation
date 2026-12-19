import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/free_packages.dart';

// 3.4.1: a store page without a free licence names its real reason.
void main() {
  String why(String html) => FreePackagesService.describeStorePageWithoutFreeSub(html);

  test('price in the buy box is paid, DLC rows ignored', () {
    final t = why('<div class="game_area_purchase_game"><div class="discount_pct">-75%</div>'
        '<div class="discount_final_price">17,49€</div></div>'
        '<div class="game_area_dlc_row"><div class="game_area_dlc_price">4,99€</div></div>');
    expect(t, contains('17,49€'));
    expect(t, contains('-75%'));
    expect(t, isNot(contains('4,99')));
    expect(FreePackagesService.skipCategory(t), 'paid');
  });

  test('Early Access without a buy option', () {
    final t = why('<div class="early_access_header">Early Access Game</div>');
    expect(t, contains('Early Access'));
    expect(FreePackagesService.skipCategory(t), 'no_free_sub');
  });

  test('coming soon, delisted, client only, nothing at all', () {
    expect(why('<div class="game_area_comingsoon">x</div>'), contains('demnächst'));
    expect(why('<div class="game_area_purchase_game">This item is no longer available on the Steam store.</div>'),
        contains('Verkauf'));
    expect(why('<div class="game_area_purchase_game"><span>Play Game</span></div>'), contains('Steam-Client'));
    expect(why('<div>nothing</div>'), contains('Keine Kaufoption'));
    expect(why(''), FreePackagesService.noFreeSubText);
  });
}
