package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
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
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.PlayersAsk
import io.github.rheinwolf.steamidle.remote.core.PlayersPage
import io.github.rheinwolf.steamidle.remote.core.PlayersRow
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.joined
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class PlayersTable(private val m: AppModel) {
    var page by mutableStateOf<PlayersPage?>(null); private set
    var items by mutableStateOf<List<PlayersRow>>(emptyList()); private set
    /** the list that is on the screen: until the new one is there, the old lines stay */
    var shown by mutableStateOf<PlayersAsk?>(null); private set
    /** counts what was started from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: PlayersAsk? = null
    private var opened = false

    suspend fun load(ask: PlayersAsk, offset: Int = 0): PlayersPage? {
        asked = ask
        val same = shown == ask
        val got = m.players(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50, !opened) ?: return null
        opened = true
        if (asked != ask) return null // something else is wanted by now
        items = joined(if (same) items else emptyList(), got.items, offset, got.total) { it.id }
        shown = ask; page = got
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun tell(action: String) { if (m.command(action, quiet = true)) round++ }
}

/** `Usual: 1,240 (+5 %) · Highest seen: 12,345`, as far as the PC knows it. */
private fun compared(r: PlayersRow): String = listOfNotNull(
    if (r.usual < 0) null else t("pn_usual") + ": " + number(r.usual) + (r.change?.let { if (it == 0) "" else " (" + (if (it > 0) "+" else "−") + number(kotlin.math.abs(it)) + " %)" } ?: ""),
    if (r.peakAt > 0) t("pn_peak") + ": " + number(r.peak) else null,
).joinToString(" · ")

/** How many people are playing the games of the library (v3.5.2). */
@Composable
fun PlayersScreen(m: AppModel, padding: PaddingValues) {
    var show by rememberSaveable { mutableStateOf(PlayersAsk.ALL) }
    var words by rememberSaveable { mutableStateOf("") }
    val ask = PlayersAsk(show, words)
    val table = remember(m.openId) { PlayersTable(m) }; val p = table.page; val scope = rememberCoroutineScope()
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.playersOn) {
        if (m.playersOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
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
                    for (key in PlayersAsk.SHOWS) FilterChip(show == key, { show = key }, { Text(t(if (key == PlayersAsk.ALL || key == PlayersAsk.NEWS) "pn_show_$key" else "pn_state_$key") + if (p == null) "" else " (${number(p.count(key))})") })
                }
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note("…")
                if (p.error.isNotEmpty() && !p.running) note(t("pn_err_${p.error}"), warn = true)
                if (p.count(PlayersAsk.ALL) > 0) free {
                    Text(t("pn_sum", number(p.players), number(p.count(PlayersAsk.ALL))))
                    if (p.count("empty") > 0) Note(t("pn_sum_empty", number(p.count("empty"))))
                    if (p.count("alone") > 0) Note(t("pn_sum_alone", number(p.count("alone"))))
                    if (p.waiting > 0) Note(t("pn_waiting", number(p.waiting)))
                }
                if (p.running) {
                    note(if (p.todo > 0) t("pn_progress", number(p.done), number(p.todo)) else t("pn_reading"))
                    if (m.can("players_stop")) row(t("stop"), icon = R.drawable.ic_stop, end = 0) { scope.launch { table.tell("players_stop") } }
                } else {
                    if (p.at > 0) note(t("pn_at", moment(p.at))) else if (p.error.isEmpty()) note(t("pn_never"))
                    if (m.can("players_look")) row(t("pn_look"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.tell("players_look") } }
                }
            }
        }
        itemsIndexed(table.items, key = { _, r -> r.id }) { i, r ->
            PlayersLine(r)
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && !p.running) item { Note(t("pn_empty"), modifier = side) }
        item { Note(t("pn_hint"), modifier = side.padding(top = 12.dp)) }
        item { Note(t("pn_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: the game and how alive it is on the left, how many people are playing it on the right. In the list of what is new the time stands below. */
@Composable
private fun PlayersLine(r: PlayersRow) {
    val c = MaterialTheme.colorScheme; val news = r.state in PlayersAsk.MOODS
    Row(side.fillMaxWidth().padding(vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
        Column(Modifier.weight(1f)) {
            Text(r.name, style = MaterialTheme.typography.bodyLarge)
            val first = listOfNotNull(t("pn_state_${r.state}"), if (r.mood.isEmpty()) null else t("pn_state_${r.mood}"), if (news) moment(r.at) else if (r.minutes > 0) hours(r.minutes / 60.0) + " h" else null).joinToString(" · ")
            for (line in listOf(first, compared(r))) if (line.isNotEmpty()) Text(line, style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
        }
        Text(if (r.n < 0) "–" else number(r.n), style = MaterialTheme.typography.bodyLarge)
    }
}
