import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/vdf_reader.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

/// Builds one Steam appinfo shard (format 0x0756442A) like `appcache/appinfo/appinfo_XX.vdf`.
Uint8List buildShard(Map<int, Map<String, String>> apps) {
  final strings = <String>[];
  int sid(String s) {
    var i = strings.indexOf(s);
    if (i < 0) {
      strings.add(s);
      i = strings.length - 1;
    }
    return i;
  }

  void u32(BytesBuilder b, int v) => b.add((ByteData(4)..setUint32(0, v, Endian.little)).buffer.asUint8List());
  final index = BytesBuilder();
  final data = BytesBuilder();
  apps.forEach((appid, common) {
    final blob = BytesBuilder()..add(List.filled(20, 0x11));
    blob.addByte(0);
    u32(blob, sid('appinfo'));
    blob.addByte(0);
    u32(blob, sid('common'));
    common.forEach((k, v) {
      blob.addByte(1);
      u32(blob, sid(k));
      blob.add(utf8.encode(v));
      blob.addByte(0);
    });
    blob.add([8, 8, 8]);
    final bytes = blob.toBytes();
    u32(index, appid);
    u32(index, data.length);
    u32(index, bytes.length);
    u32(index, 64);
    index.add(List.filled(64, 0));
    data.add(bytes);
  });
  final table = BytesBuilder();
  for (final s in strings) {
    table.add(utf8.encode(s));
    table.addByte(0);
  }
  final out = BytesBuilder();
  for (final v in [0x0756442A, 1, 0, 256, apps.length, index.length, strings.length, table.length, data.length]) {
    u32(out, v);
  }
  out.add(List.filled(8, 0));
  out.add(index.toBytes());
  out.add(table.toBytes());
  out.add(data.toBytes());
  return out.toBytes();
}

void main() {
  test('reads sharded appinfo of newer Steam clients', () async {
    final tmp = await Directory.systemTemp.createTemp('shards');
    try {
      final dir = Directory('${tmp.path}/appcache/appinfo')..createSync(recursive: true);
      File('${dir.path}/appinfo_00.vdf')
          .writeAsBytesSync(buildShard({100: {'name': 'Shard Game', 'type': 'Game'}, 101: {'name': 'A DLC', 'type': 'DLC'}}));
      File('${dir.path}/appinfo_01.vdf').writeAsBytesSync(buildShard({300: {'name': 'Shard Tool', 'type': 'Tool'}}));
      File('${dir.path}/appinfo_02.vdf').writeAsBytesSync([0x2A, 0x44, 0x56, 0x07, 1, 2, 3]); // broken shard
      final all = await SteamVdfReader.readAppInfo(tmp);
      expect(all.keys.toSet(), {100, 101, 300});
      expect(all[100]!.name, 'Shard Game');
      expect(all[100]!.type, 'game');
      expect(all[300]!.type, 'tool');
      final only = await SteamVdfReader.readAppInfo(tmp, onlyAppIds: {300});
      expect(only.keys.toSet(), {300});
    } finally {
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      tmp.deleteSync(recursive: true);
    }
  });
}
