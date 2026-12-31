package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.material3.LinearProgressIndicator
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
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.LoadDone
import io.github.rheinwolf.steamidle.remote.core.LoadItem
import io.github.rheinwolf.steamidle.remote.core.LoadPage
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.sizeText
import io.github.rheinwolf.steamidle.remote.core.speedText
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class LoadTable(private val m: AppModel) {
    var page by mutableStateOf<LoadPage?>(null); private set
    var items by mutableStateOf<List<LoadDone>>(emptyList()); private set
    /** counts what was started from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: String? = null
    private var shown: String? = null

    suspend fun load(words: String, offset: Int = 0): LoadPage? {
        asked = words
        val same = shown == words
        val got = m.downloads(words, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50) ?: return null
        if (asked != words) return null // something else is wanted by now
        shown = words; page = got
        items = (if (offset > 0) items.take(offset) + got.items else got.items + (if (same) items.drop(got.items.size) else emptyList()).take(maxOf(0, got.total - got.items.size))).distinctBy { it.appid to it.at }
        return got
    }

    suspend fun more() { val words = shown ?: return; if (words == asked && items.size < (page?.total ?: 0)) load(words, items.size) }
    suspend fun look() { if (m.command("down_look", quiet = true)) { delay(700); round++ } }
    suspend fun makeWay(on: Boolean) { if (m.command("down_way", mapOf("on" to on), quiet = true)) round++ }
}

/** What is open in one line, worded as at the PC. */
fun loadText(p: LoadPage): String = if (p.games == 0) t("dn_none") else listOfNotNull(
    t("dn_open", number(p.games)), if (p.need > 0) t("dn_of", sizeText(p.have), sizeText(p.need)) else null,
    if (p.speed > 0) speedText(p.speed, p.bits) else null, if (p.seconds >= 0) t("dn_left", lasted(p.seconds)) else null,
).joinToString(" · ")

/** Why nothing loads, and what Steam's own settings have to do with it. */
fun loadWhy(p: LoadPage): String = listOfNotNull(
    if (p.way) t("dn_way_on") + " " + t("dn_way_until", clock(p.until)) else if (p.open.any { it.state == LoadItem.HELD }) t("dn_held_now") else null,
    t(if (p.allow) "dn_rule_yes" else "dn_rule_no"), p.hours?.let { (from, to) -> t("dn_rule_hours", "$from:00", "$to:00") },
    if (p.limit > 0) t("dn_rule_limit", speedText(p.limit, p.bits)) else null,
).joinToString(" ")

private fun stateText(x: LoadItem): String = if (x.planned > 0) t("dn_planned", moment(x.planned)) else t("dn_state_${x.state}")

/** Steam's downloads (v3.4.6): what loads, what waits and why; a phone that may control can let idling make way. */
@Composable
fun DownloadsScreen(m: AppModel, padding: PaddingValues) {
    var words by rememberSaveable { mutableStateOf("") }
    val table = remember(m.openId) { LoadTable(m) }; val p = table.page; val scope = rememberCoroutineScope()
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, words, table.round, m.downloadsOn) {
        if (m.downloadsOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            if (words.isNotEmpty()) delay(250) // still typing
            var missed = 0; val pulse = Pulse()
            while (true) {
                val got = pulse.next { table.load(words) }
                missed = if (got == null) missed + 1 else 0 // a PC that does not answer is not asked every other second for ever
                pulse.rest(if (missed >= 10) 30_000L else (got?.soon ?: 2) * if (m.reach == Reach.Cloudflare) 2000L else 1000L)
            }
        }
    }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding) {
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note("…")
                if (!p.on) note(t("dn_off"), warn = true)
                if (p.error.isNotEmpty()) note(t(if (p.error == "nosteam") "rm_err_nosteam" else "dn_failed"), warn = true)
                else if (p.loaded) { note(loadText(p)); note(loadWhy(p)) }
                if (m.can("down_way") && (p.way || p.on && p.waits)) row(t(if (p.way) "dn_way_stop" else "dn_way_now"), icon = if (p.way) R.drawable.ic_play_arrow else R.drawable.ic_pause, end = 0) { scope.launch { table.makeWay(!p.way) } }
                if (p.on && m.can("down_look")) row(t("dn_look"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.look() } }
            }
        }
        items(p?.open.orEmpty(), key = { "open/${it.appid}" }) { Open(it) }
        if (p != null) item {
            Column(side.padding(top = 16.dp, bottom = 8.dp), Arrangement.spacedBy(8.dp)) {
                Note(if (p.allGames > 0) t("dn_done_sum", number(p.allGames), sizeText(p.allSize), p.bigName, sizeText(p.bigSize)) else t("dn_done_none"))
                if (p.allGames > 0) Search(words, t("fc_search")) { words = it }
            }
        }
        itemsIndexed(table.items, key = { _, d -> "${d.appid}/${d.at}" }) { i, d ->
            Line(d.name, t(if (d.install) "dn_install" else "dn_update") + " · " + recent(d.at), sizeText(d.size), if (d.speed > 0) speedText(d.speed, p?.bits == true) + " · " + lasted(d.secs) else "")
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && p.allGames > 0) item { Note(t("cl_empty"), modifier = side) }
        item { Note(t("dn_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One game that is open: the plain line, and how far it is. */
@Composable
private fun Open(x: LoadItem) = Column {
    Line(x.name, t(if (x.install) "dn_install" else "dn_update") + " · " + stateText(x), if (x.share >= 0) "${x.share} %" else "?", if (x.need > 0) t("dn_of", sizeText(x.have), sizeText(x.need)) else "")
    if (x.share >= 0) LinearProgressIndicator({ x.share / 100f }, side.fillMaxWidth().padding(bottom = 8.dp))
}

/** One plain line: the game on the left, the numbers on the right. */
@Composable
private fun Line(name: String, below: String, number: String, small: String) {
    val c = MaterialTheme.colorScheme
    Row(side.fillMaxWidth().padding(vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
        Column(Modifier.weight(1f)) {
            Text(name, style = MaterialTheme.typography.bodyLarge)
            Text(below, style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
        }
        Column(Modifier.widthIn(max = 160.dp), horizontalAlignment = Alignment.End) {
            Text(number, style = MaterialTheme.typography.bodyLarge)
            if (small.isNotEmpty()) Text(small, style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant, textAlign = TextAlign.End)
        }
    }
}
