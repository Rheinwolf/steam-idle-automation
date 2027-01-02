@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Checkbox
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.FilterChip
import androidx.compose.material3.ListItemDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.SegmentedListItem
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.BuyList
import io.github.rheinwolf.steamidle.remote.core.BuyRound
import io.github.rheinwolf.steamidle.remote.core.BuySet
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.joined
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)
private fun price(cents: Int?, currency: String) = if (cents == null) "?" else money(cents / 100.0, currency)
private fun pieces(n: Int?) = if (n == null) "?" else number(n)

/** What the PC said about the sets, as long as the page is open. */
private class Sets(private val m: AppModel, private val key: String) {
    var page by mutableStateOf<BuyList?>(null); private set
    var items by mutableStateOf<List<BuySet>>(emptyList()); private set
    /** counts what was started here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    /** every set that was on the screen once, for the sum of the ticked ones */
    val seen = HashMap<String, BuySet>()
    /** the words, the goal and the order of a question */
    private var asked: Pair<String, Pair<String, String>>? = null
    private var shown: Pair<String, Pair<String, String>>? = null
    private var opened = false

    suspend fun load(words: String, offset: Int = 0): BuyList? {
        val wish = words to (m.buyGoal to m.buyOrder)
        asked = wish
        val same = shown == wish
        val got = m.buy(words, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50, key, !opened) ?: return null
        if (asked != wish) return null // something else is wanted by now
        opened = true
        if (shown?.second?.first != m.buyGoal) seen.clear() // those numbers were for another goal
        shown = wish
        got.items.forEach { seen[it.key] = it }
        items = joined(if (same) items else emptyList(), got.items, offset, got.rows) { it.key }
        page = got
        return got
    }

    /** see [BuyList.whole] */
    val whole get() = page?.whole(shown?.first.orEmpty(), items)

    suspend fun more() { val wish = shown ?: return; if (wish == asked && items.size < (page?.rows ?: 0)) load(wish.first, items.size) }
    suspend fun tell(what: String, keys: List<String>? = null) { if (m.buyDo(what, keys) != null) round++ }
}

/** Asks when the page opens or wants something else, and again and again while the PC reads. */
@Composable
private fun asking(m: AppModel, words: String = "", key: String = ""): Sets {
    val sets = remember(m.openId, key) { Sets(m, key) }
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(sets, words, sets.round, m.buyOn, m.basketBusy, m.basketAt, m.buyGoal, m.buyOrder) {
        if (m.buyOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            if (words.isNotEmpty()) delay(250) // still typing
            val pulse = Pulse()
            while (true) {
                val p = pulse.next { sets.load(words) }
                val quick = p == null || p.busy || m.basketBusy
                if (!quick && !p!!.round.alive && !pulse.follows) break
                pulse.rest(if (!quick) 30_000 else if (m.reach == Reach.Cloudflare) 6000 else 2000) // the background needs a minute for a set
            }
        }
    }
    return sets
}

/** How far the PC is, and what went wrong. */
private fun RowsScope.state(p: BuyList) {
    if (p.wait > 0) note(t("buy_waiting", number(p.wait)))
    else if (p.busy) note(if (p.total > 0) t("buy_reading", number(p.done), number(p.total)) else t("buy_loading"))
    else if (p.error.isNotEmpty()) note(t("buy_err_${p.error}"), warn = true)
}

/** How far the background is with the whole list, and why prices are still missing. */
private fun roundText(r: BuyRound): String? {
    if (r.total == 0 || r.state == "never" || r.state.isEmpty()) return null // nothing to say, or an older PC
    return listOfNotNull(
        t("buy_all_done", number(r.done), number(r.total)),
        if (r.failed > 0) t("buy_all_failed", number(r.failed)) else null,
        when (r.state) {
            "run" -> if (r.open > 0) t("buy_all_run", shortTime(r.left / 60.0).removeSuffix(".")) else t("buy_all_renew")
            "wait" -> when (r.why) {
                "limit" -> if (r.until > 0) t("buy_all_limit", clock(r.until)) else null
                "busy" -> t("buy_all_busy"); "failed" -> t("buy_all_trouble"); "login", "offline" -> t("buy_err_${r.why}"); else -> null
            }
            "off" -> t("buy_all_off"); "rest" -> t("buy_all_rest", t("buy_prices")); else -> null
        },
    ).joinToString(" ")
}

/** v4.0.1: the way to the next Steam level, what the whole list would bring, and what comes for nothing. */
private fun gainLines(p: BuyList): List<String> {
    val g = p.gain ?: return emptyList(); val s = p.steam
    return listOfNotNull(
        if (s == null) null else if (s.cents == null) t("buy_gain_next_open", number(s.next), number(s.left), number(s.badges))
        else t("buy_gain_next", number(s.next), number(s.left), number(s.badges), price(s.cents, p.currency)),
        if (g.sets == 0) null else listOfNotNull(
            // a part of the prices is not the price
            t("buy_gain_all", number(g.sets), number(g.xp), if (g.open == 0) price(g.cents, p.currency) else if (g.cents > 0) price(g.cents, p.currency) + " + ?" else "?"),
            if (s != null && s.reaches > s.level) t("buy_gain_reach", number(s.reaches)) else null,
            if (g.open > 0) t("buy_gain_open", number(g.open)) else null,
            if (g.short > 0) t("buy_gain_short", number(g.short)) else null,
        ).joinToString(" "),
        if (g.made > 0) t("buy_gain_made", number(g.made), number(g.madeXp)) else null,
        if (g.cards == 0) null else listOfNotNull(
            t("buy_gain_drops", number(g.cards), number(g.games)), if (g.full > 0) t("buy_gain_full", number(g.full), number(g.fullXp)) else null,
        ).joinToString(" "),
    )
}

/** What the list is for and what comes first. Only this phone sees it so, the options of the PC stay as they are. */
@Composable
private fun Views(m: AppModel, p: BuyList) {
    @Composable fun line(keys: List<String>, chosen: String, name: (String) -> String, pick: (String) -> Unit) =
        Row(Modifier.horizontalScroll(rememberScrollState()).then(side), Arrangement.spacedBy(8.dp)) { for (key in keys) FilterChip(key == chosen, { pick(key) }, { Text(name(key)) }) }
    line(BuyList.GOALS, m.buyGoal.ifEmpty { p.goal }, { t("buy_goal_$it") }) { m.viewBuy(goal = it) }
    line(BuyList.ORDERS, m.buyOrder.ifEmpty { p.order }, { t("buy_order_$it") }) { m.viewBuy(order = it) }
}

/** The basket: ticked sets, one set, or the PC's suggestion. Once a page is open, the next one. */
private fun RowsScope.basket(m: AppModel, p: BuyList, keys: List<String>?, some: Boolean, go: (String) -> Boolean) {
    val b = m.basket
    if (b != null && m.basketAt > 0) {
        row(t("buy_next", number(m.basketAt + 1), number(b.pages.size)), icon = R.drawable.ic_shopping_cart) { m.openBasket(go) }
        row(t("cancel"), end = 0) { m.dropBasket() }
    } else if (some && !p.busy && !m.basketBusy) row(t("buy_cart"), icon = R.drawable.ic_shopping_cart) { m.fillBasket(keys) }
}

/** Says what would be in it, before anything opens. */
@Composable
private fun Sure(m: AppModel, go: (String) -> Boolean) {
    val b = m.basket ?: return
    if (m.basketAt > 0) return
    AlertDialog(
        onDismissRequest = { m.dropBasket() }, title = { Text(t("buy_title")) },
        text = {
            Column(Modifier.verticalScroll(rememberScrollState()), Arrangement.spacedBy(12.dp)) {
                Text(t("buy_confirm", number(b.pieces), number(b.sets), price(b.cents, b.currency)))
                if (b.pages.size > 1) Text(t("buy_pages", number(b.pages.size)))
                Text(t("buy_note"), style = MaterialTheme.typography.bodySmall)
            }
        },
        confirmButton = { TextButton({ m.openBasket(go) }, shapes = ButtonDefaults.shapes()) { Text(t("buy_yes")) } },
        dismissButton = { TextButton({ m.dropBasket() }, shapes = ButtonDefaults.shapes()) { Text(t("cancel")) } },
    )
}

/** Every set with missing cards, and what the PC would buy (v3.2.7). */
@Composable
fun BuyPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    var words by rememberSaveable { mutableStateOf("") }
    var ticked by rememberSaveable { mutableStateOf(emptyList<String>()) }
    val sets = asking(m, words); val p = sets.page
    val scope = rememberCoroutineScope(); val context = LocalContext.current
    val go: (String) -> Boolean = { context.go(it) }
    val whole = sets.whole
    LaunchedEffect(whole) { if (whole != null) ticked = ticked.filter { it in whole } }
    LaunchedEffect(m.basketThrough) { if (m.basketThrough.isNotEmpty()) { ticked = ticked - m.basketThrough.toSet(); m.basketThrough = emptyList() } }
    Sure(m, go)
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
        item { Column(side.padding(bottom = 12.dp)) { Search(words, t("fc_search")) { words = it } } }
        if (p != null && p.goal.isNotEmpty()) item { Column(Modifier.padding(bottom = 12.dp)) { Views(m, p) } }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note(t("buy_loading"))
                state(p)
                roundText(p.round)?.let { note(it) }
                val mine = ticked.map { sets.seen[it] }
                if (mine.isNotEmpty()) note(t("buy_picked", number(mine.size), pieces(mine.sum { it?.need }), price(mine.sum { it?.cents }, p.currency)))
                else if (p.sets > 0) note(t("buy_sum", number(p.sets), number(p.suggest.sets), pieces(p.suggest.pieces), price(p.suggest.cents, p.currency)))
                else if (!p.busy && p.error.isEmpty()) note(t(if (p.at == 0L) "buy_never" else if (!p.library) "buy_library" else "buy_none"))
                gainLines(p).let { all -> if (all.isNotEmpty()) free { all.forEach { Note(it) } } }
                if (p.steam != null && m.levelOn) row(t("sl_title"), icon = R.drawable.ic_trophy) { open(Page.Level) }
                if (!m.mayBuy || p.error == "login") return@Rows
                basket(m, p, ticked.ifEmpty { null }, p.sets > 0, go)
                if (p.busy || m.basketBusy || p.round.alive) row(t("stop"), icon = R.drawable.ic_stop, end = 0) { m.dropBasket(); scope.launch { sets.tell("stop") } }
                if (!p.busy && !m.basketBusy) {
                    if (p.sets > 0) row(t("buy_prices"), icon = R.drawable.ic_search, end = 0) { scope.launch { sets.tell("prices", ticked.ifEmpty { null }) } }
                    row(t("buy_load"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { sets.tell("load") } }
                }
            }
        }
        if (p != null) itemsIndexed(sets.items, key = { _, r -> r.key }) { i, r ->
            SetRow(r, p, i, sets.items.size, if (m.mayBuy) r.key in ticked else null, { on -> ticked = if (on) ticked + r.key else ticked - r.key }) { open(Page.BuyOne(r.key, r.name)) }
            if (i >= sets.items.size - 5) LaunchedEffect(sets.items.size) { sets.more() }
        }
        item { Column(side.padding(top = 12.dp), Arrangement.spacedBy(8.dp)) { Note(t("buy_hint")); if (p != null && p.goal.isNotEmpty()) Note(t("buy_goal_hint")); Note(t("buy_note")) } }
    }
}

/** null as soon as one of them is unknown. */
private fun List<BuySet?>.sum(of: (BuySet?) -> Int?): Int? = fold(0 as Int?) { all, x -> of(x)?.let { all?.plus(it) } }

private fun stateOf(r: BuySet, round: BuyRound) = when {
    r.opened > 0 && !r.current -> t("buy_state_opened", day(r.opened))
    r.cents == null -> t(if (r.failed) "buy_state_failed" else if (round.alive) "buy_state_soon" else "buy_state_new")
    r.nowhere > 0 && (r.current || r.at > 0) -> t("buy_state_short", number(r.nowhere))
    !r.current -> if (r.at > 0) t("buy_state_from", day(r.at)) else t("buy_state_new")
    else -> t("buy_state_ready")
}

@Composable
private fun SetRow(r: BuySet, p: BuyList, index: Int, count: Int, ticked: Boolean?, tick: (Boolean) -> Unit, open: () -> Unit) = SegmentedListItem(
    onClick = open, shapes = ListItemDefaults.segmentedShapes(index, count), modifier = side, colors = ListItemDefaults.segmentedColors(containerColor = MaterialTheme.colorScheme.surfaceContainer),
    leadingContent = { if (ticked == null) Art(small(r.appid), r.name, Modifier.width(80.dp).height(38.dp).clip(MaterialTheme.shapes.medium)) else Checkbox(ticked, tick) },
    supportingContent = { Text(listOfNotNull("${r.have} / ${r.total}", r.hours?.let(::shortTime), if (r.foil) t("buy_foil") else null, if (r.xp > 0) "+${number(r.xp)} XP" else null, stateOf(r, p.round)).joinToString(" · ")) },
    trailingContent = {
        Column(horizontalAlignment = Alignment.End) {
            Text(price(r.cents, p.currency), style = MaterialTheme.typography.titleMedium)
            Text("${pieces(r.need)} ×", style = MaterialTheme.typography.bodyMedium)
        }
    },
) { Text(r.name, style = MaterialTheme.typography.titleMedium, maxLines = 2, overflow = TextOverflow.Ellipsis) }

/** The cards of one set: how many there are and how many are missing. */
@Composable
fun BuyOnePage(m: AppModel, key: String, padding: PaddingValues, open: (Page) -> Unit) {
    val sets = asking(m, key = key); val p = sets.page; val r = p?.set
    val scope = rememberCoroutineScope(); val context = LocalContext.current
    val go: (String) -> Boolean = { context.go(it) }
    Sure(m, go)
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item {
            Rows {
                if (p == null) return@Rows note(t("buy_loading"))
                state(p)
                if (r == null) return@Rows note(t("buy_none"))
                free {
                    Fact(t("buy_level"), "${r.level} → ${r.target}")
                    Fact(t("buy_col_need"), pieces(r.need))
                    Fact(t("buy_col_cost"), price(r.cents, p.currency))
                    if (r.xp > 0) Fact("XP", "+${number(r.xp)}")
                    Note(stateOf(r, p.round))
                }
                if (m.mayBuy) {
                    basket(m, p, listOf(key), true, go)
                    if (p.busy || m.basketBusy) row(t("stop"), icon = R.drawable.ic_stop, end = 0) { m.dropBasket(); scope.launch { sets.tell("stop") } }
                    else row(t("buy_prices"), icon = R.drawable.ic_search, end = 0) { scope.launch { sets.tell("prices", listOf(key)) } }
                }
                row(r.name, icon = R.drawable.ic_library_books) { open(Page.GameInfo(r.appid, r.name)) }
            }
        }
        if (p != null && p.cards.isNotEmpty()) item {
            Rows {
                p.cards.forEach { c ->
                    free {
                        Fact(c.name, if (c.need > 0) "${number(c.need)} ×" else "✓")
                        Note(listOfNotNull("${t("buy_col_owned")}: ${number(c.owned)}", if (c.gone) t("buy_gone") else c.cents?.takeIf { c.need > 0 }?.let { price(it, p.currency) }).joinToString(" · "), warn = c.gone)
                    }
                }
            }
        }
        item { Note(t("buy_note"), modifier = side) }
    }
}
