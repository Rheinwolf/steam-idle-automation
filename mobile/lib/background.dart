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
    Api.roadMode = (await store.loadPrefs()).road;
    for (final pc in (await store.load()).where((p) => p.notify)) {
      try {
        final ev = await Api.forPc(pc,
                onPinChanged: (fp) => unawaited(store.update(pc.id, (p) => p.copyWith(fp: fp))),
                onHostChanged: (host) => unawaited(store.update(pc.id, (p) => p.copyWith(host: host))))
            .events(pc.lastSeq);
        // First contact, or the PC program was restarted (lower seq): remember, don't report old news.
        if (pc.lastSeq < 0 || ev.seq < pc.lastSeq) {
          await store.update(pc.id, (p) => p.copyWith(lastSeq: ev.seq));
        } else {
          for (final e in ev.events.where((e) => e.seq > pc.lastSeq)) {
            await _show(pc, e);
          }
          await store.update(pc.id, (p) => p.copyWith(lastSeq: ev.seq > p.lastSeq ? ev.seq : p.lastSeq));
        }
        await _offline(store, pc, reachable: true);
      } on RoadError catch (e) {
        if (e.pcOffline) await _offline(store, pc, reachable: false);
      } on OfflineError {
        await _offline(store, pc, reachable: false);
      } on ApiError {
        // wrong code, locked, … – the PC answered, so it is not offline; the app shows the reason.
      }
    }
  }

  static Future<void> _offline(PcStore store, Pc pc, {required bool reachable}) async {
    final now = DateTime.now().millisecondsSinceEpoch;
    final fresh = (await store.load()).where((p) => p.id == pc.id).firstOrNull ?? pc;
    final (next, note) = offlineStep(fresh, reachable: reachable, nowMs: now);
    if (next != fresh) await store.update(pc.id, (_) => next);
    if (note != null) await _notify(pc, note, offline: note != t('n_back'));
  }

  /// The offline alarm as a pure rule (tested without a phone): returns the PC with its
  /// new watch state and the notification text, or null when there is nothing to say.
  /// Like a smoke detector with a test button: it beeps once when the PC goes quiet, and once more when it is back.
  static (Pc, String?) offlineStep(Pc pc, {required bool reachable, required int nowMs}) {
    if (reachable) {
      final back = pc.offlineAlerted;
      return (pc.copyWith(lastOkMs: nowMs, offlineAlerted: false), back && pc.offlineAlarm ? t('n_back') : null);
    }
    if (!pc.offlineAlarm || pc.lastOkMs <= 0 || pc.offlineAlerted) return (pc, null);
    final minutes = (nowMs - pc.lastOkMs) ~/ 60000;
    if (minutes < pc.offlineMinutes) return (pc, null);
    return (pc.copyWith(offlineAlerted: true), t('n_offline', [minutes]));
  }

  static Future<void> _notify(Pc pc, String body, {required bool offline}) async {
    await _init();
    await _notes.show(
      id: (pc.id.hashCode * 31 + 7) & 0x7fffffff,
      title: pc.name,
      body: body,
      notificationDetails: NotificationDetails(
        android: AndroidNotificationDetails('pc_offline', t('n_channel_offline'),
            importance: offline ? Importance.high : Importance.defaultImportance),
        iOS: const DarwinNotificationDetails(),
      ),
    );
  }

  /// The text for one event, or null when it is not worth a notification.
  static String? text(RemoteEvent e) {
    String module(String m) => switch (m) { 'achievements' => t('sec_achievements'), 'free' => t('sec_free'), _ => t('sec_playtime') };
    final k = e.kind;
    final m = k.split('_').first;
    if (k == 'notice') return e.text.isEmpty ? null : e.text; // worded by the PC program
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
