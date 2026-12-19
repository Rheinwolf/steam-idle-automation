import 'dart:async';
import 'dart:io';

import 'package:flutter/widgets.dart';
import 'package:flutter_local_notifications/flutter_local_notifications.dart';
import 'package:workmanager/workmanager.dart';

import 'api/api.dart';
import 'api/models.dart';
import 'api/pc_store.dart';
import 'l10n/l10n.dart';

const _task = 'sia_events';

/// Runs in the background (separate isolate): asks every PC for new events
/// (`GET /api/v1/events`) and turns them into notifications.
/// Like a night porter who walks past every quarter of an hour and only knocks when something happened.
@pragma('vm:entry-point')
void backgroundDispatcher() {
  Workmanager().executeTask((task, _) async {
    WidgetsFlutterBinding.ensureInitialized();
    L10n.init();
    await Background.checkAll();
    return true;
  });
}

class Background {
  static final _notes = FlutterLocalNotificationsPlugin();
  static bool _ready = false;

  static Future<void> _init() async {
    if (_ready) return;
    await _notes.initialize(settings: const InitializationSettings(
      android: AndroidInitializationSettings('@drawable/ic_notification'),
      iOS: DarwinInitializationSettings(requestAlertPermission: false, requestBadgePermission: false, requestSoundPermission: false),
    ));
    _ready = true;
  }

  static Future<void> setup() async {
    await Workmanager().initialize(backgroundDispatcher);
  }

  /// Android: every 15 minutes (the shortest period it allows). iOS decides itself when
  /// to wake the app ("Background App Refresh"), usually a few times per hour.
  static Future<void> schedule() async {
    try {
      if (Platform.isAndroid) {
        await Workmanager().registerPeriodicTask(_task, _task,
            frequency: const Duration(minutes: 15),
            constraints: Constraints(networkType: NetworkType.connected),
            existingWorkPolicy: ExistingPeriodicWorkPolicy.keep);
      } else if (Platform.isIOS) {
        await Workmanager().registerPeriodicTask(_task, _task, frequency: const Duration(minutes: 15));
      }
    } catch (_) {
      // not available (e.g. tests)
    }
  }

  static Future<void> requestPermission() async {
    await _init();
    await _notes.resolvePlatformSpecificImplementation<AndroidFlutterLocalNotificationsPlugin>()?.requestNotificationsPermission();
    await _notes.resolvePlatformSpecificImplementation<IOSFlutterLocalNotificationsPlugin>()?.requestPermissions(alert: true, sound: true);
  }

  static Future<void> checkAll() async {
    final store = PcStore();
    for (final pc in (await store.load()).where((p) => p.notify)) {
      try {
        final ev = await Api.forPc(pc, onPinChanged: (fp) => unawaited(store.update(pc.id, (p) => p.copyWith(fp: fp))))
            .events(pc.lastSeq);
        // First contact, or the PC program was restarted (lower seq): remember, don't report old news.
        if (pc.lastSeq < 0 || ev.seq < pc.lastSeq) {
          await store.update(pc.id, (p) => p.copyWith(lastSeq: ev.seq));
          continue;
        }
        for (final e in ev.events.where((e) => e.seq > pc.lastSeq)) {
          await _show(pc, e);
        }
        await store.update(pc.id, (p) => p.copyWith(lastSeq: ev.seq > p.lastSeq ? ev.seq : p.lastSeq));
      } on ApiError {
        // PC off or not reachable: next round.
      }
    }
  }

  /// The text for one event, or null when it is not worth a notification.
  static String? text(RemoteEvent e) {
    String module(String m) => switch (m) { 'achievements' => t('sec_achievements'), 'free' => t('sec_free'), _ => t('sec_playtime') };
    final k = e.kind;
    final m = k.split('_').first;
    if (k == 'game_finished') return t('n_game_finished', [e.name.isNotEmpty ? e.name : '${e.appid}']);
    if (k == 'free_claimed') return t('n_free_claimed', [e.count]);
    if (k.endsWith('_finished')) return t('n_finished', [module(m)]);
    if (k.endsWith('_stopped')) return t('n_stopped', [module(m)]);
    if (k.endsWith('_standby')) return t('n_standby', [module(m)]);
    return null; // *_started: the user usually started it themselves
  }

  static Future<void> _show(Pc pc, RemoteEvent e) async {
    final body = text(e);
    if (body == null) return;
    await _init();
    await _notes.show(
      id: (pc.id.hashCode * 31 + e.seq) & 0x7fffffff,
      title: pc.name,
      body: body,
      notificationDetails: NotificationDetails(
        android: AndroidNotificationDetails('pc_activity', t('n_channel'), importance: Importance.defaultImportance),
        iOS: const DarwinNotificationDetails(),
      ),
    );
  }
}
