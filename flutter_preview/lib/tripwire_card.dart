import 'dart:async';
import 'dart:io';

import 'package:flutter/material.dart';

import 'core/debug_log.dart';
import 'core/event_texts.dart';
import 'core/l10n.dart';
import 'core/problems.dart';
import 'core/safe_store.dart';
import 'core/tripwire.dart';
import 'core/tripwire_texts.dart';
import 'theme.dart';

/// Text of the tripwire (same texts as the Python app); fills named placeholders.
String tripT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kTripDe[key] ?? kEvDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// SteamID64 and Steam's minutes per AppID.
typedef TripAnswer = (String account, Map<int, num> minutes);

/// v4.3.7: asks Steam now and then and tells what [TripWatch] finds. Twin of `tripwire_desk.py`.
class TripwireDesk extends ChangeNotifier {
  TripwireDesk({
    required this.folder,
    required this.ask,
    required this.running,
    required this.shown,
    required this.restart,
    required this.refreshMinutes,
    required this.log,
    required this.desktop,
    required this.phone,
    required this.blocked,
    DateTime Function()? clock,
  }) : _clock = clock ?? DateTime.now;

  static const stateFile = 'tripwire.json';
  static const _maxNames = 5;

  final String Function() folder;
  final Future<TripAnswer> Function() ask;
  final Iterable<int> Function() running; // playtime games that run right now
  final Map<int, (String, double)> Function() shown; // name and hours in the app
  final Future<int> Function(List<int> appids) restart;
  final int Function() refreshMinutes;
  final void Function(String text) log;
  final void Function(String title, String text) desktop;
  final void Function(String title, String text) phone;
  final bool Function() blocked;
  final DateTime Function() _clock;

  Map<String, Object> options = kTripDefaults;
  TripWatch? watch;
  String state = 'idle'; // idle | wait | no_key | error | ok | bad
  DateTime? checked;
  int games = 0;
  List<int> problems = const [];
  bool busy = false;
  String _account = '', _path = '';
  DateTime? _last, _next;
  bool _closed = false;
  final Set<int> _restarted = {};

  double get _now => _clock().millisecondsSinceEpoch / 1000;
  bool get _on => options['tripwire'] == true;

  List<String> lines() {
    final at = checked;
    final learned = watch?.learned ?? 0;
    return [
      tripT('tw_state_${_on ? state : 'off'}', {
        'time': at == null ? '' : '${'${at.hour}'.padLeft(2, '0')}:${'${at.minute}'.padLeft(2, '0')}',
        'games': games,
        'count': problems.length,
      }),
      if (learned >= 1) tripT('tw_learned', {'minutes': learned.round()}),
    ];
  }

  /// For the phone and the AI interface.
  Map<String, dynamic> status() => {
        'state': _on ? state : 'off',
        'checked': (checked?.millisecondsSinceEpoch ?? 0) ~/ 1000,
        'games': games,
        'problems': problems,
        'learned_minutes': (watch?.learned ?? 0).round(),
      };

  void setOptions(Map<String, Object> value) {
    options = value;
    _next = null;
    _changed();
  }

  void _changed() {
    if (!_closed) notifyListeners();
  }

  /// Called regularly by the window (at least every minute).
  Future<void> tick() async {
    if (_closed) return;
    final w = await _load();
    final now = _clock(), last = _last;
    _last = now;
    final run = running().toSet();
    w.tick(run, last == null ? 0 : now.difference(last).inMilliseconds / 1000);
    if (!_on || blocked()) {
      _next = null;
    } else if (run.isEmpty) {
      _next = null;
      _restarted.clear();
      if (state != 'idle' && !busy) {
        state = 'idle';
        games = 0;
        _changed();
      }
    } else if (_next == null || !now.isBefore(_next!)) {
      await check();
    }
  }

  /// Ask Steam once.
  Future<bool> check() async {
    if (busy || _closed || blocked()) return false;
    busy = true;
    _next = _clock().add(Duration(minutes: options['tripwire_check_minutes']! as int));
    if (checked == null) state = 'wait';
    _changed();
    TripAnswer? answer;
    var problem = 'error';
    try {
      answer = await ask();
    } on TripNoKey {
      problem = 'no_key';
    } catch (e) {
      DebugLogger.instance.warn('tripwire', 'check failed: ${e.runtimeType}');
    }
    final w = await _load();
    busy = false;
    if (_closed || blocked() || !_on) return true;
    if (answer == null) {
      state = problem;
      w.noAnswer();
    } else {
      await _done(answer);
    }
    _changed();
    return true;
  }

  Future<void> _done(TripAnswer answer) async {
    var w = watch!;
    final (account, steam) = answer;
    if (account != _account) {
      // another Steam account: nothing of the old one counts
      w = watch = TripWatch()..learned = w.learned;
      _account = account;
    }
    final run = running().toList(), info = shown(), o = options;
    final refresh = refreshMinutes();
    final often =
        refresh > 0 && refresh <= (o['tripwire_check_minutes']! as int) * (o['tripwire_confirm']! as int);
    final before = '${w.state()}';
    final found = w.answer(run, steam, {for (final e in info.entries) e.key: e.value.$2}, o, _now, tooLow: often);
    checked = _clock();
    games = run.length;
    problems = w.problems(run);
    state = problems.isEmpty ? 'ok' : 'bad';
    DebugLogger.instance.debug(
        'tripwire',
        'games=${run.length} known=${run.where(steam.containsKey).length} quiet=${w.quiet ~/ 60}min '
            'learned=${w.learned}min found=${[for (final f in found) '${f.kind}:${f.appids.length}']}');
    if ('${w.state()}' != before) await _save();
    await _tell(found, {for (final e in info.entries) e.key: e.value.$1}, o);
  }

  Future<void> _tell(List<TripFinding> found, Map<int, String> names, Map<String, Object> o) async {
    String listed(Iterable<String> parts) =>
        parts.take(_maxNames).join(', ') + (parts.length > _maxNames ? ' …' : '');
    String name(int id) => names[id] ?? 'App $id';
    final texts = <String>[];
    for (final f in found) {
      if (f.kind != 'ok') {
        for (final id in f.appids) {
          Problems.note(Problems.check, name(id)); // v4.3.9: counted in the good-morning report
        }
      }
      if (f.kind == 'ok' && o['tripwire_recovered'] != true) continue;
      final parts = [
        for (final (i, id) in f.appids.indexed)
          f.kind == 'diff'
              ? tripT('tw_diff_one', {'name': name(id), 'app': _hours(f.hours[i].$1), 'steam': _hours(f.hours[i].$2)})
              : name(id),
      ];
      texts.add(tripT('tw_msg_${f.kind}', {'count': f.appids.length, 'minutes': f.minutes, 'names': listed(parts)}));
      if (f.kind == 'stall' && o['tripwire_action'] == 'restart') {
        final again = f.appids.where(_restarted.add).toList(); // once per run, never in a loop
        if (again.isNotEmpty && await restart(again) > 0) {
          texts.add(tripT('tw_msg_restart', {'names': listed(again.map(name))}));
        }
      }
    }
    if (texts.isEmpty || _closed) return;
    texts.forEach(log);
    final title = tripT('tw_title'), text = texts.join('\n');
    if (o['tripwire_desktop'] == true) desktop(title, text);
    if (o['tripwire_phone'] == true) phone(title, text);
  }

  static String _hours(double v) => v == v.roundToDouble() ? '${v.toInt()}' : '$v';

  Future<TripWatch> _load() async {
    final path = '${folder()}${Platform.pathSeparator}$stateFile';
    if (watch == null || path != _path) {
      final data = await SafeStore.readJson(path, fallback: const <String, dynamic>{}, expect: (v) => v is Map);
      _path = path;
      watch ??= TripWatch()..load(data, _now);
      if (_account.isEmpty && data is Map) _account = '${data['account'] ?? ''}';
    }
    return watch!;
  }

  Future<void> _save() async {
    try {
      await SafeStore.atomicWriteJson(_path, {'account': _account, ...watch!.state()});
    } catch (e) {
      DebugLogger.instance.warn('tripwire', 'state not saved: ${e.runtimeType}');
    }
  }

  @override
  void dispose() {
    _closed = true;
    super.dispose();
  }
}

/// v4.3.7, settings card 20: what the last check said and every option.
class TripwireCard extends StatefulWidget {
  const TripwireCard({super.key, required this.palette, required this.desk, required this.onOptions});

  final AppPalette palette;
  final TripwireDesk desk;
  final ValueChanged<Map<String, Object>> onOptions;

  @override
  State<TripwireCard> createState() => _TripwireCardState();
}

class _TripwireCardState extends State<TripwireCard> {
  bool _advanced = false;
  late final Map<String, TextEditingController> _fields = {
    for (final k in [...kTripLimits.keys, 'tripwire_ignore']) k: TextEditingController(text: _text(k)),
  };

  String _text(String key) {
    final v = widget.desk.options[key];
    return v is List ? v.join(', ') : TripwireDesk._hours((v! as num).toDouble());
  }

  @override
  void dispose() {
    for (final c in _fields.values) {
      c.dispose();
    }
    super.dispose();
  }

  void _set(Map<String, Object> patch) => widget.onOptions(normalizeTripwire({...widget.desk.options, ...patch}));

  void _saveFields() {
    FocusManager.instance.primaryFocus?.unfocus();
    _set({for (final e in _fields.entries) e.key: e.key == 'tripwire_ignore' ? e.value.text : e.value.text.replaceAll(',', '.')});
    _fields.forEach((k, c) => c.text = _text(k));
  }

  @override
  Widget build(BuildContext context) => ListenableBuilder(listenable: widget.desk, builder: (_, _) => _content());

  Widget _content() {
    final p = widget.palette, desk = widget.desk, o = desk.options;
    final text = TextStyle(color: p.text, fontSize: 12.5);
    Widget check(String key, String label) => Row(children: [
          Checkbox(key: ValueKey(key), value: o[key] == true, onChanged: (v) => _set({key: v ?? false})),
          Flexible(child: Text(tripT(label), style: text)),
        ]);
    Widget field(String key, double width) => Padding(
          padding: const EdgeInsets.symmetric(vertical: 3),
          child: Row(children: [
            SizedBox(
              width: width,
              child: TextField(
                key: ValueKey(key),
                controller: _fields[key],
                style: text,
                decoration: const InputDecoration(isDense: true),
                onSubmitted: (_) => _saveFields(),
                onTapOutside: (_) => _saveFields(),
              ),
            ),
            const SizedBox(width: 10),
            Flexible(child: Text(tripT(key.replaceFirst('tripwire_', 'tw_')), style: text)),
          ]),
        );
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(tripT('tw_hint'), style: TextStyle(color: p.muted, fontSize: 11.5)),
      const SizedBox(height: 6),
      check('tripwire', 'tw_on'),
      check('tripwire_stall', 'tw_stall'),
      check('tripwire_diff', 'tw_diff'),
      const SizedBox(height: 6),
      Text(desk.lines().join('\n'),
          key: const ValueKey('tripwire_state'), style: TextStyle(color: p.text, fontSize: 12.5, height: 1.4)),
      const SizedBox(height: 8),
      FilledButton(
        key: const ValueKey('tripwire_check'),
        onPressed: desk.busy ? null : () => unawaited(desk.check()),
        child: Text(tripT('tw_check'), style: const TextStyle(fontSize: 12)),
      ),
      TextButton.icon(
        key: const ValueKey('tripwire_advanced'),
        onPressed: () => setState(() => _advanced = !_advanced),
        icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
        label: Text(tr('Erweitert'), style: TextStyle(color: p.accent, fontSize: 12)),
      ),
      if (_advanced) ...[
        for (final k in kTripLimits.keys) field(k, 76),
        const SizedBox(height: 6),
        Text(tripT('tw_action'), style: text),
        DropdownButton<String>(
          key: const ValueKey('tripwire_action'),
          isExpanded: true,
          value: '${o['tripwire_action']}',
          dropdownColor: p.surface,
          style: text,
          items: [
            for (final a in kTripActions)
              DropdownMenuItem(value: a, child: Text(tripT('tw_action_$a'), overflow: TextOverflow.ellipsis)),
          ],
          onChanged: (v) => _set({'tripwire_action': v!}),
        ),
        field('tripwire_ignore', 160),
        check('tripwire_learn', 'tw_learn'),
        check('tripwire_recovered', 'tw_recovered'),
        check('tripwire_desktop', 'ev_desktop'),
        check('tripwire_phone', 'ev_phone'),
      ],
    ]);
  }
}
