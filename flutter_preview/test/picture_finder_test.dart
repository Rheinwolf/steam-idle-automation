import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/cover_cache.dart';
import 'package:steam_idle_preview/core/picture_finder.dart';
import 'package:steam_idle_preview/core/secret_box.dart';
import 'package:steam_idle_preview/picture_sources_card.dart';
import 'package:steam_idle_preview/theme.dart';

final _jpeg = Uint8List.fromList([0xff, 0xd8, 0xff, ...List.filled(400, 1)]);
final _png = Uint8List.fromList([0x89, 0x50, 0x4e, 0x47, ...List.filled(400, 1)]);
const _key = 'kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk';

/// Answers by host; a number is an HTTP error.
class _Net {
  _Net(this.answers);
  final Map<String, Object> answers;
  final asked = <(Uri, Map<String, String>)>[];

  Future<PictureAnswer> call(Uri uri, Map<String, String> headers) async {
    asked.add((uri, headers));
    final kind = switch (uri.host) {
      'cdn.cloudflare.steamstatic.com' => 'fixed',
      'api.steampowered.com' => 'details',
      'shared.cloudflare.steamstatic.com' => 'asset',
      'www.steamgriddb.com' => 'sgdb',
      _ => 'file',
    };
    final a = answers[kind] ?? 404;
    if (a is Exception) throw a;
    if (a is int) return (status: a, body: Uint8List(0));
    return (status: 200, body: a is Uint8List ? a : Uint8List.fromList(utf8.encode(jsonEncode(a))));
  }

  int count(String host) => asked.where((a) => a.$1.host.contains(host)).length;
}

Map<String, Object> _details(int appid) => {
      'response': {
        'store_items': [
          {
            'appid': appid,
            'assets': {'asset_url_format': 'steam/apps/$appid/\${FILENAME}?t=1', 'header': 'abc/header.jpg'},
          }
        ]
      }
    };

Map<String, Object> _grids([String address = 'https://cdn2.steamgriddb.com/thumb/a.png']) => {
      'success': true,
      'data': [
        {'thumb': address, 'url': address, 'author': {'name': 'Ada'}}
      ]
    };

void main() {
  late Directory dir;
  var now = DateTime.utc(2026, 12, 22);
  setUp(() => dir = Directory.systemTemp.createTempSync('sia_pictures'));
  tearDown(() => dir.deleteSync(recursive: true));

  PictureFinder finder(_Net net, {String key = '', Map<String, Object> options = const {}}) =>
      PictureFinder(fetch: net.call, clock: () => now, pause: Duration.zero)
        ..configure(options: options, key: key, folder: dir.path);

  test('a new game comes from the store details, in one question for all', () async {
    final net = _Net({'details': _details(20), 'asset': _jpeg});
    final f = finder(net);
    final got = await Future.wait([f.find(20), f.find(30)]);
    expect(got, [_jpeg, null]);
    expect(net.count('api.steampowered.com'), 1);
    expect(net.asked.last.$1.toString(),
        'https://shared.cloudflare.steamstatic.com/store_item_assets/steam/apps/20/abc/header.jpg?t=1');
    expect(net.count('steamgriddb'), 0, reason: 'no key, no question');
    expect(f.worthAsking(30), isFalse);
  });

  test('SteamGridDB fills the gap, the key goes nowhere else', () async {
    final net = _Net({'sgdb': _grids(), 'file': _png});
    final f = finder(net, key: _key, options: {'pic_sgdb_style': 'material'});
    expect(await f.find(20), _png);
    expect(f.author(20), 'Ada');
    expect(f.fromSteamGridDb, 1);
    final (uri, headers) = net.asked.firstWhere((a) => a.$1.host == 'www.steamgriddb.com');
    expect(uri.queryParameters['styles'], 'material');
    expect(uri.queryParameters['nsfw'], 'false');
    expect(headers['Authorization'], 'Bearer $_key');
    expect(net.asked.where((a) => a.$1.host != 'www.steamgriddb.com').every((a) => a.$2.isEmpty), isTrue);
  });

  test('foreign addresses are refused', () async {
    for (final bad in ['http://cdn2.steamgriddb.com/a.png', 'https://evil.example/a.png', 'https://evilsteamgriddb.com/a.png']) {
      expect(await finder(_Net({'sgdb': _grids(bad)}), key: _key).steamGridDbChoice(5), isNull, reason: bad);
    }
  });

  test('misses are asked again later, and with a new key at once', () async {
    final net = _Net({});
    final f = finder(net);
    await f.find(20);
    final first = net.asked.length;
    await f.find(20);
    expect(net.asked.length, first);
    expect(f.configure(options: {}, key: _key, folder: dir.path), isTrue);
    expect(f.worthAsking(20), isTrue);
    f.configure(options: {}, key: '', folder: dir.path);
    expect(f.worthAsking(20), isFalse);
    now = now.add(const Duration(days: 15));
    expect(f.worthAsking(20), isTrue);
  });

  test('offline is not remembered, a wrong key stops the questions', () async {
    final off = finder(_Net({'details': const SocketException('offline')}));
    expect(await off.find(20), isNull);
    expect(off.worthAsking(20), isTrue);
    final net = _Net({'sgdb': 401});
    final f = finder(net, key: _key);
    await Future.wait([f.find(20), f.find(21), f.find(22)]);
    expect(f.keyRefused, isTrue);
    expect(net.count('steamgriddb'), 1);
  });

  test('notes have the format of the Python app', () async {
    final net = _Net({});
    await finder(net, key: _key).find(20);
    final notes = jsonDecode(File('${dir.path}/pictures.json').readAsStringSync()) as Map;
    // tests/test_pictures.py checks the same text
    expect(notes['20'], {'src': 'none', 't': now.millisecondsSinceEpoch ~/ 1000, 'at': 'sg:any:00'});
  });

  test('settings: defaults, limits, encrypted key', () {
    expect(const AppConfig().pictureOptions, kPictureDefaults);
    final o = PictureFinder.normalize({'pic_sgdb_style': 'x', 'pic_retry_days': '9999', 'pic_sgdb': 'no', 'pic_library': false});
    expect((o['pic_sgdb_style'], o['pic_retry_days'], o['pic_sgdb'], o['pic_library']), ('any', 365, true, false));
    expect(SecretBox.keys, contains('sgdb_key'));
  });

  test('the cover cache uses the finder and counts only pictures', () async {
    final net = _Net({'details': _details(20), 'asset': _jpeg});
    final c = CoverCache.instance..fetchOverride = net.call;
    addTearDown(() => c.fetchOverride = null);
    c.configure(dataDir: dir.path, mode: CoverCache.modeAll);
    final got = await Future.wait([c.fetch(20, isOwned: true), c.fetch(30, isOwned: true)]);
    expect(got[0].file?.readAsBytesSync(), _jpeg);
    expect(got[1].file, isNull);
    final folder = got[0].file!.parent;
    expect(File('${folder.path}/pictures.json').existsSync(), isTrue);
    expect((await c.stats()).fileCount, 1);
    expect((await c.clearDiskCache()).fileCount, 1);
    expect(folder.listSync(), isEmpty);
  });

  testWidgets('card: key, refused key, advanced options', (tester) async {
    var options = Map.of(kPictureDefaults);
    final key = TextEditingController();
    addTearDown(key.dispose);
    String? opened;
    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SingleChildScrollView(
          child: StatefulBuilder(
            builder: (_, set) => PictureSourcesCard(
              palette: AppPalette.of(AppStylePreset.values.first),
              options: options,
              sgdbKey: key,
              keyRefused: true,
              fromSteamGridDb: 3,
              onChanged: (o) => set(() => options = o),
              openUrl: (u) => opened = u,
            ),
          ),
        ),
      ),
    ));
    expect(find.byKey(const ValueKey('sgdb_refused')), findsOneWidget);
    await tester.tap(find.byKey(const ValueKey('sgdb_get_key')));
    expect(opened, kSteamGridDbKeyPage);
    await tester.tap(find.byKey(const ValueKey('pictures_advanced')));
    await tester.pumpAndSettle();
    await tester.enterText(find.byKey(const ValueKey('pic_retry_days')), '30');
    await tester.pump();
    await tester.tap(find.byKey(const ValueKey('pic_steam_lookup')));
    await tester.pumpAndSettle();
    expect((options['pic_retry_days'], options['pic_steam_lookup']), (30, false));
    await tester.tap(find.byKey(const ValueKey('pic_sgdb')));
    await tester.pumpAndSettle();
    expect(find.byKey(const ValueKey('sgdb_key')), findsNothing);
  });
}
