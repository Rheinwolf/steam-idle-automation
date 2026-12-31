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
import io.github.rheinwolf.steamidle.remote.core.GoneAsk
import io.github.rheinwolf.steamidle.remote.core.GonePage
import io.github.rheinwolf.steamidle.remote.core.GoneRow
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.joined
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class GoneTable(private val m: AppModel) {
    var page by mutableStateOf<GonePage?>(null); private set
    var items by mutableStateOf<List<GoneRow>>(emptyList()); private set
    /** the list that is on the screen: until the new one is there, the old lines stay */
    var shown by mutableStateOf<GoneAsk?>(null); private set
    /** counts what was started from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: GoneAsk? = null
    private var opened = false

    suspend fun load(ask: GoneAsk, offset: Int = 0): GonePage? {
        asked = ask
        val same = shown == ask
        val got = m.gone(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50, !opened) ?: return null
        opened = true
        if (asked != ask) return null // something else is wanted by now
        items = joined(if (same) items else emptyList(), got.items, offset, got.total) { it.id }
        shown = ask; page = got
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun tell(action: String) { if (m.command(action, quiet = true)) round++ }
}

/** The day it vanished; for what was gone before the first look only the day of that look is known. */
private fun sinceText(r: GoneRow): String = if (r.since > 0) t("go_since") + ": " + day(r.since) else if (r.seen > 0) t("go_since") + ": " + t("go_before", day(r.seen)) else ""

/** Games that can no longer be bought (v3.4.7). */
@Composable
fun GoneScreen(m: AppModel, padding: PaddingValues) {
    var show by rememberSaveable { mutableStateOf(GoneAsk.ALL) }
    var words by rememberSaveable { mutableStateOf("") }
    val ask = GoneAsk(show, words)
    val table = remember(m.openId) { GoneTable(m) }; val p = table.page; val scope = rememberCoroutineScope()
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.goneOn) {
        if (m.goneOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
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
                    for (key in GoneAsk.SHOWS) FilterChip(show == key, { show = key }, { Text(t(if (key in GoneAsk.STATES) "go_state_$key" else "go_show_$key") + if (p == null) "" else " (${number(p.count(key))})") })
                }
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note("…")
                if (p.error.isNotEmpty() && !p.running) note(t("go_err_${p.error}"), warn = true)
                if (p.asked > 0) free {
                    Text(t("go_sum", number(p.count(GoneAsk.ALL)), number(p.asked)))
                    if (p.waiting > 0) Note(t("go_waiting", number(p.waiting)))
                }
                if (p.running) {
                    note(if (p.todo > 0) t("go_progress", number(p.done), number(p.todo)) else t("go_reading"))
                    if (m.can("gone_stop")) row(t("stop"), icon = R.drawable.ic_stop, end = 0) { scope.launch { table.tell("gone_stop") } }
                } else {
                    if (p.at > 0) note(t("go_at", moment(p.at))) else if (p.error.isEmpty()) note(t("go_never"))
                    if (m.can("gone_look")) row(t("go_look"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.tell("gone_look") } }
                }
            }
        }
        itemsIndexed(table.items, key = { _, r -> r.id }) { i, r ->
            GoneLine(r)
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && !p.running) item { Note(t("go_empty"), modifier = side) }
        item { Note(t("go_hint"), modifier = side.padding(top = 12.dp)) }
        item { Note(t("go_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: the game and what the shop says about it on the left, the hours in it on the right. */
@Composable
private fun GoneLine(r: GoneRow) {
    val c = MaterialTheme.colorScheme
    Row(side.fillMaxWidth().padding(vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
        Column(Modifier.weight(1f)) {
            Text(r.name, style = MaterialTheme.typography.bodyLarge)
            for (line in listOf(t("go_state_${r.state}") + if (r.wish) " · ♥ " + t("go_wish") else "", sinceText(r))) if (line.isNotEmpty()) Text(line, style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
        }
        if (r.minutes > 0) Text(hours(r.minutes / 60.0) + " h", style = MaterialTheme.typography.bodyLarge)
    }
}
