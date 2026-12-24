import 'package:material_ui/material_ui.dart';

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
}
