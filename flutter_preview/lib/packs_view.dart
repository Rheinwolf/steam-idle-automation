import 'dart:async';
import 'dart:math' as math;

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import 'core/bundles.dart';
import 'core/bundles_texts.dart';
import 'core/cart.dart';
import 'core/event_helper.dart' show EvHttp, evHttp;
import 'core/l10n.dart';
import 'core/store_search.dart' show ssFmtDate, ssFmtPrice, ssNum;
import 'core/packages_texts.dart';
import 'core/steam_packages.dart';
import 'core/store_search_texts.dart';
import 'packages_card.dart' show packagesPackButton, packagesPackState;
import 'theme.dart';

/// Text of the pack search and the cart (same texts as the Python app); fills named placeholders.
String packT(String key, [Map<String, Object?> args = const {}]) {
  var s = tr(kPacksDe[key] ?? kSsDe[key] ?? key);
  args.forEach((k, v) => s = s.replaceAll('{$k}', '$v'));
  return s;
}

String packMoney(num? cents) => cents == null ? '' : ssFmtPrice(cents.roundToDouble(), comma: L10n.decimalComma);

String packNumber(int n) =>
    n.toString().replaceAllMapped(RegExp(r'(?<=\d)(?=(\d{3})+$)'), (_) => L10n.thousandsSeparator);

String _when(double stamp) {
  if (stamp <= 0) return '…';
  final d = DateTime.fromMillisecondsSinceEpoch((stamp * 1000).round());
  String two(int v) => '$v'.padLeft(2, '0');
  return '${d.year}-${two(d.month)}-${two(d.day)} ${two(d.hour)}:${two(d.minute)}';
}

String packCartError(Object error) => error is CartError
    ? packT('cart_err_${error.kind}', {'error': error.detail})
    : packT('cart_err_changed', {'error': '${error.runtimeType}'});

/// The list to look at before anything goes into the cart.
String packPlanText(CartPlan plan, int limit) => [
      for (final x in plan.lines)
        '${packMoney(x.price).padLeft(10)}   ${x.mark.name}${x.dearer ? '  (${packT('cart_dearer')})' : ''}',
      if (plan.leftOut.isNotEmpty) ...[
        '',
        packT('cart_left_out'),
        for (final (m, why) in plan.leftOut) '   ${m.name} – ${packT('cart_why_$why', {'n': limit})}',
      ],
    ].join('\n');

/// v4.5.4: the packs, the marks and the cart. Lives as long as the window, so loading goes on when
/// another tab is open, and the game list and the pack list share one set of marks.
class PackDesk extends ChangeNotifier {
  PackDesk({
    required this.save,
    required this.cachePath,
    required this.owned,
    required this.login,
    required this.country,
    this.log,
    this.http = bdHttp,
    this.cartHttp = evHttp,
    this.catalog,
    this.startCatalog,
  }) {
    catalog?.addListener(_catalogMoved);
  }

  final void Function(Map<String, Object?> patch) save;
  final String Function() cachePath;
  final Set<int> Function() owned;
  final String Function() login;
  final String Function() country;
  final void Function(String text)? log;
  final EvHttp http, cartHttp;

  /// v4.6.2: the catalog of every package; while it is on, it provides the list and loads it.
  final PackageCatalog? catalog;
  final VoidCallback? startCatalog;
  int views = 0; // how many lists are on screen

  Map<String, Object?> options = packOptions(const {});
  final CartMarks marks = CartMarks();
  BdShelf? shelf;
  BdQuery query = BdQuery();
  List<BdHit> hits = const [];
  int formGen = 0; // the fields read their start values again
  bool loading = false, cartBusy = false;
  bool _stopLoad = false, _stopCart = false, _reading = false, _gone = false;
  String progress = '', failed = '', cartText = '';
  Timer? _saveTimer;

  int number(String key) => options[key]! as int;
  bool on(String key) => options[key] == true;
  int get active => (loading ? 1 : 0) + (cartBusy ? 1 : 0);

  void useConfig(Map raw) {
    options = packOptions(raw);
    query = BdQuery.fromJson(options['bundles_query']);
    formGen++;
    _tell();
  }

  void set(String key, Object? value) {
    options = packOptions({...options, key: value});
    save({key: options[key]});
    _tell();
  }

  void _tell() {
    if (!_gone) notifyListeners();
  }

  bool get fromCatalog => catalog?.options()['pkgs_on'] == true;

  /// The catalog has news: a list on screen reads it again, but only when a part is complete.
  void _catalogMoved() {
    if (_gone || views == 0) return;
    if (shelf != null && !shelf!.current && !loading) unawaited(shown());
    if (fromCatalog) _tell();
  }

  void stop() {
    _stopLoad = _stopCart = true;
    _tell();
  }

  @override
  void dispose() {
    _gone = _stopLoad = _stopCart = true;
    _saveTimer?.cancel();
    catalog?.removeListener(_catalogMoved);
    super.dispose();
  }

  // -- packs ---------------------------------------------------------------------------------
  /// The packs became visible: read the cache once, then ask Steam if it is too old.
  Future<void> shown() async {
    if (_reading) return;
    if (shelf == null || (!shelf!.current && !loading)) {
      failed = '';
      _reading = true;
      final BdShelf read;
      try {
        final c = catalog;
        read = await (c == null ? BdShelf.open(cachePath()) : pkShelf(cachePath(), c.path(), c.options()));
      } finally {
        _reading = false;
      }
      if (_gone) return;
      shelf = read;
    }
    search();
    if (!fromCatalog && on('bundles_auto') && failed.isEmpty && shelf!.due(number('bundles_cache_hours'))) unawaited(load());
  }

  String get loadLabel => loading
      ? tr('Stopp')
      : fromCatalog
          ? packagesT(packagesPackButton(catalog!.status))
          : packT((shelf?.fetched ?? 0) > 0 ? 'bd_refresh' : 'bd_load');

  void loadClicked() {
    if (fromCatalog && !loading) {
      catalog!.status.state == PkState.running ? catalog!.pause() : startCatalog?.call();
    } else if (loading) {
      _stopLoad = true;
      _tell();
    } else if (shelf != null) {
      unawaited(load(force: shelf!.walk.isEmpty));
    }
  }

  Future<void> load({bool force = false}) async {
    final s = shelf;
    if (loading || s == null) return;
    loading = true;
    _stopLoad = false;
    failed = progress = '';
    _tell();
    String error;
    try {
      error = await s.refresh(cachePath(), options,
          language: L10n.steamLanguage, force: force, http: http, shouldStop: () => _stopLoad, onProgress: (done, total, found) {
        progress = packT('bd_loading', {'done': done, 'total': total, 'n': packNumber(found)});
        done == 1 || done % 20 == 0 ? search() : _tell(); // there is more to find now
      });
    } catch (e) {
      error = '${e.runtimeType}';
    }
    loading = false;
    progress = '';
    failed = error;
    if (_gone) return;
    if (error.isNotEmpty) log?.call(packT('bd_failed', {'error': error}));
    search();
  }

  void search() {
    final s = shelf;
    if (s == null) return;
    hits = bdSearch(s.packs, query, owned: owned());
    final now = query.toJson();
    if ('$now' != '${options['bundles_query']}') {
      options['bundles_query'] = now;
      _saveTimer?.cancel();
      _saveTimer = Timer(const Duration(seconds: 3), () => save({'bundles_query': options['bundles_query']}));
    }
    _tell();
  }

  void use(BdQuery q) {
    query = q;
    formGen++;
    search();
    _tell();
  }

  void sortBy(String key) {
    query.desc = query.sort == key ? !query.desc : kBdHighFirst.contains(key);
    query.sort = key;
    search();
  }

  List<BdHit> get visible {
    final limit = number('bundles_limit');
    return limit > 0 && hits.length > limit ? hits.sublist(0, limit) : hits;
  }

  String get status {
    final s = shelf;
    return [
      if (s != null && s.packs.isNotEmpty) ...[
        packT('bd_state', {'hits': packNumber(hits.length), 'n': packNumber(s.packs.length), 'when': _when(s.fetched)}),
        if (visible.length < hits.length) packT('bd_shown', {'n': packNumber(visible.length)}),
      ] else if (!loading)
        packT('bd_first'),
      if (loading) progress.isEmpty ? packT('ss_searching') : progress else if (failed.isNotEmpty) packT('bd_failed', {'error': failed}),
      if (fromCatalog) packagesPackState(catalog!.status),
    ].join(' · ');
  }

  // -- marks and the cart ----------------------------------------------------------------------
  /// One row: the other way round. Several (Shift): all of them marked.
  void mark(List<CartMark> list, {bool extend = false}) {
    extend ? marks.set(list) : list.forEach(marks.toggle);
    cartText = '';
    _tell();
  }

  void unmarkAll() {
    marks.clear();
    cartText = '';
    _tell();
  }

  String get cartStatus => cartText.isNotEmpty
      ? cartText
      : marks.length == 0
          ? packT('cart_none')
          : packT('cart_marked', {'n': marks.length, 'sum': packMoney(marks.total)});

  CartClient client() => CartClient(login(), country: country(), http: cartHttp);

  Future<T> _work<T>(String status, Future<T> Function() work) async {
    cartBusy = true;
    _stopCart = false;
    cartText = status;
    _tell();
    try {
      return await work();
    } finally {
      cartBusy = false;
      cartText = '';
      _tell();
    }
  }

  Future<CartPlan> check(CartClient c) => _work(packT('cart_checking'), () async => cartCheck(marks.all,
      owned: owned(), inCart: await c.content(), limit: number('cart_max_items'), http: http, language: L10n.steamLanguage));

  /// Fills the cart and says what happened; true = something new lies in it.
  Future<bool> add(CartClient c, CartPlan plan) async {
    String moved(int done, int total) => packT('cart_adding', {'done': done, 'total': total});
    final (done, missing) = await _work(
        moved(0, plan.lines.length),
        () => c.add(plan.lines,
                batch: number('cart_batch'),
                wait: Duration(milliseconds: number('cart_pause_ms')),
                shouldStop: () => _stopCart,
                onProgress: (a, b) {
                  cartText = moved(a, b);
                  _tell();
                }));
    if (on('cart_unmark')) {
      marks.drop([for (final x in done) x.mark.key, for (final (m, why) in plan.leftOut) if (why == 'in_cart' || why == 'owned') m.key]);
    }
    cartText = [
      if (done.isNotEmpty) packT('cart_done', {'n': done.length, 'sum': packMoney(done.fold<int>(0, (s, x) => s + x.price))}),
      if (missing.isNotEmpty)
        packT('cart_missing', {'names': missing.take(12).map((x) => x.mark.name).join(', ') + (missing.length > 12 ? ' …' : '')}),
    ].join('\n');
    if (cartText.isNotEmpty) log?.call(cartText);
    _tell();
    return done.isNotEmpty;
  }
}

Future<bool> _askText(BuildContext context, String title, String head, String body, {String? yes}) async =>
    await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(title),
        content: SizedBox(
          width: 640,
          child: SingleChildScrollView(
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              if (head.isNotEmpty) Padding(padding: const EdgeInsets.only(bottom: 10), child: Text(head)),
              if (body.isNotEmpty) SelectableText(body, style: const TextStyle(fontFamily: 'monospace', fontSize: 12.5, height: 1.4)),
            ]),
          ),
        ),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx, false), child: Text(packT('ss_close'))),
          if (yes != null)
            FilledButton(key: const ValueKey('cart_go'), autofocus: true, onPressed: () => Navigator.pop(ctx, true), child: Text(yes)),
        ],
      ),
    ) ??
    false;

/// The marks and the way into the cart, below both lists. Buying is never part of it.
class CartBar extends StatelessWidget {
  const CartBar({super.key, required this.palette, required this.desk, required this.shownMarks, required this.openUrl});

  final AppPalette palette;
  final PackDesk desk;
  final List<CartMark> Function() shownMarks;
  final void Function(String url) openUrl;

  void _open(String where) {
    if (where != 'none') openUrl(where == 'steam' ? kCartInSteam : kCartUrl);
  }

  /// First today's prices and the list, then the cart.
  Future<void> _add(BuildContext context) async {
    final title = packT('cart_title');
    final client = desk.client();
    if (!client.signedIn) {
      await _askText(context, title, packT('cart_err_login'), '');
      return;
    }
    try {
      final plan = await desk.check(client);
      if (!context.mounted) return;
      final limit = desk.number('cart_max_items');
      if (plan.lines.isEmpty) {
        await _askText(context, title, packT('cart_nothing'), packPlanText(plan, limit).trim());
        return;
      }
      if (desk.on('cart_confirm') &&
          !await _askText(context, title, packT('cart_head', {'n': plan.lines.length, 'sum': packMoney(plan.total)}),
              packPlanText(plan, limit),
              yes: packT('cart_go'))) {
        return;
      }
      if (!context.mounted) return;
      final warn = (desk.options['cart_warn_total']! as double) * 100;
      if (warn > 0 &&
          plan.total > warn &&
          !await _askText(context, title, packT('cart_warn', {'sum': packMoney(warn)}), '', yes: packT('cart_go'))) {
        return;
      }
      if (await desk.add(client, plan)) _open('${desk.options['cart_open']}');
    } catch (e) {
      final text = packCartError(e);
      desk.log?.call(text);
      if (context.mounted) await _askText(context, title, text, '');
    }
  }

  @override
  Widget build(BuildContext context) => ListenableBuilder(
        listenable: desk,
        builder: (context, _) {
          final ready = desk.marks.length > 0 && !desk.cartBusy;
          return Padding(
            padding: const EdgeInsets.only(top: 8),
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(desk.cartStatus,
                  key: const ValueKey('cart_status'), style: TextStyle(color: palette.muted, fontSize: 11.5)),
              const SizedBox(height: 6),
              Wrap(spacing: 8, runSpacing: 6, children: [
                FilledButton.icon(
                  key: const ValueKey('cart_add'),
                  onPressed: ready ? () => unawaited(_add(context)) : null,
                  icon: const Icon(Icons.add_shopping_cart_rounded, size: 18),
                  label: Text(packT('cart_add')),
                ),
                OutlinedButton(
                    onPressed: () => _open(desk.options['cart_open'] == 'steam' ? 'steam' : 'browser'),
                    child: Text(packT('cart_open_btn'))),
                TextButton(
                  key: const ValueKey('cart_mark_all'),
                  onPressed: () => desk.mark(shownMarks().take(desk.number('cart_max_items')).toList(), extend: true),
                  child: Text('${packT('cart_mark_all')} (≤ ${desk.number('cart_max_items')})'),
                ),
                TextButton(
                    key: const ValueKey('cart_unmark_all'),
                    onPressed: ready ? desk.unmarkAll : null,
                    child: Text(packT('cart_unmark_all'))),
              ]),
            ]),
          );
        },
      );
}

/// The box in front of a row. [rows] and [index]: with Shift everything since the last click is marked.
class CartBox extends StatelessWidget {
  const CartBox({super.key, required this.palette, required this.desk, required this.index, required this.markAt});

  final AppPalette palette;
  final PackDesk desk;
  final int index;
  final CartMark Function(int index) markAt;
  static const double width = 34;
  static (PackDesk, String, int)? _last; // desk, key and place of the last click

  void _tap() {
    final last = _last;
    final mark = markAt(index);
    final shift = HardwareKeyboard.instance.isShiftPressed;
    if (shift && last != null && identical(last.$1, desk) && _sameRow(last)) {
      desk.mark([for (var i = math.min(last.$3, index); i <= math.max(last.$3, index); i++) markAt(i)], extend: true);
    } else {
      desk.mark([mark]);
    }
    _last = (desk, mark.key, index);
  }

  bool _sameRow((PackDesk, String, int) last) {
    try {
      return markAt(last.$3).key == last.$2; // the list was sorted or searched again: start anew
    } on RangeError {
      return false;
    }
  }

  @override
  Widget build(BuildContext context) {
    final on = desk.marks.has(markAt(index).key);
    return SizedBox(
      width: width,
      child: Semantics(
        checked: on,
        child: InkWell(
          onTap: _tap,
          child: Center(
            child: Icon(on ? Icons.check_box_rounded : Icons.check_box_outline_blank_rounded,
                size: 17, color: on ? palette.success : palette.muted),
          ),
        ),
      ),
    );
  }
}

const _heads = {
  'name': 'ss_col_name', 'kind': 'ss_col_kind', 'games': 'ss_kind_game', 'price': 'ss_col_price', //
  'discount': 'ss_col_discount', 'reviews': 'ss_col_reviews', 'votes': 'ss_col_votes',
};
const _widths = <String, double>{
  'games': 76, 'new': 100, 'price': 88, 'per_new': 124, 'discount': 78, 'reviews': 92, 'votes': 84, //
  'per_game': 88, 'kind': 84, 'ends': 104,
};
const _nameWidth = 280.0;

String packCell(BdHit h, String column) {
  final x = h.pack;
  return switch (column) {
    'name' => x.name,
    'kind' => packT('bd_kind_${x.kind}'),
    'games' => packNumber(x.games),
    'new' => packNumber(h.fresh),
    'price' => packMoney(x.price),
    'per_game' => packMoney(x.perGame),
    'per_new' => packMoney(h.perNew),
    'discount' => x.discount > 0 ? '-${x.discount} %' : '',
    'reviews' => x.rvPct >= 0 ? '${x.rvPct} %' : '',
    'votes' => x.rvCount > 0 ? packNumber(x.rvCount) : '',
    _ => ssFmtDate(x.ends),
  };
}

/// Every bundle and package of the Steam store, cheapest per new game first.
class PacksView extends StatefulWidget {
  const PacksView({
    super.key,
    required this.palette,
    required this.desk,
    required this.openUrl,
    required this.copy,
    required this.live,
    required this.delayMs,
  });

  final AppPalette palette;
  final PackDesk desk;
  final void Function(String url) openUrl;
  final void Function(String text) copy;
  final bool live; // search while typing, as in the game search
  final int delayMs;

  @override
  State<PacksView> createState() => _PacksViewState();
}

class _PacksViewState extends State<PacksView> {
  final ScrollController _across = ScrollController();
  Timer? _typing;
  bool _options = false;
  String? _preset;

  PackDesk get desk => widget.desk;
  AppPalette get p => widget.palette;

  @override
  void initState() {
    super.initState();
    desk.views++;
    WidgetsBinding.instance.addPostFrameCallback((_) => unawaited(desk.shown()));
  }

  @override
  void dispose() {
    desk.views--;
    _typing?.cancel();
    _across.dispose();
    super.dispose();
  }

  void _typed() {
    if (!widget.live) return;
    _typing?.cancel();
    _typing = Timer(Duration(milliseconds: widget.delayMs), desk.search);
  }

  void _do(String action, BdPack pack) {
    switch (action) {
      case 'content':
        unawaited(_contents(pack));
      case 'mark':
        desk.mark([CartMark.pack(pack)]);
      case 'steamdb':
        widget.openUrl('https://steamdb.info/${pack.kind}/${pack.id}/');
      case 'name':
        widget.copy(pack.name);
      case 'store':
        widget.openUrl(pack.url);
    }
  }

  Future<void> _contents(BdPack pack) async {
    final mine = desk.owned();
    final work = () async {
      try {
        return [
          for (final (appid, name, game) in await bdContents(pack, http: desk.http, language: L10n.steamLanguage))
            '${mine.contains(appid) ? '✔' : '  '}  $name${game ? '' : '  (${packT('ss_row_kind_dlc')})'}',
        ].join('\n');
      } on BdError catch (e) {
        return packT('cart_err_network', {'error': e.text});
      }
    }();
    await showDialog<void>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(packT('bd_content_title', {'name': pack.name})),
        content: SizedBox(
          width: 560,
          child: FutureBuilder<String>(
            future: work,
            builder: (_, got) => SingleChildScrollView(child: SelectableText(got.data ?? packT('ss_searching'))),
          ),
        ),
        actions: [TextButton(onPressed: () => Navigator.pop(ctx), child: Text(packT('ss_close')))],
      ),
    );
  }

  Future<void> _menu(Offset at, BdPack pack) async {
    final area = Overlay.of(context).context.findRenderObject()! as RenderBox;
    final choice = await showMenu<String>(
      context: context,
      color: p.surface,
      position: RelativeRect.fromRect(at & const Size(1, 1), Offset.zero & area.size),
      items: [
        for (final (value, text) in [
          ('mark', desk.marks.has(pack.key) ? 'cart_unmark' : 'cart_mark'),
          ('content', 'bd_ctx_content'),
          ('store', 'ss_ctx_store'),
          ('steamdb', 'ss_ctx_steamdb'),
          ('name', 'ss_ctx_copy_name'),
        ])
          PopupMenuItem(value: value, height: 34, child: Text(packT(text), style: TextStyle(color: p.text, fontSize: 13))),
      ],
    );
    if (choice != null && mounted) _do(choice, pack);
  }

  // -- the form --------------------------------------------------------------------------------
  Widget _label(String text) => Text(text, style: TextStyle(color: p.muted, fontSize: 12, fontWeight: FontWeight.w600));

  Widget _pair(String label, Widget child) =>
      Row(mainAxisSize: MainAxisSize.min, children: [Flexible(child: _label(label)), const SizedBox(width: 6), child]);

  Widget _field(String key, String label, String start, ValueChanged<String> changed, {double width = 70, VoidCallback? enter}) => _pair(
        label,
        SizedBox(
          width: width,
          child: TextFormField(
            key: ValueKey('bd_${key}_${desk.formGen}'),
            initialValue: start,
            style: TextStyle(color: p.text, fontSize: 12.5),
            decoration: const InputDecoration(
                isDense: true, border: OutlineInputBorder(), contentPadding: EdgeInsets.symmetric(horizontal: 8, vertical: 8)),
            onChanged: changed,
            onFieldSubmitted: (_) => enter?.call(),
          ),
        ),
      );

  Widget _drop(String key, String label, String? value, Map<String, String> items, ValueChanged<String> changed) => _pair(
        label,
        DropdownButton<String>(
          key: ValueKey('bd_$key'),
          value: value,
          hint: Text('–', style: TextStyle(color: p.muted)),
          isDense: true,
          dropdownColor: p.surface,
          style: TextStyle(color: p.text, fontSize: 12.5),
          items: [for (final e in items.entries) DropdownMenuItem(value: e.key, child: Text(e.value))],
          onChanged: (v) => v == null ? null : changed(v),
        ),
      );

  Widget _check(String key, String text, bool value, ValueChanged<bool> changed) => FilterChip(
        key: ValueKey('bd_$key'),
        label: Text(packT(text), style: TextStyle(color: p.text, fontSize: 12)),
        selected: value,
        onSelected: changed,
        backgroundColor: p.surface,
        selectedColor: p.accent.withValues(alpha: 0.2),
        side: BorderSide(color: value ? p.accent : p.cardBorder),
        visualDensity: VisualDensity.compact,
      );

  static String _g(num? v) {
    if (v == null) return '';
    final s = v == v.roundToDouble() ? '${v.round()}' : '$v';
    return L10n.decimalComma ? s.replaceAll('.', ',') : s;
  }

  Widget _wrap(List<Widget> children) => Padding(
      padding: const EdgeInsets.only(top: 6),
      child: Wrap(spacing: 12, runSpacing: 8, crossAxisAlignment: WrapCrossAlignment.center, children: children));

  List<Widget> _form() {
    final q = desk.query;
    Widget number(String key, String label, num? start, void Function(double?) set, {double width = 60}) =>
        _field(key, packT(label), _g(start), (v) {
          set(ssNum(v));
          _typed();
        }, width: width, enter: desk.search);
    return [
      _wrap([
        _drop('preset', packT('ss_presets'), _preset, {for (final k in kBdPresets.keys) k: packT('bd_preset_$k')}, (v) {
          _preset = v;
          desk.use(BdQuery.fromJson(kBdPresets[v]));
        }),
        _field('text', packT('bd_text'), q.text, (v) {
          q.text = v.trim();
          _typed();
        }, width: 190, enter: desk.search),
        TextButton(
            key: const ValueKey('bd_reset'),
            onPressed: () {
              _preset = null;
              desk.use(BdQuery());
            },
            child: Text(packT('ss_reset'))),
        FilledButton(
            key: const ValueKey('bd_load'),
            onPressed: desk.shelf == null ? null : desk.loadClicked,
            child: Text(desk.loadLabel)),
      ]),
      _wrap([
        number('min_games', 'bd_min_games', q.minGames, (v) => q.minGames = v?.toInt()),
        number('max_price', 'bd_max_price', q.maxPrice, (v) => q.maxPrice = v),
        number('max_per', 'bd_max_per', q.maxPerGame, (v) => q.maxPerGame = v),
        number('min_discount', 'ss_discount_min', q.minDiscount, (v) => q.minDiscount = v?.toInt()),
        number('min_reviews', 'ss_reviews_min', q.minReviews, (v) => q.minReviews = v?.toInt()),
        number('min_votes', 'ss_votes_min', q.minVotes, (v) => q.minVotes = v?.toInt(), width: 76),
      ]),
      _wrap([
        _drop('owned', packT('bd_owned'), q.owned, {for (final k in kBdOwned) k: packT('bd_owned_$k')}, (v) {
          q.owned = v;
          desk.search();
        }),
        _drop('kind', '${packT('ss_col_kind')}:', q.kind,
            {for (final k in kBdKinds) k: packT(k == 'any' ? 'ss_tri_any' : 'bd_kind_$k')}, (v) {
          q.kind = v;
          desk.search();
        }),
        _check('adult', 'bd_adult', q.adult, (v) {
          q.adult = v;
          desk.search();
        }),
        TextButton.icon(
          key: const ValueKey('bd_options'),
          onPressed: () => setState(() => _options = !_options),
          icon: Icon(_options ? Icons.expand_less_rounded : Icons.expand_more_rounded, size: 18),
          label: Text(packT('ss_options')),
        ),
      ]),
      if (_options) ..._optionRows(),
    ];
  }

  /// Options of the pack list and of the cart, all in config.json.
  List<Widget> _optionRows() {
    Widget number(String key, String label, {double width = 76}) => _field(key, packT(label), _g(desk.options[key]! as num), (v) {
          final n = ssNum(v);
          if (n != null) desk.set(key, n);
        }, width: width);
    Widget check(String key, String label) => _check(key, label, desk.on(key), (v) => desk.set(key, v));
    Widget choice(String key, String label, Map<String, String> names) => _drop(
        key, packT(label), '${desk.options[key]}', {for (final e in names.entries) e.key: packT(e.value)}, (v) => desk.set(key, v));
    return [
      _wrap([
        check('bundles_auto', 'bd_opt_auto'),
        number('bundles_cache_hours', 'bd_opt_hours'),
        number('bundles_full_days', 'bd_opt_full'),
        number('bundles_pause_ms', 'bd_opt_pause'),
        number('bundles_limit', 'ss_opt_limit', width: 84),
        choice('bundles_double', 'ss_opt_double',
            const {'store': 'ss_dbl_store', 'content': 'bd_dbl_content', 'mark': 'bd_dbl_mark', 'steamdb': 'ss_dbl_steamdb'}),
      ]),
      _wrap([
        check('cart_confirm', 'cart_opt_confirm'),
        number('cart_warn_total', 'cart_opt_warn'),
        check('cart_unmark', 'cart_opt_unmark'),
        number('cart_max_items', 'cart_opt_max'),
        number('cart_batch', 'cart_opt_batch'),
        number('cart_pause_ms', 'cart_opt_pause'),
        choice('cart_open', 'cart_opt_open', {for (final k in kCartOpen) k: 'cart_open_$k'}),
      ]),
    ];
  }

  // -- the list --------------------------------------------------------------------------------
  Widget _cell(String column, Widget child) {
    final box = Padding(
      padding: const EdgeInsets.symmetric(horizontal: 5),
      child: Align(
          alignment: column == 'name' || column == 'kind' ? Alignment.centerLeft : Alignment.centerRight, child: child),
    );
    return column == 'name' ? Expanded(child: box) : SizedBox(width: _widths[column], child: box);
  }

  Widget _text(String text, Color color, {bool head = false}) => Text(text,
      maxLines: 1,
      overflow: TextOverflow.ellipsis,
      style: TextStyle(color: color, fontSize: head ? 12 : 12.5, fontWeight: head ? FontWeight.w700 : null));

  Widget _table() {
    final rows = desk.visible;
    final q = desk.query;
    final least = _widths.values.fold(_nameWidth + CartBox.width + 16, (s, w) => s + w);
    return LayoutBuilder(
      builder: (context, box) => Scrollbar(
        controller: _across,
        child: SingleChildScrollView(
          controller: _across,
          scrollDirection: Axis.horizontal,
          child: SizedBox(
            width: math.max(box.maxWidth, least),
            child: Column(children: [
              Container(
                height: 30,
                decoration: BoxDecoration(border: Border(bottom: BorderSide(color: p.cardBorder))),
                child: Row(children: [
                  const SizedBox(width: CartBox.width),
                  for (final c in kBdColumns)
                    _cell(
                      c,
                      InkWell(
                        key: ValueKey('bd_head_$c'),
                        onTap: c == 'kind' ? null : () => desk.sortBy(c),
                        child: _text(packT(_heads[c] ?? 'bd_col_$c') + (q.sort == c ? (q.desc ? ' ▾' : ' ▴') : ''), p.muted, head: true),
                      ),
                    ),
                ]),
              ),
              Expanded(
                child: ListView.builder(
                  key: const ValueKey('bd_results'),
                  itemCount: rows.length,
                  itemExtent: 28,
                  itemBuilder: (context, i) {
                    final h = rows[i];
                    final color = desk.marks.has(h.pack.key) ? p.success : p.text;
                    return ColoredBox(
                      color: i.isOdd ? p.card.withValues(alpha: 0.35) : Colors.transparent,
                      child: Row(children: [
                        // beside the rest: a double click on the row would hold back every click on the box
                        CartBox(palette: p, desk: desk, index: i, markAt: (n) => CartMark.pack(rows[n].pack)),
                        Expanded(
                          child: GestureDetector(
                            behavior: HitTestBehavior.opaque,
                            onDoubleTap: () => _do('${desk.options['bundles_double']}', h.pack),
                            onSecondaryTapDown: (d) => unawaited(_menu(d.globalPosition, h.pack)),
                            onLongPressStart: (d) => unawaited(_menu(d.globalPosition, h.pack)),
                            child: Row(children: [for (final c in kBdColumns) _cell(c, _text(packCell(h, c), color))]),
                          ),
                        ),
                      ]),
                    );
                  },
                ),
              ),
            ]),
          ),
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) => ListenableBuilder(
        listenable: desk,
        builder: (context, _) => LayoutBuilder(
          builder: (context, room) => Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            ConstrainedBox(
              // the list keeps at least 160 px, however small the window is
              constraints: BoxConstraints(maxHeight: math.max(0, room.maxHeight - 200)),
              child: SingleChildScrollView(
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Text(packT('bd_hint'), style: TextStyle(color: p.accent, fontSize: 11.5)),
                  ..._form(),
                ]),
              ),
            ),
            const SizedBox(height: 6),
            Text(desk.status,
                key: const ValueKey('bd_status'), maxLines: 2, style: TextStyle(color: p.accent, fontSize: 11.5)),
            const SizedBox(height: 4),
            Expanded(
              child: Container(
                decoration: BoxDecoration(
                    color: p.card, borderRadius: BorderRadius.circular(p.cardRadius * 0.6), border: Border.all(color: p.cardBorder)),
                child: _table(),
              ),
            ),
          ]),
        ),
      );
}
