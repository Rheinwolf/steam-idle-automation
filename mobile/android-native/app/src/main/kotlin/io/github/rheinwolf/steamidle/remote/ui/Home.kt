@file:OptIn(ExperimentalMaterial3ExpressiveApi::class, ExperimentalMaterial3Api::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.annotation.DrawableRes
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.IntrinsicSize
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.clickable
import androidx.compose.foundation.text.TextAutoSize
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.CircularWavyProgressIndicator
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.FilledIconToggleButton
import androidx.compose.material3.IconButtonDefaults
import androidx.compose.material3.LinearWavyProgressIndicator
import androidx.compose.material3.ListItem
import androidx.compose.material3.ListItemDefaults
import androidx.compose.material3.LoadingIndicator
import androidx.compose.material3.MaterialShapes
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.SegmentedListItem
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.carousel.HorizontalMultiBrowseCarousel
import androidx.compose.material3.carousel.rememberCarouselState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.compositionLocalOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.hapticfeedback.HapticFeedbackType
import androidx.compose.ui.platform.LocalHapticFeedback
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.graphics.shapes.RoundedPolygon
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Game
import io.github.rheinwolf.steamidle.remote.core.Status
import io.github.rheinwolf.steamidle.remote.core.list
import io.github.rheinwolf.steamidle.remote.core.num
import io.github.rheinwolf.steamidle.remote.core.obj
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.core.text
import org.json.JSONObject

@Composable
fun HomePage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    val st = m.status ?: return Box(Modifier.fillMaxSize(), Alignment.Center) { LoadingIndicator(Modifier.size(72.dp)) }
    var asking by remember { mutableStateOf(false) }
    if (asking) {
        AlertDialog(
            onDismissRequest = { asking = false },
            icon = { Sym(R.drawable.ic_trophy) },
            title = { Text(t("ach_confirm_title")) },
            text = { Text(t("ach_confirm_text")) },
            confirmButton = { TextButton({ asking = false; m.act("achievements_start", mapOf("confirm" to true)) }) { Text(t("ach_confirm_ok")) } },
            dismissButton = { TextButton({ asking = false }) { Text(t("cancel")) } },
        )
    }
    val c = MaterialTheme.colorScheme
    val pt = st.playtime; val ach = st.achievements; val fr = st.free
    val told = syncNews(m)
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        if (told) item { SyncNews(m) }
        st.net?.let { net -> netCard(net, read = net.report?.let(m::isRead) == true)?.let { shown -> item { NetCard(net, shown, m::showBoard, m::markRead) { open(Page.Internet) } } } }
        st.boom?.takeIf { it.on || it.before?.crashed == true }?.let { boom -> item { Column(verticalArrangement = Arrangement.spacedBy(12.dp)) { BoomNews(m, boom) } } }
        st.sale?.let { sale -> item { SaleCard(m, sale) } }
        item { Running(st.active) { open(Page.GameInfo(it.appid, it.name)) } }
        item {
            Surface({ open(Page.Playtime) }, Modifier.padding(horizontal = 16.dp).fillMaxWidth(), shape = MaterialTheme.shapes.extraLargeIncreased, color = c.primaryContainer) {
                Row(Modifier.padding(24.dp), Arrangement.spacedBy(20.dp), Alignment.CenterVertically) {
                    Box(contentAlignment = Alignment.Center) {
                        CircularWavyProgressIndicator({ pt.progress }, Modifier.size(104.dp), color = c.primary, trackColor = c.onPrimaryContainer.copy(alpha = 0.16f))
                        Text(percent(pt.progress), style = figure(20))
                    }
                    Column(Modifier.weight(1f)) {
                        Text(t("sec_playtime"), style = MaterialTheme.typography.titleMedium)
                        Text(pt.eta.ifEmpty { "–" }, style = figure(32), maxLines = 1)
                        Text(waitText(pt.paused).ifEmpty { t("d_done_of", pt.done, pt.total) }, style = MaterialTheme.typography.bodyMedium)
                    }
                    Run(pt.running, t("sec_playtime"), big = true, can = m.can(if (pt.running) "playtime_stop" else "playtime_start")) { m.act(if (pt.running) "playtime_stop" else "playtime_start") }
                }
            }
        }
        item {
            Pair {
                Tile(R.drawable.ic_trophy, MaterialShapes.Cookie9Sided, t("sec_achievements"), number(ach.unlocked), c.tertiaryContainer, c.onTertiaryContainer, c.tertiary, c.onTertiary,
                    { open(Page.Achievements) }, { Run(ach.running, t("sec_achievements"), can = m.can(if (ach.running) "achievements_stop" else "achievements_start")) { if (ach.running) m.act("achievements_stop") else asking = true } }) {
                    LinearWavyProgressIndicator({ ach.progress }, Modifier.fillMaxWidth(), color = c.tertiary, trackColor = c.onTertiaryContainer.copy(alpha = 0.16f))
                    Text(t("d_of_n", number(ach.total)), style = MaterialTheme.typography.bodyMedium)
                }
                Tile(R.drawable.ic_redeem, MaterialShapes.Clover4Leaf, t("sec_free"), number(fr.claimed), c.secondaryContainer, c.onSecondaryContainer, c.secondary, c.onSecondary,
                    { open(Page.Free) }, { Run(fr.running, t("sec_free"), can = m.can(if (fr.running) "free_stop" else "free_start"), enabled = fr.available || fr.running) { m.act(if (fr.running) "free_stop" else "free_start") } }) {
                    LinearWavyProgressIndicator({ if (fr.total > 0) fr.claimed.toFloat() / fr.total else 0f }, Modifier.fillMaxWidth(), color = c.secondary, trackColor = c.onSecondaryContainer.copy(alpha = 0.16f))
                    Text(if (!fr.available) t("free_no_session") else "${t("k_waiting")}: ${fr.waiting}", style = MaterialTheme.typography.bodyMedium)
                }
            }
        }
        val stats = m.details?.obj("stats")
        item {
            Pair {
                Tile(R.drawable.ic_library_books, MaterialShapes.Sunny, t("sec_library"), number(stats?.num("games") ?: st.libraryTotal), c.surfaceContainerHigh, c.onSurface, c.primaryContainer, c.onPrimaryContainer, { open(Page.Library) }) {
                    if (stats != null) Bars(stats.list("buckets").map { it.optInt("count") }, Modifier.fillMaxWidth().height(40.dp), c.primary, c.outlineVariant)
                }
                val rank = m.rank; val total = rank?.let { live(it, m.read) }
                Tile(R.drawable.ic_flag, MaterialShapes.Pentagon, t("d_hours"), total?.let { exactHours(it, rank.decimals.coerceAtMost(2)) } ?: "–", c.surfaceContainerHigh, c.onSurface, c.primaryContainer, c.onPrimaryContainer, { open(Page.Rank) }) {
                    rank?.next?.let { goal ->
                        LinearWavyProgressIndicator({ rank.share(total!!) }, Modifier.fillMaxWidth())
                        Text("→ ${number(goal.hours.toLong())} h", style = MaterialTheme.typography.bodyMedium)
                    }
                }
            }
        }
        item { Strips(m, st, open) }
        item { PingCard(m) { open(Page.Pings) } }
        st.boom?.let { boom -> item { BoomDoor(m, boom) } }
    }
}

/** The covers of the games that run right now, in Google's carousel. */
@Composable
private fun Running(games: List<Game>, open: (Game) -> Unit) = Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
    if (games.isEmpty()) {
        Text(t("nothing_running"), Modifier.padding(horizontal = 24.dp), color = MaterialTheme.colorScheme.onSurfaceVariant)
        return@Column
    }
    HorizontalMultiBrowseCarousel(rememberCarouselState { games.size }, 168.dp, Modifier.fillMaxWidth().height(224.dp), itemSpacing = 8.dp, contentPadding = PaddingValues(horizontal = 16.dp)) { i ->
        val g = games[i]
        Box(Modifier.fillMaxSize().maskClip(MaterialTheme.shapes.extraLarge).clickable { open(g) }.semantics { contentDescription = g.name }) {
            FillCover(g, Modifier.fillMaxSize())
            Box(Modifier.fillMaxSize().background(Brush.verticalGradient(0.55f to Color.Transparent, 1f to Color.Black.copy(alpha = 0.8f))))
            // only the wide item has room for words
            Column(Modifier.align(Alignment.BottomStart).padding(16.dp).graphicsLayer { alpha = ((carouselItemDrawInfo.size / carouselItemDrawInfo.maxSize - 0.7f) / 0.3f).coerceIn(0f, 1f) }) {
                Text(g.name, color = Color.White, style = MaterialTheme.typography.titleMedium, maxLines = 1, overflow = TextOverflow.Ellipsis)
                Text((g.targetHours ?: 0.0).let { if (it > 0) hoursOf(g.hours ?: 0.0, it) else t("hours", hours(g.hours ?: 0.0)) }, color = Color.White.copy(alpha = 0.85f), style = MaterialTheme.typography.bodyMedium, maxLines = 1)
            }
        }
    }
}

/** The user wants to be asked before something is stopped (v3.1.4). */
val LocalAsksToStop = compositionLocalOf { false }

/** What a tap on a start/stop button does: [act] with "start" or "stop", and before a stop the question if the user wants it. */
@Composable
fun asking(running: Boolean, what: String, act: (String) -> Unit): () -> Unit {
    val asks = LocalAsksToStop.current
    var sure by remember { mutableStateOf(false) }
    if (sure) AlertDialog(
        onDismissRequest = { sure = false }, icon = { Sym(R.drawable.ic_stop) }, title = { Text(t("ios_stop_confirm", what)) },
        confirmButton = { TextButton({ sure = false; act("stop") }) { Text(t("stop"), color = MaterialTheme.colorScheme.error) } },
        dismissButton = { TextButton({ sure = false }) { Text(t("cancel")) } },
    )
    return { if (!running) act("start") else if (asks) sure = true else act("stop") }
}

/** Start and stop: round while it waits, square while it runs. */
@Composable
fun Run(running: Boolean, what: String, big: Boolean = false, can: Boolean = true, enabled: Boolean = true, act: () -> Unit) {
    if (!can) return // the PC does not offer it
    val feel = LocalHapticFeedback.current
    val label = "${t(if (running) "stop" else "start")} $what"
    val tap = asking(running, what) { act() }
    FilledIconToggleButton(
        running, { feel.performHapticFeedback(if (running) HapticFeedbackType.ToggleOff else HapticFeedbackType.ToggleOn); tap() }, modifier = Modifier.size(if (big) 64.dp else 48.dp).semantics { contentDescription = label }, enabled = enabled,
        shapes = IconButtonDefaults.toggleableShapes(),
    ) { Sym(if (running) R.drawable.ic_stop else R.drawable.ic_play_arrow, Modifier.size(if (big) 32.dp else 24.dp)) }
}

@Composable
private fun Pair(content: @Composable PairScope.() -> Unit) =
    Row(Modifier.padding(horizontal = 16.dp).height(IntrinsicSize.Min), Arrangement.spacedBy(12.dp)) { PairScope(Modifier.weight(1f).fillMaxHeight()).content() }

private class PairScope(val cell: Modifier)

@Composable
private fun PairScope.Tile(
    @DrawableRes icon: Int, shape: RoundedPolygon, title: String, value: String, color: Color, on: Color, badge: Color, onBadge: Color,
    open: () -> Unit, button: (@Composable () -> Unit)? = null, more: @Composable ColumnScope.() -> Unit,
) = Surface(open, cell, shape = MaterialTheme.shapes.extraLarge, color = color, contentColor = on) {
    Column(Modifier.padding(18.dp), Arrangement.spacedBy(8.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Badge(icon, shape, badge, onBadge, 48.dp)
            Spacer(Modifier.weight(1f))
            button?.invoke()
        }
        Column {
            Text(title, style = MaterialTheme.typography.titleMedium, maxLines = 1, overflow = TextOverflow.Ellipsis)
            Text(value, style = figure(28), maxLines = 1, autoSize = TextAutoSize.StepBased(12.sp, 28.sp))
        }
        more()
    }
}

@Composable
private fun Strips(m: AppModel, st: Status, open: (Page) -> Unit) {
    val c = MaterialTheme.colorScheme
    val talks = m.chat?.state?.collectAsState()?.value
    val rows = listOfNotNull(
        if (!m.chatOn && talks?.chats.isNullOrEmpty()) null else Strip(Page.Chats, R.drawable.ic_chat, MaterialShapes.Cookie4Sided, t("ch_title"),
            (talks?.unread ?: 0).let { if (it > 1) t("ch_note_many", it) else if (it == 1) t("ch_note_one") else t("ch_hint") }, c.secondaryContainer, c.onSecondaryContainer),
        // a goal was reached, until the person has seen the picture on this phone
        m.freshGoal?.let { Strip(Page.Party, R.drawable.ic_flag, MaterialShapes.Sunny, t("pty_title", goalText(it)), t("pty_show"), c.tertiaryContainer, c.onTertiaryContainer) },
        // only around New Year, the PC says when and for which year
        m.details?.optInt("review")?.takeIf { it > 0 && m.has("review") }?.let { year ->
            Strip(Page.Review(), R.drawable.ic_history, MaterialShapes.Cookie12Sided, t("rv_title", year), t("rv_button"), c.tertiaryContainer, c.onTertiaryContainer)
        },
        st.tripwire?.takeIf { it.text("state") != "off" }?.let { w ->
            val bad = w.text("state") == "bad"
            Strip(Page.Tripwire, R.drawable.ic_verified_user, MaterialShapes.Cookie6Sided, t("d_tripwire"), tripwire(w), if (bad) c.errorContainer else c.primaryContainer, if (bad) c.onErrorContainer else c.onPrimaryContainer)
        },
        st.events?.takeIf { it.text("mode") != "off" }?.let { e -> Strip(Page.Events, R.drawable.ic_event, MaterialShapes.Slanted, t("d_events"), events(e), c.tertiaryContainer, c.onTertiaryContainer) },
        // only when a game has lost its 100 %
        m.perfect?.takeIf { it.open > 0 }?.let { Strip(Page.Perfect, R.drawable.ic_trophy, MaterialShapes.Cookie9Sided, t("pf_title"), perfectLine(it), c.tertiaryContainer, c.onTertiaryContainer) },
        m.cards?.let { Strip(Page.Cards, R.drawable.ic_view_list, MaterialShapes.Cookie4Sided, t("cards_open"), cardLine(it), c.primaryContainer, c.onPrimaryContainer) },
    )
    if (rows.isNotEmpty()) Column(Modifier.padding(horizontal = 16.dp), Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
        rows.forEachIndexed { i, r ->
            SegmentedListItem(
                onClick = { open(r.page) }, shapes = ListItemDefaults.segmentedShapes(i, rows.size),
                colors = ListItemDefaults.segmentedColors(containerColor = c.surfaceContainerHigh),
                leadingContent = { Badge(r.icon, r.shape, r.color, r.on) },
                supportingContent = { Text(r.text) },
                trailingContent = { Sym(R.drawable.ic_chevron_right) },
            ) { Text(r.title, style = MaterialTheme.typography.titleMedium) }
        }
    }
}

private class Strip(val page: Page, val icon: Int, val shape: RoundedPolygon, val title: String, val text: String, val color: Color, val on: Color)

fun tripwire(w: JSONObject) = when (val s = w.text("state")) {
    "ok" -> t("d_tw_ok", w.optInt("games"))
    "bad" -> w.optInt("missing").let { if (it > 0) t("tw_missing", hoursMinutes(it)) else t("d_tw_bad") }
    "no_key", "error", "wait", "off" -> t("d_tw_$s")
    else -> t("d_tw_idle")
}

fun events(e: JSONObject) =
    if (e.optInt("items_total") > 0) t("d_ev_items", e.optInt("items_earned"), e.optInt("items_total"))
    else e.list("events").firstOrNull { it.optBoolean("now") }?.text("name") ?: t("d_ev_none")
