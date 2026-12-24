import 'dart:async';
import 'dart:io';

import 'package:flutter/foundation.dart';
import 'package:flutter/widgets.dart';
import 'package:flutter_foreground_task/flutter_foreground_task.dart';
import 'package:steam_idle_preview/core/relay_letter.dart' show RelayError;

import 'api/api.dart';
import 'api/models.dart';
import 'api/pc_store.dart';
import 'api/road_line.dart';
import 'background.dart';
import 'l10n/l10n.dart';

/// Android's own way to news at once (v4.7.7), without Google, Firebase or a second app: a foreground service
/// that keeps a line to every PC. Like staying on the phone with the PC instead of calling it every quarter of an hour.
///
/// At home the PC holds the request `events?wait=` until something happens; on the road the letter box rings
/// ([RoadLine]). The check every 15 minutes ([Background]) stays as the safety net.
class Live {
  static bool get possible => !kIsWeb && Platform.isAndroid;

  static Future<bool> get running async {
    try {
      return possible && await FlutterForegroundTask.isRunningService;
    } on Object {
      return false; // tests
    }
  }

  static const _service = 4707;

  /// Starts, stops or refreshes the service, as the PCs and the settings want it.
  static Future<void> sync([PcStore? store]) async {
    if (!possible) return;
    try {
      store ??= PcStore();
      final prefs = await store.loadPrefs();
      final wanted = prefs.live && (await store.load()).any((p) => p.notify);
      final runs = await FlutterForegroundTask.isRunningService;
      if (!wanted) {
        if (runs) await FlutterForegroundTask.stopService();
        return;
      }
      final options = ForegroundTaskOptions(
        eventAction: ForegroundTaskEventAction.nothing(),
        autoRunOnBoot: true,
        autoRunOnMyPackageReplaced: true,
        allowWakeLock: prefs.liveAwake,
      );
      FlutterForegroundTask.init(
        androidNotificationOptions: AndroidNotificationOptions(
          channelId: 'pc_line',
          channelName: t('push_line'),
          // the lowest that Android accepts for a service: no sound, no icon jumping up
          channelImportance: NotificationChannelImportance.LOW,
          priority: NotificationPriority.LOW,
          onlyAlertOnce: true,
        ),
        iosNotificationOptions: const IOSNotificationOptions(showNotification: false),
        foregroundTaskOptions: options,
      );
      if (runs) {
        await FlutterForegroundTask.updateService(foregroundTaskOptions: options);
        FlutterForegroundTask.sendDataToTask('sync');
      } else {
        await FlutterForegroundTask.startService(
          serviceId: _service,
          serviceTypes: [ForegroundServiceTypes.specialUse],
          notificationTitle: t('push_line'),
          notificationText: '…',
          notificationIcon: const NotificationIcon(metaDataName: 'io.github.rheinwolf.steamidle.remote.LINE_ICON'),
          callback: liveStart,
        );
      }
    } on Object {
      // Not allowed right now (started from the background) or no Android: the check every 15 minutes goes on.
    }
  }

  /// `false` = Android may cut the line at night.
  static Future<bool> get spared async {
    try {
      return !possible || await FlutterForegroundTask.isIgnoringBatteryOptimizations;
    } on Object {
      return true;
    }
  }

  static Future<void> askToSpare() async {
    try {
      await FlutterForegroundTask.requestIgnoreBatteryOptimization();
    } on Object {
      // no such page on this phone
    }
  }
}

@pragma('vm:entry-point')
void liveStart() => FlutterForegroundTask.setTaskHandler(_LiveTask());

class _LiveTask extends TaskHandler {
  final _desk = LiveDesk(PcStore(), onState: (text) => unawaited(FlutterForegroundTask.updateService(notificationText: text)));

  @override
  Future<void> onStart(DateTime timestamp, TaskStarter starter) async {
    WidgetsFlutterBinding.ensureInitialized();
    L10n.init();
    await _desk.sync();
  }

  @override
  void onRepeatEvent(DateTime timestamp) {}

  @override
  void onReceiveData(Object data) => unawaited(_desk.sync());

  @override
  void onNotificationPressed() => FlutterForegroundTask.launchApp();

  @override
  Future<void> onDestroy(DateTime timestamp, bool isTimeout) async => _desk.close();
}

/// One [NewsLine] per PC that may notify.
class LiveDesk {
  LiveDesk(this.store, {required this.onState});
  final PcStore store;
  final void Function(String text) onState;
  final Map<String, NewsLine> _lines = {};
  String _said = '';

  Future<void> sync() async {
    final ids = {for (final p in await store.load()) if (p.notify) p.id};
    for (final id in _lines.keys.toList()) {
      if (!ids.contains(id)) _lines.remove(id)!.close();
    }
    for (final id in ids) {
      final old = _lines[id];
      if (old != null) {
        old.poke();
      } else {
        unawaited((_lines[id] = NewsLine(store, id, onChange: _tell)).run());
      }
    }
    _tell();
  }

  void _tell() {
    String names(bool ok) => _lines.values.where((l) => l.ok == ok && l.name.isNotEmpty).map((l) => l.name).join(', ');
    final on = names(true), off = names(false);
    final text = [if (on.isNotEmpty) t('push_line_on', [on]), if (off.isNotEmpty) t('push_line_wait', [off])].join('\n');
    if (text.isEmpty || text == _said) return;
    onState(_said = text);
  }

  void close() {
    for (final l in _lines.values) {
      l.close();
    }
    _lines.clear();
  }
}

/// The line to one PC. Every round reads the PC and the settings afresh, so a change needs no restart.
class NewsLine {
  NewsLine(this.store, this.id, {this.onChange, this.show, this.hold = 240, this.pauses = const [5, 15, 30, 60, 120, 300], this.unit = const Duration(seconds: 1)});
  final PcStore store;
  final String id;
  final void Function()? onChange;
  final Future<void> Function(Pc pc, RemoteEvent e, String body)? show; // tests

  /// Seconds the PC may hold a request at home; [pauses]: seconds between tries while it does not answer.
  final int hold;
  final List<int> pauses;
  final Duration unit;

  /// Fetched anyway after this long, in case a ring got lost.
  static const _anyway = 600;

  String name = '';
  bool? ok;
  bool _closed = false, _mayWait = false;
  int _fails = 0;
  RoadLine? _road;
  Completer<void> _poke = Completer<void>();

  Future<void> run() async {
    while (!_closed) {
      try {
        await _round();
      } on Object {
        await _sleep(60); // a surprise must not end the line for good
      }
    }
  }

  /// Something changed, or the user opened the app: do not sleep on.
  void poke() {
    _fails = 0;
    final p = _poke;
    _poke = Completer<void>();
    p.complete();
  }

  void close() {
    _closed = true;
    _hangUp();
    poke();
  }

  void _hangUp() {
    _road?.close();
    _road = null;
  }

  Future<void> _sleep(int seconds) => _closed ? Future.value() : Future.any([Future<void>.delayed(unit * seconds), _poke.future]);

  void _state(bool now) {
    if (ok == now) return;
    ok = now;
    if (!_closed) onChange?.call();
  }

  Future<void> _round() async {
    final prefs = await store.loadPrefs(), pc = (await store.load()).where((p) => p.id == id).firstOrNull;
    if (pc == null || !pc.notify) return _sleep(60);
    name = pc.name;
    Api.roadMode = prefs.road;
    final api = Background.client(store, pc), asked = _mayWait && pc.lastSeq >= 0;
    var fine = true;
    try {
      final ev = await Background.check(store, pc, prefs, api: api, wait: asked ? hold : 0, wanted: () => !_closed, show: show);
      _fails = 0;
      _state(true);
      if (!api.far) {
        _hangUp();
        _mayWait = true;
        // It should have waited and did not: an older PC program, or too many phones wait already.
        if (asked && ev.wait == 0) await _sleep(60);
        return;
      }
    } on OfflineError {
      fine = false;
      _state(false);
    } on ApiError {
      _state(false);
      return _sleep(300); // wrong code, locked, …: only the user can help
    }
    _mayWait = false;
    final way = pc.relay;
    if (way == null || !api.far && _road == null || !prefs.liveRoad) {
      _hangUp();
      return _sleep(fine ? prefs.roadMinutes * 60 : _pause());
    }
    try {
      if (_road == null || _road!.closed) _road = await RoadLine.open(way);
    } on RelayError {
      return _sleep(_pause());
    }
    if (_closed) return _hangUp();
    final road = _road;
    if (road == null) return _sleep(prefs.roadMinutes * 60); // an old letter box
    // The first word says whether the PC is there; news that came before the line stood are fetched with it.
    final word = await road.next(unit * (fine ? _anyway : _pause()), orUntil: _poke.future);
    if (word == 'pc:0') _state(false);
    if (road.closed) {
      _road = null;
      Api.forgetWays(); // another network, maybe home
      await _sleep(_pause());
    }
  }

  int _pause() => pauses[_fails < pauses.length ? _fails++ : pauses.length - 1];
}
