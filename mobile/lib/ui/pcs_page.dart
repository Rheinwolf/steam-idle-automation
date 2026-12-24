import 'package:material_ui/material_ui.dart';

import '../app_state.dart';
import '../l10n/l10n.dart';
import 'pair_page.dart';
import 'settings_page.dart';
import 'theme.dart';

class PcsPage extends StatelessWidget {
  const PcsPage({super.key, required this.state});
  final AppState state;

  @override
  Widget build(BuildContext context) {
    final pcs = state.shownPcs;
    final hiddenCount = state.pcs.length - state.pcs.where((p) => !state.prefs.hidden.contains(p.id)).length;
    return Scaffold(
      appBar: AppBar(title: Text(t('pcs_title')), actions: [
        IconButton(
          tooltip: t('settings_title'),
          icon: const Icon(Icons.settings_outlined),
          onPressed: () async {
            await Navigator.of(context).push(MaterialPageRoute<void>(builder: (_) => SettingsPage(state: state)));
            state.leaveOverview();
          },
        ),
      ]),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: () => Navigator.of(context).push(MaterialPageRoute<void>(builder: (_) => PairPage(state: state))),
        icon: const Icon(Icons.add),
        label: Text(t('add_pc')),
      ),
      body: pcs.isEmpty && hiddenCount == 0
          ? Center(
              child: Padding(
                padding: const EdgeInsets.all(32),
                child: Column(mainAxisSize: MainAxisSize.min, children: [
                  const Icon(Icons.computer, size: 72, color: Sia.accent),
                  const SizedBox(height: 16),
                  Text(t('pcs_empty'), textAlign: TextAlign.center, style: const TextStyle(color: Sia.muted, fontSize: 16)),
                ]),
              ),
            )
          : ListView.separated(
              padding: const EdgeInsets.fromLTRB(16, 16, 16, 96),
              itemCount: pcs.length + (hiddenCount > 0 ? 1 : 0),
              separatorBuilder: (_, _) => const SizedBox(height: 10),
              itemBuilder: (_, i) {
                if (i == pcs.length) {
                  // v3.6.5: PCs hidden in the settings stay paired; one tap lists them again.
                  return TextButton.icon(
                    onPressed: state.toggleShowHidden,
                    icon: Icon(state.showHidden ? Icons.visibility_off_outlined : Icons.visibility_outlined),
                    label: Text(state.showHidden ? t('hidden_hide') : t('hidden_show', [hiddenCount])),
                  );
                }
                final pc = pcs[i];
                return Card(
                  margin: EdgeInsets.zero,
                  child: ListTile(
                    contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 6),
                    leading: const Icon(Icons.computer, color: Sia.accent),
                    title: Text(pc.name),
                    subtitle: Text('${pc.programLabel} v${pc.version} · ${pc.host}:${pc.port}', style: const TextStyle(color: Sia.muted)),
                    trailing: const Icon(Icons.chevron_right, color: Sia.muted),
                    onTap: () => state.open(pc.id),
                  ),
                );
              },
            ),
    );
  }
}
