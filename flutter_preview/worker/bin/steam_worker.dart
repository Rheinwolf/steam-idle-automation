// v3.7.4: entry point for `dart compile exe` (run inside flutter_preview/worker).
// The worker code stays in flutter_preview/bin/steam_worker.dart; this small package
// has no dependencies, so sqlite3's build hooks of the app are not involved.
import '../../bin/steam_worker.dart' as worker;

Future<void> main(List<String> args) async => worker.main(args);
