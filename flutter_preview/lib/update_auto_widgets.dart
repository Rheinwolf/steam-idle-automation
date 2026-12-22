import 'package:flutter/material.dart';

import 'changelog_view.dart' show updateT;
import 'core/elevate.dart';
import 'core/self_update.dart';
import 'core/update_permission.dart';
import 'theme.dart';

/// One line about an automatic update that stays until a button is pressed (v4.2.0).
class UpdateNotice {
  const UpdateNotice(this.text, {this.counting = false, this.buttons = const []});

  final String text;
  final bool counting;
  final List<(String, VoidCallback)> buttons;
}

class UpdateNoticeBar extends StatelessWidget {
  const UpdateNoticeBar({super.key, required this.palette, required this.notice});

  final AppPalette palette;
  final ValueNotifier<UpdateNotice?> notice;

  @override
  Widget build(BuildContext context) => ValueListenableBuilder<UpdateNotice?>(
        valueListenable: notice,
        builder: (_, n, _) => n == null
            ? const SizedBox.shrink()
            : Container(
                key: const ValueKey('update_notice'),
                margin: const EdgeInsets.fromLTRB(16, 0, 16, 10),
                padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 6),
                decoration: BoxDecoration(
                  color: palette.surface,
                  borderRadius: BorderRadius.circular(palette.cardRadius),
                  border: Border.all(color: palette.accent),
                ),
                child: Row(children: [
                  Expanded(child: Text(n.text, style: TextStyle(color: palette.text, fontSize: 12.5))),
                  for (final (label, press) in n.buttons)
                    TextButton(onPressed: press, child: Text(label, style: TextStyle(color: palette.accent))),
                ]),
              ),
      );
}

/// One question of Windows for good; only shown for a copy inside Program Files.
class UpdatePermissionRow extends StatefulWidget {
  const UpdatePermissionRow({super.key, required this.palette, this.onChanged, this.copy, this.granted, this.ask});

  final AppPalette palette;
  final Future<void> Function()? onChanged;

  /// Only for tests; normally this program itself.
  final SelfUpdateCopy? copy;
  final Future<bool> Function()? granted;
  final Future<void> Function(bool on)? ask;

  @override
  State<UpdatePermissionRow> createState() => _UpdatePermissionRowState();
}

class _UpdatePermissionRowState extends State<UpdatePermissionRow> {
  late final SelfUpdateCopy _copy = widget.copy ?? SelfUpdate.detectCopy();
  late final bool _shown = widget.granted != null || (UpdatePermission.protected(_copy) && ElevatedUpdate.needed(_copy));
  bool? _given;
  bool _busy = false;
  String _error = '';

  @override
  void initState() {
    super.initState();
    if (_shown) _look();
  }

  Future<void> _look() async {
    final given = await (widget.granted ?? () => UpdatePermission.granted(_copy))();
    if (mounted) setState(() => _given = given);
  }

  Future<void> _change(bool on) async {
    setState(() {
      _busy = true;
      _error = '';
    });
    try {
      await (widget.ask ?? (v) => UpdatePermission.ask(v, _copy))(on);
    } catch (e) {
      _error = e is SelfUpdateError ? e.message : '$e';
    }
    await _look();
    await widget.onChanged?.call();
    if (mounted) setState(() => _busy = false);
  }

  @override
  Widget build(BuildContext context) {
    if (!_shown) return const SizedBox.shrink();
    final p = widget.palette, given = _given == true;
    final muted = TextStyle(color: p.muted, fontSize: 11.5);
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 8),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(updateT('upd_perm_title'), style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700)),
        const SizedBox(height: 4),
        Text(updateT(given ? 'upd_perm_on' : 'upd_perm_off'), style: TextStyle(color: p.text, fontSize: 12.5)),
        const SizedBox(height: 6),
        OutlinedButton(
          key: const ValueKey('update_permission_button'),
          onPressed: _busy || _given == null ? null : () => _change(!given),
          child: Text(updateT(given ? 'upd_perm_revoke_btn' : 'upd_perm_allow_btn')),
        ),
        const SizedBox(height: 4),
        Text(updateT('upd_perm_hint'), style: muted),
        if (_error.isNotEmpty)
          Text(updateT('upd_perm_failed', {'error': _error}), style: muted.copyWith(color: p.warning)),
      ]),
    );
  }
}
