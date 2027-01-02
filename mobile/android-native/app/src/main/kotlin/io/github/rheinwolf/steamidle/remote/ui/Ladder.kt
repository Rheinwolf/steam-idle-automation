package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.FilterChip
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.core.LadderList
import io.github.rheinwolf.steamidle.remote.core.LadderPage
import io.github.rheinwolf.steamidle.remote.core.LadderRow
import io.github.rheinwolf.steamidle.remote.core.joined
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. */
private class LadderTable(private val m: AppModel) {
    var page by mutableStateOf<LadderPage?>(null); private set
    var items by mutableStateOf<List<LadderRow>>(emptyList()); private set
    /** the list that is on the screen: until the new one is there, the old lines stay */
    private var shown: LadderList? = null
    private var asked: LadderList? = null

    suspend fun load(ask: LadderList, offset: Int = 0): LadderPage? {
        asked = ask
        val same = shown == ask
        val got = m.ladder(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50) ?: return null
        if (asked != ask) return null // something else is wanted by now
        items = joined(if (same) items else emptyList(), got.items, offset, got.total) { it.place }
        shown = ask; page = got
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
}

/** Everybody Steam Ladder named in its last answer (v4.0.7). */
@Composable
fun LadderScreen(m: AppModel, padding: PaddingValues) {
    var area by rememberSaveable { mutableStateOf("") }
    var words by rememberSaveable { mutableStateOf("") }
    val ask = LadderList(area, words)
    val table = remember(m.openId) { LadderTable(m) }; val p = table.page; val context = LocalContext.current
    val owner = LocalLifecycleOwner.current
    val at = m.details?.optJSONObject("rank")?.optJSONObject("ladder")?.optLong("at") ?: 0
    LaunchedEffect(table, ask, at, m.askingLadder) { // a new answer of Steam Ladder is a new list
        owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            if (ask.words.isNotEmpty()) delay(250) // still typing
            while (table.load(ask) == null) delay(20_000)
        }
    }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding) {
        item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(words, t("fc_search")) { words = it }
                if (p != null && p.areas.size > 1) Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    for (key in p.areas) FilterChip(key == area.ifEmpty { p.area }, { area = key }, { Text(t("d_area_$key")) })
                }
            }
        }
        item {
            Column(side.fillMaxWidth().padding(bottom = 8.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                if (p == null) Note("…") else if (p.names > 0) {
                    Note(t("d_ladder_state", number(p.names), moment(p.at)))
                    if (p.missing > 0) Note(t("d_ladder_missing", "#" + number(p.names), exactHours(p.missing, 0)))
                }
                m.ladderAsk?.let { AskLadder(m, it, onlyLoad = true) }
                TextButton({ context.go("https://steamladder.com/") }, shapes = ButtonDefaults.shapes()) { Text("steamladder.com") } // a condition of their API
            }
        }
        itemsIndexed(table.items, key = { _, r -> r.place }) { i, r ->
            LadderLine(r) { if (r.profile.isNotEmpty()) context.go(r.profile) }
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0) item { Note(t("d_ladder_none"), modifier = side) }
    }
}

/** One plain line: place and name on the left, the hours on the right; below the gap and how fast this one is. A tap opens the Steam profile. */
@Composable
private fun LadderLine(r: LadderRow, open: () -> Unit) {
    val c = MaterialTheme.colorScheme; val color = if (r.me) c.primary else c.onSurface
    Row(Modifier.fillMaxWidth().clickable(onClick = open).padding(horizontal = 16.dp, vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
        Column(Modifier.weight(1f)) {
            Text("#${number(r.place)}  ${r.name}", style = MaterialTheme.typography.bodyLarge, color = color)
            val below = listOfNotNull(
                r.gap?.takeIf { !r.me }?.let { t("d_ladder_gap") + ": " + (if (it > 0) "+" else if (it < 0) "−" else "") + exactHours(kotlin.math.abs(it), 0) },
                r.speed?.let { t("d_ladder_speed") + ": " + exactHours(it, 1) },
            ).joinToString(" · ")
            if (below.isNotEmpty()) Text(below, style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
        }
        Text(exactHours(r.hours, 0), style = MaterialTheme.typography.bodyLarge, color = color)
    }
}
