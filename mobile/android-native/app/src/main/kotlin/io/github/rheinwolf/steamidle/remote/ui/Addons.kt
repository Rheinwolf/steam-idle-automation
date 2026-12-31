package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.material3.FilterChip
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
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
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.AddonAsk
import io.github.rheinwolf.steamidle.remote.core.AddonPage
import io.github.rheinwolf.steamidle.remote.core.AddonRow
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.joined
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class AddonTable(private val m: AppModel) {
    var page by mutableStateOf<AddonPage?>(null); private set
    var items by mutableStateOf<List<AddonRow>>(emptyList()); private set
    /** the list that is on the screen: until the new one is there, the old lines stay */
    var shown by mutableStateOf<AddonAsk?>(null); private set
    /** counts what was started from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: AddonAsk? = null
    private var opened = false

    suspend fun load(ask: AddonAsk, offset: Int = 0): AddonPage? {
        asked = ask
        val same = shown == ask
        val got = m.addons(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50, !opened) ?: return null
        opened = true
        if (asked != ask) return null // something else is wanted by now
        items = joined(if (same) items else emptyList(), got.items, offset, got.total) { it.id }
        shown = ask; page = got
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun tell(action: String) { if (m.command(action, quiet = true)) round++ }
}

/** Today's price, or why there is none. */
private fun priceText(r: AddonRow): String = if (r.state == "soon" || r.state == "off") t("ad_state_${r.state}") else r.price.ifEmpty { t("ad_state_free") }

/** The DLCs of the own games: what is missing, on sale or new, and how complete every game is (v3.4.9). */
@Composable
fun AddonScreen(m: AppModel, padding: PaddingValues) {
    var show by rememberSaveable { mutableStateOf(AddonAsk.ALL) }
    var words by rememberSaveable { mutableStateOf("") }
    var game by rememberSaveable { mutableIntStateOf(0) }; var name by rememberSaveable { mutableStateOf("") } // only the DLCs of this game
    val ask = AddonAsk(show, words, game); val links = LocalUriHandler.current
    val table = remember(m.openId) { AddonTable(m) }; val p = table.page; val scope = rememberCoroutineScope()
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.addonsOn) {
        if (m.addonsOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            if (ask.words.isNotEmpty()) delay(250) // still typing
            var missed = 0; val pulse = Pulse()
            while (true) {
                val got = pulse.next { table.load(ask) }
                missed = if (got == null) missed + 1 else 0 // a PC that does not answer is not asked every other second for ever
                pulse.rest(if (got?.running == false || missed >= 10) 30_000 else if (m.reach == Reach.Cloudflare) 6000 else 2000)
            }
        }
    }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding) {
        item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(words, t("fc_search")) { words = it }
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp)) {
                    for (key in AddonAsk.SHOWS) FilterChip(show == key, { show = key }, { Text(t("ad_show_$key") + if (p == null) "" else " (${number(p.count(key))})") })
                }
                if (game > 0 && show != AddonAsk.GAMES) FilterChip(true, { game = 0 }, { Text(name) }, leadingIcon = { Sym(R.drawable.ic_filter_list, Modifier.size(18.dp)) })
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note("…")
                if (p.error.isNotEmpty() && !p.running) note(t(if (p.error == "changed") "ad_err_changed" else "go_err_${p.error}"), warn = true)
                if (p.asked > 0) free {
                    Text(t("ad_sum", number(p.count(AddonAsk.ALL)), number(p.left), number(p.count(AddonAsk.SALE))))
                    if (p.cost.isNotEmpty()) Text(if (p.full.isEmpty()) t("ad_sum_cost", p.cost) else t("ad_sum_save", p.cost, p.full))
                    if (!p.known) Note(t("ad_unsure"))
                }
                if (p.running) {
                    note(if (p.todo > 0) t("ad_progress", number(p.done), number(p.todo)) else t("go_reading"))
                    if (m.can("addon_stop")) row(t("stop"), icon = R.drawable.ic_stop, end = 0) { scope.launch { table.tell("addon_stop") } }
                } else {
                    if (p.at > 0) note(t("go_at", moment(p.at))) else if (p.error.isEmpty()) note(t("go_never"))
                    if (m.can("addon_look")) row(t("go_look"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.tell("addon_look") } }
                }
            }
        }
        itemsIndexed(table.items, key = { _, r -> r.id }) { i, r ->
            AddonLine(r, p?.known != false, when {
                r.isGame -> ({ game = r.appid; name = r.name; words = ""; show = AddonAsk.ALL })
                m.demo -> null // these DLCs are invented
                else -> ({ runCatching { links.openUri("https://store.steampowered.com/app/${r.appid}/") } })
            })
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && !p.running) item { Note(t("go_empty"), modifier = side) }
        item { Note(t("ad_hint"), modifier = side.padding(top = 12.dp)) }
        item { Note(t("go_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: on the left the DLC and its game, or the game and how much of it is there; on the right what it costs. */
@Composable
private fun AddonLine(r: AddonRow, known: Boolean, open: (() -> Unit)?) {
    val c = MaterialTheme.colorScheme
    Row(Modifier.fillMaxWidth().then(if (open == null) Modifier else Modifier.clickable(onClick = open)).padding(horizontal = 16.dp, vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
        Column(Modifier.weight(1f)) {
            Text(r.name, style = MaterialTheme.typography.bodyLarge)
            val under = if (r.isGame) listOf(t("ad_have", if (known) number(r.have) else "?", number(r.all)) + if (known) " (${r.percent} %)" else "", if (r.left > 0) t("ad_left") + ": " + number(r.left) else "")
                else listOf(r.game, if (r.cut > 0 && r.ends > 0) t("wp_until", day(r.ends)) else "", if (r.at > 0) moment(r.at) else "")
            Text(under.filter { it.isNotEmpty() }.joinToString(" · "), style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
        }
        Column(horizontalAlignment = Alignment.End) {
            val price = if (r.isGame) r.price else priceText(r)
            if (price.isNotEmpty()) Text(price, style = MaterialTheme.typography.bodyLarge)
            val was = listOf(if (r.cut > 0) "−${r.cut} %" else "", r.full).filter { it.isNotEmpty() }.joinToString(" · ")
            if (was.isNotEmpty()) Text(was, style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
        }
    }
}
