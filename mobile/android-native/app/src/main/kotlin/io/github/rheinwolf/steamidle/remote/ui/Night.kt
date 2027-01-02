@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Checkbox
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.FilterChip
import androidx.compose.material3.ListItemDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.SegmentedListItem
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
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.NightAsk
import io.github.rheinwolf.steamidle.remote.core.NightGame
import io.github.rheinwolf.steamidle.remote.core.NightPage
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.joined
import io.github.rheinwolf.steamidle.remote.core.short
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class NightTable(private val m: AppModel) {
    var page by mutableStateOf<NightPage?>(null); private set
    var items by mutableStateOf<List<NightGame>>(emptyList()); private set
    /** the game that was drawn, until the group changes */
    var drawn by mutableStateOf<NightGame?>(null); private set
    /** counts what was started from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: NightAsk? = null
    private var shown: NightAsk? = null
    private var read: NightAsk? = null

    suspend fun load(ask: NightAsk, offset: Int = 0): NightPage? {
        if (asked?.with != ask.with) drawn = null
        asked = ask
        val same = shown == ask
        // the PC may read what a group lacks once, and once more when it was busy with the group before
        val opened = offset == 0 && (read == null || read?.with != ask.with || page?.running == true)
        val got = m.night(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50, opened = opened) ?: return null
        if (opened) read = ask
        if (asked != ask) return null // something else is wanted by now
        items = joined(if (same) items else emptyList(), got.items, offset, got.total) { it.appid }
        shown = ask; page = got
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun roll(ask: NightAsk) { m.night(ask, 0, 1, roll = true)?.let { if (asked == ask) drawn = it.drawn } }
    suspend fun tell(name: String, vararg more: Pair<String, String>): Boolean = m.command(name, more.toMap(), quiet = true).also { if (it) round++ }
}

/** Who has it, in words: everyone, one copy is enough, or the names of those who lack it. */
private fun has(g: NightGame) = if (g.state == "share" || g.missing.isEmpty()) t("ng_state_${if (g.state == "share") "share" else "all"}") else t("ng_lacks", g.missing.joinToString { it.ifEmpty { t("ng_me") } })

/** What several friends can play together tonight (v3.6.7). */
@Composable
fun NightScreen(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    var with by rememberSaveable { mutableStateOf<String?>(null) } // null = the group of the PC, until somebody taps
    var kind by rememberSaveable { mutableStateOf("") }
    var show by rememberSaveable { mutableStateOf("") }
    var played by rememberSaveable { mutableStateOf("") }
    var sort by rememberSaveable { mutableStateOf("") }
    var words by rememberSaveable { mutableStateOf("") }
    var choosing by rememberSaveable { mutableStateOf(false) }
    var naming by rememberSaveable { mutableStateOf(false) }
    val ask = NightAsk(with?.split(",")?.filter { it.isNotEmpty() }, kind, show, played, sort, words)
    val table = remember(m.openId) { NightTable(m) }; val p = table.page
    val scope = rememberCoroutineScope(); val context = LocalContext.current; val owner = LocalLifecycleOwner.current
    fun choose(ids: List<String>) { with = ids.joinToString(",") }
    LaunchedEffect(table, ask, table.round, m.nightOn) {
        if (m.nightOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            if (ask.words.isNotEmpty() || ask.with != null) delay(300) // still typing, or ticking one friend after the other
            var missed = 0; val pulse = Pulse()
            while (true) {
                val got = pulse.next { table.load(ask) }
                missed = if (got == null) missed + 1 else 0 // a PC that does not answer is not asked every other second for ever
                pulse.rest(if (got?.running == false || missed >= 10) 30_000 else if (m.reach == Reach.Cloudflare) 6000 else 2000)
            }
        }
    }
    if (choosing && p != null) People(p, ask.with ?: p.chosen.map { it.id }, ::choose) { choosing = false }
    if (naming && p != null) GroupName(p.group, { naming = false }) { name ->
        naming = false
        scope.launch { table.tell("night_save", "name" to name, "with" to p.chosen.joinToString(",") { it.id }) }
    }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
        item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Rows(modifier = Modifier) {
                    if (p == null) return@Rows note("…")
                    row(t("ng_who"), p.chosen.joinToString { it.name }.ifEmpty { t("ng_pick_one") }, R.drawable.ic_group) { choosing = true }
                    p.chosen.filter { it.unknown }.takeIf { it.isNotEmpty() }?.let { who -> note(t("ng_unknown", who.joinToString { it.name })) }
                    if (p.chosen.isNotEmpty() && m.can("night_save")) row(t("ng_save"), icon = R.drawable.ic_add, end = 0) { naming = true }
                    if (p.group.isNotEmpty() && m.can("night_forget")) row(t("ng_forget"), p.group, R.drawable.ic_delete, end = 0) { scope.launch { table.tell("night_forget", "name" to p.group) } }
                }
                if (p != null && p.groups.isNotEmpty()) Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp)) {
                    for (g in p.groups) FilterChip(p.group == g.name, { choose(g.ids) }, { Text(g.name) })
                }
            }
        }
        if (p != null && p.chosen.isNotEmpty()) item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(words, t("fc_search")) { words = it }
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp)) {
                    for (key in NightAsk.SHOWS) FilterChip(p.show == key, { show = key }, { Text(t("ng_show_$key") + if (key == NightAsk.ANY) "" else " (${number(p.count(key))})") })
                }
                Rows(modifier = Modifier) {
                    choice(t("ng_kind"), p.kind, NightAsk.KINDS.map { it to t("ng_kind_$it") }) { kind = it }
                    choice(t("ng_played"), p.played, NightAsk.PLAYED.map { it to t("ng_played_$it") }) { played = it }
                    choice(t("ng_sort"), p.sort, NightAsk.SORTS.map { it to t("ng_sort_$it") }) { sort = it }
                }
            }
        }
        if (p != null) item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p.error.isNotEmpty() && !p.running) note(t("fc_err_${p.error}"), warn = true)
                if (p.running) note(if (p.todo <= 0) t("fc_loading") else if (p.step == "people") t("fc_reading", number(minOf(p.done + 1, p.todo)), number(p.todo)) else t("ng_reading_${if (p.step == "prices") "prices" else "store"}", number(minOf(p.done, p.todo)), number(p.todo)))
                if (p.left > 0) note(t("ng_left", number(p.left)))
                table.drawn?.let { g -> free { Text(t("ng_drawn", g.name), style = MaterialTheme.typography.titleLarge); Note(has(g)) } }
                if (p.total > 0) {
                    row(t("ng_draw"), icon = R.drawable.ic_redeem, end = 0) { scope.launch { table.roll(ask) } }
                    row(t("ng_copy"), icon = R.drawable.ic_content_copy, end = 0) { scope.launch { m.night(ask, 0, 1, text = true)?.text?.takeIf { it.isNotEmpty() }?.let { context.copy(it); m.message = t("ng_copied") } } }
                }
                if (p.running) { if (m.can("night_stop")) row(t("stop"), icon = R.drawable.ic_stop, end = 0) { scope.launch { table.tell("night_stop") } } }
                else if (m.can("night_load")) row(t("fc_load"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.tell("night_load", "with" to p.chosen.joinToString(",") { it.id }) } }
            }
        }
        itemsIndexed(table.items, key = { _, g -> g.appid }) { i, g ->
            Together(g, i, table.items.size) { if ("" in g.missing) context.go("https://store.steampowered.com/app/${g.appid}/") else open(Page.GameInfo(g.appid, g.name)) } // the library has no page for a game that is not in it
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && p.chosen.isNotEmpty() && !p.running) item { Note(t("cl_empty"), modifier = side) }
        item { Note(t("ng_no_max"), modifier = side.padding(top = 12.dp)) }
        item { Note(t("ng_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

@Composable
private fun Together(g: NightGame, index: Int, count: Int, open: () -> Unit) = SegmentedListItem(
    onClick = open, shapes = ListItemDefaults.segmentedShapes(index, count), modifier = side, colors = ListItemDefaults.segmentedColors(containerColor = MaterialTheme.colorScheme.surfaceContainer),
    leadingContent = { Art(small(g.appid), g.name, Modifier.width(80.dp).height(38.dp).clip(MaterialTheme.shapes.medium)) },
    supportingContent = {
        Column {
            Text(has(g))
            Text(listOfNotNull(shortTime(g.minutes / 60.0), if (g.reviews < 0) null else t("ng_col_reviews") + ": ${g.reviews} %").joinToString(" · "))
        }
    },
    trailingContent = {
        if (g.missing.isNotEmpty() && g.state != "share") Column(horizontalAlignment = Alignment.End) {
            Text(if (g.free) t("ng_free_game") else g.price, style = MaterialTheme.typography.titleMedium)
            if (g.cut > 0) Text("−${g.cut} %", style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.tertiary)
        }
    },
) { Text(g.name, style = MaterialTheme.typography.titleMedium, maxLines = 2, overflow = TextOverflow.Ellipsis) }

/** Everybody who may be ticked; those who are ticked when the list opens stand on top. */
@Composable
private fun People(p: NightPage, ticked: List<String>, choose: (List<String>) -> Unit, close: () -> Unit) {
    var words by rememberSaveable { mutableStateOf("") }
    val first = remember { ticked.toSet() }
    val shown = p.people.filter { it.name.contains(words.trim(), true) }.sortedBy { it.id !in first }
    AlertDialog(
        onDismissRequest = close, title = { Text(t("ng_who")) },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                Search(words, t("ng_find")) { words = it }
                if (ticked.size >= p.most) Note(t("ng_full", number(p.most)))
                LazyColumn(Modifier.heightIn(max = 380.dp)) {
                    items(shown, key = { it.id }) { f ->
                        val on = f.id in ticked; val may = on || ticked.size < p.most
                        Row(Modifier.fillMaxWidth().clickable(may) { choose(if (on) ticked - f.id else ticked + f.id) }.padding(vertical = 2.dp), Arrangement.spacedBy(4.dp), Alignment.CenterVertically) {
                            Checkbox(on, null, Modifier.padding(12.dp), enabled = may)
                            Column(Modifier.weight(1f)) {
                                Text(f.name, style = MaterialTheme.typography.bodyLarge)
                                if (f.unknown) Note(t("fc_state_private"))
                            }
                        }
                    }
                }
            }
        },
        confirmButton = { TextButton(close) { Text(t("f_done")) } },
    )
}

@Composable
private fun GroupName(now: String, close: () -> Unit, save: (String) -> Unit) {
    var name by rememberSaveable { mutableStateOf(now) }
    AlertDialog(
        onDismissRequest = close, title = { Text(t("ng_save")) },
        text = { OutlinedTextField(name, { name = it.short(40) }, label = { Text(t("ng_save_name")) }, singleLine = true) },
        confirmButton = { TextButton({ save(name.trim()) }, enabled = name.isNotBlank()) { Text(t("pcset_save")) } },
        dismissButton = { TextButton(close) { Text(t("cancel")) } },
    )
}
