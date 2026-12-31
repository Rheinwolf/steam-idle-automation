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
import io.github.rheinwolf.steamidle.remote.core.DiaryAsk
import io.github.rheinwolf.steamidle.remote.core.DiaryPage
import io.github.rheinwolf.steamidle.remote.core.DiaryRow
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
private class DiaryTable(private val m: AppModel) {
    var page by mutableStateOf<DiaryPage?>(null); private set
    var items by mutableStateOf<List<DiaryRow>>(emptyList()); private set
    /** the list that is on the screen: until the new one is there, the old lines keep their form */
    var shown by mutableStateOf<DiaryAsk?>(null); private set
    /** counts what was started from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: DiaryAsk? = null

    suspend fun load(ask: DiaryAsk, offset: Int = 0): DiaryPage? {
        asked = ask
        val same = shown == ask
        val got = m.diary(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50) ?: return null
        if (asked != ask) return null // something else is wanted by now
        items = (if (offset > 0) items.take(offset) + got.items else got.items + (if (same) items.drop(got.items.size) else emptyList()).take(maxOf(0, got.total - got.items.size))).distinctBy { it.id }
        shown = ask; page = got
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun look() { if (m.command("diary_look", quiet = true)) round++ }
}

/** The day as the PC writes it, "2026-12-29", in the words of this phone. */
private fun dayText(iso: String): String = SimpleDateFormat("yyyy-MM-dd HH", Locale.ROOT).parse("$iso 12", ParsePosition(0))?.let { day(it.time / 1000) } ?: iso

private fun played(seconds: Long): String = if (seconds < 60) lasted(seconds) else hoursMinutes((seconds / 60).toInt())
private fun inHours(minutes: Int): String = hours(minutes / 60.0) + " h"

/** The numbers of one period in one line, worded as at the PC. */
fun diaryText(p: DiaryPage, period: String): String = if (p.seconds == 0L) t("dy_empty") else listOfNotNull(
    t("dy_sum", played(p.seconds)), if (period != DiaryAsk.TODAY) t("dy_days", number(p.days)) else null, t("dy_most", played(p.longest)),
    if (p.before >= 0) t("dy_before", played(p.before)) else null,
).joinToString(" · ")

/** The play diary (v3.4.1): what was really played, without the idling, and the real hours of the library. */
@Composable
fun DiaryScreen(m: AppModel, padding: PaddingValues) {
    var show by rememberSaveable { mutableStateOf(DiaryAsk.GAMES) }
    var period by rememberSaveable { mutableStateOf(DiaryAsk.WEEK) }
    var words by rememberSaveable { mutableStateOf("") }
    var one by remember { mutableStateOf<DiaryRow?>(null) }
    val ask = DiaryAsk(show, period, words)
    val table = remember(m.openId) { DiaryTable(m) }; val p = table.page; val scope = rememberCoroutineScope()
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.diaryOn) {
        if (m.diaryOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            if (ask.words.isNotEmpty()) delay(250) // still typing
            var missed = 0; val pulse = Pulse()
            while (true) {
                val got = pulse.next { table.load(ask) }
                missed = if (got == null) missed + 1 else 0 // a PC that does not answer is not asked every other second for ever
                pulse.rest(if (got?.busy == false || missed >= 10) 30_000 else if (m.reach == Reach.Cloudflare) 6000 else 2000)
            }
        }
    }
    one?.let { r -> OneGame(r) { one = null } }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding) {
        item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(words, t("fc_search")) { words = it }
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                    for (key in DiaryAsk.SHOWS) FilterChip(show == key, { show = key }, { Text(t("dy_show_$key") + if (p == null) "" else " (${number(p.count(key))})") })
                }
                if (show != DiaryAsk.LIBRARY) Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                    for (key in DiaryAsk.PERIODS) FilterChip(period == key, { period = key }, { Text(t("dy_period_$key")) })
                }
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note("…")
                if (!p.on) note(t("dy_off"), warn = true) else if (!p.watch) note(t("dy_watch"), warn = true)
                if (p.failed && !p.loaded) note(t("dy_failed"), warn = true)
                for (g in p.playing) note(t("dy_now", g.name, clock(g.start), played(maxOf(0, p.now - g.start))))
                if (show != DiaryAsk.LIBRARY) note(diaryText(p, period))
                if (p.libraryTotal > 0) note(t("dy_library", hours(p.libraryTotal / 60.0), hours(p.libraryIdled / 60.0), hours((p.libraryTotal - p.libraryIdled) / 60.0)) + if (p.idleSince > 0) " " + t("dy_unknown", day(p.idleSince)) else "")
                if (p.since > 0) note(t("dy_since", day(p.since)))
                if (p.running) note(t("dy_reading"))
                else if (m.can("diary_look")) row(t("dy_look"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.look() } }
            }
        }
        val list = table.shown?.show ?: show
        itemsIndexed(table.items, key = { _, r -> r.id }) { i, r ->
            Entry(r, list) { one = r }
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && p.loaded) item { Note(t("cl_empty"), modifier = side) }
        item { Note(t("dy_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: what and when on the left, how long on the right. Only a game has more to say. */
@Composable
private fun Entry(r: DiaryRow, list: String, open: () -> Unit) {
    val c = MaterialTheme.colorScheme
    Surface(onClick = open, enabled = list == DiaryAsk.GAMES, color = c.surface) {
        Row(side.fillMaxWidth().padding(vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
            Column(Modifier.weight(1f)) {
                Text(if (list == DiaryAsk.DAYS) dayText(r.day) else r.name, style = MaterialTheme.typography.bodyLarge)
                Text(
                    when (list) {
                        DiaryAsk.DAYS -> r.name
                        DiaryAsk.SESSIONS -> moment(r.start) + " – " + if (day(r.start) == day(r.end)) clock(r.end) else moment(r.end)
                        DiaryAsk.LIBRARY -> t("dy_steam") + ": " + inHours(r.total) + if (r.idled > 0) " · " + t("dy_idled") + ": " + inHours(r.idled) else ""
                        else -> t("dy_last") + ": " + day(r.end)
                    }, style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant,
                )
            }
            Text(if (list == DiaryAsk.LIBRARY) inHours(r.own) else played(r.seconds), Modifier.widthIn(max = 160.dp), style = MaterialTheme.typography.bodyLarge, textAlign = TextAlign.End)
        }
    }
}

/** What is known about one game in the chosen period. */
@Composable
private fun OneGame(r: DiaryRow, close: () -> Unit) = AlertDialog(
    onDismissRequest = close, title = { Text(r.name) },
    text = {
        Column(Modifier.verticalScroll(rememberScrollState()), Arrangement.spacedBy(12.dp)) {
            for ((title, value) in listOfNotNull(
                t("dy_played") to played(r.seconds), t("dy_sessions") to number(r.sessions), t("dy_longest") to played(r.longest), t("dy_last") to moment(r.end),
                if (r.own >= 0) t("dy_own") to inHours(r.own) else null,
            )) Column { Text(value); Note(title) }
        }
    },
    confirmButton = { TextButton(close) { Text(t("back")) } },
)
