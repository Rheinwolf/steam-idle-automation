import 'dart:async';

import 'package:flutter/rendering.dart' show ScrollDirection;
import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';

import '../api/log_terminal.dart';
import '../app_state.dart';
import '../l10n/l10n.dart';
import 'theme.dart';

/// The log of the PC in a small terminal window: loading rushes through, afterwards it stays live.
class LogTerminalView extends StatefulWidget {
  const LogTerminalView(this.s, {super.key});
  final AppState s;

  @override
  State<LogTerminalView> createState() => _LogTerminalViewState();
}

class _LogTerminalViewState extends State<LogTerminalView> {
  final _scroll = ScrollController();

  /// Off while the user reads older lines.
  bool _follow = true;

  AppState get s => widget.s;
  LogTerminal get term => s.terminal;

  @override
  void dispose() {
    _scroll.dispose();
    super.dispose();
  }

  /// The colours of the terminal: `green` · `amber` · `white` · `app`.
  Color get _ink => switch (s.prefs.termColor) {
        'amber' => const Color(0xFFFFB000),
        'white' => Sia.text,
        'app' => Sia.accent,
        _ => const Color(0xFF3DF56B),
      };

  void _toEnd() => WidgetsBinding.instance.addPostFrameCallback((_) {
        if (mounted && _follow && _scroll.hasClients) _scroll.jumpTo(_scroll.position.maxScrollExtent);
      });

  /// Touching the lines stops following; letting go at the end starts it again.
  bool _scrolled(ScrollNotification n) {
    if (n.metrics.axis != Axis.vertical) return false;
    final end = n.metrics.pixels >= n.metrics.maxScrollExtent - 40;
    final follow = switch (n) {
      UserScrollNotification(direction: ScrollDirection.forward) => false,
      ScrollEndNotification() when end => true,
      _ => _follow,
    };
    if (follow != _follow) setState(() => _follow = follow);
    return false;
  }

  void _reload() {
    setState(() => _follow = true);
    unawaited(s.reloadLog(calm: MediaQuery.disableAnimationsOf(context)));
  }

  @override
  Widget build(BuildContext context) => ListenableBuilder(
        listenable: term,
        builder: (context, _) {
          final ink = _ink, dim = ink.withValues(alpha: 0.6);
          if (_follow) _toEnd();
          return Padding(
            padding: const EdgeInsets.fromLTRB(12, 8, 12, 10),
            child: DecoratedBox(
              position: DecorationPosition.foreground,
              decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(14), border: Border.all(color: ink.withValues(alpha: 0.35))),
              child: ClipRRect(
                borderRadius: BorderRadius.circular(14),
                child: ColoredBox(
                  color: const Color(0xFF05080B),
                  child: DefaultTextStyle.merge(
                    style: TextStyle(fontFamily: 'monospace', fontSize: 12.5, color: ink),
                    child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                      _bar(_header(ink, dim)),
                      Expanded(child: _screen(ink, dim)),
                      _bar(Padding(padding: const EdgeInsets.fromLTRB(14, 9, 14, 9), child: _footer(ink, dim))),
                    ]),
                  ),
                ),
              ),
            ),
          );
        },
      );

  Widget _bar(Widget child) => ColoredBox(color: Colors.white.withValues(alpha: 0.06), child: child);

  Widget _header(Color ink, Color dim) {
    Widget button(String label, IconData icon, VoidCallback? act) =>
        IconButton(tooltip: label, icon: Icon(icon, size: 19), color: ink, onPressed: act);
    return Row(children: [
      const SizedBox(width: 14),
      for (final c in const [Sia.bad, Sia.warn, Sia.ok])
        Container(width: 11, height: 11, margin: const EdgeInsets.only(right: 7), decoration: BoxDecoration(color: c, shape: BoxShape.circle)),
      Expanded(
        child: Text('sia@${s.current?.name ?? 'pc'}',
            textAlign: TextAlign.center, maxLines: 1, overflow: TextOverflow.ellipsis, style: TextStyle(color: dim)),
      ),
      button(t('term_copy'), Icons.copy, term.printed == 0 ? null : () {
        unawaited(Clipboard.setData(ClipboardData(text: term.text)));
        unawaited(HapticFeedback.lightImpact());
      }),
      button(t(_follow ? 'term_pause' : 'term_resume'), _follow ? Icons.pause : Icons.vertical_align_bottom,
          () => setState(() => _follow = !_follow)),
      button(t('term_reload'), Icons.refresh, term.phase == TermPhase.loading ? null : _reload),
    ]);
  }

  Widget _screen(Color ink, Color dim) {
    final wrap = s.prefs.termWrap, size = s.prefs.logFontSize;
    final list = SelectionArea(
      child: ListView.builder(
        controller: _scroll,
        padding: const EdgeInsets.all(12),
        itemCount: term.rows.length + 1,
        itemBuilder: (_, i) => Padding(
          padding: const EdgeInsets.symmetric(vertical: 1),
          child: i == term.rows.length
              ? _Cursor(ink, size)
              : Text.rich(_line(term.rows[i], ink, dim), softWrap: wrap, style: TextStyle(fontSize: size, height: 1.3)),
        ),
      ),
    );
    return Directionality(
      textDirection: TextDirection.ltr,
      child: NotificationListener<ScrollNotification>(
        onNotification: _scrolled,
        child: wrap
            ? list
            : LayoutBuilder(builder: (context, box) {
                // a monospaced letter is 0.6 of its size wide; wide signs (Japanese, emoji) take two places
                final longest = term.rows.fold(0, (n, r) {
                  final wide = r.text.runes.fold(8, (w, c) => w + (c > 0x2E7F ? 2 : 1));
                  return wide > n ? wide : n;
                });
                final width = MediaQuery.textScalerOf(context).scale(size) * 0.62 * longest + 24;
                return SingleChildScrollView(
                  scrollDirection: Axis.horizontal,
                  child: SizedBox(width: width < box.maxWidth ? box.maxWidth : width, child: list),
                );
              }),
      ),
    );
  }

  TextSpan _line(TermRow row, Color ink, Color dim) {
    TextSpan two(String a, Color ca, String b, Color cb, [FontWeight? w]) => TextSpan(children: [
          TextSpan(text: a, style: TextStyle(color: ca)),
          TextSpan(text: b, style: TextStyle(color: cb, fontWeight: w)),
        ]);
    switch (row.kind) {
      case TermKind.command:
        return two(r'$ ', dim, row.text, ink, FontWeight.w700);
      case TermKind.ok:
        return two('[ ok ] ', dim, row.text, ink);
      case TermKind.failed:
        return two('[fail] ', Sia.bad, row.text, Sia.bad);
      case TermKind.log:
        final up = row.text.toUpperCase();
        final color = up.contains('ERROR') || up.contains('FEHLER') ? Sia.bad : (up.contains('WARN') ? Sia.warn : ink);
        final time = row.text.indexOf('  ') == 8 ? 10 : 0;
        return two(row.text.substring(0, time), dim, row.text.substring(time), color);
    }
  }

  Widget _footer(Color ink, Color dim) {
    final online = s.conn == Conn.online;
    switch (term.phase) {
      case TermPhase.live:
        return Row(children: [
          Container(width: 7, height: 7, decoration: BoxDecoration(color: online ? Sia.ok : Sia.bad, shape: BoxShape.circle)),
          const SizedBox(width: 8),
          Expanded(child: Text(online ? t('term_live') : t('offline_banner'), maxLines: 1, overflow: TextOverflow.ellipsis)),
          Text('${term.printed}'),
        ]);
      case TermPhase.failed:
        return Align(
          alignment: AlignmentDirectional.centerStart,
          child: InkWell(onTap: _reload, child: Text(t('term_reload'), style: const TextStyle(fontWeight: FontWeight.w700))),
        );
      case TermPhase.idle || TermPhase.loading:
        final percent = term.percent;
        return Row(children: [
          Expanded(
            child: LinearProgressIndicator(
                value: (percent ?? 0) / 100, minHeight: 9, color: ink, backgroundColor: ink.withValues(alpha: 0.15)),
          ),
          const SizedBox(width: 8),
          Text(percent == null ? '…' : '$percent %', style: const TextStyle(fontWeight: FontWeight.w700)),
          if (term.goal > 0) Text('  ${term.printed}/${term.goal}', style: TextStyle(color: dim)),
        ]);
    }
  }
}

class _Cursor extends StatefulWidget {
  const _Cursor(this.color, this.size);
  final Color color;
  final double size;
  @override
  State<_Cursor> createState() => _CursorState();
}

class _CursorState extends State<_Cursor> {
  bool _on = true;
  Timer? _blink;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _blink?.cancel();
    _on = true;
    if (MediaQuery.disableAnimationsOf(context)) return;
    _blink = Timer.periodic(const Duration(milliseconds: 500), (_) => setState(() => _on = !_on));
  }

  @override
  void dispose() {
    _blink?.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => ExcludeSemantics(
        child: Text(r'$ ▌', style: TextStyle(fontSize: widget.size, height: 1.3, color: widget.color.withValues(alpha: _on ? 1 : 0.35))),
      );
}
