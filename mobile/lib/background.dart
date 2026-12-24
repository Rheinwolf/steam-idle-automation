import 'dart:async';
import 'dart:io';

import 'package:flutter/widgets.dart';
import 'package:flutter_local_notifications/flutter_local_notifications.dart';
import 'package:workmanager/workmanager.dart';

import 'api/api.dart';
import 'api/app_prefs.dart';
import 'api/models.dart';
import 'api/pc_store.dart';
import 'l10n/l10n.dart';
import 'live.dart';

const _task = 'sia_events';

/// Runs in the background (separate isolate): asks every PC for new events
/// (`GET /api/v1/events`) and turns them into notifications.
/// Like a night porter who walks past every quarter of an hour and only knocks when something happened.
@pragma('vm:entry-point')
void backgroundDispatcher() {
  Workmanager().executeTask((task, _) async {
    WidgetsFlutterBinding.ensureInitialized();
    L10n.init();
    // The open line (v4.7.5) already tells everything; if it is gone, look now and try to bring it back.
    if (await Live.running) return true;
    await Background.checkAll();
    await Live.sync();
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
    final prefs = await store.loadPrefs();
    Api.roadMode = prefs.road;
    for (final pc in (await store.load()).where((p) => p.notify)) {
      try {
        await check(store, pc, prefs);
      } on ApiError {
        // [check] has seen to the offline alarm
      }
    }
  }

  /// Fetches the news of one PC, shows them and keeps the offline alarm up to date. The error goes on to the caller.
  /// [wanted] is asked before anything is shown: a line that was closed meanwhile keeps quiet.
  static Future<EventPage> check(PcStore store, Pc pc, AppPrefs prefs,
      {Api? api, int wait = 0, bool Function()? wanted, Future<void> Function(Pc pc, RemoteEvent e, String body)? show}) async {
    try {
      final ev = await (api ?? client(store, pc)).events(pc.lastSeq, wait: wait);
      if (wanted != null && !wanted()) return ev;
      // First contact, or the PC program was restarted (lower seq): remember, don't report old news.
      if (pc.lastSeq >= 0 && ev.seq >= pc.lastSeq) {
        for (final e in ev.events.where((e) => e.seq > pc.lastSeq)) {
          final body = text(e, prefs);
          if (body != null) await (show ?? _show)(pc, e, body);
        }
      }
      await _offline(store, pc.copyWith(lastSeq: ev.seq), reachable: true);
      return ev;
    } on RoadError catch (e) {
      if (e.pcOffline) await _offline(store, pc, reachable: false);
      rethrow;
    } on OfflineError {
      await _offline(store, pc, reachable: false);
      rethrow;
    }
    // wrong code, locked, …: the PC answered, so it is not offline; the app shows the reason.
  }

  static Api client(PcStore store, Pc pc) => Api.forPc(pc,
      onPinChanged: (fp) => unawaited(store.update(pc.id, (p) => p.copyWith(fp: fp))),
      onHostChanged: (host) => unawaited(store.update(pc.id, (p) => p.copyWith(host: host))));

  /// Is the phone in any network at all? Without one, nothing can be said about the PC.
  static Future<bool> online() async {
    try {
      return (await NetworkInterface.list()).isNotEmpty;
    } on Object {
      return true;
    }
  }

  static Future<void> _offline(PcStore store, Pc pc, {required bool reachable}) async {
    final now = DateTime.now().millisecondsSinceEpoch;
    if (!reachable && !await online()) {
      // flight mode: the clock of the alarm stands still
      if (pc.lastOkMs > 0 && !pc.offlineAlerted) await store.saveWatch(pc.copyWith(lastOkMs: now));
      return;
    }
    final (next, note) = offlineStep(pc, reachable: reachable, nowMs: now);
    if (next != pc || reachable) await store.saveWatch(next);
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

  /// The text for one event, or null when it is not worth a notification (by the user's choice).
  static String? text(RemoteEvent e, [AppPrefs prefs = const AppPrefs()]) {
    String module(String m) => switch (m) { 'achievements' => t('sec_achievements'), 'free' => t('sec_free'), _ => t('sec_playtime') };
    final k = e.kind;
    final m = k.split('_').first;
    if (k == 'notice') return e.text.isEmpty ? null : e.text; // worded by the PC program
    if (k == 'game_finished') return !prefs.notifyGameFinished ? null : t('n_game_finished', [e.name.isNotEmpty ? e.name : '${e.appid}']);
    if (k == 'free_claimed') return !prefs.notifyFreeClaimed ? null : t('n_free_claimed', [e.count]);
    if (k.endsWith('_finished')) return !prefs.notifyModuleFinished ? null : t('n_finished', [module(m)]);
    if (k.endsWith('_stopped')) return !prefs.notifyStopped ? null : t('n_stopped', [module(m)]);
    if (k.endsWith('_standby')) return !prefs.notifyStandby ? null : t('n_standby', [module(m)]);
    if (k.endsWith('_started')) return prefs.notifyStarted ? t('n_started', [module(m)]) : null;
    return null;
  }

  static Future<void> _show(Pc pc, RemoteEvent e, String body) async {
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
