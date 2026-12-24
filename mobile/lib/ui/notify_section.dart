import 'dart:async';

import 'package:material_ui/material_ui.dart';

import '../api/app_prefs.dart';
import '../api/models.dart';
import '../app_state.dart';
import '../l10n/l10n.dart';
import '../live.dart';
import 'theme.dart';
import 'widgets.dart';

/// The notifications of this app itself (v4.7.5): on Android they arrive at once, over a line the app keeps open.
class NotifySection extends StatefulWidget {
  const NotifySection({super.key, required this.s, required this.pc, this.android, this.spared});
  final AppState s;
  final Pc pc;
  final bool? android; // tests
  final Future<bool> Function()? spared;

  @override
  State<NotifySection> createState() => _NotifySectionState();
}

class _NotifySectionState extends State<NotifySection> with WidgetsBindingObserver {
  bool _spared = true, _busy = false;
  AppState get s => widget.s;

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addObserver(this);
    unawaited(_look());
  }

  @override
  void dispose() {
    WidgetsBinding.instance.removeObserver(this);
    super.dispose();
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState state) {
    if (state == AppLifecycleState.resumed) unawaited(_look()); // back from Android's battery page
  }

  Future<void> _look() async {
    final spared = await (widget.spared ?? () => Live.spared)();
    if (mounted && spared != _spared) setState(() => _spared = spared);
  }

  Future<void> _test() async {
    setState(() => _busy = true);
    await s.testNotify();
    if (mounted) setState(() => _busy = false);
  }

  Widget _switch(String key, String text, bool value, ValueChanged<bool> set) => Row(children: [
        Expanded(child: Note(text)),
        Switch(key: ValueKey(key), value: value, onChanged: set),
      ]);

  Widget _choice<T>(String key, String text, T value, List<T> all, String Function(T) label, ValueChanged<T> set) => Row(children: [
        Expanded(child: Note(text)),
        DropdownButton<T>(
          key: ValueKey(key),
          value: value,
          items: [for (final v in all) DropdownMenuItem(value: v, child: Text(label(v)))],
          onChanged: (v) => v == null ? null : set(v),
        ),
      ]);

  @override
  Widget build(BuildContext context) {
    final pc = widget.pc, prefs = s.prefs, android = widget.android ?? Live.possible;
    void put(AppPrefs p) => unawaited(s.setPrefs(p));
    String minutes(int m) => t('minutes_n', [m]);
    const offline = [15, 30, 60, 120, 240];
    return Section(title: t('notifications'), tag: '', children: [
      _switch('notify', t(android ? 'push_own_text' : 'push_own_ios'), pc.notify, (v) => s.setNotify(pc.id, v)),
      if (pc.notify) ...[
        if (s.push?.enabled ?? false) Note(t('push_double'), color: Sia.warn),
        if (android && prefs.live && !_spared) ...[
          Note(t('push_battery'), color: Sia.warn),
          Align(
              alignment: Alignment.centerLeft,
              child: OutlinedButton(
                  key: const ValueKey('push_battery'),
                  onPressed: () async {
                    await Live.askToSpare();
                    await _look();
                  },
                  child: Text(t('push_battery_allow')))),
        ],
        if (s.ping?.canNotifyTest ?? false)
          Align(
              alignment: Alignment.centerLeft,
              child: FilledButton(
                  key: const ValueKey('notify_test'), onPressed: _busy ? null : _test, child: Text(t('push_test')))),
        _switch('offline_alarm', t('offline_alarm_text'), pc.offlineAlarm, (v) => s.setOfflineAlarm(pc.id, on: v)),
        if (pc.offlineAlarm)
          _choice('offline_minutes', t('offline_after'), offline.contains(pc.offlineMinutes) ? pc.offlineMinutes : 30, offline, minutes,
              (m) => s.setOfflineAlarm(pc.id, minutes: m)),
        ExpansionTile(
          key: const ValueKey('notify_more'),
          title: Text(t('ios_advanced')),
          tilePadding: EdgeInsets.zero,
          expandedCrossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            if (android) ...[
              _switch('live', t('push_live'), prefs.live, (v) => put(prefs.copyWith(live: v))),
              Note(t('push_live_hint')),
              if (prefs.live) ...[
                _switch('live_road', t('push_live_road'), prefs.liveRoad, (v) => put(prefs.copyWith(liveRoad: v))),
                _choice('road_minutes', t('push_live_every'), prefs.roadMinutes, AppPrefs.roadChoices, minutes,
                    (m) => put(prefs.copyWith(roadMinutes: m))),
                _switch('live_awake', t('push_live_awake'), prefs.liveAwake, (v) => put(prefs.copyWith(liveAwake: v))),
              ],
              const SizedBox(height: 8),
            ],
            Text(t('ios_notify_kinds'), style: const TextStyle(fontWeight: FontWeight.w700)),
            _switch('kind_game', t('n_game_finished', ['…']), prefs.notifyGameFinished, (v) => put(prefs.copyWith(notifyGameFinished: v))),
            _switch('kind_module', t('n_finished', ['…']), prefs.notifyModuleFinished, (v) => put(prefs.copyWith(notifyModuleFinished: v))),
            _switch('kind_stopped', t('n_stopped', ['…']), prefs.notifyStopped, (v) => put(prefs.copyWith(notifyStopped: v))),
            _switch('kind_standby', t('n_standby', ['…']), prefs.notifyStandby, (v) => put(prefs.copyWith(notifyStandby: v))),
            _switch('kind_claimed', t('n_free_claimed', ['…']), prefs.notifyFreeClaimed, (v) => put(prefs.copyWith(notifyFreeClaimed: v))),
            _switch('kind_started', t('n_started', ['…']), prefs.notifyStarted, (v) => put(prefs.copyWith(notifyStarted: v))),
          ],
        ),
      ],
    ]);
  }
}
