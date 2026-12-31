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
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.SaveAsk
import io.github.rheinwolf.steamidle.remote.core.SavePage
import io.github.rheinwolf.steamidle.remote.core.SaveRow
import io.github.rheinwolf.steamidle.remote.core.sizeText
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class SaveTable(private val m: AppModel) {
    var page by mutableStateOf<SavePage?>(null); private set
    var items by mutableStateOf<List<SaveRow>>(emptyList()); private set
    /** counts what was started from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: SaveAsk? = null
    private var shown: SaveAsk? = null

    suspend fun load(ask: SaveAsk, offset: Int = 0): SavePage? {
        asked = ask
        val same = shown == ask
        val got = m.saves(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50) ?: return null
        if (asked != ask) return null // something else is wanted by now
        shown = ask; page = got
        items = (if (offset > 0) items.take(offset) + got.items else got.items + (if (same) items.drop(got.items.size) else emptyList()).take(maxOf(0, got.total - got.items.size))).distinctBy { it.appid }
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun look() { if (m.command("saves_look", quiet = true)) round++ }
    suspend fun all() { if (m.command("saves_all", quiet = true)) round++ }
    suspend fun one(appid: Int) { if (m.command("saves_one", mapOf("appid" to appid), quiet = true)) round++ }
}

/** The line under the switches: is the PC on guard, and how did its last look end? */
fun saveState(p: SavePage): List<String> = listOfNotNull(
    if (!p.on) t("sv_off") else if (!p.watch) t("sv_cannot") else if (p.playing > 0) t("sv_playing") else t("sv_waits"),
    if (p.last.at > 0) moment(p.last.at) + ": " + t("sv_result", number(p.last.done), sizeText(p.last.size), number(p.last.same)) + (if (p.last.bad > 0) " · " + t("sv_problems", number(p.last.bad)) else "") else null,
)

/** The savegame backups (v3.3.4): which game has how many, from when; a phone that may control can have more made. */
@Composable
fun SavesPage(m: AppModel, padding: PaddingValues) {
    var show by rememberSaveable { mutableStateOf(SaveAsk.ALL) }
    var words by rememberSaveable { mutableStateOf("") }
    var one by remember { mutableStateOf<SaveRow?>(null) }
    val ask = SaveAsk(show, words)
    val table = remember(m.openId) { SaveTable(m) }; val p = table.page; val scope = rememberCoroutineScope()
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.savesOn) {
        if (m.savesOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            if (ask.words.isNotEmpty()) delay(250) // still typing
            val pulse = Pulse()
            while (true) { val got = pulse.next { table.load(ask) }; pulse.rest(if (got?.busy == false) 30_000 else if (m.reach == Reach.Cloudflare) 6000 else 2000) } // a game may end while the page is open
        }
    }
    one?.let { r -> OneSave(r, m.can("saves_one") && p?.running == false, { one = null }) { one = null; scope.launch { table.one(r.appid) } } }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding) {
        item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(words, t("fc_search")) { words = it }
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                    for (key in SaveAsk.SHOWS) FilterChip(show == key, { show = key }, {
                        val n = when (key) { SaveAsk.AUTO -> p?.auto; SaveAsk.HAND -> p?.hand; else -> p?.games }
                        Text(t("sv_show_$key") + if (n == null) "" else " (${number(n)})")
                    })
                }
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note("…")
                if (p.error.isNotEmpty()) note(t("sv_err_${p.error}"), warn = true)
                saveState(p).forEach { note(it) }
                if (p.running) note(t("sv_running"))
                else if (m.can("saves_all")) row(t("sv_now"), icon = R.drawable.ic_download, end = 0) { scope.launch { table.all() } }
            }
        }
        itemsIndexed(table.items, key = { _, r -> r.appid }) { i, r ->
            Saved(r) { one = r }
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && p.loaded) item { Note(t(if (p.games == 0) "sv_none" else "cl_empty"), modifier = side) }
        item { Note(t("sv_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: the game and its backups on the left, the newest one and the room they take on the right. */
@Composable
private fun Saved(r: SaveRow, open: () -> Unit) {
    val c = MaterialTheme.colorScheme
    Surface(onClick = open, color = c.surface) {
        Row(side.fillMaxWidth().padding(vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
            Column(Modifier.weight(1f)) {
                Text(r.name, style = MaterialTheme.typography.bodyLarge)
                Text(t("sv_count", number(r.count), number(r.auto)), style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
            }
            Column(horizontalAlignment = Alignment.End) {
                Text(moment(r.last), style = MaterialTheme.typography.bodyLarge)
                Text(sizeText(r.size), style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
            }
        }
    }
}

/** All backups of one game. */
@Composable
private fun OneSave(r: SaveRow, may: Boolean, close: () -> Unit, go: () -> Unit) = AlertDialog(
    onDismissRequest = close, title = { Text(r.name) },
    text = {
        Column(Modifier.verticalScroll(rememberScrollState()), Arrangement.spacedBy(12.dp)) {
            for (copy in r.copies) Column {
                Text(moment(copy.at) + " · " + t(copy.tag))
                Note(t("sv_files", number(copy.files)) + " · " + sizeText(copy.size))
            }
            if (r.count > r.copies.size) Note("…")
        }
    },
    confirmButton = { if (may) TextButton(go) { Text(t("sv_one")) } },
    dismissButton = { TextButton(close) { Text(t("back")) } },
)
