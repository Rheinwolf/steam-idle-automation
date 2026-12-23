import 'dart:async';

import 'package:flutter/material.dart';

import 'accounts_card.dart' show accT;
import 'core/inventory.dart';
import 'core/l10n.dart';
import 'core/market.dart';
import 'core/market_desk.dart';
import 'core/trade_stock.dart';
import 'core/unlock_pacing.dart';
import 'theme.dart';
import 'unlock_pacing_card.dart' show paceT;

const _tabs = ['items', 'badges', 'boosters', 'listings', 'options'];
const _links = {'mk_open_market', 'mk_trade_open', 'mk_trade_matcher'}; // only open the browser, always possible

/// Inventory, badges and market (v4.0.4). What may be sent is decided in [MarketDesk].
class MarketDialog extends StatefulWidget {
  const MarketDialog({
    super.key,
    required this.palette,
    required this.desk,
    required this.options,
    required this.onOption,
    required this.openUrl,
    this.tab = 'items',
  });

  final AppPalette palette;
  final MarketDesk desk;
  final Map<String, Object> Function() options;
  final void Function(String key, Object value) onOption;
  final void Function(String url) openUrl;
  final String tab;

  @override
  State<MarketDialog> createState() => _MarketDialogState();
}

class _MarketDialogState extends State<MarketDialog> {
  late String _tab = widget.tab;
  void Function() _before = () {}; // the Inventory page watches the same desk
  String _search = '';
  bool _advanced = false;
  final Set<String> _items = {};
  final Set<String> _listings = {};
  final Set<int> _boosters = {};
  String? _badge;
  String _hint = ''; // why a button did nothing

  MarketDesk get desk => widget.desk;
  AppPalette get p => widget.palette;

  @override
  void initState() {
    super.initState();
    _before = desk.changed;
    desk.changed = _refresh;
    final lent = desk;
    if (lent is InventoryDesk) lent.careful = true; // here the careful rules of this window count
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (_tab != 'items') {
        _setTab(_tab);
      } else if (!desk.young('items')) {
        desk.load();
      }
    });
  }

  @override
  void dispose() {
    desk.changed = _before;
    final lent = desk;
    if (lent is InventoryDesk) {
      lent.careful = false; // its work goes on and is shown on the Inventory page
      scheduleMicrotask(_before);
    } else {
      lent.stop();
    }
    super.dispose();
  }

  void _refresh() {
    if (!mounted) return;
    setState(() {});
    if (desk.busy.isNotEmpty) return;
    final plan = desk.takePlan();
    if (plan is MarketPlan) _confirmSale(plan);
    if (plan is MarketPricePlan) _confirmPrices(plan);
  }

  void _setTab(String name) {
    setState(() {
      _tab = name;
      _hint = '';
    });
    if (name == 'badges' && !desk.young('badges')) desk.loadBadges();
    if (name == 'boosters' && !desk.young('boosters')) desk.loadBoosters();
    if (name == 'listings' && !desk.young('listings')) desk.loadListings();
  }

  List<MarketItem> get _chosen => [for (final i in desk.items) if (_items.contains(i.key)) i];

  bool _tell(String key) {
    setState(() => _hint = marketT(key));
    return false;
  }

  bool _switchedOn(String key, String text) {
    if (widget.options()[key] == true) return true;
    setState(() => _tab = 'options');
    return _tell(text);
  }

  bool _picked(Iterable<Object> rows) => rows.isNotEmpty || _tell('mk_select_first');

  void _browse(Iterable<String> names) {
    for (final n in names.where((n) => n.isNotEmpty).toSet().take(5)) {
      widget.openUrl(marketUrl(n));
    }
  }

  // -- sending -----------------------------------------------------------------------------------
  void _send(bool Function() work) {
    try {
      work();
    } on MarketNotAllowed catch (e) {
      if (e.why == 'busy') {
        setState(() => _hint = accT('acc_busy'));
      } else {
        _tell(switch (e.why) {
          'wallet' => 'mk_no_wallet',
          'market_destroy_enabled' => 'mk_destroy_off',
          _ => 'mk_sell_off',
        });
      }
    }
  }

  /// The exact list before anything is sent. Without [yes] there is nothing to say yes to.
  Future<bool> _ask(String title, String head, {String rows = '', String? yes}) async {
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        backgroundColor: p.surface,
        title: Text(title, style: TextStyle(color: p.text)),
        content: SizedBox(
          width: 620,
          child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(head, style: TextStyle(color: p.text, fontSize: 13, height: 1.35)),
            if (rows.isNotEmpty) ...[
              const SizedBox(height: 10),
              ConstrainedBox(
                constraints: const BoxConstraints(maxHeight: 320),
                child: SingleChildScrollView(
                    child: SelectableText(rows, style: TextStyle(color: p.muted, fontSize: 12, height: 1.45))),
              ),
            ],
          ]),
        ),
        actions: [
          TextButton(
              key: const ValueKey('mk_no'),
              onPressed: () => Navigator.of(ctx).pop(false),
              child: Text(tr('Schließen'))),
          if (yes != null)
            TextButton(
                key: const ValueKey('mk_yes'),
                onPressed: () => Navigator.of(ctx).pop(true),
                child: Text(yes, style: TextStyle(color: p.success))),
        ],
      ),
    );
    return ok == true && mounted;
  }

  void _sell() {
    if (_switchedOn('market_sell_enabled', 'mk_sell_off') && _picked(_chosen)) {
      desk.prepare(_chosen); // _refresh shows the finished plan
    }
  }

  Future<void> _confirmSale(MarketPlan plan) async {
    final (head, rows) = desk.preview(plan);
    final any = plan.lines.isNotEmpty;
    if (await _ask(marketT('mk_plan_title'), head, rows: rows, yes: any ? marketT('mk_plan_yes') : null)) {
      _send(() => desk.sell(plan, confirmed: true));
    }
  }

  void _sellOrder() {
    if (_switchedOn('market_sell_enabled', 'mk_sell_off') && _picked(_chosen)) desk.prepareOrders(_chosen);
  }

  List<MarketListing> get _chosenListings => [for (final x in desk.listings) if (_listings.contains(x.id)) x];

  void _reprice() {
    if (_switchedOn('market_sell_enabled', 'mk_sell_off') && _picked(_chosenListings)) {
      desk.prepareReprice(_chosenListings);
    }
  }

  Future<void> _confirmPrices(MarketPricePlan plan) async {
    final (head, rows) = desk.previewPrices(plan);
    final yes = plan.lines.isEmpty ? null : marketT('mk_price_yes');
    if (await _ask(marketT('mk_price_title'), head, rows: rows, yes: yes)) {
      _send(() => desk.reprice(plan, confirmed: true));
    }
  }

  Future<void> _unpack() async {
    if (!_switchedOn('market_destroy_enabled', 'mk_destroy_off') || !_picked(_chosen)) return;
    final plan = desk.unpackPlan(_chosen);
    if (plan.isEmpty) {
      _tell('mk_plan_empty');
      return;
    }
    final head = marketT('mk_ask_unpack', {'n': plan.fold<int>(0, (s, x) => s + x.$2.length)});
    final rows = [for (final (i, a) in plan) '${a.length} × ${i.name} (${i.game})'].join('\n');
    if (await _ask(_title('mk_unpack'), head, rows: rows, yes: marketT('mk_unpack'))) {
      _send(() => desk.unpack(plan, confirmed: true));
    }
  }

  String _title(String key) => marketT(key).replaceAll(RegExp(r'[ …]+$'), '');

  List<MarketBooster> get _chosenBoosters => [for (final b in desk.boosters) if (_boosters.contains(b.appid)) b];

  Future<void> _create() async {
    if (!_switchedOn('market_destroy_enabled', 'mk_destroy_off') || !_picked(_chosenBoosters)) return;
    final (take, head, rows) = desk.boosterPreview(_chosenBoosters);
    final yes = take.isEmpty ? null : marketT('mk_create');
    if (await _ask(_title('mk_create'), head, rows: rows, yes: yes)) {
      _send(() => desk.createBoosters(take, confirmed: true));
    }
  }

  Future<void> _grind() async {
    if (!_switchedOn('market_destroy_enabled', 'mk_destroy_off') || !_picked(_chosen)) return;
    final plan = desk.gemPlan(_chosen);
    if (plan.isEmpty) {
      _tell('mk_plan_empty');
      return;
    }
    final head = marketT('mk_ask_grind', {
      'n': plan.fold<int>(0, (s, x) => s + x.$2.length),
      'gems': plan.fold<int>(0, (s, x) => s + x.$2.length * x.$3),
    });
    final rows = [for (final (i, a, g) in plan) '${a.length} × ${i.name} (${i.game}): $g'].join('\n');
    if (await _ask(marketT('mk_gems'), head, rows: rows, yes: marketT('mk_grind'))) {
      _send(() => desk.toGems(plan, confirmed: true));
    }
  }

  MarketBadge? get _chosenBadge => desk.badges.where((b) => b.key == _badge).firstOrNull;

  Future<void> _craft() async {
    final b = _chosenBadge;
    if (!_switchedOn('market_destroy_enabled', 'mk_destroy_off') || !_picked([if (b != null && b.ready) b])) return;
    if (await _ask(marketT('mk_title'), marketT('mk_ask_craft', {'name': b!.name}), yes: marketT('mk_craft'))) {
      _send(() => desk.craft(b, confirmed: true));
    }
  }

  Future<void> _cancel() async {
    final rows = _chosenListings;
    if (!_picked(rows)) return;
    if (await _ask(marketT('mk_title'), marketT('mk_ask_cancel', {'n': rows.length}), yes: marketT('mk_cancel'))) {
      _send(() => desk.cancel(rows, confirmed: true));
    }
  }

  // -- pages -------------------------------------------------------------------------------------
  Widget _buttons(List<(String, VoidCallback)> buttons) => ConstrainedBox(
      constraints: const BoxConstraints(maxHeight: 92), // small window: the rest scrolls
      child: SingleChildScrollView(child: _buttonRows(buttons)));

  Widget _buttonRows(List<(String, VoidCallback)> buttons) => Wrap(spacing: 6, runSpacing: 4, children: [
        for (final (key, fn) in buttons)
          OutlinedButton(
            key: ValueKey(key),
            onPressed: desk.busy.isNotEmpty && !_links.contains(key) ? null : fn,
            child: Text(marketT(key), style: const TextStyle(fontSize: 12)),
          ),
      ]);

  Widget _row({
    required String id,
    required String title,
    required String subtitle,
    required String side,
    Color? sideColor,
    required bool chosen,
    required VoidCallback onTap,
  }) =>
      ListTile(
        key: ValueKey('mk_row_$id'),
        dense: true,
        visualDensity: VisualDensity.compact,
        selected: chosen,
        selectedTileColor: p.accent.withValues(alpha: 0.14),
        leading: Icon(chosen ? Icons.check_box_rounded : Icons.check_box_outline_blank_rounded,
            size: 18, color: chosen ? p.accent : p.muted),
        title: Text(title, style: TextStyle(color: p.text, fontSize: 12.5)),
        subtitle: Text(subtitle, style: TextStyle(color: p.muted, fontSize: 11)),
        trailing: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 250),
          child: Text(side,
              textAlign: TextAlign.end, style: TextStyle(color: sideColor ?? p.text, fontSize: 11.5, height: 1.35)),
        ),
        onTap: onTap,
      );

  bool _shown(String a, String b) => _search.isEmpty || '$a $b'.toLowerCase().contains(_search);

  Widget _itemsPage() {
    final rows = [for (final i in desk.items) if (_shown(i.name, i.game)) i];
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Expanded(
        child: ListView.builder(
          itemCount: rows.length,
          itemBuilder: (_, n) {
            final i = rows[n];
            final gems = desk.gemsOf(i);
            final better = desk.betterText(i);
            final order = desk.highestOrder(i.marketKey);
            return _row(
              id: i.key,
              title: '${i.count} × ${i.name}',
              subtitle: [i.game, marketT('mk_kind_${i.kind}'), if (i.note.isNotEmpty) i.note].join(' · '),
              side: [
                if (i.marketable) '${desk.money(desk.priceOf(i)?.lowest)} → ${desk.money(desk.netOf(i))}',
                if (order != null) '${marketT('mk_col_order')}: ${desk.money(order)}',
                [if (gems != null) '${marketT('mk_col_gems')}: $gems', if (better.isNotEmpty) i.marketable ? '${marketT('mk_col_better')}: $better' : better].join(' · '),
              ].where((x) => x.isNotEmpty).join('\n'),
              sideColor: i.marketable ? null : p.muted,
              chosen: _items.contains(i.key),
              onTap: () => setState(() => _items.remove(i.key) || _items.add(i.key)),
            );
          },
        ),
      ),
      Text('${marketT('mk_col_price')} → ${marketT('mk_col_net')}', style: TextStyle(color: p.muted, fontSize: 11)),
      const SizedBox(height: 6),
      _buttons([
        ('mk_load', desk.load),
        ('mk_prices', () => desk.loadPrices(_chosen.isEmpty ? desk.items : _chosen)),
        ('mk_orders', () => desk.loadOrders(_chosen.isEmpty ? desk.items : _chosen)),
        ('mk_gems', () => desk.loadGems(_chosen.isEmpty ? desk.items : _chosen)),
        ('mk_suggest', () => setState(() => _items
          ..clear()
          ..addAll(desk.suggested().map((i) => i.key)))),
        ('mk_sell', _sell),
        ('mk_sell_order', _sellOrder),
        ('mk_unpack', _unpack),
        ('mk_grind', _grind),
        ('mk_open_market', () => _browse(_chosen.map((i) => i.marketKey))),
      ]),
    ]);
  }

  /// Market price and, once read, the stock of the exchange bot.
  String _cardFacts(MarketBadge b, MarketSetCard c, bool trade) {
    final bot = trade ? desk.botCardText(b, c) : '';
    final price = desk.money(desk.cardOffer(b, c).$2);
    return bot.isEmpty ? price : '$price; ${marketT('mk_trade_col')}: $bot';
  }

  Widget _badgesPage() {
    final rows = [for (final b in desk.shownBadges()) if (_shown(b.name, '')) b];
    final trade = widget.options()['market_trade_bot'] == true;
    final badge = _chosenBadge;
    final cards = badge == null ? const <MarketSetCard>[] : (desk.sets[badge.key] ?? const <MarketSetCard>[]);
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Expanded(
        child: ListView.builder(
          itemCount: rows.length,
          itemBuilder: (_, n) {
            final b = rows[n];
            final bot = trade ? desk.tradeText(b) : '';
            return _row(
              id: b.key,
              title: b.name,
              subtitle: '${marketT('mk_kind_${b.foil ? 'foil' : 'card'}')} · ${marketT('mk_col_level')} ${b.level}'
                  ' · ${marketT('mk_col_set')} ${b.have} / ${b.total}',
              side: '${desk.badgeState(b)}${bot.isEmpty ? '' : '\n${marketT('mk_trade_col')}: $bot'}',
              sideColor: b.ready || bot.isNotEmpty && desk.tradeComplete(b) ? p.success : (b.missing == 1 ? p.warning : p.muted),
              chosen: b.key == _badge,
              onTap: () => setState(() => _badge = b.key),
            );
          },
        ),
      ),
      if (cards.isNotEmpty)
        ConstrainedBox(
          constraints: const BoxConstraints(maxHeight: 150),
          child: SingleChildScrollView(
            child: Wrap(spacing: 6, runSpacing: 4, children: [
              for (final c in cards)
                ActionChip(
                  key: ValueKey('mk_card_${c.name}'),
                  label: Text(
                      c.owned > 0 ? '${c.owned} × ${c.name}' : '${c.name}: ${_cardFacts(badge!, c, trade)}',
                      style: TextStyle(color: c.owned > 0 ? p.muted : p.text, fontSize: 11.5)),
                  onPressed: () => _browse([desk.cardOffer(badge!, c).$1]),
                ),
            ]),
          ),
        ),
      const SizedBox(height: 6),
      _buttons([
        ('mk_load', desk.loadBadges),
        ('mk_set', () {
          if (_picked([?badge])) desk.loadSet(badge!);
        }),
        ('mk_craft', _craft),
        if (trade) ...[
          ('mk_trade_load', desk.loadTrade),
          ('mk_trade_open', () {
            if (_picked([?badge])) widget.openUrl(tradeGameUrl(badge!.appid));
          }),
          ('mk_trade_matcher', () => widget.openUrl(kTradeMatcherUrl)),
        ],
      ]),
      if (trade && MediaQuery.sizeOf(context).height >= 640) ...[
        const SizedBox(height: 6),
        Text(marketT('mk_trade_hint'), style: TextStyle(color: p.muted, fontSize: 11, height: 1.35)),
      ],
    ]);
  }

  Widget _boostersPage() {
    final rows = [for (final b in desk.boosters) if (_shown(b.name, '')) b];
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Expanded(
        child: ListView.builder(
          itemCount: rows.length,
          itemBuilder: (_, n) {
            final b = rows[n];
            final profit = desk.boosterProfit(b);
            return _row(
              id: '${b.appid}',
              title: b.name,
              subtitle: '${marketT('mk_col_cost')}: ${b.gems} (${desk.money(desk.gemMoney(b.gems))})'
                  ' · ${desk.boosterState(b)}',
              side: '${marketT('mk_col_net')}: ${desk.money(desk.boosterNet(b))}\n'
                  '${marketT('mk_col_profit')}: ${desk.money(profit)}',
              sideColor: profit == null ? p.muted : (profit > 0 ? p.success : p.danger),
              chosen: _boosters.contains(b.appid),
              onTap: () => setState(() => _boosters.remove(b.appid) || _boosters.add(b.appid)),
            );
          },
        ),
      ),
      const SizedBox(height: 6),
      _buttons([
        ('mk_load', desk.loadBoosters),
        ('mk_prices', () => desk.loadBoosterPrices(_chosenBoosters.isEmpty ? desk.boosters : _chosenBoosters)),
        ('mk_create', _create),
        ('mk_open_market', () => _browse(_chosenBoosters.map((b) => b.hashName))),
      ]),
    ]);
  }

  Widget _listingsPage() {
    final rows = [for (final x in desk.listings) if (_shown(x.name, x.game)) x];
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Expanded(
        child: ListView.builder(
          itemCount: rows.length,
          itemBuilder: (_, n) {
            final x = rows[n];
            final offer = desk.listingOffer(x);
            return _row(
              id: x.id,
              title: x.name,
              subtitle: '${x.game} · ${desk.listingState(x)}',
              side: '${marketT('mk_col_ask')}: ${desk.money(x.price)}'
                  '${offer == null ? '' : '\n${marketT('mk_col_price')}: ${desk.money(offer)}'}',
              sideColor: offer == null ? null : (x.price > offer ? p.danger : p.success),
              chosen: _listings.contains(x.id),
              onTap: () => setState(() => _listings.remove(x.id) || _listings.add(x.id)),
            );
          },
        ),
      ),
      const SizedBox(height: 6),
      _buttons([
        ('mk_load', desk.loadListings),
        ('mk_prices', desk.loadListingPrices),
        ('mk_reprice', _reprice),
        ('mk_cancel', _cancel),
        ('mk_open_market', () => _browse(_chosenListings.map((x) => x.hashName))),
      ]),
    ]);
  }

  void _put(String key, Object value) {
    widget.onOption(key, marketOptions({...widget.options(), key: value})[key]!);
    setState(() {});
  }

  String _numberText(num v) => UnlockPacing.formatNumber(v).replaceAll('.', L10n.decimalSeparator);

  String _label(String key) {
    final label = marketT('mk_opt_${key.substring(7)}');
    final value = kMarketDefaults[key]!;
    if (key == 'market_strategy') return paceT('pace_rec', {'label': label, 'value': marketT('mk_strategy_$value')});
    if (key == 'market_trade_filter') {
      return paceT('pace_rec', {'label': label, 'value': marketT('mk_trade_filter_$value')});
    }
    if (value is! num || key == 'market_currency') return label;
    return paceT('pace_rec', {'label': label, 'value': _numberText(value)});
  }

  Widget _option(String key, String kind) {
    final value = widget.options()[key]!;
    final style = TextStyle(color: p.text, fontSize: 12.5);
    final label = Text(_label(key), style: style);
    if (kind == 'check') {
      return CheckboxListTile(
        key: ValueKey(key),
        dense: true,
        contentPadding: EdgeInsets.zero,
        controlAffinity: ListTileControlAffinity.leading,
        title: label,
        value: value == true,
        onChanged: (v) => _put(key, v == true),
      );
    }
    if (kind == 'kinds') {
      final on = '$value'.split(',').toSet();
      return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        label,
        const SizedBox(height: 4),
        Wrap(spacing: 6, runSpacing: 4, children: [
          for (final k in kMarketKinds)
            FilterChip(
              key: ValueKey('mk_kind_$k'),
              label: Text(marketT('mk_kind_$k'), style: const TextStyle(fontSize: 11.5)),
              selected: on.contains(k),
              onSelected: (v) => _put(key, (v ? {...on, k} : on.difference({k})).join(',')),
            ),
        ]),
      ]);
    }
    final words = kMarketChoices[kind];
    if (words != null || kind == 'currency') {
      final choices = <Object, String>{
        if (words != null)
          for (final s in words.$1) s: marketT('${words.$2}$s')
        else
          for (final e in kMarketCurrencies.entries.toList()..sort((a, b) => a.value.compareTo(b.value))) e.key: e.value,
      };
      return DropdownButtonFormField<Object>(
        key: ValueKey(key),
        initialValue: value,
        isExpanded: true,
        dropdownColor: p.surface,
        style: style,
        decoration: InputDecoration(isDense: true, labelText: _label(key)),
        items: [
          for (final e in choices.entries)
            DropdownMenuItem(value: e.key, child: Text(e.value, overflow: TextOverflow.ellipsis)),
        ],
        onChanged: (v) => _put(key, v ?? kMarketDefaults[key]!),
      );
    }
    final field = TextFormField(
      key: ValueKey(key),
      initialValue: value is num ? _numberText(value) : '$value',
      style: style,
      decoration: const InputDecoration(isDense: true),
      onChanged: (v) {
        if (kind == 'text') return _put(key, v);
        final n = double.tryParse(v.trim().replaceAll(',', '.'));
        if (n != null) _put(key, n);
      },
    );
    return Row(children: [
      SizedBox(width: kind == 'text' ? 220 : 90, child: field),
      const SizedBox(width: 10),
      Expanded(child: label),
    ]);
  }

  Widget _optionsPage() => ListView(children: [
        for (final (key, kind) in kMarketBasicOptions)
          Padding(padding: const EdgeInsets.only(bottom: 8), child: _option(key, kind)),
        Align(
          alignment: AlignmentDirectional.centerStart,
          child: TextButton.icon(
            key: const ValueKey('mk_advanced'),
            onPressed: () => setState(() => _advanced = !_advanced),
            icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, size: 18),
            label: Text(paceT('pace_advanced')),
          ),
        ),
        if (_advanced)
          for (final (key, kind) in kMarketMoreOptions)
            Padding(padding: const EdgeInsets.only(bottom: 8), child: _option(key, kind)),
      ]);

  /// In a small window the tabs stay in one line that can be pushed sideways.
  Widget _tabBar(bool roomy) {
    final chips = [
      for (final t in _tabs)
        ChoiceChip(
          key: ValueKey('mk_tab_$t'),
          label: Text(marketT('mk_tab_$t'), style: const TextStyle(fontSize: 12)),
          selected: _tab == t,
          onSelected: (_) => _setTab(t),
        ),
    ];
    return roomy
        ? Wrap(spacing: 6, runSpacing: 4, children: chips)
        : SingleChildScrollView(scrollDirection: Axis.horizontal, child: Row(spacing: 6, children: chips));
  }

  @override
  Widget build(BuildContext context) => AlertDialog(
        backgroundColor: p.surface,
        title: Text(marketT('mk_title'), style: TextStyle(color: p.text)),
        content: SizedBox(
          width: 980,
          height: 600,
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            if (MediaQuery.sizeOf(context).height >= 640) ...[
              Text(marketT('mk_hint'), style: TextStyle(color: p.muted, fontSize: 12, height: 1.35)),
              const SizedBox(height: 8),
            ],
            _tabBar(MediaQuery.sizeOf(context).height >= 640),
            if (_tab != 'options')
              TextField(
                key: const ValueKey('mk_search'),
                style: TextStyle(color: p.text, fontSize: 12.5),
                decoration: InputDecoration(isDense: true, prefixIcon: Icon(Icons.search, size: 18, color: p.muted)),
                onChanged: (v) => setState(() => _search = v.trim().toLowerCase()),
              ),
            const SizedBox(height: 6),
            Expanded(
              child: Material(
                type: MaterialType.transparency,
                child: switch (_tab) {
                  'badges' => _badgesPage(),
                  'boosters' => _boostersPage(),
                  'listings' => _listingsPage(),
                  'options' => _optionsPage(),
                  _ => _itemsPage(),
                },
              ),
            ),
            const SizedBox(height: 6),
            Text(_hint.isEmpty ? desk.status : _hint,
                key: const ValueKey('mk_status'),
                maxLines: 3,
                overflow: TextOverflow.ellipsis,
                style: TextStyle(
                    color: _hint.isNotEmpty || desk.problem ? p.danger : p.muted, fontSize: 11.5, height: 1.35)),
          ]),
        ),
        actions: [
          TextButton(
              key: const ValueKey('mk_stop'),
              onPressed: desk.busy.isEmpty ? null : desk.stop,
              child: Text(marketT('mk_stop'))),
          TextButton(onPressed: () => Navigator.of(context).pop(), child: Text(tr('Schließen'))),
        ],
      );
}
