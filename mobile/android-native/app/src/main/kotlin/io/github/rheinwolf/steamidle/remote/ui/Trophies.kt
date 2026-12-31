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
import androidx.compose.material3.Surface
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
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.TrophyAsk
import io.github.rheinwolf.steamidle.remote.core.TrophyPage
import io.github.rheinwolf.steamidle.remote.core.TrophyRow
import io.github.rheinwolf.steamidle.remote.core.joined
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class TrophyTable(private val m: AppModel) {
    var page by mutableStateOf<TrophyPage?>(null); private set
    var items by mutableStateOf<List<TrophyRow>>(emptyList()); private set
    /** the list that is on the screen: until the new one is there, the old lines keep their form */
    var shown by mutableStateOf<TrophyAsk?>(null); private set
    /** counts what was started from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: TrophyAsk? = null
    private var opened = false

    suspend fun load(ask: TrophyAsk, offset: Int = 0): TrophyPage? {
        asked = ask
        val same = shown == ask
        val got = m.trophies(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50, !opened) ?: return null
        opened = true
        if (asked != ask) return null // something else is wanted by now
        items = joined(if (same) items else emptyList(), got.items, offset, got.total) { it.id }
        shown = ask; page = got
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun tell(action: String) { if (m.command(action, quiet = true)) round++ }
}

/** Never a flat zero for something that somebody has. */
fun rarity(v: Double): String = (if (v < 0.1) "< " else "") + String.format(Texts.locale, "%.1f", maxOf(0.1, v)) + " %"

/** How many there are of each rarity, worded as at the PC. */
fun trophySteps(p: TrophyPage): String = p.steps.mapIndexed { i, (to, n) ->
    (if (i == 0) t("tr_first", "$to %") else t("tr_step", "${p.steps[i - 1].first} %", "$to %")) + ": " + number(n)
}.joinToString(" · ")

/** The trophy cabinet (v3.4.3): the rarest achievements of the whole library. */
@Composable
fun TrophyScreen(m: AppModel, padding: PaddingValues) {
    var show by rememberSaveable { mutableStateOf(TrophyAsk.RAREST) }
    var own by rememberSaveable { mutableStateOf<Boolean?>(null) } // null = as the PC wants it
    var game by rememberSaveable { mutableIntStateOf(0) }
    var gameName by rememberSaveable { mutableStateOf("") }
    var words by rememberSaveable { mutableStateOf("") }
    val ask = TrophyAsk(show, own, if (show == TrophyAsk.GAMES) 0 else game, words)
    val table = remember(m.openId) { TrophyTable(m) }; val p = table.page; val scope = rememberCoroutineScope()
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.trophiesOn) {
        if (m.trophiesOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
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
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                    for (key in TrophyAsk.SHOWS) FilterChip(show == key, { show = key }, { Text(t("tr_show_$key") + if (p == null) "" else " (${number(p.count(key))})") })
                }
                if (game > 0 && show != TrophyAsk.GAMES) FilterChip(true, { game = 0; gameName = "" }, { Text("$gameName  ✕") })
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note("…")
                if (p.error.isNotEmpty() && !p.running) note(t("tr_err_${p.error}"), warn = true)
                if (p.unlocked > 0) free {
                    Text(t("tr_sum", number(p.unlocked), number(p.points), number(p.count(TrophyAsk.GAMES)), number(p.perfect)))
                    Note(trophySteps(p))
                    if (p.leftOut > 0) Note(t("tr_left_out", number(p.leftOut)))
                }
                switch(t("tr_own"), own ?: p.own, t("tr_own_hint")) { own = it }
                if (p.running) {
                    note(if (p.todo > 0) t("tr_progress", number(p.done), number(p.todo)) else t("tr_reading"))
                    if (m.can("trophy_stop")) row(t("stop"), icon = R.drawable.ic_stop, end = 0) { scope.launch { table.tell("trophy_stop") } }
                } else {
                    if (p.at > 0) note(t("tr_at", moment(p.at))) else if (p.error.isEmpty()) note(t("tr_never"))
                    if (m.can("trophy_look")) row(t("tr_look"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.tell("trophy_look") } }
                }
            }
        }
        val list = table.shown?.show ?: show
        itemsIndexed(table.items, key = { _, r -> r.id }) { i, r ->
            TrophyLine(r, list) { game = r.appid; gameName = r.game; show = TrophyAsk.RAREST }
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && !p.running) item { Note(t("tr_empty"), modifier = side) }
        item { Note(t("tr_points"), modifier = side.padding(top = 12.dp)) }
        item { Note(t("tr_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: the achievement and its game on the left, how many players have it on the right. A game opens its own achievements. */
@Composable
private fun TrophyLine(r: TrophyRow, list: String, open: () -> Unit) {
    val c = MaterialTheme.colorScheme; val game = list == TrophyAsk.GAMES
    Surface(onClick = open, enabled = game, color = c.surface) {
        Row(side.fillMaxWidth().padding(vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
            Column(Modifier.weight(1f)) {
                Text(if (game) r.game else r.title, style = MaterialTheme.typography.bodyLarge)
                for (line in if (game) listOf("${number(r.unlocked)}/${number(r.of)}" + (if (r.rare > 0) " · ${t("tr_rare")}: ${number(r.rare)}" else "") + if (r.rarest >= 0) " · ${t("tr_rarest")}: ${rarity(r.rarest)}" else "")
                else listOf(r.game + if (r.at > 0) " · " + day(r.at) else "", r.text)) if (line.isNotEmpty()) Text(line, style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
            }
            Column(horizontalAlignment = Alignment.End) {
                Text(if (game) number(r.points) else rarity(r.percent), style = MaterialTheme.typography.bodyLarge)
                if (game) Text(t("tr_col_points"), style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
            }
        }
    }
}
