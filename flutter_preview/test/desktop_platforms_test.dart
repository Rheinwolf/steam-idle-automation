import 'dart:typed_data';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/autostart.dart';
import 'package:steam_idle_preview/core/steam_paths.dart';
import 'package:steam_idle_preview/core/steamworks_finder.dart';

/// v3.6.9: the Flutter edition also runs on Linux and macOS.
void main() {
  group('Steam folders on every system (same list as Python find_steam_folder)', () {
    test('Linux: native, Flatpak and Snap Steam', () {
      final c = SteamPaths.steamDirCandidates('', os: 'linux', home: '/home/tobi');
      expect(c.first, '/home/tobi/.steam/steam');
      expect(c, contains('/home/tobi/.local/share/Steam'));
      expect(c, contains('/home/tobi/.var/app/com.valvesoftware.Steam/.local/share/Steam'));
      expect(c, contains('/home/tobi/snap/steam/common/.local/share/Steam'));
    });

    test('macOS: Application Support', () {
      expect(SteamPaths.steamDirCandidates('', os: 'macos', home: '/Users/tobi'),
          ['/Users/tobi/Library/Application Support/Steam']);
    });

    test('Windows keeps Program Files first and the setting before everything', () {
      final c = SteamPaths.steamDirCandidates(r'E:\Steam', os: 'windows');
      expect(c.take(3), [r'E:\Steam', r'C:\Program Files (x86)\Steam', r'C:\Program Files\Steam']);
    });

    test('library and helper names per system', () {
      expect(SteamPaths.steamApiName(os: 'windows'), 'steam_api64.dll');
      expect(SteamPaths.steamApiName(os: 'linux'), 'libsteam_api.so');
      expect(SteamPaths.steamApiName(os: 'macos'), 'libsteam_api.dylib');
      expect(SteamPaths.workerName(os: 'windows'), 'steam_worker.exe');
      expect(SteamPaths.workerName(os: 'linux'), 'steam_worker');
      expect(SteamPaths.steamClientCandidates('/s', os: 'linux', home: '/h'),
          ['/s/linux64/steamclient.so', '/h/.steam/sdk64/steamclient.so']);
      expect(SteamPaths.steamClientCandidates('/s', os: 'macos').single,
          '/s/Steam.AppBundle/Steam/Contents/MacOS/steamclient.dylib');
    });
  });

  group('library headers', () {
    Uint8List blank() => Uint8List(256);

    test('ELF64 must match the CPU', () async {
      final h = blank()..setAll(0, [0x7F, 0x45, 0x4C, 0x46, 2, 1]);
      ByteData.sublistView(h).setUint16(18, 62, Endian.little);
      expect(await SteamworksFinder.checkHeader(h, os: 'linux', arm64: false), isTrue);
      expect(await SteamworksFinder.checkHeader(h, os: 'linux', arm64: true), isFalse);
      h[4] = 1; // 32-bit
      expect(await SteamworksFinder.checkHeader(h, os: 'linux', arm64: false), isFalse);
    });

    test('Mach-O thin and Universal', () async {
      final thin = blank();
      ByteData.sublistView(thin)
        ..setUint32(0, 0xFEEDFACF, Endian.little)
        ..setUint32(4, 0x0100000C, Endian.little);
      expect(await SteamworksFinder.checkHeader(thin, os: 'macos', arm64: true), isTrue);
      expect(await SteamworksFinder.checkHeader(thin, os: 'macos', arm64: false), isFalse);

      final fat = blank();
      ByteData.sublistView(fat)
        ..setUint32(0, 0xCAFEBABE, Endian.big)
        ..setUint32(4, 2, Endian.big)
        ..setUint32(8, 0x01000007, Endian.big)
        ..setUint32(28, 0x0100000C, Endian.big);
      expect(await SteamworksFinder.checkHeader(fat, os: 'macos', arm64: true), isTrue);
      expect(await SteamworksFinder.checkHeader(fat, os: 'macos', arm64: false), isTrue);
    });

    test('PE AMD64 still accepted on Windows, an ELF file is not', () async {
      final pe = blank()..setAll(0, [0x4D, 0x5A]);
      ByteData.sublistView(pe).setUint32(60, 128, Endian.little);
      pe.setAll(128, [0x50, 0x45, 0, 0]);
      ByteData.sublistView(pe).setUint16(132, 0x8664, Endian.little);
      expect(await SteamworksFinder.checkHeader(pe, os: 'windows', arm64: false), isTrue);
      expect(await SteamworksFinder.checkHeader(pe, os: 'linux', arm64: false), isFalse);
    });
  });

  test('macOS sign-in entry is a LaunchAgent with its own label', () {
    final xml = Autostart.launchAgent(['/Applications/A & B.app/Contents/MacOS/x', '--autostart']);
    expect(xml, contains('<string>io.github.rheinwolf.steamidle.flutter</string>'));
    expect(xml, contains('<string>/Applications/A &amp; B.app/Contents/MacOS/x</string>'));
    expect(xml, contains('<key>RunAtLoad</key>\n    <true/>'));
  });
}
