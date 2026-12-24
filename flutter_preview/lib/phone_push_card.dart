import 'package:flutter/material.dart';

import 'core/l10n.dart';
import 'core/phone_push.dart';
import 'theme.dart';

/// v4.3.1, settings card 19: the three steps, the secret channel, a test and what is reported.
class PhonePushCard extends StatefulWidget {
  const PhonePushCard({
    super.key,
    required this.palette,
    required this.push,
    required this.copy,
    required this.confirm,
    required this.openUrl,
  });

  final AppPalette palette;
  final PhonePush push;
  final void Function(String text) copy;
  final Future<bool> Function(String message) confirm;
  final void Function(String url) openUrl;

  @override
  State<PhonePushCard> createState() => _PhonePushCardState();
}

class _PhonePushCardState extends State<PhonePushCard> {
  bool _advanced = false;
  final Map<String, TextEditingController> _fields = {};
  final Map<String, String> _shown = {}; // what the settings said when a field was last filled

  PhonePush get push => widget.push;

  @override
  void dispose() {
    for (final c in _fields.values) {
      c.dispose();
    }
    super.dispose();
  }

  TextEditingController _field(String key) {
    final c = _fields.putIfAbsent(key, TextEditingController.new), now = '${push.options[key]}';
    if (_shown[key] != now) c.text = _shown[key] = now; // changed by the phone app or by "New channel"
    return c;
  }

  void _save(String key) {
    FocusManager.instance.primaryFocus?.unfocus();
    final text = _fields[key]!.text.trim();
    final bad = switch (key) {
      'push_topic' => text.isNotEmpty && !validPushTopic(text),
      'push_server' => cleanPushServer(text).isEmpty,
      _ => false,
    };
    if (!bad && text != _shown[key]) push.patch({key: text});
    _fields[key]!.text = '${push.options[key]}';
  }

  @override
  Widget build(BuildContext context) => ListenableBuilder(listenable: push, builder: (_, _) => _content());

  Widget _content() {
    final p = widget.palette, on = push.on('push_enabled'), alarm = on && push.tell.contains('offline');
    final text = TextStyle(color: p.text, fontSize: 12.5), small = TextStyle(color: p.muted, fontSize: 11.5);
    final topic = push.text('push_topic');

    Widget check(String key, String label, bool value, bool usable, void Function(bool) onChanged) => Row(children: [
          Checkbox(key: ValueKey(key), value: value, onChanged: usable ? (v) => onChanged(v ?? false) : null),
          Flexible(child: Text(ppT(label), style: usable ? text : small)),
        ]);
    Widget option(String key, [bool usable = true, String? label]) =>
        check(key, label ?? key.replaceFirst('push_', 'pp_'), push.on(key), usable, (v) => push.patch({key: v}));
    Widget field(String key, {double width = 76, bool usable = true, bool secret = false, String? label}) => TextField(
          key: ValueKey(key),
          controller: _field(key),
          enabled: usable,
          obscureText: secret,
          keyboardType: width < 100 ? TextInputType.number : null,
          style: text,
          decoration: InputDecoration(isDense: true, labelText: label),
          onSubmitted: (_) => _save(key),
          onTapOutside: (_) => _save(key),
        );
    Widget number(String key, [bool usable = true, String? label]) => Padding(
          padding: const EdgeInsets.symmetric(vertical: 3),
          child: Row(children: [
            SizedBox(width: 76, child: field(key, usable: usable)),
            const SizedBox(width: 10),
            Flexible(child: Text(ppT(label ?? key.replaceFirst('push_', 'pp_')), style: usable ? text : small)),
          ]),
        );
    Widget line(String key, {bool secret = false}) => Padding(
          padding: const EdgeInsets.symmetric(vertical: 4),
          child: field(key, width: 400, secret: secret, label: ppT(key.replaceFirst('push_', 'pp_'))),
        );
    Widget label(String key) => Text(ppT(key), style: const TextStyle(fontSize: 12));

    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(ppT('pp_hint'), style: small),
      option('push_enabled', true, 'pp_enable'),
      Text(ppT('pp_steps'), style: text.copyWith(height: 1.4)),
      Wrap(spacing: 4, children: [
        TextButton(onPressed: () => widget.openUrl(kPushAppStore), child: const Text('App Store', style: TextStyle(fontSize: 12))),
        TextButton(onPressed: () => widget.openUrl(kPushPlayStore), child: const Text('Google Play', style: TextStyle(fontSize: 12))),
      ]),
      Text(ppT('pp_topic'), style: small),
      SelectableText(topic.isEmpty ? '–' : topic,
          key: const ValueKey('push_topic_shown'),
          style: TextStyle(color: p.accent, fontSize: 15, fontWeight: FontWeight.w800)),
      const SizedBox(height: 8),
      Wrap(spacing: 8, runSpacing: 6, children: [
        FilledButton(
            key: const ValueKey('push_test'), onPressed: push.sending ? null : push.test, child: label('pp_test')),
        OutlinedButton(
            key: const ValueKey('push_copy'),
            onPressed: topic.isEmpty ? null : () => widget.copy(topic),
            child: label('pp_copy')),
        OutlinedButton(
            key: const ValueKey('push_new'),
            onPressed: () async {
              if (await widget.confirm(ppT('pp_new_ask'))) push.patch({'push_topic': newPushTopic()});
            },
            child: label('pp_new')),
      ]),
      const SizedBox(height: 6),
      Text(push.line(),
          key: const ValueKey('push_state'),
          style: TextStyle(color: push.error.isEmpty ? p.text : p.danger, fontSize: 12.5)),
      const SizedBox(height: 8),
      Text(ppT('pp_tell'), style: text),
      for (final kind in kPushTell)
        check('push_tell_$kind', 'pp_tell_$kind', push.tell.contains(kind), on, (v) {
          push.patch({
            'push_tell': [
              for (final k in kPushTell)
                if (k == kind ? v : push.tell.contains(k)) k,
            ],
          });
        }),
      TextButton.icon(
        key: const ValueKey('push_advanced'),
        onPressed: () => setState(() => _advanced = !_advanced),
        icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
        label: Text(tr('Erweitert'), style: TextStyle(color: p.accent, fontSize: 12)),
      ),
      if (_advanced) ...[
        number('push_offline_minutes', alarm),
        option('push_offline_running', alarm),
        number('push_collect_minutes', on, 'pp_collect'),
        number('push_priority', on),
        option('push_quiet', on),
        if (push.on('push_quiet')) ...[
          number('push_quiet_from', on),
          number('push_quiet_to', on),
          option('push_alarm_loud', alarm),
        ],
        option('push_names', on),
        option('push_pc_name', on),
        number('push_day_max', on),
        option('push_click', on),
        line('push_topic'),
        line('push_server'),
        line('push_token', secret: true),
        Text(ppT('pp_token_hint'), style: small),
      ],
    ]);
  }
}
