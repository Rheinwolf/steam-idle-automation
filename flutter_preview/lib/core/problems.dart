/// What went wrong since the last look (v4.3.9): a small basket. Twin of `problems.py`.
///
/// The place where a mistake happens only says `Problems.note(Problems.game, 'Portal')`. Whoever
/// writes a report empties the basket with [Problems.take].
class Problems {
  static const String game = 'game', steam = 'steam', library = 'library', login = 'login', check = 'check';
  static const List<String> kinds = [game, steam, library, login, check];
  static const int most = 500; // nobody reads more, and nobody may be reading at all

  static List<(String, String)> _basket = [];

  static void note(String kind, [String name = '']) {
    if (kinds.contains(kind) && _basket.length < most) _basket.add((kind, name));
  }

  static List<(String, String)> take() {
    final out = _basket;
    _basket = [];
    return out;
  }
}
