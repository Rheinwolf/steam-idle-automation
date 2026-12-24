import 'collection_rules.dart';
import 'collections_tidy.dart';
import 'game_facts.dart';

/// v4.3.3: what Steam does not tell the collection rules – playthrough times, ProtonDB ratings, last
/// played (mirror of `collection_extras.py`).
///
/// ProtonDB is asked one game at a time, so this runs beside the preview. Until the last answer is
/// in, writing stays locked, because a game without a rating would leave its collection by mistake.
/// Without an IGDB key the playthrough times are what the person typed in.
const Set<String> kCollPlayedFields = {'last_days', 'beat_pct'}; // idling changes them too
const Set<String> kCollPlayedBy = {'played_new', 'played_old'};

typedef FactFetch = Future<(GameFacts, Map<String, String>)> Function(
    Iterable<int> beat, Iterable<int> proton, String dataDir, FactOptions options,
    {bool Function()? shouldStop, void Function(int done, int total)? onProgress});

/// One trip to IGDB and ProtonDB; [stop] ends it after the current question.
/// [halt] is "Stop everything": the preview does not ask again by itself afterwards.
class FactRun {
  static final Set<FactRun> active = {}; // of every window, for "Stop everything"

  FactRun(this.todo);
  final Map<String, List<int>> todo;
  bool stopped = false, halted = false;
  Map<String, String> errors = {};

  void stop() => stopped = true;
  void halt() => stopped = halted = true;
  int get protonCount => todo[kFactProton]?.length ?? 0;
}

class CollExtras {
  CollExtras(this.games, this.dataDir, this.options, {this.played = const {}, FactFetch? fetchFacts})
      : _fetch = fetchFacts ?? GameFacts.fetch;
  final List<TidyGame> games;
  final String dataDir;
  final FactOptions options;
  final Map<int, int> played;
  final FactFetch _fetch;
  GameFacts known = const GameFacts();
  final Map<String, Set<int>> _tried = {for (final k in kFactKinds) k: {}};
  Map<String, String> _errors = {};

  Future<void> load() async => known = await GameFacts.load(dataDir, options);

  void addTo(CollFacts facts) => facts
    ..beat = known.beat
    ..proton = known.proton
    ..played = played;

  /// What to ask for now: decides something, is missing or old, and was not tried since [again].
  Map<String, List<int>> todo(List<CollRule> rules, CollFacts facts) {
    final found = collOpenFacts(rules, games, facts, (kind, a) => !known.current(kind, a));
    final out = <String, List<int>>{};
    for (final e in found.entries) {
      if (e.key == kFactBeat && !options.hasKey) continue;
      final ids = [for (final a in e.value) if (!_tried[e.key]!.contains(a)) a];
      if (ids.isNotEmpty) out[e.key] = ids;
    }
    return out;
  }

  /// The answers are saved as they come. Never throws: writing stays locked, the text says why.
  Future<void> fetch(FactRun run, void Function(int done, int total) onProgress) async {
    FactRun.active.add(run);
    try {
      final (_, errors) = await _fetch(run.todo[kFactBeat] ?? const [], run.todo[kFactProton] ?? const [], dataDir,
          options, shouldStop: () => run.stopped, onProgress: onProgress);
      run.errors = errors;
    } catch (e) {
      run.errors = {for (final kind in run.todo.keys) kind: '${e.runtimeType}'};
    } finally {
      FactRun.active.remove(run);
    }
    await load();
    if (run.stopped && !run.halted) return;
    if (!run.stopped) _errors = run.errors;
    run.todo.forEach((kind, ids) => _tried[kind]!.addAll(ids));
  }

  void again() {
    for (final ids in _tried.values) {
      ids.clear();
    }
    _errors = {};
  }

  /// (hints, why writing is locked). [t] is the text function of the window.
  (List<String>, String) notes(
      String Function(String key, [Map<String, Object?> args]) t, List<CollRule> rules, CollFacts facts) {
    final lines = <String>[], locked = <String>[];
    collOpenFacts(rules, games, facts).forEach((kind, ids) {
      if (ids.isEmpty) return;
      if (kind == kFactBeat && !options.hasKey) {
        lines.add('${t('cr_beat_no_key', {'n': ids.length})} ${t('ss_facts_no_key')}');
        return;
      }
      final error = _errors[kind] ?? '';
      locked.add(t('cr_${kind}_missing', {'n': ids.length}) + (error.isEmpty ? '' : ' (${factError(t, kind, error)})'));
    });
    final idling = rules.any((r) =>
        r['on'] == true &&
        (((r['limit'] as int) > 0 && kCollPlayedBy.contains(r['by'])) ||
            (r['conds'] as List).any((c) => kCollPlayedFields.contains((c as Map)['f']))));
    if (idling) lines.add(t('cr_idle_note'));
    return (lines, locked.join('\n'));
  }

  /// Games of one rule that cannot be decided yet.
  int waiting(CollRule rule, CollFacts facts) =>
      {for (final ids in collOpenFacts([rule], games, facts).values) ...ids}.length;
}

/// A problem in words: IGDB's codes have texts, the rest is technical ("HTTP 503").
String factError(String Function(String key, [Map<String, Object?> args]) t, String kind, String error) =>
    kind == kFactBeat && const {'login', 'network'}.contains(error) ? t('beat_err_$error') : error;
