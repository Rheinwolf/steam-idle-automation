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
import androidx.compose.foundation.text.selection.SelectionContainer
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
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.style.TextDirection
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.LaunchAsk
import io.github.rheinwolf.steamidle.remote.core.LaunchPage
import io.github.rheinwolf.steamidle.remote.core.LaunchRow
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.joined
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class LaunchTable(private val m: AppModel) {
    var page by mutableStateOf<LaunchPage?>(null); private set
    var items by mutableStateOf<List<LaunchRow>>(emptyList()); private set
    /** the list that is on the screen: until the new one is there, the old lines stay */
    var shown by mutableStateOf<LaunchAsk?>(null); private set
    /** counts what was started from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: LaunchAsk? = null
    private var opened = false

    suspend fun load(ask: LaunchAsk, offset: Int = 0): LaunchPage? {
        asked = ask
        val same = shown == ask
        val got = m.launch(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50, !opened) ?: return null
        opened = true
        if (asked != ask) return null // something else is wanted by now
        items = joined(if (same) items else emptyList(), got.items, offset, got.total) { it.appid }
        shown = ask; page = got
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun tell(action: String) { if (m.command(action, quiet = true)) round++ }
}

/** Steam's launch options, only to read (v3.5.0). */
@Composable
fun LaunchScreen(m: AppModel, padding: PaddingValues) {
    var show by rememberSaveable { mutableStateOf(LaunchAsk.WITH) }
    var words by rememberSaveable { mutableStateOf("") }
    val ask = LaunchAsk(show, words)
    val table = remember(m.openId) { LaunchTable(m) }; val p = table.page; val scope = rememberCoroutineScope()
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.launchOn) {
        if (m.launchOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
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
                    for (key in LaunchAsk.SHOWS) FilterChip(show == key, { show = key }, { Text(t("ln_show_$key") + if (p == null) "" else " (${number(p.count(key))})") })
                }
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note("…")
                if (p.error.isNotEmpty() && !p.running) note(t("ln_err_${p.error}"), warn = true)
                if (p.at > 0) free {
                    Text(t("ln_sum", number(p.using), number(p.games)))
                    val waiting = p.count(LaunchAsk.WAITING)
                    if (waiting > 0) Note(t(if (p.auto) "ln_waits" else "ln_waits_hand", number(waiting)))
                }
                if (p.running) note(t("ln_reading")) else {
                    if (p.at > 0) note(t("ln_at", moment(p.at))) else if (p.error.isEmpty()) note(t("ln_never"))
                    if (m.can("launch_look")) row(t("ln_look"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.tell("launch_look") } }
                }
            }
        }
        itemsIndexed(table.items, key = { _, r -> r.appid }) { i, r ->
            LaunchLine(r)
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && !p.running) item { Note(t("ln_empty"), modifier = side) }
        item { Note(t("ln_hint"), modifier = side.padding(top = 12.dp)) }
        item { Note(t("ln_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: the game, its launch options as they stand in Steam's file, what they will be, and what looks like a slip. */
@Composable
private fun LaunchLine(r: LaunchRow) {
    val c = MaterialTheme.colorScheme
    Row(side.fillMaxWidth().padding(vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
        Column(Modifier.weight(1f)) {
            Text(r.name, style = MaterialTheme.typography.bodyLarge)
            if (r.text.isNotEmpty()) SelectionContainer { Text(r.text, style = MaterialTheme.typography.bodyMedium.copy(textDirection = TextDirection.Ltr), fontFamily = FontFamily.Monospace) }
            r.planned?.let { Text(if (it.isEmpty()) t("ln_will_none") else t("ln_will", it), style = MaterialTheme.typography.bodyMedium, color = c.primary) }
            if (r.hints.isNotEmpty()) Text(r.hints.joinToString(" · ") { t("ln_hint_$it") }, style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
        }
        if (r.minutes > 0) Text(hours(r.minutes / 60.0) + " h", style = MaterialTheme.typography.bodyLarge)
    }
}
