import 'dart:async';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/free_packages.dart';

void main() {
  group('internet outage is not a package error', () {
    test('network exceptions are recognised as offline', () {
      expect(FreePackagesService.isNetworkError(const SocketException('Failed host lookup')), isTrue);
      expect(FreePackagesService.isNetworkError(TimeoutException('slow')), isTrue);
      expect(FreePackagesService.isNetworkError(const HttpException('Connection closed')), isTrue);
      expect(FreePackagesService.isNetworkError(const FormatException('bad json')), isFalse);
      expect(FreePackagesService.isNetworkError(StateError('x')), isFalse);
    });

    test('only Steam hosts are probed', () {
      for (final url in FreePackagesService.connectivityUrls) {
        final host = Uri.parse(url).host;
        expect(host.endsWith('steampowered.com') || host.endsWith('steamcommunity.com'), isTrue, reason: url);
      }
    });
  });
}
