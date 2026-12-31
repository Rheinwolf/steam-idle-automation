package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.FilterChip
import androidx.compose.material3.MaterialTheme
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
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.PileAsk
import io.github.rheinwolf.steamidle.remote.core.PilePage
import io.github.rheinwolf.steamidle.remote.core.PileRow
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import java.text.ParsePosition
import java.text.SimpleDateFormat
import java.util.Locale

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class PileTable(private val m: AppModel) {
    var page by mutableStateOf<PilePage?>(null); private set
    var items by mutableStateOf<List<PileRow>>(emptyList()); private set
    /** counts what was started from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: PileAsk? = null
    private var shown: PileAsk? = null

    suspend fun load(ask: PileAsk, offset: Int = 0): PilePage? {
        asked = ask
        val same = shown == ask
        val got = m.pile(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50) ?: return null
        if (asked != ask) return null // something else is wanted by now
        shown = ask; page = got
        items = (if (offset > 0) items.take(offset) + got.items else got.items + (if (same) items.drop(got.items.size) else emptyList()).take(maxOf(0, got.total - got.items.size))).distinctBy { it.appid }
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun look() { if (m.command("pile_look", quiet = true)) round++ }
    suspend fun mark(appid: Int, state: String) { if (m.command("pile_mark", mapOf("appid" to appid, "state" to state), quiet = true)) round++ }
}

private fun inHours(minutes: Int): String = hours(minutes / 60.0) + " h"
private fun dayText(iso: String): String = SimpleDateFormat("yyyy-MM-dd HH", Locale.ROOT).parse("$iso 12", ParsePosition(0))?.let { day(it.time / 1000) } ?: iso

/** How high the pile is and when it is gone, worded as at the PC. */
fun pileText(p: PilePage): String = if (p.games == 0) t("pl_empty") else listOfNotNull(
    t("pl_sum", number(p.games), if (p.left > 0) inHours(p.left) else "?"), if (p.unknown > 0) t("pl_unknown", number(p.unknown)) else null,
    if (p.left == 0) null else if (p.until >= 0) t("pl_pace", hours(p.pace / 60.0), lasted(p.until)) else t("pl_never"),
    if (p.since.isNotEmpty()) t("pl_trend", dayText(p.since), if (p.more > 0) "+${number(p.more)}" else if (p.more == 0) "±0" else number(p.more)) else null,
).joinToString(" · ")

/** When the person really played it: idling does not count. */
private fun lastText(r: PileRow): String = if (r.last > 0) day(r.last) else if (r.lately) t("pl_date_lately") else if (r.own == 0) t("pl_date_none") else if (r.idled) t("pl_date_idled") else "?"

private fun stateText(r: PileRow): String = t("pl_state_${r.state}") + if (r.hand) " ✋" else ""

/** The pile of shame (v3.4.4): what waits, how long it takes and what to finish next; a phone that may control can set the state of a game. */
@Composable
fun PileScreen(m: AppModel, padding: PaddingValues) {
    var show by rememberSaveable { mutableStateOf(PileAsk.NEXT) }
    var words by rememberSaveable { mutableStateOf("") }
    var one by remember { mutableStateOf<PileRow?>(null) }
    val ask = PileAsk(show, words)
    val table = remember(m.openId) { PileTable(m) }; val p = table.page; val scope = rememberCoroutineScope()
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.pileOn) {
        if (m.pileOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            if (ask.words.isNotEmpty()) delay(250) // still typing
            var missed = 0; val pulse = Pulse()
            while (true) {
                val got = pulse.next { table.load(ask) }
                missed = if (got == null) missed + 1 else 0 // a PC that does not answer is not asked every other second for ever
                pulse.rest(if (got?.busy == false || missed >= 10) 30_000 else if (m.reach == Reach.Cloudflare) 6000 else 2000)
            }
        }
    }
    one?.let { r -> OneGame(r, m.can("pile_mark"), { one = null }) { state -> one = null; scope.launch { table.mark(r.appid, state) } } }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding) {
        item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(words, t("fc_search")) { words = it }
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                    for (key in PileAsk.SHOWS) FilterChip(show == key, { show = key }, { Text(t(if (key in PileAsk.STATES) "pl_state_$key" else "pl_show_$key") + if (p == null) "" else " (${number(p.count(key))})") })
                }
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note("…")
                if (p.failed && !p.loaded) note(t("pl_failed"), warn = true)
                if (p.loaded) {
                    note(pileText(p))
                    note(t("pl_share", number(p.share)))
                    if (p.games > 0 && p.unknown == p.games) note(t("pl_no_times"), warn = true)
                    if (show == PileAsk.NEXT) note(t("pl_order", t("pl_order_${p.order}")))
                }
                if (p.running) note(t("pl_reading"))
                else if (m.can("pile_look")) row(t("pl_look"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.look() } }
            }
        }
        itemsIndexed(table.items, key = { _, r -> r.appid }) { i, r ->
            Entry(r) { one = r }
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && p.loaded) item { Note(t("cl_empty"), modifier = side) }
        item { Note(t("pl_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: the game and its state on the left, what is left of it and how far it is on the right. */
@Composable
private fun Entry(r: PileRow, open: () -> Unit) {
    val c = MaterialTheme.colorScheme
    Surface(onClick = open, color = c.surface) {
        Row(side.fillMaxWidth().padding(vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
            Column(Modifier.weight(1f)) {
                Text(r.name, style = MaterialTheme.typography.bodyLarge)
                Text(stateText(r), style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
            }
            Column(Modifier.widthIn(max = 160.dp), horizontalAlignment = Alignment.End) {
                Text(if (!r.open) inHours(r.own) else if (r.left < 0) "?" else (if (r.guess) "~" else "") + inHours(r.left), style = MaterialTheme.typography.bodyLarge)
                if (r.open && r.share >= 0) Text("${r.share} %", style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant, textAlign = TextAlign.End)
            }
        }
    }
}

/** What is known about one game, and what the person says about it. */
@Composable
private fun OneGame(r: PileRow, may: Boolean, close: () -> Unit, mark: (String) -> Unit) = AlertDialog(
    onDismissRequest = close, title = { Text(r.name) },
    text = {
        Column(Modifier.verticalScroll(rememberScrollState()), Arrangement.spacedBy(12.dp)) {
            Text(stateText(r))
            for ((title, value) in listOfNotNull(
                t("pl_own") to inHours(r.own), if (r.need > 0) t("pl_need") to (if (r.guess) "~" else "") + inHours(r.need) else null,
                if (r.open && r.left >= 0) t("pl_left") to inHours(r.left) else null, t("pl_played") to lastText(r),
            )) Column { Text(value); Note(title) }
            if (may) Column {
                Note(t("pl_mark"))
                for (state in PileAsk.MARKS) if (!r.hand || state != r.state) TextButton({ mark(state) }) { Text(t("pl_state_$state")) }
                if (r.hand) TextButton({ mark("") }) { Text(t("pl_state_auto")) }
            }
        }
    },
    confirmButton = { TextButton(close) { Text(t("back")) } },
)
