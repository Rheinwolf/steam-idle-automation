import 'package:material_ui/material_ui.dart';

import '../app_state.dart';
import '../l10n/l10n.dart';
import 'pair_page.dart';
import 'theme.dart';

class PcsPage extends StatelessWidget {
  const PcsPage({super.key, required this.state});
  final AppState state;

  @override
  Widget build(BuildContext context) {
    final pcs = state.pcs;
    return Scaffold(
      appBar: AppBar(title: Text(t('pcs_title'))),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: () => Navigator.of(context).push(MaterialPageRoute<void>(builder: (_) => PairPage(state: state))),
        icon: const Icon(Icons.add),
        label: Text(t('add_pc')),
      ),
      body: pcs.isEmpty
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
              itemCount: pcs.length,
              separatorBuilder: (_, _) => const SizedBox(height: 10),
              itemBuilder: (_, i) {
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
