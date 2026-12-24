import 'dart:async';

import 'package:flutter/material.dart';

import 'core/card_farming.dart';
import 'core/debug_log.dart';
import 'core/event_helper.dart';
import 'core/event_texts.dart';
import 'core/l10n.dart';
import 'core/wishlist.dart';
import 'theme.dart';

/// Text of the event helper (same texts as the Python app); fills named placeholders.
String evT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kEvDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

/// The login and account the helper works with right now.
typedef EvLogin = ({String account, String sessionId, String loginSecure, String country});

/// v4.0.5: knows when it is time, runs one round and passes the news on. Twin of `event_desk.py`.
class EventDesk extends ChangeNotifier {
  EventDesk({
    required this.helper,
    required this.login,
    required this.log,
    required this.desktop,
    required this.phone,
    required this.blocked,
  });

  final EvHelper helper;
  final EvLogin Function() login;
  final void Function(String text) log;
  final void Function(String title, String text) desktop;
  final void Function(String title, String text) phone;
  final bool Function() blocked;

  EvOptions options = EvOptions.defaults;
  EvOverview view = const EvOverview();
  EvReport? live; // while the queue is running
  bool running = false;
  bool _closed = false;
  bool _asking = false;
  String _problem = '';

  bool get signedIn => login().loginSecure.trim().isNotEmpty;

  /// The account of the login; the SteamID from the settings while there is none.
  static String accountOf(String loginSecure, String steamId) =>
      '${CardFarming.steamIdFromLoginSecure(loginSecure) ?? steamId.trim()}';

  List<String> lines() => running
      ? [live == null ? evT('ev_checking') : evT('ev_running', {'apps': live!.apps, 'queues': live!.queues})]
      : evOverviewLines(evT, view, helper.now(), signedIn: signedIn);

  List<String> dates() => evEventLines(evT, view, helper.now());

  EvEvent? get award {
    final now = helper.now();
    return view.events.where((e) => e.kind == 'awards' && e.running(now)).firstOrNull;
  }

  /// For the phone and the AI interface.
  Map<String, dynamic> status() {
    final now = helper.now(), r = view.reward;
    return {
      'mode': options.mode,
      'running': running,
      'items_total': r?.total ?? 0,
      'items_earned': view.earned,
      'ends': r?.end ?? 0,
      'checked': view.checked,
      'error': view.error,
      'events': [
        for (final e in view.events.where((e) => !e.cancelled).take(8))
          {'kind': e.kind, 'name': e.name, 'start': e.start, 'end': e.end, 'now': e.running(now)},
      ],
    };
  }

  void setOptions(EvOptions value) {
    options = value;
    if (running && value.mode == 'off') stop();
    _changed();
  }

  void _changed() {
    if (!_closed) notifyListeners();
  }

  Future<void> refresh() async {
    final v = await helper.view(login().account);
    if (_closed || running) return;
    view = v;
    _changed();
  }

  /// Called regularly by the window.
  Future<void> tick() async {
    if (running || _asking || _closed || blocked()) return;
    _asking = true;
    try {
      await refresh(); // the other app may have done it already
      if (await helper.due(options, login().account)) unawaited(start());
    } finally {
      _asking = false;
    }
  }

  void stop() => helper.stopping = true;

  /// [run]: true = go through the queue now, false = only look, null = as the options say.
  Future<bool> start([bool? run]) async {
    if (running || _closed || blocked()) return false;
    final opts = options, me = login();
    helper.stopping = false;
    running = true;
    live = run == true ? EvReport() : null;
    _changed();
    EvOutcome out;
    try {
      out = await helper.round(opts,
          account: me.account,
          sessionId: me.sessionId,
          loginSecure: me.loginSecure,
          language: L10n.steamLanguage,
          country: me.country.isEmpty ? Wishlist.defaultCountry() : me.country,
          run: run, progress: (rep) {
        live = rep;
        _changed();
      });
    } catch (e) {
      DebugLogger.instance.warn('events', '${e.runtimeType}');
      out = EvOutcome(EvOverview(error: 'changed', checked: view.checked, events: view.events), const [],
          run == true ? (EvReport()..error = 'changed') : null);
    }
    running = false;
    live = null;
    if (_closed) return true;
    view = out.overview;
    _tell(out, opts, manual: run != null);
    _changed();
    return true;
  }

  void _tell(EvOutcome out, EvOptions opts, {required bool manual}) {
    final texts = <String>[];
    final rep = out.report, error = out.overview.error;
    if (rep != null) {
      final text = evReportText(evT, rep, out.overview);
      final did = rep.apps > 0 || rep.sticker;
      if (text.isNotEmpty && (did || manual || rep.error.isNotEmpty && rep.error != _problem)) {
        log(text);
        if (did || rep.error.isNotEmpty) texts.add(text);
      }
    }
    if (error.isNotEmpty && (rep == null || rep.error.isEmpty)) {
      if (error != _problem) {
        // the look failed, there was nothing to run
        log(evT('ev_err_$error'));
        if (rep != null) texts.add(evT('ev_err_$error'));
      }
    } else if (manual && rep == null) {
      log(evOverviewLines(evT, out.overview, helper.now(), signedIn: signedIn).first);
    }
    _problem = error.isNotEmpty ? error : rep?.error ?? '';
    for (final n in out.notices) {
      final text = evNoticeText(evT, n);
      log(text);
      texts.add(text);
    }
    if (texts.isEmpty) return;
    final title = evT('ev_title'), text = texts.join('\n');
    if (opts.on('event_desktop')) desktop(title, text);
    if (opts.on('event_phone')) phone(title, text);
  }

  @override
  void dispose() {
    _closed = true;
    stop();
    super.dispose();
  }
}

/// v4.0.5, settings card 14: what is open, the dates of Steam's events and what the app may do.
class EventsCard extends StatefulWidget {
  const EventsCard({
    super.key,
    required this.palette,
    required this.desk,
    required this.onOptions,
    required this.confirm,
    required this.openUrl,
  });

  final AppPalette palette;
  final EventDesk desk;
  final ValueChanged<Map<String, dynamic>> onOptions;
  final Future<bool> Function(String message) confirm;
  final void Function(String url) openUrl;

  @override
  State<EventsCard> createState() => _EventsCardState();
}

class _EventsCardState extends State<EventsCard> {
  bool _advanced = false;
  late final Map<String, TextEditingController> _numbers = {
    for (final k in kEvLimits.keys) k: TextEditingController(text: '${widget.desk.options.number(k)}'),
  };

  @override
  void initState() {
    super.initState();
    unawaited(widget.desk.refresh());
  }

  @override
  void dispose() {
    for (final c in _numbers.values) {
      c.dispose();
    }
    super.dispose();
  }

  void _saveNumbers() {
    FocusManager.instance.primaryFocus?.unfocus();
    final next = widget.desk.options.patched({for (final e in _numbers.entries) e.key: e.value.text});
    widget.onOptions({for (final k in kEvLimits.keys) k: next.number(k)});
    _numbers.forEach((k, c) => c.text = '${next.number(k)}');
  }

  Future<void> _run() async {
    if (!widget.desk.signedIn) {
      widget.desk.log(evT('ev_err_login'));
      widget.desk.desktop(evT('ev_title'), evT('ev_err_login'));
    } else if (await widget.confirm(evT('ev_run_ask'))) {
      unawaited(widget.desk.start(true));
    }
  }

  @override
  Widget build(BuildContext context) => ListenableBuilder(listenable: widget.desk, builder: (_, _) => _content());

  Widget _content() {
    final p = widget.palette, desk = widget.desk, o = desk.options;
    final text = TextStyle(color: p.text, fontSize: 12.5), small = TextStyle(color: p.muted, fontSize: 11.5);
    final award = desk.award;

    Widget check(String key, String label, bool value, void Function(bool) onChanged) => Row(children: [
          Checkbox(key: ValueKey(key), value: value, onChanged: (v) => onChanged(v ?? false)),
          Flexible(child: Text(evT(label), style: text)),
        ]);
    Widget option(String key) =>
        check(key, key.replaceFirst('event_', 'ev_'), o.on(key), (v) => widget.onOptions({key: v}));
    Widget pick(String key, String value, Iterable<String> values, String prefix) => DropdownButton<String>(
          key: ValueKey(key),
          isExpanded: true,
          value: value,
          dropdownColor: p.surface,
          style: text,
          items: [
            for (final v in values)
              DropdownMenuItem(value: v, child: Text(evT('$prefix$v'), overflow: TextOverflow.ellipsis)),
          ],
          onChanged: (v) => widget.onOptions({key: v}),
        );
    Widget number(String key) => Padding(
          padding: const EdgeInsets.symmetric(vertical: 3),
          child: Row(children: [
            SizedBox(
              width: 76,
              child: TextField(
                key: ValueKey(key),
                controller: _numbers[key],
                keyboardType: TextInputType.number,
                style: text,
                decoration: const InputDecoration(isDense: true),
                onSubmitted: (_) => _saveNumbers(),
                onTapOutside: (_) => _saveNumbers(),
              ),
            ),
            const SizedBox(width: 10),
            Flexible(child: Text(evT(key.replaceFirst('event_', 'ev_')), style: text)),
          ]),
        );
    Widget link(String key, String url) => TextButton(
          key: ValueKey(key),
          onPressed: () => widget.openUrl(url),
          child: Text(evT(key), style: TextStyle(color: p.accent, fontSize: 12)),
        );

    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(evT('ev_hint'), style: small),
      const SizedBox(height: 8),
      Text(desk.lines().join('\n'),
          key: const ValueKey('event_state'), style: TextStyle(color: p.text, fontSize: 12.5, height: 1.4)),
      const SizedBox(height: 8),
      Wrap(spacing: 8, runSpacing: 6, children: [
        FilledButton(
          key: const ValueKey('event_check'),
          onPressed: desk.running ? null : () => unawaited(desk.start(false)),
          child: Text(evT('ev_check'), style: const TextStyle(fontSize: 12)),
        ),
        OutlinedButton(
          key: const ValueKey('event_run'),
          onPressed: desk.running ? null : _run,
          child: Text(evT('ev_run'), style: const TextStyle(fontSize: 12)),
        ),
        if (desk.running)
          OutlinedButton(
            key: const ValueKey('event_stop'),
            onPressed: desk.stop,
            child: Text(evT('ev_stop'), style: const TextStyle(fontSize: 12)),
          ),
      ]),
      Wrap(spacing: 4, children: [
        link('ev_open_queue', kEvQueuePage),
        link('ev_open_items', kEvItemsPage),
        if (award != null) link('ev_open_awards', evAwardsPage(award)),
      ]),
      Text('${evT('ev_dates')}:\n${desk.dates().join('\n')}', style: small),
      const SizedBox(height: 10),
      Text(evT('ev_mode'), style: text),
      pick('event_mode', o.mode, kEvModes, 'ev_mode_'),
      TextButton.icon(
        key: const ValueKey('event_advanced'),
        onPressed: () => setState(() => _advanced = !_advanced),
        icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
        label: Text(tr('Erweitert'), style: TextStyle(color: p.accent, fontSize: 12)),
      ),
      if (_advanced) ...[
        number('event_check_hours'),
        number('event_start_hour'),
        const SizedBox(height: 6),
        option('event_queue'),
        Text(evT('ev_queue_type'), style: text),
        pick('event_queue_type', o.queueType, kEvQueueTypes.keys, 'ev_type_'),
        number('event_queues_max'),
        number('event_item_seconds'),
        option('event_queue_always'),
        option('event_sticker'),
        const SizedBox(height: 6),
        Text(evT('ev_notify'), style: text),
        for (final n in kEvNotices)
          check('event_notify_$n', 'ev_tell_$n', o.notify.contains(n), (v) {
            widget.onOptions({
              'event_notify': [
                for (final x in kEvNotices)
                  if (x == n ? v : o.notify.contains(x)) x,
              ],
            });
          }),
        number('event_days_before'),
        number('event_last_days'),
        option('event_desktop'),
        option('event_phone'),
      ],
    ]);
  }
}
