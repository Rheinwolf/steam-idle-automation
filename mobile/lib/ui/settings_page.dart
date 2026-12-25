import 'package:material_ui/material_ui.dart';

import '../api/app_prefs.dart';
import '../app_state.dart';
import '../l10n/l10n.dart';
import 'change_log_page.dart';
import 'theme.dart';

/// Settings of the app itself (v3.6.5): which screen it opens with, and which PCs the overview lists.
class SettingsPage extends StatelessWidget {
  const SettingsPage({super.key, required this.state});
  final AppState state;

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
      listenable: state,
      builder: (context, _) {
        final prefs = state.prefs;
        final choices = <(String, String)>[
          if (prefs.overview) ('auto', t('start_auto')),
          if (prefs.overview) ('overview', t('start_overview')),
          if (prefs.overview) ('last', t('start_last')),
          for (final pc in state.pcs) (pc.id, prefs.overview ? t('start_pc', [state.label(pc)]) : state.label(pc)),
          if (!prefs.overview) ('last', t('start_last')),
        ];
        return Scaffold(
          appBar: AppBar(title: Text(t('settings_title'))),
          body: ListView(
            padding: const EdgeInsets.fromLTRB(16, 12, 16, 32),
            children: [
              Text(t('start_title'), style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 16)),
              const SizedBox(height: 4),
              SwitchListTile(
                key: const ValueKey('overview'),
                contentPadding: EdgeInsets.zero,
                value: prefs.overview,
                title: Text(t('ov_show')),
                subtitle: Text(t('ov_hint'), style: const TextStyle(color: Sia.muted)),
                onChanged: state.setOverview,
              ),
              const SizedBox(height: 8),
              Text(t(prefs.overview ? 'start_hint' : 'main_pc'), style: const TextStyle(color: Sia.muted)),
              RadioGroup<String>(
                groupValue: choices.any((c) => c.$1 == prefs.start) ? prefs.start : (prefs.overview ? 'auto' : 'last'),
                onChanged: (v) {
                  if (v != null) state.setPrefs(prefs.copyWith(start: v));
                },
                child: Column(children: [
                  for (final c in choices)
                    RadioListTile<String>(value: c.$1, title: Text(c.$2), contentPadding: EdgeInsets.zero),
                ]),
              ),
              const SizedBox(height: 16),
              Text(t('road_title'), style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 16)),
              const SizedBox(height: 4),
              Text(t('road_hint'), style: const TextStyle(color: Sia.muted)),
              RadioGroup<String>(
                groupValue: prefs.road,
                onChanged: (v) {
                  if (v != null) state.setPrefs(prefs.copyWith(road: v));
                },
                child: Column(children: [
                  for (final way in const ['auto', 'home', 'only'])
                    RadioListTile<String>(
                        key: ValueKey('road_$way'), value: way, title: Text(t('road_$way')), contentPadding: EdgeInsets.zero),
                ]),
              ),
              for (final pc in state.pcs)
                ListTile(
                  key: ValueKey('road_pc_${pc.id}'),
                  contentPadding: EdgeInsets.zero,
                  leading: Icon(pc.relay == null ? Icons.home_outlined : Icons.public, color: Sia.muted),
                  title: Text(pc.name),
                  subtitle: Text(t(pc.relay == null ? 'road_none' : 'road_ready'), style: const TextStyle(color: Sia.muted)),
                ),
              const SizedBox(height: 16),
              ..._terminal(prefs),
              if (state.pcs.length > 1 && prefs.overview) ...[
                const SizedBox(height: 16),
                Text(t('shown_title'), style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 16)),
                const SizedBox(height: 4),
                Text(t('shown_hint'), style: const TextStyle(color: Sia.muted)),
                for (final pc in state.pcs)
                  CheckboxListTile(
                    contentPadding: EdgeInsets.zero,
                    value: !prefs.hidden.contains(pc.id),
                    title: Text(pc.name),
                    subtitle: Text('${pc.host}:${pc.port}', style: const TextStyle(color: Sia.muted)),
                    onChanged: (on) {
                      final hidden = {...prefs.hidden};
                      if (on ?? true) {
                        hidden.remove(pc.id);
                      } else {
                        hidden.add(pc.id);
                      }
                      state.setPrefs(prefs.copyWith(hidden: hidden));
                    },
                  ),
              ],
              const SizedBox(height: 16),
              VersionTile(state),
            ],
          ),
        );
      },
    );
  }

  /// The log as a terminal (v4.8.6).
  List<Widget> _terminal(AppPrefs prefs) {
    Widget pick<T>(String key, T now, List<(T, String)> all, AppPrefs Function(T) change) => ListTile(
          contentPadding: EdgeInsets.zero,
          title: Text(t(key)),
          trailing: DropdownButton<T>(
            key: ValueKey(key),
            value: now,
            items: [for (final (value, text) in all) DropdownMenuItem(value: value, child: Text(t(text)))],
            onChanged: (v) {
              if (v != null) state.setPrefs(change(v));
            },
          ),
        );
    Widget slide(String key, double now, double from, double to, double step, String shown, AppPrefs Function(double) change) => ListTile(
          contentPadding: EdgeInsets.zero,
          title: Text('${t(key)}: $shown'),
          subtitle: Slider(
              key: ValueKey(key), value: now, min: from, max: to, divisions: ((to - from) / step).round(),
              onChanged: (v) => state.setPrefs(change(v))),
        );
    return [
      Text(t('term_title'), style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 16)),
      pick('term_replay', prefs.termReplay, const [('once', 'term_once'), ('always', 'term_always')], (v) => prefs.copyWith(termReplay: v)),
      pick('term_speed', prefs.termSpeed, const [(60, 'term_slow'), (150, 'term_normal'), (400, 'term_fast'), (0, 'term_instant')],
          (v) => prefs.copyWith(termSpeed: v)),
      pick('term_color', prefs.termColor,
          const [('green', 'term_green'), ('amber', 'term_amber'), ('white', 'term_white'), ('app', 'term_app')], (v) => prefs.copyWith(termColor: v)),
      slide('ios_log_lines', prefs.logLines.toDouble(), 20, 1000, 20, '${prefs.logLines}', (v) => prefs.copyWith(logLines: v.round())),
      slide('ios_log_size', prefs.logFontSize, 8, 18, 0.5, '${prefs.logFontSize}', (v) => prefs.copyWith(logFontSize: v)),
      SwitchListTile(
        key: const ValueKey('term_wrap'), contentPadding: EdgeInsets.zero, value: prefs.termWrap, title: Text(t('term_wrap')),
        onChanged: (on) => state.setPrefs(prefs.copyWith(termWrap: on)),
      ),
    ];
  }
}
