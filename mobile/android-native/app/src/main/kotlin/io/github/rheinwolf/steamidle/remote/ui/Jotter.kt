package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Checkbox
import androidx.compose.material3.FilterChip
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Slider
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
import androidx.compose.runtime.saveable.Saver
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.stateDescription
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.core.JotterAsk
import io.github.rheinwolf.steamidle.remote.core.JotterPage
import io.github.rheinwolf.steamidle.remote.core.JotterRow
import io.github.rheinwolf.steamidle.remote.core.PileAsk
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Rating
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import org.json.JSONObject
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import kotlin.math.roundToInt

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class JotterTable(private val m: AppModel) {
    var page by mutableStateOf<JotterPage?>(null); private set
    var items by mutableStateOf<List<JotterRow>>(emptyList()); private set
    /** counts what was written from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: JotterAsk? = null
    private var shown: JotterAsk? = null

    suspend fun load(ask: JotterAsk, offset: Int = 0): JotterPage? {
        asked = ask
        val same = shown == ask
        val got = m.jotter(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50) ?: return null
        if (asked != ask) return null // something else is wanted by now
        shown = ask; page = got
        items = (if (offset > 0) items.take(offset) + got.items else got.items + (if (same) items.drop(got.items.size) else emptyList()).take(maxOf(0, got.total - got.items.size))).distinctBy { it.appid }
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun write(changes: Map<String, Any>): Boolean = m.command("jot_set", changes, quiet = true).also { if (it) round++ }
}

private fun stateText(r: JotterRow): String = if (r.state.isEmpty()) "" else t("pl_state_${r.state}") + if (r.hand) " ✋" else ""

/** How many notes there are and what the games are worth, worded as at the PC. */
fun jotterText(p: JotterPage): String {
    val noted = p.count(JotterAsk.NOTED); val rated = p.count(JotterAsk.RATED)
    if (noted == 0 && rated == 0) return t("jo_empty")
    return listOfNotNull(t("jo_sum", number(noted)), if (rated > 0) t("jo_sum_rated", number(rated), Rating.text(p.average, p.scale)) else null).joinToString(" · ")
}

private val keepRow = Saver<JotterRow?, String>(save = { it?.json()?.toString().orEmpty() }, restore = { if (it.isEmpty()) null else JotterRow(JSONObject(it)) })

/** The own notes about the games (v3.5.5): where the person stopped, what a game is worth, and whether it is done; a phone that may control can write. */
@Composable
fun JotterScreen(m: AppModel, padding: PaddingValues) {
    var show by rememberSaveable { mutableStateOf(JotterAsk.NOTED) }
    var words by rememberSaveable { mutableStateOf("") }
    var one by rememberSaveable(stateSaver = keepRow) { mutableStateOf(null) } // what is being written outlives a turn of the phone
    val ask = JotterAsk(show, words)
    val table = remember(m.openId) { JotterTable(m) }; val p = table.page
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.jotterOn) {
        if (m.jotterOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            if (ask.words.isNotEmpty()) delay(250) // still typing
            var missed = 0; var seen = 0; val pulse = Pulse()
            while (true) {
                val got = pulse.next { table.load(ask) }
                missed = if (got == null) missed + 1 else 0 // a PC that does not answer is not asked every other second for ever
                if (got?.loaded == true) seen++ // the first answer may be older than the file
                pulse.rest(if (seen >= 2 || missed >= 10) 30_000 else if (m.reach == Reach.Cloudflare) 6000 else 2000)
            }
        }
    }
    one?.let { r -> OneNote(r, p?.scale ?: Rating.SCALES[0], p?.max ?: 2000, m.can("jot_set"), { one = null }) { table.write(it) } }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding) {
        item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(words, t("fc_search")) { words = it }
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                    for (key in JotterAsk.SHOWS) FilterChip(show == key, { show = key }, { Text(t("jo_show_$key") + if (p == null) "" else " (${number(p.count(key))})") })
                }
            }
        }
        item { Rows(modifier = side.padding(bottom = 12.dp)) { note(if (p?.loaded == true) jotterText(p) else "…") } }
        itemsIndexed(table.items, key = { _, r -> r.appid }) { i, r ->
            Entry(r, p?.scale ?: Rating.SCALES[0]) { one = r }
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && p.loaded) item { Note(t("cl_empty"), modifier = side) }
        item { Note(t("jo_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: the game and the beginning of its note on the left, the rating and the state on the right. */
@Composable
private fun Entry(r: JotterRow, scale: String, open: () -> Unit) {
    val c = MaterialTheme.colorScheme
    Surface(onClick = open, color = c.surface) {
        Row(side.fillMaxWidth().padding(vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
            Column(Modifier.weight(1f)) {
                Text((if (r.pin) "📌 " else "") + r.name, style = MaterialTheme.typography.bodyLarge)
                if (r.line.isNotEmpty()) Text(r.line, style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant, maxLines = 2, overflow = TextOverflow.Ellipsis)
            }
            Column(Modifier.widthIn(max = 140.dp), horizontalAlignment = Alignment.End) {
                if (r.rating > 0) Text(Rating.text(r.rating, scale), style = MaterialTheme.typography.bodyLarge)
                if (r.state.isNotEmpty()) Text(stateText(r), style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
            }
        }
    }
}

/** The page of one game. [save] says whether the PC took it; until then nothing that was written goes away. */
@Composable
private fun OneNote(r: JotterRow, scale: String, max: Int, may: Boolean, close: () -> Unit, save: suspend (Map<String, Any>) -> Boolean) {
    var text by rememberSaveable(r.appid) { mutableStateOf(r.text) }
    var rating by rememberSaveable(r.appid) { mutableIntStateOf(r.rating) }
    var pin by rememberSaveable(r.appid) { mutableStateOf(r.pin) }
    var state by rememberSaveable(r.appid) { mutableStateOf(if (r.hand) r.state else "") }
    var busy by remember { mutableStateOf(false) }; var failed by remember { mutableStateOf(false) }
    val scope = rememberCoroutineScope()
    val letters = text.trim().let { it.codePointCount(0, it.length) } // the PC counts an emoji as one
    val changes = r.changes(text, rating, pin, if (r.state.isEmpty()) null else state)
    AlertDialog(
        onDismissRequest = { if (changes.isEmpty()) close() }, title = { Text(r.name) }, // a tap beside it does not throw a text away
        text = {
            Column(Modifier.verticalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp)) {
                Text(listOfNotNull(stateText(r).ifEmpty { null }, if (r.here) hours(r.minutes / 60.0) + " h" else null).joinToString(" · "))
                if (!may) {
                    if (r.text.isNotEmpty()) Text(r.text)
                    if (r.rating > 0) Text("${t("jo_rating")}: ${Rating.text(r.rating, scale)}")
                } else {
                    OutlinedTextField(text, { text = it }, Modifier.fillMaxWidth(), label = { Text(t("jo_note")) }, placeholder = { Text(t("jo_text")) }, minLines = 4, maxLines = 10, isError = letters > max,
                        supportingText = { Text(t("jo_letters", number(letters), number(max))) })
                    TextButton({ text += (if (text.isEmpty() || text.endsWith("\n")) "" else "\n") + SimpleDateFormat("yyyy-MM-dd", Locale.ROOT).format(Date()) + ": " }) { Text(t("jo_date")) }
                    val said = Rating.text(rating, scale).ifEmpty { t("jo_no_rating") }; val most = Rating.most(scale)
                    Text("${t("jo_rating")}: $said")
                    Slider(Rating.step(rating, scale).toFloat(), { v -> v.roundToInt().let { if (it != Rating.step(rating, scale)) rating = Rating.points(it, scale) } }, valueRange = 0f..most.toFloat(), steps = if (most > 10) 0 else most - 1,
                        modifier = Modifier.semantics { contentDescription = t("jo_rating"); stateDescription = said })
                    Row(Modifier.fillMaxWidth().heightIn(min = 48.dp).clickable(role = Role.Checkbox) { pin = !pin }, Arrangement.spacedBy(12.dp), Alignment.CenterVertically) { Checkbox(pin, null); Text(t("jo_pin")) }
                    if (r.state.isNotEmpty()) {
                        Note(t("jo_state"))
                        Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp)) {
                            for (key in listOf("") + PileAsk.MARKS) FilterChip(state == key, { state = key }, { Text(t(if (key.isEmpty()) "jo_auto" else "pl_state_$key")) })
                        }
                    }
                    if (!r.empty) TextButton({ text = ""; rating = 0; pin = false }) { Text(t("jo_clear")) } // gone only once it is saved
                }
                if (failed) Text(t("jo_failed"), color = MaterialTheme.colorScheme.error)
                if (r.at > 0 && !r.empty) Note("${t("jo_at")}: ${day(r.at)}")
            }
        },
        confirmButton = {
            if (may) TextButton({ busy = true; scope.launch { failed = !save(changes); if (!failed) close(); busy = false } }, enabled = changes.isNotEmpty() && !busy && letters <= max) { Text(t("pcset_save")) }
        },
        dismissButton = { TextButton(close) { Text(t(if (may) "cancel" else "back")) } },
    )
}
