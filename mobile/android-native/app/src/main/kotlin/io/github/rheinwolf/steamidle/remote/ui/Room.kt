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
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.RoomAsk
import io.github.rheinwolf.steamidle.remote.core.RoomDrive
import io.github.rheinwolf.steamidle.remote.core.RoomPage
import io.github.rheinwolf.steamidle.remote.core.RoomRow
import io.github.rheinwolf.steamidle.remote.core.sizeText
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class RoomTable(private val m: AppModel) {
    var page by mutableStateOf<RoomPage?>(null); private set
    var items by mutableStateOf<List<RoomRow>>(emptyList()); private set
    /** counts what was started from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: RoomAsk? = null
    private var shown: RoomAsk? = null

    suspend fun load(ask: RoomAsk, offset: Int = 0): RoomPage? {
        asked = ask
        val same = shown == ask
        val got = m.room(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50) ?: return null
        if (asked != ask) return null // something else is wanted by now
        shown = ask; page = got
        items = (if (offset > 0) items.take(offset) + got.items else got.items + (if (same) items.drop(got.items.size) else emptyList()).take(maxOf(0, got.total - got.items.size))).distinctBy { it.drive to it.appid }
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun look() { if (m.command("room_look", quiet = true)) round++ }
    suspend fun keep(appid: Int, on: Boolean) { if (m.command("room_keep", mapOf("appid" to appid, "on" to on), quiet = true)) round++ }
}

/** What the suggestions come to on one drive, worded as at the PC. */
fun driveText(d: RoomDrive): String = listOfNotNull(
    t("rm_drive", d.name.trimEnd(':'), sizeText(d.free), sizeText(d.total)),
    if (d.need > 0) t("rm_need", sizeText(d.need), sizeText(d.goal)) else t("rm_fine", sizeText(d.goal)),
    if (d.need > 0 && d.left > 0) t("rm_left", sizeText(d.left)) else null,
    if (d.need > 0 && d.picks > 0) t("rm_picks", number(d.picks), sizeText(d.gain)) else null,
    if (d.short > 0) t("rm_short", sizeText(d.short)) else null,
).joinToString(" · ")

/** When the person really played it: idling does not count. */
fun playedText(r: RoomRow): String = if (r.lately) t("rm_date_lately") else if (r.played > 0) day(r.played) else t(if (r.idled) "rm_date_idled" else "rm_date_none")

/** Room on full drives (v3.4.0): how full they are and which games could go; a phone that may control can protect a game. */
@Composable
fun RoomScreen(m: AppModel, padding: PaddingValues) {
    var show by rememberSaveable { mutableStateOf(RoomAsk.PICKS) }
    var drive by rememberSaveable { mutableStateOf("") }
    var words by rememberSaveable { mutableStateOf("") }
    var one by remember { mutableStateOf<RoomRow?>(null) }
    val ask = RoomAsk(show, drive, words)
    val table = remember(m.openId) { RoomTable(m) }; val p = table.page; val scope = rememberCoroutineScope()
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.roomOn) {
        if (m.roomOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            if (ask.words.isNotEmpty()) delay(250) // still typing
            var missed = 0; val pulse = Pulse()
            while (true) {
                val got = pulse.next { table.load(ask) }
                missed = if (got == null) missed + 1 else 0 // a PC that does not answer is not asked every other second for ever
                pulse.rest(if (got?.busy == false || missed >= 10) 30_000 else if (m.reach == Reach.Cloudflare) 6000 else 2000)
            }
        }
    }
    LaunchedEffect(p, drive) { if (drive.isNotEmpty() && p != null && p.loaded && p.drives.none { it.name == drive }) drive = "" } // unplugged
    one?.let { r -> OneGame(r, m.can("room_keep"), { one = null }) { one = null; scope.launch { table.keep(r.appid, !r.never) } } }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding) {
        item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(words, t("fc_search")) { words = it }
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                    for (key in RoomAsk.SHOWS) FilterChip(show == key, { show = key }, { Text(t("rm_show_$key") + if (p == null) "" else " (${number(p.count(key))})") })
                }
                if (p != null && p.drives.size > 1) Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                    for (name in listOf("") + p.drives.map { it.name }) FilterChip(drive == name, { drive = name }, { Text(name.ifEmpty { t("rm_all_drives") }) })
                }
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note("…")
                if (p.error.isNotEmpty()) note(t("rm_err_${p.error}"), warn = true)
                for (d in p.drives) if (drive.isEmpty() || d.name == drive) note(driveText(d), warn = d.low)
                note(t(if (p.on) "rm_on" else "rm_off"))
                if (p.running) note(t("rm_reading"))
                else if (m.can("room_look")) row(t("rm_look"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.look() } }
            }
        }
        itemsIndexed(table.items, key = { _, r -> "${r.drive}/${r.appid}" }) { i, r ->
            Installed(r) { one = r }
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && p.loaded) item { Note(t("cl_empty"), modifier = side) }
        item { Note(t("rm_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: the game and what is to become of it on the left, its size and the last real play on the right. */
@Composable
private fun Installed(r: RoomRow, open: () -> Unit) {
    val c = MaterialTheme.colorScheme
    Surface(onClick = open, color = c.surface) {
        Row(side.fillMaxWidth().padding(vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
            Column(Modifier.weight(1f)) {
                Text(r.name, style = MaterialTheme.typography.bodyLarge)
                Text(if (r.keep.isEmpty()) t("rm_pick") else t("rm_keep_${r.keep}"), style = MaterialTheme.typography.bodyMedium, color = if (r.pick) c.primary else c.onSurfaceVariant)
            }
            Column(Modifier.widthIn(max = 160.dp), horizontalAlignment = Alignment.End) {
                Text(sizeText(r.size), style = MaterialTheme.typography.bodyLarge)
                Text(playedText(r), style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant, textAlign = TextAlign.End)
            }
        }
    }
}

/** What is known about one game. */
@Composable
private fun OneGame(r: RoomRow, may: Boolean, close: () -> Unit, go: () -> Unit) = AlertDialog(
    onDismissRequest = close, title = { Text(r.name) },
    text = {
        Column(Modifier.verticalScroll(rememberScrollState()), Arrangement.spacedBy(12.dp)) {
            Text(sizeText(r.size) + " · " + r.drive)
            for ((title, value) in listOfNotNull(
                t("rm_played") to playedText(r), if (r.minutes >= 0) t("rm_hours") to hours(r.minutes / 60.0) + " h" else null,
                if (r.backup >= 0) t("rm_backup") to (if (r.backup > 0) day(r.backup) else t("rm_backup_none")) else null,
            )) Column { Text(value); Note(title) }
            if (r.keep.isNotEmpty()) Note(t("rm_keep_${r.keep}"))
        }
    },
    confirmButton = { if (may) TextButton(go) { Text(t(if (r.never) "rm_again" else "rm_never")) } },
    dismissButton = { TextButton(close) { Text(t("back")) } },
)
