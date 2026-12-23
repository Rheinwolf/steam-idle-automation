import 'beat_times.dart';
import 'protondb.dart';

/// v4.3.3: playthrough time and ProtonDB rating beside the Steam catalog (mirror of `game_facts.py`).
///
/// The store search and the collection rules both ask "how long is it" and "does it run on Linux".
/// Steam's catalog knows neither. This file reads what is already here and gets what is missing.
const String kFactBeat = 'beat', kFactProton = 'proton';
const List<String> kFactKinds = [kFactBeat, kFactProton];

/// What asking needs from the settings.
class FactOptions {
  const FactOptions({required this.beat, required this.proton, this.clientId = '', this.secret = ''});
  final Map<String, Object> beat;
  final Map<String, int> proton;
  final String clientId, secret;

  bool get hasKey => clientId.trim().isNotEmpty && secret.trim().isNotEmpty; // for IGDB
}

/// An AppID that is missing in a table was never asked for; that differs from "has none".
class GameFacts {
  const GameFacts([this.beat = const {}, this.proton = const {}, this.old = const {}]);
  final Map<int, double?> beat; // hours; null = IGDB has no time
  final Map<int, ProtonRating> proton;
  final Map<String, Set<int>> old; // kind -> answers older than the options allow

  bool knows(String kind, int appid) => kind == kFactBeat ? beat.containsKey(appid) : proton.containsKey(appid);

  /// Known and not too old: no need to ask again.
  bool current(String kind, int appid) => knows(kind, appid) && !(old[kind]?.contains(appid) ?? false);

  /// What is stored on this computer, without asking anybody.
  static Future<GameFacts> load(String dataDir, FactOptions options, {double? at}) async {
    final times = BeatTimes.loadCache(dataDir);
    final own = await BeatTimes.loadOwn(dataDir);
    final ratings = ProtonDb.loadCache(dataDir);
    final now = at ?? ProtonDb.now();
    final beatAge = (options.beat['beat_cache_days']! as num) * 86400;
    final protonAge = options.proton['proton_cache_days']! * 86400;
    return GameFacts({
      for (final a in {...times.keys, ...own.keys}) a: BeatTimes.baseHours(a, times, own, options.beat),
    }, ratings, {
      kFactBeat: {
        for (final e in times.entries)
          if (!own.containsKey(e.key) && now - e.value.fetched >= beatAge) e.key,
      },
      kFactProton: {
        for (final e in ratings.entries)
          if (now - e.value.fetched >= protonAge) e.key,
      },
    });
  }

  /// Ask IGDB and ProtonDB for these games: everything known afterwards, and what went wrong per kind.
  /// [onProgress] counts the ProtonDB questions; IGDB answers for 200 games at once.
  static Future<(GameFacts, Map<String, String>)> fetch(
      Iterable<int> beat, Iterable<int> proton, String dataDir, FactOptions options,
      {BeatPost? post,
      ProtonGet get = ProtonDb.httpGet,
      Future<void> Function(Duration)? sleep,
      bool Function()? shouldStop,
      void Function(int done, int total)? onProgress}) async {
    final errors = <String, String>{};
    bool stopped() => shouldStop?.call() ?? false;
    if (beat.isNotEmpty && !stopped()) {
      final result = await BeatTimes.refresh(beat, dataDir, options.beat,
          clientId: options.clientId, secret: options.secret, post: post, show: false);
      if (result.error.isNotEmpty) errors[kFactBeat] = result.error;
    }
    if (proton.isNotEmpty && !stopped()) {
      final (_, error) = await ProtonDb.refresh(proton, dataDir, options.proton,
          get: get, sleep: sleep, shouldStop: shouldStop, onProgress: onProgress);
      if (error.isNotEmpty) errors[kFactProton] = error;
    }
    return (await load(dataDir, options), errors);
  }
}
