import 'package:material_ui/material_ui.dart';

import 'app_state.dart';
import 'background.dart';
import 'l10n/l10n.dart';
import 'ui/pcs_page.dart';
import 'ui/remote_page.dart';
import 'ui/theme.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  L10n.init();
  try {
    await Background.setup();
  } catch (_) {
    // background checks are a bonus; the app works without them
  }
  final state = AppState();
  runApp(RemoteApp(state: state));
  await state.init();
}

class RemoteApp extends StatelessWidget {
  const RemoteApp({super.key, required this.state});
  final AppState state;

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: t('app_name'),
      debugShowCheckedModeBanner: false,
      theme: Sia.theme(),
      home: ListenableBuilder(
        listenable: state,
        builder: (context, _) {
          if (!state.loaded) return const Scaffold(body: Center(child: CircularProgressIndicator()));
          // Two "rooms": the list of PCs, and the remote for the PC that is open.
          return state.current == null ? PcsPage(state: state) : RemotePage(key: ValueKey(state.openId), state: state);
        },
      ),
    );
  }
}
