import 'package:flutter/material.dart';

import 'accounts_card.dart' show accT;
import 'core/inventory.dart';
import 'core/l10n.dart';
import 'core/market.dart';
import 'core/market_desk.dart';
import 'core/store_search_texts.dart';
import 'core/unlock_pacing.dart';
import 'theme.dart';
import 'unlock_pacing_card.dart' show paceT;

const _views = ['items', 'games', 'sold'];
const _columnTexts = {
  'name': 'mk_col_name',
  'game': 'mk_col_game',
  'kind': 'mk_col_kind',
  'count': 'mk_col_count',
  'price': 'mk_col_price',
  'order': 'mk_col_order',
  'net': 'mk_col_net',
  'total': 'inv_col_total',
  'gems': 'mk_col_gems',
  'state': 'mk_col_state',
};
const _widths = <String, double>{
  'game': 130, 'kind': 105, 'count': 62, 'price': 92, 'order': 92, 'net': 88, 'total': 92, 'gems': 70, 'state': 112, //
};
const _dropFirst = ['kind', 'gems', 'order', 'price', 'game', 'state', 'total']; // when the window is narrow

/// The Inventory page (v4.3.6): every Steam inventory as one list, filters, protection and a bulk sale.
/// What may be sold is decided in [InventoryDesk]; nothing is sent before the person has said yes to the exact list.
class InventoryView extends StatefulWidget {
  const InventoryView({
    super.key,
    required this.palette,
    required this.desk,
    required this.options,
    required this.onOption,
    required this.openUrl,
    required this.openMarket,
    required this.toLogin,
    required this.export,
    required this.tell,
  });

  final AppPalette palette;
  final InventoryDesk? desk; // null without a login
  final Map<String, Object> Function() options;
  final void Function(String key, Object value) onOption;
  final void Function(String url) openUrl;
  final void Function(String tab) openMarket;
  final VoidCallback toLogin;
  final void Function(List<List<String>> rows, List<String> heads) export;
  final void Function(String text) tell;

  @override
  State<InventoryView> createState() => _InventoryViewState();
}

class _InventoryViewState extends State<InventoryView> {
  String _view = 'items';
  String _search = '';
  String _sort = '';
  bool _down = false;
  bool? _panel; // null: as the width allows
  bool _advanced = false;
  bool _asking = false;
  int _resets = 0; // text boxes start again with the new value
  final Set<String> _items = {};
  final Set<String> _games = {};
  (String, DateTime)? _lastTap;

  AppPalette get p => widget.palette;
  Map<String, Object> get _own => inventoryOptions(widget.options());
  InventoryFilter get _filter => InventoryFilter.from(widget.options()['inventory_filter']);

  @override
  void initState() {
    super.initState();
    _attach();
  }

  @override
  void didUpdateWidget(InventoryView old) {
    super.didUpdateWidget(old);
    if (identical(old.desk, widget.desk)) return;
    if (old.desk?.changed == _changed) old.desk?.changed = () {};
    _items.clear();
    _games.clear();
    _attach();
  }

  @override
  void dispose() {
    // a running sale goes on; the page shows it again when it is opened the next time
    if (widget.desk?.changed == _changed) widget.desk?.changed = () {};
    super.dispose();
  }

  void _attach() {
    final desk = widget.desk;
    if (desk == null) return;
    desk.changed = _changed;
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (!mounted || !identical(desk, widget.desk)) return;
      if (!desk.loaded && desk.busy.isEmpty && !desk.problem && _own['inventory_autoload'] == true) {
        desk.load();
      } else {
        _changed();
      }
    });
  }

  void _changed() {
    if (!mounted) return;
    setState(() {});
    final desk = widget.desk;
    if (desk == null || desk.busy.isNotEmpty || desk.careful || _asking) return;
    if (_view == 'sold') _readSales();
    final plan = desk.takePlan();
    if (plan is MarketPlan) _confirmSale(desk, plan);
    // new prices for own listings: the market window was closed before their list was ready
    if (plan is MarketPricePlan) _confirmPrices(desk, plan);
  }

  Future<void> _readSales() async {
    await widget.desk?.readSales();
    if (mounted) setState(() {});
  }

  void _setView(String name) {
    setState(() {
      _view = name;
      _sort = '';
    });
    if (name == 'sold') _readSales();
  }

  void _put(String key, Object value) {
    widget.onOption(key, cleanInventoryOption(key, value));
    setState(() {});
  }

  void _filterBy(String key, Object value) => _put('inventory_filter', {..._filter.toMap(), key: value});

  // -- what is shown and meant -------------------------------------------------------------------
  int? _net(MarketItem i) => i.marketable ? widget.desk?.netOf(i) : null;
  int? _total(MarketItem i) {
    final net = _net(i);
    return net == null ? null : net * i.count;
  }

  String _kind(MarketItem i) => i.kind == 'other' && i.type.isNotEmpty ? i.type : marketT('mk_kind_${i.kind}');
  String _state(MarketItem i) {
    final text = marketT('inv_state_${widget.desk!.state(i)}');
    return i.note.isEmpty ? text : '$text · ${i.note}';
  }

  /// Exactly what the person sees: filter and search box both count.
  List<MarketItem> _visible() {
    final rows = widget.desk?.shown(_filter) ?? const <MarketItem>[];
    if (_search.isEmpty) return rows;
    return [for (final i in rows) if ('${i.name} ${i.game} ${i.type}'.toLowerCase().contains(_search)) i];
  }

  List<MarketItem> _chosen() => [
        for (final i in _visible())
          if (_view == 'items' && _items.contains(i.key) || _view == 'games' && _games.contains(i.game)) i
      ];

  List<MarketItem> _picked() {
    final rows = _chosen();
    if (rows.isEmpty) widget.tell(marketT('mk_select_first'));
    return rows;
  }

  List<MarketItem> _sorted(List<MarketItem> rows) {
    if (_sort.isEmpty) return rows;
    final Comparable<Object> Function(MarketItem) key = switch (_sort) {
      'count' => (i) => i.count,
      'price' => (i) => widget.desk?.priceOf(i)?.lowest ?? -1,
      'order' => (i) => widget.desk?.highestOrder(i.marketKey) ?? -1,
      'net' => (i) => _net(i) ?? -1,
      'total' => (i) => _total(i) ?? -1,
      'gems' => (i) => widget.desk?.gemsOf(i) ?? -1,
      'game' => (i) => i.game.toLowerCase(),
      'kind' => (i) => _kind(i).toLowerCase(),
      'state' => _state,
      _ => (i) => i.name.toLowerCase(),
    };
    final keyed = [for (final i in rows) (key(i), i)]..sort((a, b) => a.$1.compareTo(b.$1));
    final out = [for (final x in keyed) x.$2];
    return _down ? out.reversed.toList() : out;
  }

  // -- work --------------------------------------------------------------------------------------
  Future<bool> _ask(String title, String head, {String rows = '', String? yes}) async {
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        backgroundColor: p.surface,
        title: Text(title, style: TextStyle(color: p.text)),
        content: SizedBox(
          width: 640,
          child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(head, style: TextStyle(color: p.text, fontSize: 13, height: 1.35)),
            if (rows.isNotEmpty) ...[
              const SizedBox(height: 10),
              Flexible(
                child: SingleChildScrollView(
                    child: SelectableText(rows, style: TextStyle(color: p.muted, fontSize: 12, height: 1.45))),
              ),
            ],
          ]),
        ),
        actions: [
          TextButton(
              key: const ValueKey('inv_no'),
              onPressed: () => Navigator.of(ctx).pop(false),
              child: Text(tr('Schließen'))),
          if (yes != null)
            TextButton(
                key: const ValueKey('inv_yes'),
                onPressed: () => Navigator.of(ctx).pop(true),
                child: Text(yes, style: TextStyle(color: p.success))),
        ],
      ),
    );
    return ok == true && mounted;
  }

  Future<void> _prepare(List<MarketItem> rows, {bool toOrders = false}) async {
    final desk = widget.desk!;
    if (rows.isEmpty) return widget.tell(marketT('inv_nothing'));
    if (widget.options()['market_sell_enabled'] != true) {
      final yes = await _ask(marketT('mk_plan_title'), marketT('inv_allow_ask'), yes: marketT('mk_opt_sell_enabled'));
      if (!yes) return;
      _put('market_sell_enabled', true);
    }
    toOrders ? desk.prepareOrders(rows) : desk.prepare(rows); // _changed shows the finished plan
  }

  /// At once to whoever pays the most, instead of waiting for a buyer.
  void _sellOrder() {
    final rows = _picked();
    if (rows.isNotEmpty) _prepare(rows, toOrders: true);
  }

  void _sellAll() {
    if (_view == 'sold') _setView('items');
    _prepare(widget.desk!.forSale(_visible()));
  }

  void _sellSome() {
    // chosen by hand: the kinds of "sell everything" do not matter, protection and limits still do
    final rows = _picked();
    if (rows.isNotEmpty) _prepare(rows);
  }

  Future<void> _confirmSale(InventoryDesk desk, MarketPlan plan) async {
    final (head, rows) = desk.preview(plan);
    _asking = true;
    final yes = await _ask(marketT('mk_plan_title'), head,
        rows: rows, yes: plan.lines.isEmpty ? null : marketT('mk_plan_yes'));
    _asking = false;
    if (yes && plan.lines.isNotEmpty && identical(desk, widget.desk)) _send(() => desk.sell(plan, confirmed: true));
  }

  Future<void> _confirmPrices(InventoryDesk desk, MarketPricePlan plan) async {
    final (head, rows) = desk.previewPrices(plan);
    _asking = true;
    final yes = await _ask(marketT('mk_price_title'), head,
        rows: rows, yes: plan.lines.isEmpty ? null : marketT('mk_price_yes'));
    _asking = false;
    if (yes && plan.lines.isNotEmpty && identical(desk, widget.desk)) _send(() => desk.reprice(plan, confirmed: true));
  }

  void _send(bool Function() work) {
    try {
      work();
    } on MarketNotAllowed catch (e) {
      widget.tell(switch (e.why) {
        'busy' => accT('acc_busy'),
        'wallet' => marketT('mk_no_wallet'),
        'market_destroy_enabled' => marketT('mk_destroy_off'),
        _ => marketT('mk_sell_off'),
      });
    }
  }

  void _protect(List<MarketItem> rows) {
    if (rows.isEmpty) return;
    _put('inventory_protect', toggledProtection(_own['inventory_protect']! as List<String>, rows));
  }

  Future<void> _grind() async {
    final desk = widget.desk!;
    final rows = _picked();
    if (rows.isEmpty) return;
    if (widget.options()['market_destroy_enabled'] != true) {
      setState(() => _panel = _advanced = true);
      return widget.tell(marketT('mk_destroy_off'));
    }
    if (rows.any((i) => i.gemType.$1 != 0 && desk.gemsOf(i) == null)) {
      desk.loadGems(rows); // first the values, then the person can decide
      return;
    }
    final plan = desk.gemPlan(rows);
    if (plan.isEmpty) return widget.tell(marketT('mk_plan_empty'));
    final head = marketT('mk_ask_grind', {
      'n': plan.fold<int>(0, (s, x) => s + x.$2.length),
      'gems': plan.fold<int>(0, (s, x) => s + x.$2.length * x.$3),
    });
    final text = [for (final (i, a, g) in plan) '${a.length} × ${i.name} (${i.game}): $g'].join('\n');
    if (await _ask(marketT('mk_gems'), head, rows: text, yes: marketT('mk_grind')) && identical(desk, widget.desk)) {
      _send(() => desk.toGems(plan, confirmed: true));
    }
  }

  void _activate(MarketItem i) {
    switch (_own['inventory_double']) {
      case 'protect':
        _protect([i]);
      case 'sell':
        if (widget.desk!.busy.isEmpty) _prepare([i]);
      default:
        if (i.hashName.isNotEmpty) widget.openUrl(marketUrl(i.marketKey));
    }
  }

  void _never(int appid) {
    final never = marketAppIds(widget.options()['market_exclude'])..add(appid);
    _put('market_exclude', never.join(', '));
  }

  Future<void> _menu(MarketItem i, Offset at) async {
    final size = MediaQuery.sizeOf(context);
    final what = await showMenu<String>(
      context: context,
      color: p.surface,
      position: RelativeRect.fromLTRB(at.dx, at.dy, size.width - at.dx, size.height - at.dy),
      items: [
        for (final key in ['mk_open_market', 'mk_orders', 'mk_sell', 'mk_sell_order', 'inv_protect', if (i.gameAppid > 0) 'inv_never_game'])
          PopupMenuItem(
              value: key,
              enabled: !const {'mk_orders', 'mk_sell', 'mk_sell_order'}.contains(key) || widget.desk!.busy.isEmpty,
              child: Text(marketT(key), style: TextStyle(color: p.text, fontSize: 12.5))),
      ],
    );
    if (!mounted) return;
    switch (what) {
      case 'mk_open_market':
        if (i.hashName.isNotEmpty) widget.openUrl(marketUrl(i.marketKey));
      case 'mk_orders':
        widget.desk!.loadOrders([i]);
      case 'mk_sell':
        _prepare([i]);
      case 'mk_sell_order':
        _prepare([i], toOrders: true);
      case 'inv_protect':
        _protect([i]);
      case 'inv_never_game':
        _never(i.gameAppid);
    }
  }

  void _export() {
    final desk = widget.desk!;
    final rows = _sorted(_visible());
    widget.export([
      for (final i in rows)
        [
          i.name, i.game, _kind(i), '${i.count}', desk.money(desk.priceOf(i)?.lowest), //
          desk.money(desk.highestOrder(i.marketKey)), desk.money(_net(i)),
          desk.money(_total(i)), '${desk.gemsOf(i) ?? ''}', _state(i),
        ]
    ], [
      for (final c in kInventoryColumns) marketT(_columnTexts[c]!)
    ]);
  }

  // -- lists -------------------------------------------------------------------------------------
  Widget _table({
    required List<(String, String, double)> columns, // id, title, width (0 = the rest)
    required int count,
    required List<(String, Color?)> Function(int row) cells,
    required String Function(int row) id,
    bool Function(int row)? chosen,
    void Function(int row)? onTap,
    void Function(int row, Offset at)? onMenu,
    bool sortable = false,
  }) {
    Widget cell(int c, Widget child) => columns[c].$3 == 0
        ? Expanded(child: child)
        : SizedBox(width: columns[c].$3, child: Padding(padding: const EdgeInsetsDirectional.only(start: 8), child: child));
    bool right(int c) => const {'count', 'price', 'order', 'net', 'total', 'gems'}.contains(columns[c].$1);
    return Column(children: [
      Padding(
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
        child: Row(children: [
          for (var c = 0; c < columns.length; c++)
            cell(
              c,
              InkWell(
                key: ValueKey('inv_head_${columns[c].$1}'),
                onTap: !sortable
                    ? null
                    : () => setState(() {
                          _down = _sort == columns[c].$1 ? !_down : right(c);
                          _sort = columns[c].$1;
                        }),
                child: Text(
                  '${columns[c].$2}${sortable && _sort == columns[c].$1 ? (_down ? ' ▾' : ' ▴') : ''}',
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                  textAlign: right(c) ? TextAlign.end : TextAlign.start,
                  style: TextStyle(color: p.muted, fontSize: 11.5, fontWeight: FontWeight.w700),
                ),
              ),
            ),
        ]),
      ),
      Divider(height: 1, color: p.cardBorder),
      Expanded(
        child: ListView.builder(
          itemCount: count,
          itemExtent: 32,
          itemBuilder: (_, row) {
            final texts = cells(row);
            final on = chosen?.call(row) ?? false;
            return InkWell(
              key: ValueKey('inv_row_${id(row)}'),
              onTap: onTap == null ? null : () => onTap(row),
              onSecondaryTapUp: onMenu == null ? null : (d) => onMenu(row, d.globalPosition),
              child: Container(
                color: on ? p.accent.withValues(alpha: 0.16) : null,
                padding: const EdgeInsets.symmetric(horizontal: 10),
                child: Row(children: [
                  for (var c = 0; c < columns.length; c++)
                    cell(
                      c,
                      Text(texts[c].$1,
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          textAlign: right(c) ? TextAlign.end : TextAlign.start,
                          style: TextStyle(color: texts[c].$2 ?? (c == 0 ? p.text : p.muted), fontSize: 12.5)),
                    ),
                ]),
              ),
            );
          },
        ),
      ),
    ]);
  }

  Widget _itemsList(List<MarketItem> shown, double width) {
    final desk = widget.desk!;
    final columns = [...(_own['inventory_columns']! as List).cast<String>()];
    for (final c in _dropFirst) {
      if (width - columns.fold<double>(20, (s, x) => s + (_widths[x] ?? 0)) >= 170) break;
      columns.remove(c);
    }
    final rows = _sorted(shown);
    return _table(
      columns: [for (final c in columns) (c, marketT(_columnTexts[c]!), _widths[c] ?? 0)],
      count: rows.length,
      sortable: true,
      id: (n) => rows[n].key,
      chosen: (n) => _items.contains(rows[n].key),
      onTap: (n) {
        final key = rows[n].key;
        final now = DateTime.now();
        final last = _lastTap;
        _lastTap = (key, now);
        setState(() => _items.remove(key) || _items.add(key));
        if (last != null && last.$1 == key && now.difference(last.$2).inMilliseconds < 400) {
          _lastTap = null;
          _activate(rows[n]);
        }
      },
      onMenu: (n, at) => _menu(rows[n], at),
      cells: (n) {
        final i = rows[n];
        final state = desk.state(i);
        return [
          for (final c in columns)
            switch (c) {
              'name' => (i.name, null),
              'game' => (i.game, null),
              'kind' => (_kind(i), null),
              'count' => ('${i.count}', null),
              'price' => (desk.money(desk.priceOf(i)?.lowest), null),
              'order' => (desk.money(desk.highestOrder(i.marketKey)), null),
              'net' => (desk.money(_net(i)), null),
              'total' => (desk.money(_total(i)), p.text),
              'gems' => ('${desk.gemsOf(i) ?? '–'}', null),
              _ => (_state(i), state == 'protected' ? p.warning : (state == 'sellable' ? p.success : null)),
            }
        ];
      },
    );
  }

  Widget _gamesList(List<MarketItem> shown) {
    final desk = widget.desk!;
    final rows = InventoryTotals.byGame(shown, desk.netOf);
    return _table(
      columns: [
        ('name', marketT('mk_col_game'), 0),
        ('count', marketT('mk_col_count'), 80),
        ('net', marketT('inv_card_sellable'), 100),
        ('total', marketT('inv_card_value'), 140),
        ('state', '', 160),
      ],
      count: rows.length,
      id: (n) => 'game_${rows[n].name}',
      chosen: (n) => _games.contains(rows[n].name),
      onTap: (n) {
        final name = rows[n].name;
        final now = DateTime.now();
        final last = _lastTap;
        _lastTap = ('game $name', now);
        if (last != null && last.$1 == 'game $name' && now.difference(last.$2).inMilliseconds < 400) {
          _filterBy('game', name);
          _setView('items');
          return;
        }
        setState(() => _games.remove(name) || _games.add(name));
      },
      cells: (n) => [
        (rows[n].name, null),
        ('${rows[n].pieces}', null),
        ('${rows[n].sellable}', null),
        (desk.money(rows[n].value), p.text),
        (rows[n].unpriced > 0 ? marketT('inv_unpriced', {'n': rows[n].unpriced}) : '', null),
      ],
    );
  }

  Widget _soldList() {
    final rows = widget.desk!.sales;
    String money(Map<dynamic, dynamic> e, String key) =>
        moneyText(marketInt(e[key], 0), marketInt(e['currency'], 0), comma: L10n.decimalComma);
    return _table(
      columns: [
        ('name', marketT('mk_col_name'), 0),
        ('time', marketT('inv_col_time'), 140),
        ('price', marketT('mk_col_ask'), 120),
        ('net', marketT('mk_col_net'), 120),
      ],
      count: rows.length,
      id: (n) => 'sold_$n',
      onTap: (n) => widget.openUrl(marketUrl('${rows[n]['hash_name']}')),
      cells: (n) => [
        ('${rows[n]['name'] ?? ''}', null),
        (inventoryWhen(rows[n]), null),
        (money(rows[n], 'price'), null),
        (money(rows[n], 'net'), p.text),
      ],
    );
  }

  // -- panel -------------------------------------------------------------------------------------
  TextStyle get _small => TextStyle(color: p.text, fontSize: 12.5);
  String _numberText(num v) => UnlockPacing.formatNumber(v).replaceAll('.', L10n.decimalSeparator);

  Widget _choice<T>(String key, String label, T value, Map<T, String> choices, void Function(T) set) => Padding(
        padding: const EdgeInsets.only(bottom: 8),
        child: DropdownButtonFormField<T>(
          key: ValueKey('$key|$value|${choices.length}'),
          initialValue: choices.containsKey(value) ? value : choices.keys.first,
          isExpanded: true,
          dropdownColor: p.surface,
          style: _small,
          decoration: InputDecoration(isDense: true, labelText: label),
          items: [
            for (final e in choices.entries)
              DropdownMenuItem(value: e.key, child: Text(e.value, overflow: TextOverflow.ellipsis)),
          ],
          onChanged: (v) => set(v as T),
        ),
      );

  Widget _check(String key, String label, bool value, void Function(bool) set) => CheckboxListTile(
        key: ValueKey(key),
        dense: true,
        visualDensity: VisualDensity.compact,
        contentPadding: EdgeInsets.zero,
        controlAffinity: ListTileControlAffinity.leading,
        title: Text(label, style: _small),
        value: value,
        onChanged: (v) => set(v == true),
      );

  Widget _field(String key, String label, Object value, void Function(Object) set) => Padding(
        padding: const EdgeInsets.only(bottom: 8),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(label, style: TextStyle(color: p.muted, fontSize: 11.5)),
          TextFormField(
            key: ValueKey('$key#$_resets'),
            initialValue: value is num ? _numberText(value) : '$value',
            style: _small,
            decoration: const InputDecoration(isDense: true),
            onChanged: (v) {
              if (value is! num) return set(v);
              final n = double.tryParse(v.trim().replaceAll(',', '.'));
              if (n != null) set(n);
            },
          ),
        ]),
      );

  Widget _ticks(String key, String label, List<String> all, List<String> on, String Function(String) text,
          Object Function(List<String>) pack) =>
      Padding(
        padding: const EdgeInsets.only(bottom: 8),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(label, style: TextStyle(color: p.muted, fontSize: 11.5)),
          const SizedBox(height: 4),
          Wrap(spacing: 5, runSpacing: 4, children: [
            for (final x in all)
              FilterChip(
                key: ValueKey('${key}_$x'),
                visualDensity: VisualDensity.compact,
                label: Text(text(x), style: const TextStyle(fontSize: 11)),
                selected: on.contains(x),
                onSelected: (v) => _put(key, pack([for (final y in all) if (y == x ? v : on.contains(y)) y])),
              ),
          ]),
        ]),
      );

  String _label(String key) {
    final label = marketT(inventoryOptionKey(key));
    final standard = (kInventoryDefaults[key] ?? kMarketDefaults[key])!;
    if (key == 'market_strategy') return paceT('pace_rec', {'label': label, 'value': marketT('mk_strategy_$standard')});
    return standard is num ? paceT('pace_rec', {'label': label, 'value': _numberText(standard)}) : label;
  }

  Widget _option(String key, String kind) {
    final value = cleanInventoryOption(key, widget.options()[key] ?? (kInventoryDefaults[key] ?? kMarketDefaults[key])!);
    return switch (kind) {
      'check' => _check(key, _label(key), value == true, (v) => _put(key, v)),
      'choice' => _choice<String>(
          key,
          _label(key),
          '$value',
          {
            if (key == 'market_strategy')
              for (final s in kMarketStrategies) s: marketT('mk_strategy_$s')
            else
              for (final s in kInventoryDouble) s: marketT('inv_double_$s')
          },
          (v) => _put(key, v)),
      'kinds' => _ticks(key, _label(key), kMarketKinds, '$value'.split(','), (k) => marketT('mk_kind_$k'),
          (on) => on.join(',')),
      'columns' => _ticks(key, _label(key), kInventoryColumns.sublist(1), (value as List).cast<String>(),
          (c) => marketT(_columnTexts[c]!), (on) => on),
      _ => _field(key, _label(key), value, (v) => _put(key, v)),
    };
  }

  Widget _sidePanel(double width) {
    final wanted = _filter;
    final games = {for (final i in widget.desk?.items ?? const <MarketItem>[]) i.game}.toList()
      ..sort((a, b) => a.toLowerCase().compareTo(b.toLowerCase()));
    Widget head(String text) => Padding(
        padding: const EdgeInsets.only(top: 6, bottom: 8),
        child: Text(text, style: TextStyle(color: p.text, fontSize: 13, fontWeight: FontWeight.w800)));
    return Container(
      width: width,
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
          color: p.card, borderRadius: BorderRadius.circular(p.cardRadius), border: Border.all(color: p.cardBorder)),
      child: Material(
        type: MaterialType.transparency,
        child: ListView(key: const ValueKey('inv_panel'), children: [
          _choice<String>('inv_f_game', marketT('mk_col_game'), wanted.game, {
            '': marketT('inv_all_games'),
            for (final g in games) if (g.isNotEmpty) g: g,
            if (wanted.game.isNotEmpty) wanted.game: wanted.game,
          }, (v) => _filterBy('game', v)),
          _choice<String>('inv_f_kind', marketT('mk_col_kind'), wanted.kind, {
            '': marketT('inv_all_kinds'),
            for (final k in kMarketKinds) k: marketT('mk_kind_$k'),
          }, (v) => _filterBy('kind', v)),
          _choice<String>('inv_f_state', marketT('mk_col_state'), wanted.state,
              {for (final s in kInventoryStates) s: marketT('inv_state_$s')}, (v) => _filterBy('state', v)),
          _field('inv_f_low', marketT('inv_low'), wanted.low, (v) => _filterBy('low', v)),
          _field('inv_f_high', marketT('inv_high'), wanted.high, (v) => _filterBy('high', v)),
          _check('inv_f_twice', marketT('inv_twice'), wanted.twice, (v) => _filterBy('twice', v)),
          OutlinedButton(
              key: const ValueKey('inv_reset'),
              onPressed: () {
                _resets++;
                _put('inventory_filter', const <String, Object>{});
              },
              child: Text(marketT('inv_reset'), style: const TextStyle(fontSize: 12))),
          const SizedBox(height: 8),
          head(marketT('inv_rules')),
          Text(marketT('inv_rules_hint'), style: TextStyle(color: p.muted, fontSize: 11.5, height: 1.35)),
          const SizedBox(height: 6),
          for (final (key, kind) in kInventorySellOptions) _option(key, kind),
          Align(
            alignment: AlignmentDirectional.centerStart,
            child: TextButton.icon(
              key: const ValueKey('inv_advanced'),
              onPressed: () => setState(() => _advanced = !_advanced),
              icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, size: 18),
              label: Text(paceT('pace_advanced')),
            ),
          ),
          if (_advanced)
            for (final (key, kind) in kInventoryMoreOptions) _option(key, kind),
        ]),
      ),
    );
  }

  // -- the page ----------------------------------------------------------------------------------
  Widget _card(String title, String value, [String note = '']) => Expanded(
        child: Container(
          padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 9),
          decoration: BoxDecoration(
              color: p.card,
              borderRadius: BorderRadius.circular(p.cardRadius * 0.75),
              border: Border.all(color: p.cardBorder)),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(title, maxLines: 1, overflow: TextOverflow.ellipsis, style: TextStyle(color: p.muted, fontSize: 11.5)),
            Text(value,
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
                style: TextStyle(color: p.text, fontSize: 18, fontWeight: FontWeight.w800)),
            Text(note, maxLines: 1, overflow: TextOverflow.ellipsis, style: TextStyle(color: p.muted, fontSize: 11)),
          ]),
        ),
      );

  Widget _button(String key, VoidCallback fn, {bool main = false, bool always = false}) {
    final off = widget.desk == null || !always && widget.desk!.busy.isNotEmpty;
    final label = Text(marketT(key), style: const TextStyle(fontSize: 12));
    return main
        ? FilledButton(key: ValueKey(key), onPressed: off ? null : fn, child: label)
        : OutlinedButton(key: ValueKey(key), onPressed: off ? null : fn, child: label);
  }

  @override
  Widget build(BuildContext context) => LayoutBuilder(builder: (context, box) {
        final desk = widget.desk;
        final shown = _visible();
        final sums = InventoryTotals.of(shown, (i) => _net(i));
        final wide = box.maxWidth >= 820;
        final open = _panel ?? wide;
        final low = box.maxHeight < 600;
        final value = shown.isEmpty || desk == null ? '–' : desk.money(sums.value);
        final status = [
          if (desk != null) _view == 'sold' && desk.busy.isEmpty ? desk.salesText() : desk.status,
          if (desk != null && desk.busy.isNotEmpty) desk.progress(),
        ].where((x) => x.isNotEmpty).join(' · ');
        final page = Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Wrap(spacing: 8, runSpacing: 6, crossAxisAlignment: WrapCrossAlignment.center, children: [
            Text(marketT('mk_tab_items'), style: TextStyle(color: p.text, fontSize: 15, fontWeight: FontWeight.w800)),
            for (final tab in ['badges', 'listings'])
              _button('mk_tab_$tab', () => widget.openMarket(tab), always: true),
            OutlinedButton(
                key: const ValueKey('inv_export'),
                onPressed: desk == null || desk.items.isEmpty ? null : _export,
                child: Text(tr(kSsDe['ss_export']!), style: const TextStyle(fontSize: 12))),
            IconButton(
                key: const ValueKey('inv_filter'),
                tooltip: marketT('inv_rules'),
                isSelected: open,
                onPressed: () => setState(() => _panel = !open),
                icon: Icon(Icons.tune_rounded, size: 20, color: open ? p.accent : p.muted)),
          ]),
          if (!low) ...[
            const SizedBox(height: 4),
            Text(marketT('inv_hint'), style: TextStyle(color: p.muted, fontSize: 11.5, height: 1.35)),
          ],
          if (desk == null) ...[
            const SizedBox(height: 12),
            Text(marketT('inv_need_login'), style: TextStyle(color: p.text, fontSize: 13)),
            const SizedBox(height: 8),
            FilledButton(
                key: const ValueKey('inv_to_login'), onPressed: widget.toLogin, child: Text(marketT('inv_to_login'))),
          ] else ...[
            const SizedBox(height: 8),
            if (low)
              Text(
                  '${marketT('inv_card_shown')}: ${sums.pieces} · ${marketT('inv_card_sellable')}: ${sums.sellable}'
                  ' · ${marketT('inv_card_value')}: $value',
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                  style: TextStyle(color: p.text, fontSize: 12.5, fontWeight: FontWeight.w700))
            else
              Row(children: [
                _card(marketT('inv_card_shown'), '${sums.pieces}'),
                const SizedBox(width: 8),
                _card(marketT('inv_card_sellable'), '${sums.sellable}'),
                const SizedBox(width: 8),
                _card(marketT('inv_card_value'), value,
                    sums.unpriced > 0 ? marketT('inv_unpriced', {'n': sums.unpriced}) : ''),
              ]),
            const SizedBox(height: 8),
            Row(children: [
              Flexible(
                child: Wrap(spacing: 6, runSpacing: 4, children: [
                  for (final v in _views)
                    ChoiceChip(
                      key: ValueKey('inv_view_$v'),
                      label: Text(marketT('inv_view_$v'), style: const TextStyle(fontSize: 12)),
                      selected: _view == v,
                      onSelected: (_) => _setView(v),
                    ),
                ]),
              ),
              const SizedBox(width: 10),
              SizedBox(
                width: 200,
                child: TextField(
                  key: const ValueKey('inv_search'),
                  style: _small,
                  decoration: InputDecoration(isDense: true, prefixIcon: Icon(Icons.search, size: 18, color: p.muted)),
                  onChanged: (v) => setState(() => _search = v.trim().toLowerCase()),
                ),
              ),
            ]),
            const SizedBox(height: 6),
            Expanded(
              child: Material(
                type: MaterialType.transparency,
                child: LayoutBuilder(
                  builder: (_, inner) => switch (_view) {
                    'games' => _gamesList(shown),
                    'sold' => _soldList(),
                    _ => _itemsList(shown, inner.maxWidth),
                  },
                ),
              ),
            ),
            if (status.isNotEmpty)
              Padding(
                padding: const EdgeInsets.symmetric(vertical: 5),
                child: Text(status,
                    key: const ValueKey('inv_status'),
                    maxLines: 3,
                    overflow: TextOverflow.ellipsis,
                    style: TextStyle(color: desk.problem ? p.danger : p.muted, fontSize: 11.5, height: 1.35)),
              ),
            ConstrainedBox(
              constraints: BoxConstraints(maxHeight: low ? 84 : 140), // small window: the rest scrolls
              child: SingleChildScrollView(
                child: Wrap(spacing: 6, runSpacing: 5, children: [
                  _button('mk_load', desk.load),
                  _button('mk_prices', () {
                    final chosen = _chosen();
                    desk.loadPrices(chosen.isNotEmpty ? chosen : (shown.isNotEmpty ? shown : desk.items));
                  }),
                  _button('inv_sell_all', _sellAll, main: true),
                  _button('inv_sell_some', _sellSome),
                  _button('mk_sell_order', _sellOrder),
                  _button('inv_protect', () => _protect(_picked()), always: true),
                  _button('mk_grind', _grind),
                  TextButton(
                      key: const ValueKey('inv_stop'),
                      onPressed: desk.busy.isEmpty ? null : desk.stop,
                      child: Text(marketT('mk_stop'))),
                ]),
              ),
            ),
          ],
        ]);
        return Padding(
          padding: const EdgeInsets.fromLTRB(16, 12, 16, 12),
          child: Row(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            if (wide || !open) Expanded(child: page),
            if (wide && open) const SizedBox(width: 12),
            if (open && wide) _sidePanel(290),
            if (open && !wide)
              Expanded(
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  TextButton.icon(
                      key: const ValueKey('inv_back'),
                      onPressed: () => setState(() => _panel = false),
                      icon: const Icon(Icons.arrow_back_rounded, size: 18),
                      label: Text(marketT('mk_tab_items'))),
                  Expanded(child: _sidePanel(double.infinity)),
                ]),
              ),
          ]),
        );
      });
}
