@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.material3.ButtonGroupDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.FilterChip
import androidx.compose.material3.ListItemDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.SegmentedListItem
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.ToggleButton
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
import io.github.rheinwolf.steamidle.remote.core.FriendAsk
import io.github.rheinwolf.steamidle.remote.core.FriendGame
import io.github.rheinwolf.steamidle.remote.core.FriendPage
import io.github.rheinwolf.steamidle.remote.core.FriendRow
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.joined
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)
private fun played(minutes: Int) = shortTime(minutes / 60.0)
/** "+ 12 h": the friend has more than I have, "− 3 h": less. The same everywhere, as on the PC. */
private fun gap(minutes: Int) = if (minutes == 0) "=" else (if (minutes > 0) "+ " else "− ") + played(Math.abs(minutes))

/** What the PC said about the friends, as long as the page is open. The phone keeps nothing of it. */
private class Table(private val m: AppModel) {
    var page by mutableStateOf<FriendPage?>(null); private set
    var people by mutableStateOf<List<FriendRow>>(emptyList()); private set
    var games by mutableStateOf<List<FriendGame>>(emptyList()); private set
    /** counts the taps on "Read again" and "Stop": the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: FriendAsk? = null
    private var shown: FriendAsk? = null
    private var opened = false
    val size get() = if (page?.view == FriendAsk.FRIENDS) people.size else games.size

    suspend fun load(ask: FriendAsk, offset: Int = 0): FriendPage? {
        asked = ask
        val same = shown == ask
        val got = m.friends(ask, offset, if (offset == 0 && same) size.coerceIn(50, 200) else 50, !opened) ?: return null
        if (asked != ask) return null // something else is wanted by now
        opened = true; shown = ask; page = got
        people = joined(if (same) people else emptyList(), got.people, offset, got.total) { it.id }
        games = joined(if (same) games else emptyList(), got.games, offset, got.total) { it.appid }
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && size < (page?.total ?: 0)) load(ask, size) }
    suspend fun tell(name: String, with: String = "") { if (m.command(name, if (with.isEmpty()) emptyMap() else mapOf("with" to with), quiet = true)) round++ }
}

/** Asks when the page opens or wants something else, and again and again while the PC reads. */
@Composable
private fun asking(m: AppModel, ask: FriendAsk): Table {
    val table = remember(m.openId) { Table(m) }
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.friendsOn) {
        if (m.friendsOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            if (ask.words.isNotEmpty()) delay(250) // still typing
            val pulse = Pulse()
            while (pulse.next { table.load(ask) }?.reading?.running != false || pulse.follows) pulse.rest(if (m.reach == Reach.Cloudflare) 6000 else 2500)
        }
    }
    return table
}

/** The ranking with the friends, and every game beside theirs (v3.2.1). */
@Composable
fun FriendsPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    var view by rememberSaveable { mutableStateOf("") } // "" = as set on the PC, until somebody taps
    var by by rememberSaveable { mutableStateOf("") }
    var both by rememberSaveable { mutableStateOf<Boolean?>(null) }
    var words by rememberSaveable { mutableStateOf("") }
    val table = asking(m, FriendAsk(view, by, both, words = words)); val p = table.page; val scope = rememberCoroutineScope()
    val games = view.ifEmpty { p?.view } == FriendAsk.GAMES
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
        item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(words, t("fc_search")) { words = it }
                Row(Modifier.fillMaxWidth(), Arrangement.spacedBy(ButtonGroupDefaults.ConnectedSpaceBetween)) {
                    ToggleButton(!games, { view = FriendAsk.FRIENDS }, Modifier.weight(1f), shapes = ButtonGroupDefaults.connectedLeadingButtonShapes(), contentPadding = PaddingValues(horizontal = 8.dp)) {
                        Text(t("fc_view_friends"), maxLines = 1, overflow = TextOverflow.Ellipsis)
                    }
                    ToggleButton(games, { view = FriendAsk.GAMES }, Modifier.weight(1f), shapes = ButtonGroupDefaults.connectedTrailingButtonShapes(), contentPadding = PaddingValues(horizontal = 8.dp)) {
                        Text(t("fc_view_games"), maxLines = 1, overflow = TextOverflow.Ellipsis)
                    }
                }
                Measures(p, { by = it }, if (games) ({ both = it }) else null)
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note(t("fc_loading"))
                val r = p.reading
                if (r.error.isNotEmpty()) note(t("fc_err_${r.error}"), warn = true)
                if (p.me != null && p.counted > 1) free {
                    Words(t("fc_line_place", number(p.me.place), number(p.counted)))
                    p.above?.let { Note(t("fc_line_above", it.name, played(it.ahead))) }
                    p.below?.let { Note(t("fc_line_below", it.name, played(-it.ahead))) }
                }
                if (r.running) note(if (r.total > 0) t("fc_reading", number(r.done), number(r.total)) else t("fc_loading"))
                else if (r.at == 0L) { if (r.error.isEmpty()) note(t("fc_never")) }
                else free { Note(t("fc_done", number(r.open), number(r.closed))); Note(t("fc_checked", recent(r.at))) }
                if (r.running) { if (m.can("friends_stop")) row(t("stop"), icon = R.drawable.ic_stop, end = 0) { scope.launch { table.tell("friends_stop") } } }
                else if (m.can("friends_load")) row(t("fc_load"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.tell("friends_load") } }
            }
        }
        if (p != null && p.view == FriendAsk.FRIENDS) itemsIndexed(table.people, key = { _, r -> "f${r.id}" }) { i, r ->
            Person(r, p.by, i, table.people.size) { open(Page.OneFriend(r)) }
            More(table, i)
        } else if (p != null) itemsIndexed(table.games, key = { _, g -> "g${g.appid}" }) { i, g ->
            Played(g, i, table.games.size, if (g.best.isEmpty()) "" else "${t("fc_col_best")}: ${g.best}, ${played(g.bestMinutes)}", played(g.mine), if (g.place > 0) "${g.place} / ${g.owners}" else "") { open(Page.GameInfo(g.appid, g.name)) }
            More(table, i)
        }
        if (p != null && p.total == 0 && p.reading.at > 0) item { Note(t("cl_empty"), modifier = side) }
        item { Note(t("fc_phone_note"), modifier = side.padding(top = 12.dp)) }
    }
}

/** The next part comes before the end is reached. */
@Composable
private fun More(table: Table, index: Int) { if (index >= table.size - 5) LaunchedEffect(table.size) { table.more() } }

/** All hours or the last two weeks, and only games that both have played. */
@Composable
private fun Measures(p: FriendPage?, by: (String) -> Unit, both: ((Boolean) -> Unit)?) = Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
    FilterChip(p?.by == "total", { by("total") }, { Text(t("fc_by_total")) })
    FilterChip(p?.by == "recent", { by("recent") }, { Text(t("fc_by_recent")) })
    if (both != null) FilterChip(p?.played == true, { both(p?.played != true) }, { Text(t("fc_played")) })
}

@Composable
private fun Person(r: FriendRow, by: String, index: Int, count: Int, open: () -> Unit) {
    val c = MaterialTheme.colorScheme; val shapes = ListItemDefaults.segmentedShapes(index, count)
    val name = if (r.me) t("fc_me") else r.name
    val below = when {
        r.state != "ok" -> t("fc_state_${r.state}")
        r.me -> "${t("fc_col_games")}: ${number(r.games)}"
        else -> "${t("fc_col_games")}: ${number(r.games)} · ${t("fc_col_shared")}: ${number(r.shared)}"
    }
    val end: @Composable () -> Unit = {
        if (r.state == "ok") Column(horizontalAlignment = Alignment.End) {
            Text(played(if (by == "recent") r.recent else r.minutes), style = MaterialTheme.typography.titleMedium)
            if (!r.me) Text(gap(r.ahead), style = MaterialTheme.typography.bodyMedium, color = if (r.ahead > 0) c.tertiary else c.onSurfaceVariant)
        }
    }
    val place: @Composable () -> Unit = { Text(if (r.place > 0) number(r.place) else "–", Modifier.width(32.dp), style = MaterialTheme.typography.titleLarge, color = c.primary, maxLines = 1) }
    val title: @Composable () -> Unit = { Text(name, style = MaterialTheme.typography.titleMedium, maxLines = 1, overflow = TextOverflow.Ellipsis) }
    if (r.me) Surface(side.fillMaxWidth(), shapes.shape, c.secondaryContainer) { // nothing to open behind yourself
        Row(Modifier.padding(horizontal = 16.dp, vertical = 12.dp), Arrangement.spacedBy(12.dp), Alignment.CenterVertically) {
            place()
            Column(Modifier.weight(1f)) { title(); Text(below, style = MaterialTheme.typography.bodyMedium) }
            end()
        }
    } else SegmentedListItem(
        onClick = open, shapes = shapes, modifier = side, colors = ListItemDefaults.segmentedColors(containerColor = c.surfaceContainer),
        leadingContent = place, supportingContent = { Text(below) }, trailingContent = end,
    ) { title() }
}

@Composable
private fun Played(g: FriendGame, index: Int, count: Int, below: String, value: String, fine: String, open: () -> Unit) = SegmentedListItem(
    onClick = open, shapes = ListItemDefaults.segmentedShapes(index, count), modifier = side, colors = ListItemDefaults.segmentedColors(containerColor = MaterialTheme.colorScheme.surfaceContainer),
    leadingContent = { Art(small(g.appid), g.name, Modifier.width(80.dp).height(38.dp).clip(MaterialTheme.shapes.medium)) },
    supportingContent = if (below.isEmpty()) null else ({ Text(below) }),
    trailingContent = {
        Column(horizontalAlignment = Alignment.End) {
            Text(value, style = MaterialTheme.typography.titleMedium)
            if (fine.isNotEmpty()) Text(fine, style = MaterialTheme.typography.bodyMedium)
        }
    },
) { Text(g.name, style = MaterialTheme.typography.titleMedium, maxLines = 2, overflow = TextOverflow.Ellipsis) }

/** One friend: every game both own, side by side. */
@Composable
fun OneFriendPage(m: AppModel, who: FriendRow, padding: PaddingValues, open: (Page) -> Unit) {
    var by by rememberSaveable { mutableStateOf("") }
    var both by rememberSaveable { mutableStateOf<Boolean?>(null) }
    var show by rememberSaveable { mutableStateOf("all") }
    var words by rememberSaveable { mutableStateOf("") }
    val table = asking(m, FriendAsk(FriendAsk.TOGETHER, by, both, who.id, show, words)); val p = table.page
    val scope = rememberCoroutineScope(); val context = LocalContext.current
    val state = p?.friend?.first ?: if (p == null) who.state else "error"
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (state == "ok" && who.state == "ok") free {
                    Fact(t("fc_col_total"), played(who.minutes))
                    Fact(t("fc_col_recent"), played(who.recent))
                    Fact(t("fc_col_games"), number(who.games))
                    if (who.place > 0) Fact(t("fc_col_ahead"), gap(who.ahead))
                }
                when (state) {
                    "ok" -> if (p != null) note(t("fc_line_two", number(p.common), number(p.more), who.name, number(p.less)))
                    "private", "no_hours" -> note(t("fc_why_$state", who.name))
                    else -> note(t("fc_state_$state"), warn = state == "error")
                }
                if (p?.reading?.running == true) note(if (p.reading.total > 0) t("fc_reading", number(p.reading.done), number(p.reading.total)) else t("fc_loading"))
                else p?.reading?.error?.takeIf { it.isNotEmpty() }?.let { note(t("fc_err_$it"), warn = true) }
                p?.friend?.second?.takeIf { it > 0 }?.let { note(t("fc_checked", recent(it))) }
                if (m.can("friends_load") && p?.friend != null && !p.reading.running) row(t("fc_again"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.tell("friends_load", who.id) } }
                who.profile?.let { link -> row(t("fc_profile"), icon = R.drawable.ic_group) { context.go(link) } }
            }
        }
        if (state == "ok") item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(words, t("fc_search")) { words = it }
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                    for ((key, label) in listOf("all" to "f_all", "ahead" to "fc_show_ahead", "behind" to "fc_show_behind")) FilterChip(show == key, { show = key }, { Text(t(label)) })
                }
                Measures(p, { by = it }) { both = it }
            }
        }
        if (p != null) itemsIndexed(table.games, key = { _, g -> "g${g.appid}" }) { i, g ->
            Played(g, i, table.games.size, "${t("fc_me")}: ${played(g.mine)} · ${who.name}: ${played(g.theirs)}", gap(g.theirs - g.mine), "") { open(Page.GameInfo(g.appid, g.name)) }
            More(table, i)
        }
        if (p != null && state == "ok" && p.total == 0) item { Note(t("cl_empty"), modifier = side) }
        item { Note(t("fc_phone_note"), modifier = side.padding(top = 12.dp)) }
    }
}
