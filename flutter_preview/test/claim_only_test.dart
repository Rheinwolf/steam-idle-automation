// Since 3.4.8 Free Packages only claims: old pipeline steps are switched off for good.
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:steam_idle_preview/core/config_store.dart';
import 'package:steam_idle_preview/core/safe_store.dart';
import 'package:steam_idle_preview/core/cache_store.dart';

void main() {
  test('defaults are claim only', () {
    const c = AppConfig();
    expect(c.pipelineClaim, isTrue);
    expect(c.pipelineReload || c.pipelineAchievements || c.pipelinePlaytime, isFalse);
  });

  test('old config with pipeline steps loads as claim only, loop stays a free choice', () async {
    final tmp = await Directory.systemTemp.createTemp('claim_only');
    try {
      await SafeStore.atomicWriteJson('${tmp.path}${Platform.pathSeparator}config.json', {
        'pipeline_claim': false,
        'pipeline_reload': true,
        'pipeline_achievements': true,
        'pipeline_playtime': true,
        'pipeline_loop': false,
      });
      final st = await ConfigStore.loadReadOnly(overrideDir: tmp.path);
      expect(st.config.pipelineClaim, isTrue);
      expect(st.config.pipelineReload, isFalse);
      expect(st.config.pipelineAchievements, isFalse);
      expect(st.config.pipelinePlaytime, isFalse);
      expect(st.config.pipelineLoop, isFalse);
    } finally {
      CacheStore.closeAll(); // v3.7.5: Windows keeps an open steam_cache.db
      await tmp.delete(recursive: true);
    }
  });
}
