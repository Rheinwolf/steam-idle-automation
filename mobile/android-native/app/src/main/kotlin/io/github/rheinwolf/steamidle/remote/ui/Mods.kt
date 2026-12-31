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
import io.github.rheinwolf.steamidle.remote.core.ModAsk
import io.github.rheinwolf.steamidle.remote.core.ModPage
import io.github.rheinwolf.steamidle.remote.core.ModRow
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.joined
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class ModTable(private val m: AppModel) {
    var page by mutableStateOf<ModPage?>(null); private set
    var items by mutableStateOf<List<ModRow>>(emptyList()); private set
    /** the list that is on the screen: until the new one is there, the old lines stay */
    var shown by mutableStateOf<ModAsk?>(null); private set
    /** counts what was started from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: ModAsk? = null
    private var opened = false

    suspend fun load(ask: ModAsk, offset: Int = 0): ModPage? {
        asked = ask
        val same = shown == ask
        val got = m.mods(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50, !opened) ?: return null
        opened = true
        if (asked != ask) return null // something else is wanted by now
        items = joined(if (same) items else emptyList(), got.items, offset, got.total) { it.item }
        shown = ask; page = got
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun tell(action: String, item: String = "") { if (m.command(action, if (item.isNotEmpty()) mapOf("item" to item) else emptyMap(), quiet = true)) round++ }
}

/** The mods from the Steam Workshop: which ones have an update, which ones have vanished, and whether the PC has a copy (v3.5.9). */
@Composable
fun ModsScreen(m: AppModel, padding: PaddingValues) {
    var show by rememberSaveable { mutableStateOf(ModAsk.ALL) }
    var words by rememberSaveable { mutableStateOf("") }
    var chosen by rememberSaveable { mutableStateOf("") } // the mod with its buttons
    val ask = ModAsk(show, words)
    val table = remember(m.openId) { ModTable(m) }; val p = table.page; val scope = rememberCoroutineScope(); val links = LocalUriHandler.current
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.modsOn) {
        if (m.modsOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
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
                    for (key in ModAsk.SHOWS) FilterChip(show == key, { show = key }, { Text(t(if (key == ModAsk.OPEN) "cf_show_open" else "mo_show_$key") + if (p == null) "" else " (${number(p.count(key))})") })
                }
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note("…")
                if (p.error.isNotEmpty() && !p.running) note(t(ModPage.errorKey(p.error)), warn = true)
                if (p.mods > 0) note(t("mo_sum", number(p.mods), number(p.games), p.size, number(p.gone), number(p.copied)))
                if (p.running) {
                    note(if (p.copying && p.todo > 0) t("mo_progress", number(p.done), number(p.todo), p.mod).trim() else t("go_reading"))
                    if (m.can("mods_stop")) row(t("stop"), icon = R.drawable.ic_stop, end = 0) { scope.launch { table.tell("mods_stop") } }
                } else {
                    if (p.at > 0) note(t("go_at", moment(p.at))) else if (p.error.isEmpty()) note(t("go_never"))
                    if (m.can("mods_look")) row(t("go_look"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.tell("mods_look") } }
                    if (m.can("mods_save") && p.mods > 0) row(t("mo_now"), icon = R.drawable.ic_download, end = 0) { scope.launch { table.tell("mods_save") } }
                }
            }
        }
        itemsIndexed(table.items, key = { _, r -> r.item }) { i, r ->
            val may = m.can("mods_save") && r.here; val page = if (m.demo) "" else r.url
            ModLine(r, if (may || page.isNotEmpty()) ({ chosen = if (chosen == r.item) "" else r.item }) else null)
            if (chosen == r.item) Rows(modifier = side.padding(bottom = 8.dp)) {
                if (may && p?.running == false) row(t("mo_this"), icon = R.drawable.ic_download, end = 0) { chosen = ""; scope.launch { table.tell("mods_save", r.item) } }
                if (page.isNotEmpty()) row(t("mo_web"), icon = R.drawable.ic_share, end = 0) { links.openUri(page) }
            }
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && !p.running) item { Note(t(if (p.at > 0 && p.mods == 0 && p.count(ModAsk.LEFT) == 0) "mo_none" else "go_empty"), modifier = side) }
        item { Note(t("mo_hint"), modifier = side.padding(top = 12.dp)) }
        item { Note(t("mo_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: the mod with its game, its state and its copy on the left, the size on the right. */
@Composable
private fun ModLine(r: ModRow, open: (() -> Unit)?) {
    val c = MaterialTheme.colorScheme; val small = MaterialTheme.typography.bodyMedium
    Row(Modifier.fillMaxWidth().then(if (open == null) Modifier else Modifier.clickable(onClick = open)).padding(horizontal = 16.dp, vertical = 8.dp), Arrangement.spacedBy(12.dp), Alignment.Top) {
        Column(Modifier.weight(1f)) {
            Text(r.name, style = MaterialTheme.typography.bodyLarge)
            Text(r.game, style = small, color = c.onSurfaceVariant)
            Text(listOf(t(r.stateKey), if (r.moved > 0) moment(r.moved) else "").filter { it.isNotEmpty() }.joinToString(" · "), style = small, color = if (r.state == ModAsk.GONE) c.error else c.onSurfaceVariant)
            if (r.since) Text(t("mo_show_since"), style = small, color = c.onSurfaceVariant)
            Text(t("cf_copy") + ": " + when { r.copied <= 0 || r.copy == "none" -> t("cf_none"); r.copy == "good" -> moment(r.copied); else -> t("cf_new", moment(r.copied)) }, style = small, color = c.onSurfaceVariant)
        }
        Text(r.size, style = MaterialTheme.typography.bodyLarge)
    }
}
