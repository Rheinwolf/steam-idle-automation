import 'dart:async';

import 'package:flutter/material.dart';

import 'changelog_view.dart' show updateT;
import 'core/l10n.dart';
import 'core/version_back.dart';
import 'theme.dart';

/// v4.6.3: the warning before an older version. "Continue" can only be pressed after
/// [VersionBack.waitSeconds] seconds; pops with `true` then.
class VersionBackDialog extends StatefulWidget {
  const VersionBackDialog({super.key, required this.palette, required this.version, required this.installed, required this.lines});

  final AppPalette palette;
  final String version, installed;
  final List<String> lines;

  static Future<bool> ask(BuildContext context, AppPalette palette, String version, String installed, List<String> lines) async =>
      await showDialog<bool>(
        context: context,
        barrierDismissible: false,
        builder: (_) => VersionBackDialog(palette: palette, version: version, installed: installed, lines: lines),
      ) ??
      false;

  @override
  State<VersionBackDialog> createState() => _VersionBackDialogState();
}

class _VersionBackDialogState extends State<VersionBackDialog> {
  int _left = VersionBack.waitSeconds;
  late final Timer _timer;

  @override
  void initState() {
    super.initState();
    _timer = Timer.periodic(const Duration(seconds: 1), (t) {
      setState(() => _left--);
      if (_left <= 0) t.cancel();
    });
  }

  @override
  void dispose() {
    _timer.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final p = widget.palette;
    return AlertDialog(
      key: const ValueKey('version_back_dialog'),
      backgroundColor: p.surface,
      shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(p.cardRadius), side: BorderSide(color: p.cardBorder)),
      title: Text(updateT('vb_head', {'version': widget.version, 'current': widget.installed}),
          style: TextStyle(color: p.warning, fontSize: 16)),
      content: SizedBox(
        width: 560,
        child: SingleChildScrollView(
          child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
            for (final line in widget.lines)
              Padding(
                padding: const EdgeInsets.only(bottom: 10),
                child: Text(line, style: TextStyle(color: p.text, fontSize: 12.5, height: 1.4)),
              ),
          ]),
        ),
      ),
      actions: [
        ElevatedButton(
          key: const ValueKey('version_back_next'),
          style: ElevatedButton.styleFrom(backgroundColor: p.accent, foregroundColor: p.bg),
          onPressed: _left > 0 ? null : () => Navigator.of(context).pop(true),
          child: Text(updateT('vb_next') + (_left > 0 ? ' ($_left)' : ''), style: const TextStyle(fontWeight: FontWeight.w800)),
        ),
        TextButton(
          key: const ValueKey('version_back_cancel'),
          autofocus: true,
          onPressed: () => Navigator.of(context).pop(false),
          child: Text(tr('Abbrechen'), style: TextStyle(color: p.muted)),
        ),
      ],
    );
  }
}
