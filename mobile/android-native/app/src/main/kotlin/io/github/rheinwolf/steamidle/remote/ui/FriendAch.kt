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
import io.github.rheinwolf.steamidle.remote.core.AchAsk
import io.github.rheinwolf.steamidle.remote.core.AchGame
import io.github.rheinwolf.steamidle.remote.core.AchLine
import io.github.rheinwolf.steamidle.remote.core.AchPage
import io.github.rheinwolf.steamidle.remote.core.AchPerson
import io.github.rheinwolf.steamidle.remote.core.FriendAsk
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.joined
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)
private fun share(v: Double) = String.format(Texts.locale, "%.1f %%", v)
/** In what is counted: a number of achievements or games, or the average in percent. */
private fun amount(v: Double, by: String) = if (by == "average") share(v) else number(Math.round(v))
/** "+ 12": the friend has more than I have, "− 3": less. The same everywhere, as on the PC. */
private fun gap(v: Double, by: String = "") = if (v == 0.0) "=" else (if (v > 0) "+ " else "− ") + amount(Math.abs(v), by)
/** The day, a plain "yes" when Steam does not say when, "–" when it is still locked. */
private fun since(at: Long?) = if (at == null) "–" else if (at == 0L) t("fa_yes") else day(at)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class AchTable(private val m: AppModel) {
    var page by mutableStateOf<AchPage?>(null); private set
    var people by mutableStateOf<List<AchPerson>>(emptyList()); private set
    var games by mutableStateOf<List<AchGame>>(emptyList()); private set
    var lines by mutableStateOf<List<AchLine>>(emptyList()); private set
    /** counts the taps on "Read again" and "Stop": the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: AchAsk? = null
    private var shown: AchAsk? = null
    private var opened = false
    private var again = false
    val size get() = when (page?.view) { FriendAsk.FRIENDS -> people.size; AchAsk.GAME -> lines.size; else -> games.size }

    suspend fun load(ask: AchAsk, offset: Int = 0): AchPage? {
        asked = ask
        val same = shown == ask
        val got = m.friendAch(ask, offset, if (offset == 0 && same) size.coerceIn(50, 200) else 50, !opened, again && offset == 0) ?: return null
        if (asked != ask) return null // something else is wanted by now
        if (offset == 0) again = false
        opened = true; shown = ask; page = got
        people = joined(if (same) people else emptyList(), got.people, offset, got.total) { it.id }
        games = joined(if (same) games else emptyList(), got.games, offset, got.total) { it.appid }
        lines = if (offset > 0) lines.take(offset) + got.lines else got.lines + (if (same) lines.drop(got.lines.size) else emptyList()).take(maxOf(0, got.total - got.lines.size)) // two may have the same name
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && size < (page?.total ?: 0)) load(ask, size) }
    suspend fun tell(name: String, with: String = "") { if (m.command(name, if (with.isEmpty()) emptyMap() else mapOf("with" to with), quiet = true)) round++ }
    /** One game: the PC asks Steam once more. */
    fun anew() { again = true; round++ }
}

/** Asks when the page opens or wants something else, and again and again while the PC reads. */
@Composable
private fun asking(m: AppModel, ask: AchAsk): AchTable {
    val table = remember(m.openId) { AchTable(m) }
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.friendAchOn) {
        if (m.friendAchOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            if (ask.words.isNotEmpty()) delay(250) // still typing
            val pulse = Pulse()
            while (pulse.next { table.load(ask) }?.let { it.reading.running || it.loading } != false || pulse.follows) pulse.rest(if (m.reach == Reach.Cloudflare) 6000 else if (ask.view == AchAsk.GAME) 1200 else 2500)
        }
    }
    return table
}

/** The ranking with the friends by achievements, and every game beside theirs (v3.2.6). */
@Composable
fun FriendAchPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    var view by rememberSaveable { mutableStateOf("") } // "" = as set on the PC, until somebody taps
    var by by rememberSaveable { mutableStateOf("") }
    var both by rememberSaveable { mutableStateOf<Boolean?>(null) }
    var words by rememberSaveable { mutableStateOf("") }
    val table = asking(m, AchAsk(view, by, both, words = words)); val p = table.page; val scope = rememberCoroutineScope()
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
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                    if (games) FilterChip(p?.played == true, { both = p?.played != true }, { Text(t("fa_started")) })
                    else for (key in listOf("unlocked", "perfect", "average")) FilterChip(p?.by == key, { by = key }, { Text(t("fa_by_$key")) })
                }
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note(t("fa_loading"))
                val r = p.reading
                if (r.error.isNotEmpty()) note(t("fc_err_${r.error}"), warn = true)
                if (p.me != null && p.counted > 1) free {
                    Words(t("fc_line_place", number(p.me.place), number(p.counted)))
                    p.above?.let { Note(t("fa_line_above", it.name, amount(it.ahead, p.by))) }
                    p.below?.let { Note(t("fa_line_below", it.name, amount(-it.ahead, p.by))) }
                }
                if (r.running) note(if (r.total > 0) t("fc_reading", number(r.done), number(r.total)) else t("fa_loading"))
                else if (r.at == 0L) { if (r.error.isEmpty()) note(t("fc_never")) }
                else free { Note(t("fa_done", number(r.open), number(r.closed))); Note(t("fc_checked", recent(r.at))) }
                if (r.running) { if (m.can("friend_ach_stop")) row(t("stop"), icon = R.drawable.ic_stop, end = 0) { scope.launch { table.tell("friend_ach_stop") } } }
                else if (m.can("friend_ach_load")) row(t("fc_load"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.tell("friend_ach_load") } }
            }
        }
        if (p != null && p.view == FriendAsk.FRIENDS) itemsIndexed(table.people, key = { _, r -> "f${r.id}" }) { i, r ->
            Person(r, p.by, i, table.people.size) { open(Page.OneFriendAch(r)) }
            More(table, i)
        } else if (p != null) itemsIndexed(table.games, key = { _, g -> "g${g.appid}" }) { i, g ->
            Compared(g, i, table.games.size, if (g.best.isEmpty()) "" else "${t("fa_col_best")}: ${g.best}, ${number(g.bestCount)}", "${number(g.mine)} / ${number(g.all)}", if (g.place > 0) "${g.place} / ${g.owners}" else "") {
                open(Page.GameAch(g.appid, g.name, g.bestId))
            }
            More(table, i)
        }
        if (p != null && p.total == 0 && p.reading.at > 0) item { Note(t("cl_empty"), modifier = side) }
        item { Note(t("fc_phone_note"), modifier = side.padding(top = 12.dp)) }
    }
}

/** The next part comes before the end is reached. */
@Composable
private fun More(table: AchTable, index: Int) { if (index >= table.size - 5) LaunchedEffect(table.size) { table.more() } }

@Composable
private fun Person(r: AchPerson, by: String, index: Int, count: Int, open: () -> Unit) {
    val c = MaterialTheme.colorScheme; val shapes = ListItemDefaults.segmentedShapes(index, count)
    // what is not counted at the moment stands below
    val below = if (r.state != "ok") t("fc_state_${r.state}") else listOfNotNull(
        if (by != "unlocked") "${t("fa_col_unlocked")}: ${number(r.unlocked)}" else null,
        if (by != "perfect") "${t("fa_col_perfect")}: ${number(r.perfect)}" else null,
        if (by != "average") "${t("fa_col_average")}: ${share(r.average)}" else null,
    ).joinToString(" · ")
    val end: @Composable () -> Unit = {
        if (r.state == "ok") Column(horizontalAlignment = Alignment.End) {
            Text(amount(r.value(by), by), style = MaterialTheme.typography.titleMedium)
            if (!r.me) Text(gap(r.ahead, by), style = MaterialTheme.typography.bodyMedium, color = if (r.ahead > 0) c.tertiary else c.onSurfaceVariant)
        }
    }
    val place: @Composable () -> Unit = { Text(if (r.place > 0) number(r.place) else "–", Modifier.width(32.dp), style = MaterialTheme.typography.titleLarge, color = c.primary, maxLines = 1) }
    val title: @Composable () -> Unit = { Text(if (r.me) t("fc_me") else r.name, style = MaterialTheme.typography.titleMedium, maxLines = 1, overflow = TextOverflow.Ellipsis) }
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
private fun Compared(g: AchGame, index: Int, count: Int, below: String, value: String, fine: String, open: () -> Unit) = SegmentedListItem(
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
fun OneFriendAchPage(m: AppModel, who: AchPerson, padding: PaddingValues, open: (Page) -> Unit) {
    var both by rememberSaveable { mutableStateOf<Boolean?>(null) }
    var show by rememberSaveable { mutableStateOf("all") }
    var words by rememberSaveable { mutableStateOf("") }
    val table = asking(m, AchAsk(FriendAsk.TOGETHER, "", both, who.id, show, words)); val p = table.page
    val scope = rememberCoroutineScope(); val context = LocalContext.current
    val state = p?.friend?.first ?: if (p == null) who.state else "error"
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (state == "ok" && who.state == "ok") free {
                    Fact(t("fa_col_unlocked"), number(who.unlocked))
                    Fact(t("fa_col_perfect"), number(who.perfect))
                    Fact(t("fa_col_average"), share(who.average))
                    Fact(t("fa_col_started"), number(who.started))
                }
                when (state) {
                    "ok" -> if (p != null) note(t("fa_line_two", number(p.common), number(p.more), who.name, number(p.less)))
                    "private" -> note(t("fa_why_private", who.name))
                    else -> note(t("fc_state_$state"), warn = state == "error")
                }
                if (p?.reading?.running == true) note(if (p.reading.total > 0) t("fc_reading", number(p.reading.done), number(p.reading.total)) else t("fa_loading"))
                else p?.reading?.error?.takeIf { it.isNotEmpty() }?.let { note(t("fc_err_$it"), warn = true) }
                p?.friend?.second?.takeIf { it > 0 }?.let { note(t("fc_checked", recent(it))) }
                if (m.can("friend_ach_load") && p?.friend != null && !p.reading.running) row(t("fc_again"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.tell("friend_ach_load", who.id) } }
                who.profile?.let { link -> row(t("fc_profile"), icon = R.drawable.ic_group) { context.go(link) } }
            }
        }
        if (state == "ok") item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(words, t("fc_search")) { words = it }
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                    for ((key, label) in listOf("all" to "f_all", "ahead" to "fc_show_ahead", "behind" to "fc_show_behind")) FilterChip(show == key, { show = key }, { Text(t(label)) })
                    FilterChip(p?.played == true, { both = p?.played != true }, { Text(t("fa_started")) })
                }
            }
        }
        if (p != null) itemsIndexed(table.games, key = { _, g -> "g${g.appid}" }) { i, g ->
            Compared(g, i, table.games.size, "${t("fc_me")}: ${number(g.mine)} · ${who.name}: ${number(g.theirs)}", gap((g.theirs - g.mine).toDouble()), "/ ${number(g.all)}") { open(Page.GameAch(g.appid, g.name, who.id)) }
            More(table, i)
        }
        if (p != null && state == "ok" && p.total == 0) item { Note(t("cl_empty"), modifier = side) }
        item { Note(t("fc_phone_note"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One game: every achievement, who has it and since when. */
@Composable
fun GameAchPage(m: AppModel, page: Page.GameAch, padding: PaddingValues) {
    var with by rememberSaveable { mutableStateOf(page.with) } // "" = the friend with the most
    var has by rememberSaveable { mutableStateOf("all") }
    var words by rememberSaveable { mutableStateOf("") }
    val table = asking(m, AchAsk(AchAsk.GAME, with = with, words = words, appid = page.appid, has = has)); val p = table.page
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
        if (p != null && p.owners.isNotEmpty()) item {
            Row(side.padding(bottom = 8.dp).horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                for (o in p.owners) FilterChip(p.friendId == o.id, { with = o.id }, { Text("${o.name} · ${number(o.unlocked)}") })
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null || p.loading) return@Rows note(t("fa_loading"))
                if (p.friend == null) return@Rows note(t("cl_empty")) // no friend has this game
                if (p.error.isNotEmpty()) note(t("fc_err_${p.error}"), warn = true)
                else if (p.all == 0) note(t("fa_no_achievements"))
                else {
                    note(t("fa_line_game", number(p.all), number(p.mine), p.friendName, number(p.theirs), number(p.both)))
                    if (p.mineClosed) note(t("fa_mine_closed"), warn = true)
                    if (p.theirsClosed) note(t("fa_why_private", p.friendName))
                }
                row(t("fc_again"), icon = R.drawable.ic_refresh, end = 0) { table.anew() }
            }
        }
        if (p != null && p.all > 0) item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(words, t("fc_search")) { words = it }
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                    for (key in listOf("all", "theirs", "mine", "both", "nobody")) FilterChip(has == key, { has = key }, { Text(t("fa_has_$key")) })
                }
            }
        }
        if (p != null) itemsIndexed(table.lines) { i, a ->
            Line(a, p.friendName, i, table.lines.size)
            More(table, i)
        }
        if (p != null && p.all > 0 && p.total == 0) item { Note(t("cl_empty"), modifier = side) }
        item { Note(t("fc_phone_note"), modifier = side.padding(top = 12.dp)) }
    }
}

@Composable
private fun Line(a: AchLine, friend: String, index: Int, count: Int) = Surface(side.fillMaxWidth(), ListItemDefaults.segmentedShapes(index, count).shape, MaterialTheme.colorScheme.surfaceContainer) {
    val c = MaterialTheme.colorScheme
    Column(Modifier.padding(16.dp), Arrangement.spacedBy(4.dp)) {
        Text(a.name, style = MaterialTheme.typography.titleMedium)
        val text = if (a.secret) t("fa_secret") else a.text
        if (text.isNotEmpty()) Note(text)
        Fact(t("fc_me"), since(a.mine), if (a.mine != null) c.primary else c.onSurfaceVariant)
        Fact(friend, since(a.theirs), if (a.theirs != null) c.tertiary else c.onSurfaceVariant)
        a.percent?.let { Note("${t("fa_col_rare")}: ${share(it)}") }
    }
}
