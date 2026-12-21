import 'catalog.dart';

/// Fine filter for Free Packages (v3.9.4): rating, tags and languages, plus the pause while you
/// play. Port of the Python app's `free_filter.py`; both apps share the `free_*` keys.
///
/// A filtered package is never saved as skipped: relax the filter and it is back at once.
/// SubIDs pasted by hand carry no AppID and are never filtered – you picked them yourself.

const int kFfBatch = 200;
const Duration kFfBatchDelay = Duration(milliseconds: 400);
const int kFfMaxReviews = 1000000;
const int kFfMaxResumeMinutes = 240;

/// Steam's ELanguage number -> the name in the language itself (needs no translation).
const Map<int, String> kFfLanguages = {
  0: 'English', 1: 'Deutsch', 2: 'Français', 3: 'Italiano', 4: '한국어', 5: 'Español (España)',
  6: '简体中文', 7: '繁體中文', 8: 'Русский', 9: 'ไทย', 10: '日本語', 11: 'Português (Portugal)',
  12: 'Polski', 13: 'Dansk', 14: 'Nederlands', 15: 'Suomi', 16: 'Norsk', 17: 'Svenska',
  18: 'Magyar', 19: 'Čeština', 20: 'Română', 21: 'Türkçe', 22: 'Português (Brasil)',
  23: 'Български', 24: 'Ελληνικά', 25: 'العربية', 26: 'Українська', 27: 'Español (Latinoamérica)',
  28: 'Tiếng Việt', 30: 'Bahasa Indonesia',
};

/// Tags offered in the pick list; every other tag can be typed.
const List<int> kFfPopularTags = [
  19, 21, 122, 9, 599, 597, 492, 1664, 1625, 1774, 1662, 1667, 1695, 3859, 1685, 4182,
  4085, 3964, 4166, 1742, 21978, 6650, 12095, 24904, 9130,
];

/// Every option with its default (= config.json key).
const Map<String, Object> kFfDefaults = {
  'free_include_playtests': false,
  'free_playtest_request': false,
  'free_min_rating': 0,
  'free_min_reviews': 0,
  'free_keep_unrated': false,
  'free_rating_from_base': true,
  'free_tags_include': <int>[],
  'free_tags_mode': 'any',
  'free_tags_exclude': <int>[],
  'free_languages': <int>[],
  'free_languages_mode': 'any',
  'free_language_audio': false,
  'free_keep_unknown': true,
  'free_refine_open': false,
  'free_pause_when_playing': true,
  'free_pause_resume_minutes': 0,
};

/// Keys the "clear" button resets (the pause and the playtest choice stay as they are).
const List<String> kFfFilterKeys = [
  'free_min_rating', 'free_min_reviews', 'free_keep_unrated', 'free_rating_from_base',
  'free_tags_include', 'free_tags_mode', 'free_tags_exclude', 'free_languages', 'free_languages_mode',
  'free_language_audio', 'free_keep_unknown',
];

List<int> _ids(Object? raw, [bool Function(int)? allowed]) {
  final out = <int>{};
  if (raw is Iterable) {
    for (final v in raw) {
      final n = v is int ? v : int.tryParse('$v'.trim());
      if (n != null && n >= 0 && (allowed == null || allowed(n))) out.add(n);
    }
  }
  return out.toList()..sort();
}

/// Every key of this module, cleaned up (config.json may hold anything).
Map<String, Object> ffNormalize(Map<String, dynamic> raw) {
  int number(String key, int high) {
    final n = num.tryParse('${raw[key] ?? kFfDefaults[key]}'.replaceAll(',', '.').trim());
    return n == null || !n.isFinite ? kFfDefaults[key]! as int : n.toInt().clamp(0, high);
  }

  bool flag(String key) => raw[key] is bool ? raw[key] as bool : kFfDefaults[key]! as bool;
  String mode(String key) => '${raw[key] ?? ''}'.trim().toLowerCase() == 'all' ? 'all' : 'any';

  return {
    'free_include_playtests': flag('free_include_playtests'),
    'free_playtest_request': flag('free_playtest_request'),
    'free_min_rating': number('free_min_rating', 100),
    'free_min_reviews': number('free_min_reviews', kFfMaxReviews),
    'free_keep_unrated': flag('free_keep_unrated'),
    'free_rating_from_base': flag('free_rating_from_base'),
    'free_tags_include': _ids(raw['free_tags_include']),
    'free_tags_mode': mode('free_tags_mode'),
    'free_tags_exclude': _ids(raw['free_tags_exclude']),
    'free_languages': _ids(raw['free_languages'], kFfLanguages.containsKey),
    'free_languages_mode': mode('free_languages_mode'),
    'free_language_audio': flag('free_language_audio'),
    'free_keep_unknown': flag('free_keep_unknown'),
    'free_refine_open': flag('free_refine_open'),
    'free_pause_when_playing': flag('free_pause_when_playing'),
    'free_pause_resume_minutes': number('free_pause_resume_minutes', kFfMaxResumeMinutes),
  };
}

class RefineOptions {
  RefineOptions(Map<String, dynamic> raw) : this._(ffNormalize(raw));

  RefineOptions._(Map<String, Object> o)
      : minRating = o['free_min_rating']! as int,
        minReviews = o['free_min_reviews']! as int,
        keepUnrated = o['free_keep_unrated']! as bool,
        ratingFromBase = o['free_rating_from_base']! as bool,
        tagsInclude = {...o['free_tags_include']! as List<int>},
        tagsAll = o['free_tags_mode'] == 'all',
        tagsExclude = {...o['free_tags_exclude']! as List<int>},
        languages = {...o['free_languages']! as List<int>},
        languagesAll = o['free_languages_mode'] == 'all',
        languageAudio = o['free_language_audio']! as bool,
        keepUnknown = o['free_keep_unknown']! as bool,
        signature = [for (final k in kFfFilterKeys) '${o[k]}'].join('|');

  final int minRating; // positive reviews in percent, 0 = off
  final int minReviews; // 0 = off
  final bool keepUnrated;
  final bool ratingFromBase; // DLC, demo, soundtrack without reviews: the base game counts
  final Set<int> tagsInclude;
  final bool tagsAll;
  final Set<int> tagsExclude;
  final Set<int> languages;
  final bool languagesAll;
  final bool languageAudio;
  final bool keepUnknown;
  final String signature;

  bool get wantsRating => minRating > 0 || minReviews > 0;
  bool get active => wantsRating || tagsInclude.isNotEmpty || tagsExclude.isNotEmpty || languages.isNotEmpty;
}

/// What is known about an app.
class RefineFacts {
  const RefineFacts({
    this.found = true,
    this.rating = -1,
    this.reviews = 0,
    this.tags = const {},
    this.languages = const {},
    this.audio = const {},
    this.parent = 0,
  });

  final bool found;
  final int rating; // -1 = no reviews
  final int reviews;
  final Set<int> tags;
  final Set<int> languages;
  final Set<int> audio;
  final int parent;

  /// Null when the catalog does not know enough yet.
  static RefineFacts? of(CatalogApp? e, {bool needLanguages = true}) {
    if (e == null || e.kind == null || e.detailsAt <= 0) return null;
    if (e.kind == kCatKindNoStore) return const RefineFacts(found: false);
    if (e.dv < (needLanguages ? 3 : 2)) return null;
    return RefineFacts(
      rating: e.rvPct, reviews: e.rvCount, tags: e.tags.toSet(),
      languages: e.langs.toSet(), audio: e.audio.toSet(), parent: e.parent,
    );
  }
}

/// Why the fine filter leaves an app out: `(German text, arguments)` for `tr()`; null = it passes.
typedef RefineReason = (String, List<Object?>);

RefineReason? refineReason(RefineFacts f, RefineOptions o, [RefineFacts? base]) {
  if (!o.active) return null;
  if (!f.found) {
    return o.keepUnknown ? null : ('Steam nennt dafür weder Bewertung noch Tags oder Sprachen', const []);
  }
  if (o.wantsRating) {
    var rating = f.rating, reviews = f.reviews, fromBase = false;
    if (rating < 0 && o.ratingFromBase && base != null && base.found && base.rating >= 0) {
      rating = base.rating;
      reviews = base.reviews;
      fromBase = true;
    }
    if (rating < 0) {
      if (!o.keepUnrated) return ('noch keine Bewertungen', const []);
    } else if (reviews < o.minReviews) {
      return ('nur {0} Bewertungen – du willst mindestens {1}', [reviews, o.minReviews]);
    } else if (rating < o.minRating) {
      return (
        fromBase
            ? '{0} % positiv (Basisspiel) – du willst mindestens {1} %'
            : '{0} % positiv – du willst mindestens {1} %',
        [rating, o.minRating]
      );
    }
  }
  if (f.tags.any(o.tagsExclude.contains)) return ('hat einen Tag, den du nicht willst', const []);
  if (o.tagsInclude.isNotEmpty) {
    final hits = o.tagsInclude.where(f.tags.contains).length;
    if (hits == 0 || (o.tagsAll && hits < o.tagsInclude.length)) return ('ohne die gewünschten Tags', const []);
  }
  if (o.languages.isNotEmpty) {
    final have = o.languageAudio ? f.audio : f.languages;
    final hits = o.languages.where(have.contains).length;
    if (hits == 0 || (o.languagesAll && hits < o.languages.length)) {
      return (
        o.languageAudio
            ? 'keine Sprachausgabe in den gewünschten Sprachen'
            : 'keine Unterstützung für die gewünschten Sprachen',
        const []
      );
    }
  }
  return null;
}

/// Fast answers for a list of 40,000 packages: verdicts are remembered until the options change.
class RefineFilter {
  RefineFilter(this._catalog, {this._get = catalogHttpGet});

  final SteamCatalog? Function() _catalog;
  final CatalogGet _get;
  RefineOptions options = RefineOptions(const {});
  final Map<int, RefineFacts> _facts = {}; // asked from Steam in this session
  final Map<int, RefineReason?> _verdicts = {};

  /// True when something changed (the list has to be drawn again).
  bool setOptions(RefineOptions o) {
    if (o.signature == options.signature) return false;
    options = o;
    _verdicts.clear();
    return true;
  }

  RefineFacts? facts(int appid) =>
      _facts[appid] ?? RefineFacts.of(_catalog()?.apps[appid], needLanguages: options.languages.isNotEmpty);

  /// `(facts, base facts, app that still has to be asked)`.
  (RefineFacts?, RefineFacts?, int) _parts(int appid) {
    final own = facts(appid);
    if (own == null) return (null, null, appid);
    if (own.found && own.rating < 0 && own.parent > 0 && options.wantsRating && options.ratingFromBase) {
      final base = facts(own.parent);
      return (own, base, base != null ? 0 : own.parent);
    }
    return (own, null, 0);
  }

  bool known(int appid) => !options.active || _verdicts.containsKey(appid) || _parts(appid).$3 == 0;

  /// The verdict for one app; null also while its details are still unknown.
  RefineReason? reason(int appid) {
    if (appid <= 0 || !options.active) return null;
    if (_verdicts.containsKey(appid)) return _verdicts[appid];
    final (own, base, ask) = _parts(appid);
    if (own == null || ask != 0) return null;
    return _verdicts[appid] = refineReason(own, options, base);
  }

  /// The apps Steam still has to be asked about (each once, given order).
  List<int> missing(Iterable<int> appids) {
    if (!options.active) return const [];
    final out = <int>{};
    for (final a in appids) {
      if (a <= 0 || _verdicts.containsKey(a)) continue;
      final ask = _parts(a).$3;
      if (ask != 0) out.add(ask);
    }
    return out.toList();
  }

  /// Ask Steam for everything [missing] names. False = Steam was not reachable.
  Future<bool> load(
    Iterable<int> appids, {
    bool Function()? shouldStop,
    void Function(int done, int total)? onBatch,
    Duration delay = kFfBatchDelay,
  }) async {
    final wanted = appids.toList();
    var done = 0;
    for (var round = 0; round < 2; round++) {
      // second round: base games named by the first
      final todo = missing(wanted);
      for (var i = 0; i < todo.length; i += kFfBatch) {
        if (shouldStop != null && shouldStop()) return true;
        final chunk = todo.sublist(i, i + kFfBatch > todo.length ? todo.length : i + kFfBatch);
        final items = <int, Map>{};
        try {
          final data = await _get(catalogStoreItemsUri(chunk));
          final response = data['response'];
          if (response is! Map) return false;
          final list = response['store_items'];
          for (final it in list is List ? list : const []) {
            final id = it is Map ? int.tryParse('${it['appid'] ?? it['id']}') : null;
            if (id != null) items[id] = it as Map;
          }
        } catch (_) {
          return false;
        }
        final tmp = SteamCatalog(null);
        final now = DateTime.now().millisecondsSinceEpoch / 1000;
        for (final a in chunk) {
          tmp.setDetails(a, items[a] ?? const {'success': 0}, now);
          _facts[a] = RefineFacts.of(tmp.apps[a]) ?? const RefineFacts(found: false);
        }
        done += chunk.length;
        onBatch?.call(done, done > todo.length ? done : todo.length);
        if (delay > Duration.zero && i + kFfBatch < todo.length) await Future<void>.delayed(delay);
      }
    }
    return true;
  }
}

// -- playtests -----------------------------------------------------------------------------------

enum PlaytestOffer { open, request, done, none }

final RegExp _confirmRe = RegExp(r'ConfirmRequestPlaytestAccess\(\s*(true|false)\s*\)', caseSensitive: false);

/// What the playtest box of a store page offers: `( true )` = "Join the Playtest" (added at once),
/// `( false )` = "Request Access". Works in every Steam language, unlike the button text.
PlaytestOffer playtestOffer(String html) {
  final found = {for (final m in _confirmRe.allMatches(html)) m.group(1)!.toLowerCase()};
  if (found.contains('true')) return PlaytestOffer.open;
  if (found.isNotEmpty) return PlaytestOffer.request;
  return html.contains('ajaxrequestplaytestaccess/') ? PlaytestOffer.done : PlaytestOffer.none;
}

String playtestName(String name) {
  final n = name.trim();
  return n.isEmpty || n.toLowerCase().endsWith('playtest') ? n : '$n Playtest';
}

// -- pause while you play ------------------------------------------------------------------------

/// Holds the claimer back while a game of your own runs.
class PlayGate {
  PlayGate([DateTime Function()? clock]) : _clock = clock ?? DateTime.now;

  final DateTime Function() _clock;
  Set<int> games = {};
  bool _closed = false;
  DateTime? _reopenAt;

  /// A game of your own runs. True when this closed the gate just now.
  bool playing(Set<int> appids) {
    final fresh = !_closed || _reopenAt != null;
    games = {...appids};
    _closed = true;
    _reopenAt = null;
    return fresh;
  }

  /// The game was closed: open the gate, after [resumeMinutes] if you like a buffer.
  void quiet(int resumeMinutes) {
    if (_closed) _reopenAt ??= _clock().add(Duration(minutes: resumeMinutes));
  }

  void open() {
    games = {};
    _closed = false;
    _reopenAt = null;
  }

  /// Buffer still to wait after the game was closed (zero = still playing or open).
  Duration get left {
    final at = _reopenAt;
    if (!_closed || at == null) return Duration.zero;
    final d = at.difference(_clock());
    return d.isNegative ? Duration.zero : d;
  }

  bool get blocked {
    final at = _reopenAt;
    if (_closed && at != null && !_clock().isBefore(at)) open();
    return _closed;
  }
}
