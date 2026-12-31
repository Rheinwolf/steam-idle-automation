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
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.CloudAsk
import io.github.rheinwolf.steamidle.remote.core.CloudPage
import io.github.rheinwolf.steamidle.remote.core.CloudRow
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.joined
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class CloudTable(private val m: AppModel) {
    var page by mutableStateOf<CloudPage?>(null); private set
    var items by mutableStateOf<List<CloudRow>>(emptyList()); private set
    /** the list that is on the screen: until the new one is there, the old lines stay */
    var shown by mutableStateOf<CloudAsk?>(null); private set
    /** counts what was started from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: CloudAsk? = null
    private var opened = false

    suspend fun load(ask: CloudAsk, offset: Int = 0): CloudPage? {
        asked = ask
        val same = shown == ask
        val got = m.cloud(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50, !opened) ?: return null
        opened = true
        if (asked != ask) return null // something else is wanted by now
        items = joined(if (same) items else emptyList(), got.items, offset, got.total) { it.appid }
        shown = ask; page = got
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun tell(action: String, appid: Int = 0) { if (m.command(action, if (appid > 0) mapOf("appid" to appid) else emptyMap(), quiet = true)) round++ }
}

/** The savegames in the Steam Cloud: which games have some, how large they are, and whether the PC has a copy (v3.5.3). */
@Composable
fun CloudScreen(m: AppModel, padding: PaddingValues) {
    var show by rememberSaveable { mutableStateOf(CloudAsk.ALL) }
    var words by rememberSaveable { mutableStateOf("") }
    var chosen by rememberSaveable { mutableIntStateOf(0) } // the game with its button
    val ask = CloudAsk(show, words)
    val table = remember(m.openId) { CloudTable(m) }; val p = table.page; val scope = rememberCoroutineScope()
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.cloudOn) {
        if (m.cloudOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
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
                    for (key in CloudAsk.SHOWS) FilterChip(show == key, { show = key }, { Text(t("cf_show_$key") + if (p == null) "" else " (${number(p.count(key))})") })
                }
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note("…")
                if (p.error.isNotEmpty() && !p.running) note(t(CloudPage.errorKey(p.error)), warn = true)
                if (p.games > 0) note(t("cf_sum", number(p.games), number(p.files), p.size, number(p.copied)))
                if (p.running) {
                    note(if (p.copying && p.todo > 0) t("cf_progress", number(p.done), number(p.todo), p.game).trim() else t("go_reading"))
                    if (m.can("cloud_stop")) row(t("stop"), icon = R.drawable.ic_stop, end = 0) { scope.launch { table.tell("cloud_stop") } }
                } else {
                    if (p.at > 0) note(t("go_at", moment(p.at))) else if (p.error.isEmpty()) note(t("go_never"))
                    if (m.can("cloud_look")) row(t("go_look"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.tell("cloud_look") } }
                    if (m.can("cloud_save")) row(t("cf_now"), icon = R.drawable.ic_download, end = 0) { scope.launch { table.tell("cloud_save") } }
                }
            }
        }
        itemsIndexed(table.items, key = { _, r -> r.appid }) { i, r ->
            val may = m.can("cloud_save") && !r.gone
            CloudLine(r, if (may) ({ chosen = if (chosen == r.appid) 0 else r.appid }) else null)
            if (may && chosen == r.appid && p?.running == false) Rows(modifier = side.padding(bottom = 8.dp)) { row(t("cf_these"), icon = R.drawable.ic_download, end = 0) { chosen = 0; scope.launch { table.tell("cloud_save", r.appid) } } }
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && !p.running) item { Note(t("go_empty"), modifier = side) }
        item { Note(t("cf_hint"), modifier = side.padding(top = 12.dp)) }
        item { Note(t("cf_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: the game with its files and its copy on the left, the size on the right. */
@Composable
private fun CloudLine(r: CloudRow, open: (() -> Unit)?) {
    val c = MaterialTheme.colorScheme
    Row(Modifier.fillMaxWidth().then(if (open == null) Modifier else Modifier.clickable(onClick = open)).padding(horizontal = 16.dp, vertical = 8.dp), Arrangement.spacedBy(12.dp), Alignment.Top) {
        Column(Modifier.weight(1f)) {
            Text(r.name, style = MaterialTheme.typography.bodyLarge)
            Text(listOf(t("sv_files", number(r.files)), if (r.installed || r.gone) "" else t("cf_show_absent")).filter { it.isNotEmpty() }.joinToString(" · "), style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
            Text(t("cf_copy") + ": " + when { r.copied <= 0 -> t("cf_none"); r.fresh -> moment(r.copied); else -> t("cf_new", moment(r.copied)) }, style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
        }
        Text(r.size, style = MaterialTheme.typography.bodyLarge)
    }
}
