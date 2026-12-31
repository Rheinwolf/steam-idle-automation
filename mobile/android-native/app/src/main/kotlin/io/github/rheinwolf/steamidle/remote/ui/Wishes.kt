package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Checkbox
import androidx.compose.material3.FilterChip
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Surface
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
import androidx.compose.ui.platform.LocalUriHandler
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.Wish
import io.github.rheinwolf.steamidle.remote.core.WishAsk
import io.github.rheinwolf.steamidle.remote.core.WishPage
import io.github.rheinwolf.steamidle.remote.core.WishRow
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)
private fun cash(cents: Long, currency: String) = money(cents / 100.0, currency)

/** The wish in short: "≤ 9,99 € · ≥ 50 %", the same as in the list on the PC. */
fun wishText(w: Wish): String = if (w.mute) t("wp_silent") else listOfNotNull(
    if (w.most > 0) "≤ " + cash(w.most, w.currency) else null, if (w.cut > 0) "≥ ${w.cut} %" else null, if (w.low) t("wp_col_low") else null,
).joinToString(" · ")

/** The lowest price with its story, "" while nobody knows it. */
fun lowText(r: WishRow): String = when {
    r.low <= 0 -> ""
    r.lowEver -> t("wp_low_ever", cash(r.low, r.currency) + if (r.lowAt > 0) " (${day(r.lowAt)})" else "")
    else -> t("wp_low_seen", day(r.lowSince), cash(r.low, r.currency))
}

private fun priceText(r: WishRow) = if (r.free) t("d_kind_free") else r.text.ifEmpty { "–" }

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class WishTable(private val m: AppModel) {
    var page by mutableStateOf<WishPage?>(null); private set
    var items by mutableStateOf<List<WishRow>>(emptyList()); private set
    /** counts what was changed from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: WishAsk? = null
    private var shown: WishAsk? = null

    suspend fun load(ask: WishAsk, offset: Int = 0): WishPage? {
        asked = ask
        val same = shown == ask
        val got = m.wishes(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50) ?: return null
        if (asked != ask) return null // something else is wanted by now
        shown = ask; page = got
        items = (if (offset > 0) items.take(offset) + got.items else got.items + (if (same) items.drop(got.items.size) else emptyList()).take(maxOf(0, got.total - got.items.size))).distinctBy { it.appid }
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun look() { if (m.command("wish_look", quiet = true)) round++ }
    suspend fun set(appid: Int, wish: Wish) { if (m.command("wish_set", wish.body(appid), quiet = true)) round++ }
}

/** The wishlist (v3.3.3): what every game costs today, how cheap it has been, and what it may cost. */
@Composable
fun WishesPage(m: AppModel, padding: PaddingValues) {
    var show by rememberSaveable { mutableStateOf(WishAsk.ALL) }
    var words by rememberSaveable { mutableStateOf("") }
    var one by remember { mutableStateOf<WishRow?>(null) }
    val ask = WishAsk(show, words)
    val table = remember(m.openId) { WishTable(m) }; val p = table.page; val scope = rememberCoroutineScope()
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.wishesOn) {
        if (m.wishesOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            if (ask.words.isNotEmpty()) delay(250) // still typing
            val pulse = Pulse()
            while (pulse.next { table.load(ask) }?.running != false || pulse.follows) pulse.rest(if (m.reach == Reach.Cloudflare) 6000 else 2000)
        }
    }
    one?.let { r -> OneWish(r, p?.currency ?: r.currency, m.can("wish_set"), !m.demo, { one = null }) { w -> one = null; scope.launch { table.set(r.appid, w) } } }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding) {
        item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(words, t("fc_search")) { words = it }
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                    for (key in WishAsk.SHOWS) FilterChip(show == key, { show = key }, {
                        val n = when (key) { WishAsk.SALE -> p?.sale; WishAsk.FITS -> p?.fits; WishAsk.OWN -> p?.own; else -> p?.games }
                        Text(t("wp_show_$key") + if (n == null) "" else " (${number(n)})")
                    })
                }
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note(t("wp_looking"))
                if (p.error.isNotEmpty()) note(t("wp_err_${p.error}"), warn = true)
                if (p.at > 0) note(t("wp_checked", moment(p.at)))
                if (p.running) note(t("wp_looking"))
                else if (m.can("wish_look")) row(t("wp_look"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.look() } }
            }
        }
        itemsIndexed(table.items, key = { _, r -> r.appid }) { i, r ->
            Wished(r) { one = r }
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && p.at > 0) item { Note(t("cl_empty"), modifier = side) }
        item { Note(t("wp_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: the game and its wish on the left, today's price on the right. */
@Composable
private fun Wished(r: WishRow, open: () -> Unit) {
    val c = MaterialTheme.colorScheme; val fits = r.why.isNotEmpty()
    Surface(onClick = open, color = c.surface) {
        Row(side.fillMaxWidth().padding(vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
            Column(Modifier.weight(1f)) {
                Text(r.name, style = MaterialTheme.typography.bodyLarge)
                val wish = wishText(r.wish); val low = if (r.low > 0) "${t("wp_col_low")}: ${cash(r.low, r.currency)}" else ""
                listOf(wish, listOf(low, if (r.cut > 0 && r.until > 0) t("wp_until", moment(r.until)) else "").filter { it.isNotEmpty() }.joinToString(" · ")).forEachIndexed { i, text ->
                    if (text.isNotEmpty()) Text(text, style = MaterialTheme.typography.bodyMedium, color = if (i == 0 && fits) c.primary else c.onSurfaceVariant)
                }
            }
            Column(horizontalAlignment = Alignment.End) {
                Text(priceText(r), style = MaterialTheme.typography.bodyLarge, color = if (fits) c.primary else c.onSurface)
                if (r.cut > 0) Text("−${r.cut} % · ${r.was}", style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
            }
        }
    }
}

/** What may this one game cost? A phone that may only look sees the wish and the way to the store. */
@Composable
private fun OneWish(r: WishRow, currency: String, may: Boolean, store: Boolean, close: () -> Unit, save: (Wish) -> Unit) {
    val now = r.currency.takeIf { r.text.isNotEmpty() && it.isNotEmpty() } ?: currency
    var most by rememberSaveable(r.appid) { mutableStateOf(if (r.wish.most > 0 && r.wish.currency == now) String.format(Texts.locale, "%.2f", r.wish.most / 100.0) else "") }
    var cut by rememberSaveable(r.appid) { mutableStateOf(if (r.wish.cut > 0) "${r.wish.cut}" else "") }
    var low by rememberSaveable(r.appid) { mutableStateOf(r.wish.low) }
    var mute by rememberSaveable(r.appid) { mutableStateOf(r.wish.mute) }
    val cents = Wish.cents(most); val off = Wish.percent(cut); val links = LocalUriHandler.current
    AlertDialog(
        onDismissRequest = close, title = { Text(r.name) },
        text = {
            Column(Modifier.verticalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp)) {
                Text(t("wp_today", priceText(r)) + if (r.cut > 0) " (−${r.cut} %)" else "")
                lowText(r).let { if (it.isNotEmpty()) Note(it) }
                if (may) {
                    OutlinedTextField(most, { most = it }, Modifier.fillMaxWidth(), label = { Text("${t("wp_most")} ($now)") }, singleLine = true, isError = cents == null, keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal))
                    OutlinedTextField(cut, { cut = it }, Modifier.fillMaxWidth(), label = { Text(t("wp_cut")) }, singleLine = true, isError = off == null, keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number))
                    Tick(t("wp_at_low"), low) { low = it }
                    Tick(t("wp_mute"), mute) { mute = it }
                    Note(t("wp_own_hint"))
                    if (!r.wish.empty) TextButton({ save(Wish()) }) { Text(t("wp_clear")) }
                } else if (!r.wish.empty) Text("${t("wp_set")}: ${wishText(r.wish)}")
                if (store) TextButton({ runCatching { links.openUri("https://store.steampowered.com/app/${r.appid}/") } }) { Text(t("d_store")) }
            }
        },
        confirmButton = { if (may) TextButton({ if (cents != null && off != null) save(Wish(cents, now, off, low, mute)) }, enabled = cents != null && off != null) { Text(t("pcset_save")) } },
        dismissButton = { TextButton(close) { Text(t(if (may) "cancel" else "back")) } },
    )
}

@Composable
private fun Tick(text: String, on: Boolean, set: (Boolean) -> Unit) =
    Row(Modifier.fillMaxWidth().heightIn(min = 48.dp).clickable(role = Role.Checkbox) { set(!on) }, Arrangement.spacedBy(12.dp), Alignment.CenterVertically) { Checkbox(on, null); Text(text) }
