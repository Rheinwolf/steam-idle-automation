import 'package:flutter/material.dart';

import 'core/phone_login.dart';
import 'theme.dart';

/// v4.4.6, settings card 21: who may sign in to Steam from the phone, and how long the PC waits for it.
class PhoneLoginCard extends StatefulWidget {
  const PhoneLoginCard({super.key, required this.palette, required this.login});
  final AppPalette palette;
  final PhoneLogin login;

  @override
  State<PhoneLoginCard> createState() => _PhoneLoginCardState();
}

class _PhoneLoginCardState extends State<PhoneLoginCard> {
  final Map<String, TextEditingController> _fields = {};
  final Map<String, String> _shown = {};
  PhoneLogin get login => widget.login;

  @override
  void dispose() {
    for (final c in _fields.values) {
      c.dispose();
    }
    super.dispose();
  }

  void _save(String key) {
    final text = _fields[key]!.text.trim();
    if (text != _shown[key]) login.patch({key: text});
    _fields[key]!.text = _shown[key] = '${login.options[key]}';
  }

  @override
  Widget build(BuildContext context) => ListenableBuilder(listenable: login, builder: (_, _) => _content());

  Widget _content() {
    final p = widget.palette, usable = login.on('phone_login');
    final text = TextStyle(color: p.text, fontSize: 12.5), small = TextStyle(color: p.muted, fontSize: 11.5);
    Widget option(String key, String label, [bool can = true]) => Row(children: [
          Checkbox(
              key: ValueKey(key), value: login.on(key), onChanged: can ? (v) => login.patch({key: v ?? false}) : null),
          Flexible(child: Text(plT(label), style: can ? text : small)),
        ]);
    Widget field(String key, String label, double width) {
      final c = _fields.putIfAbsent(key, TextEditingController.new), now = '${login.options[key]}';
      if (_shown[key] != now) c.text = _shown[key] = now;
      return Padding(
        padding: const EdgeInsets.symmetric(vertical: 3),
        child: Row(children: [
          SizedBox(
            width: width,
            child: TextField(
              key: ValueKey(key),
              controller: c,
              enabled: usable,
              style: text,
              decoration: const InputDecoration(isDense: true),
              onSubmitted: (_) => _save(key),
              onTapOutside: (_) {
                FocusManager.instance.primaryFocus?.unfocus();
                _save(key);
              },
            ),
          ),
          const SizedBox(width: 10),
          Flexible(child: Text(plT(label), style: usable ? text : small)),
        ]),
      );
    }

    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(plT('pl_hint'), style: small),
      option('phone_login', 'pl_enable'),
      option('phone_login_keep', 'pl_keep', usable),
      option('phone_login_notify', 'pl_notify', usable),
      field('phone_login_minutes', 'pl_minutes', 76),
      field('phone_login_name', 'pl_name', 260),
    ]);
  }
}
