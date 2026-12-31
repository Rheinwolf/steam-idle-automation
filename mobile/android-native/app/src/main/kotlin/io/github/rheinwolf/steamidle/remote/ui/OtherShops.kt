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
import io.github.rheinwolf.steamidle.remote.core.OtherAsk
import io.github.rheinwolf.steamidle.remote.core.OtherPage
import io.github.rheinwolf.steamidle.remote.core.OtherRow
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.joined
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class OtherTable(private val m: AppModel) {
    var page by mutableStateOf<OtherPage?>(null); private set
    var items by mutableStateOf<List<OtherRow>>(emptyList()); private set
    /** the list that is on the screen: until the new one is there, the old lines stay */
    var shown by mutableStateOf<OtherAsk?>(null); private set
    /** counts what was started from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: OtherAsk? = null
    private var opened = false

    suspend fun load(ask: OtherAsk, offset: Int = 0): OtherPage? {
        asked = ask
        val same = shown == ask
        val got = m.shops(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50, !opened) ?: return null
        opened = true
        if (asked != ask) return null // something else is wanted by now
        items = joined(if (same) items else emptyList(), got.items, offset, got.total) { it.name }
        shown = ask; page = got
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun tell(action: String) { if (m.command(action, quiet = true)) round++ }
}

/** Whether Steam has it, too; a match without the edition is only a guess. */
private fun matchText(r: OtherRow): String {
    if (r.appid == 0 && r.wish == 0) return ""
    val words = t(if (r.appid > 0) "os_library" else "os_wish")
    return "Steam: " + if (r.sure) words else t("os_maybe", words)
}

/** Games from other shops (v3.5.6). */
@Composable
fun OtherShopsScreen(m: AppModel, padding: PaddingValues) {
    var show by rememberSaveable { mutableStateOf(OtherAsk.ALL) }
    var words by rememberSaveable { mutableStateOf("") }
    val ask = OtherAsk(show, words)
    val table = remember(m.openId) { OtherTable(m) }; val p = table.page; val scope = rememberCoroutineScope()
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.shopsOn) {
        if (m.shopsOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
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
                    for (key in OtherAsk.SHOWS) FilterChip(show == key, { show = key }, { Text(t("os_show_$key") + if (p == null) "" else " (${number(p.count(key))})") })
                }
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note("…")
                if (p.failed && !p.running) note(t("os_failed"), warn = true)
                if (p.count(OtherAsk.ALL) > 0) free { Text(t("os_sum", number(p.count(OtherAsk.ALL)), number(p.count(OtherAsk.STEAM)), number(p.count(OtherAsk.WISH)))) }
                if (p.running) {
                    note(t("os_reading"))
                    if (m.can("shops_stop")) row(t("stop"), icon = R.drawable.ic_stop, end = 0) { scope.launch { table.tell("shops_stop") } }
                } else {
                    if (p.at > 0) note(t("os_at", moment(p.at)) + p.launchers.joinToString("") { "\n${it.name}: " + t("os_state_${it.state}", number(it.games)) }) else if (!p.failed) note(t("os_never"))
                    if (m.can("shops_look")) row(t("os_look"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.tell("shops_look") } }
                }
            }
        }
        itemsIndexed(table.items, key = { _, r -> r.name }) { i, r ->
            OtherLine(r)
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && !p.running) item { Note(t("os_empty"), modifier = side) }
        item { Note(t("os_hint"), modifier = side.padding(top = 12.dp)) }
        item { Note(t("os_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: the game, its shops and the match with Steam on the left, the hours in it on the right. */
@Composable
private fun OtherLine(r: OtherRow) {
    val c = MaterialTheme.colorScheme
    Row(side.fillMaxWidth().padding(vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
        Column(Modifier.weight(1f)) {
            Text(r.name, style = MaterialTheme.typography.bodyLarge)
            for (line in listOf(r.shops.joinToString(", ") + if (r.here) " · " + t("os_here") else "", matchText(r))) if (line.isNotEmpty()) Text(line, style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
        }
        if (r.minutes > 0) Text(hours(r.minutes / 60.0) + " h", style = MaterialTheme.typography.bodyLarge)
    }
}
