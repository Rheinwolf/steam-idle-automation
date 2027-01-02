@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyListScope
import androidx.compose.foundation.text.TextAutoSize
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ButtonGroupDefaults
import androidx.compose.material3.CircularWavyProgressIndicator
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.LinearWavyProgressIndicator
import androidx.compose.material3.ListItemDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.RadioButton
import androidx.compose.material3.SegmentedListItem
import androidx.compose.material3.Slider
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.ToggleButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.role
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Cost
import io.github.rheinwolf.steamidle.remote.core.Game
import io.github.rheinwolf.steamidle.remote.core.Invisible
import io.github.rheinwolf.steamidle.remote.core.LadderAsk
import io.github.rheinwolf.steamidle.remote.core.Places
import io.github.rheinwolf.steamidle.remote.core.Rank
import io.github.rheinwolf.steamidle.remote.core.RankDigits
import io.github.rheinwolf.steamidle.remote.core.list
import io.github.rheinwolf.steamidle.remote.core.num
import io.github.rheinwolf.steamidle.remote.core.obj
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.core.text
import kotlinx.coroutines.delay
import org.json.JSONObject

private val side = Modifier.padding(horizontal = 16.dp)

/** The ring and the big number on top of a detail page. */
@Composable
private fun Head(part: Float, value: String, below: String, color: Color, on: Color, ring: Color, fine: String = "") =
    Surface(side.fillMaxWidth(), MaterialTheme.shapes.extraLargeIncreased, color, on) {
        Row(Modifier.padding(24.dp), Arrangement.spacedBy(22.dp), Alignment.CenterVertically) {
            Box(contentAlignment = Alignment.Center) {
                CircularWavyProgressIndicator({ part }, Modifier.size(116.dp), color = ring, trackColor = on.copy(alpha = 0.16f))
                Text(percent(part), style = figure(22))
            }
            Column {
                Text(value, style = figure(38), maxLines = 1, autoSize = TextAutoSize.StepBased(9.sp, 38.sp))
                if (fine.isNotEmpty()) Text(fine, style = MaterialTheme.typography.bodyMedium, fontFamily = FontFamily.Monospace, fontWeight = FontWeight.SemiBold)
                Text(below, style = MaterialTheme.typography.bodyLarge)
            }
        }
    }

@Composable
fun PlaytimePage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    val p = m.status?.playtime ?: return
    val c = MaterialTheme.colorScheme
    var slots by remember(p.slots) { mutableStateOf(p.slots.toFloat()) }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item { Head(p.progress, p.eta.ifEmpty { "–" }, waitText(p.paused).ifEmpty { p.etaSub.ifEmpty { t("k_eta") } }, c.primaryContainer, c.onPrimaryContainer, c.primary) }
        if (p.etaAll.isNotEmpty()) item {
            Block(t("k_eta"), side) {
                Fact(t("k_eta_now"), "${p.eta.ifEmpty { "–" }} · ${percent(p.progress)}"); Fact(t("k_eta_all"), "${p.etaAll} · ${percent(p.progressAll)}")
                Note("${t("k_eta_new", number(p.coming))}\n${p.etaAllSub}".trim())
            }
        }
        if (m.has("settings")) item { t("play_plan").let { name -> Rows { row(name, t("play_plan_sub"), R.drawable.ic_tune) { open(Page.OptionGroup("run", name)) } } } }
        if (m.can("set_playtime_slots")) item {
            Block(t("slots"), side, "${slots.toInt()}") {
                Slider(slots, { slots = it }, valueRange = 1f..32f, onValueChangeFinished = { m.act("set_playtime_slots", mapOf("value" to slots.toInt())) })
            }
        }
        item {
            Block(t("sec_library"), side) {
                Fact(t("k_active"), "${p.active} / ${p.slots}"); Fact(t("k_open"), number(p.open)); Fact(t("f_done"), "${number(p.done)} / ${number(p.total)}")
            }
        }
        item { Schedule(m, "playtime") }
        m.invisible?.let { v -> item { Hidden(m, v) } }
        m.details?.optJSONObject("cost")?.let { c -> item { Electricity(Cost(c)) } }
        item { Active(m.status?.active.orEmpty().filter { it.mode != "achievements" }, open) }
        item { OldPc(m) }
    }
}

/** The games that run right now. */
@Composable
private fun Active(games: List<Game>, open: (Page) -> Unit) {
    if (games.isNotEmpty()) Column(side, Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
        Text(t("active_title"), Modifier.padding(8.dp), style = MaterialTheme.typography.titleLarge)
        games.forEachIndexed { i, g -> GameRow(g, i, games.size) { open(Page.GameInfo(g.appid, g.name)) } }
    }
}

/** What the Steam friends see right now, and one button to change it. */
@Composable
private fun Hidden(m: AppModel, v: Invisible) = Rows(t("iv_title")) {
    note(invisibleText(v), warn = v.phase == "failed")
    if (v.skip) { if (m.can("inv_hide")) row(t("iv_hide"), icon = R.drawable.ic_visibility_off, end = 0) { m.invisible(false) } }
    else if (v.hidden && m.can("inv_show")) row(t("iv_show"), icon = R.drawable.ic_visibility, end = 0) { m.invisible(true) }
}

fun invisibleText(v: Invisible) = v.lines.joinToString(" ") { (key, gap) -> if (gap.isEmpty()) t(key) else t(key, if (gap.startsWith("iv_")) t(gap) else gap) }

/** What idling costs in electricity, always as an estimate. */
@Composable
private fun Electricity(c: Cost) = Block(t("d_cost"), side, c.first?.let { "≈ ${money(it.cost, c.currency)}" }.orEmpty()) {
    c.periods.forEach { Fact(t("d_cost_${it.key}"), "≈ ${money(it.cost, c.currency)} · ${upTo(it.kwh, 2)} kWh") }
    Note(t("d_cost_estimate", upTo(c.watts, 1), "${upTo(c.price, 4)} ${if (c.currency == "EUR") "€" else c.currency}") + if (c.typical) " " + t("d_cost_typical") else "")
    c.extraWatts?.let { Note(t("d_cost_extra", upTo(it, 1))) }
    Note(listOfNotNull(t("d_cost_around", money(c.around, c.currency)), c.perThousand?.let { t("d_cost_thousand", money(it, c.currency)) }).joinToString(" "))
    Note(if (c.since > 0) t("d_cost_since", day(c.since)) else t("d_cost_none"))
}

/** When the PC's timetable switches this part on or off next. */
@Composable
private fun Schedule(m: AppModel, mode: String) {
    val s = m.details?.obj("schedule")?.obj("modes")?.optJSONObject(mode) ?: return
    val on = s.optBoolean("allowed", true)
    Block(t("d_schedule"), side) { Fact(t(if (on) "d_sched_on" else "d_sched_off"), s.optLong("next").takeIf { it > 0 }?.let(::moment) ?: "–", if (on) Color.Unspecified else MaterialTheme.colorScheme.error) }
}

/** An old PC program does not send the details. */
@Composable
fun OldPc(m: AppModel) { if (m.ping != null && !m.has("details")) Note(t("d_old_pc", m.status?.version.orEmpty()), modifier = side) }

@Composable
fun AchievementsPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    val a = m.status?.achievements ?: return
    val c = MaterialTheme.colorScheme
    val x = m.details?.obj("stats")?.obj("achievements")
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item { Head(a.progress, number(a.unlocked), waitText(a.paused).ifEmpty { t("ach_progress", number(a.unlocked), number(a.total)) }, c.tertiaryContainer, c.onTertiaryContainer, c.onTertiaryContainer) }
        item { Block(t("d_games"), side) { Fact(t("k_active"), "${a.active} / ${a.slots}"); Fact(t("k_open"), number(a.open)); Fact(t("k_eta"), a.eta.ifEmpty { "–" }) } }
        if (x != null && x.optInt("games") > 0) item {
            Block(t("d_stats"), side) {
                Fact(t("d_perfect"), "${number(x.optInt("perfect"))} / ${number(x.optInt("games"))}")
                Fact(t("d_started"), number(x.optInt("started")))
                Fact(t("d_ach_avg"), "${hours(x.num("percent") ?: 0.0)} %")
            }
        }
        m.perfect?.let { p -> item { Rows { row(t("pf_title"), perfectLine(p), R.drawable.ic_trophy) { open(Page.Perfect) } } } }
        item { Schedule(m, "achievements") }
        m.invisible?.let { v -> item { Hidden(m, v) } }
        item { Active(m.status?.active.orEmpty().filter { it.mode == "achievements" }, open) }
        item { OldPc(m) }
    }
}

@Composable
fun FreePage(m: AppModel, padding: PaddingValues) {
    val f = m.status?.free ?: return
    val c = MaterialTheme.colorScheme
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item { Head(if (f.total > 0) f.claimed.toFloat() / f.total else 0f, number(f.claimed), t("k_claimed"), c.secondaryContainer, c.onSecondaryContainer, c.secondary) }
        item { SteamLogin(m, side) }
        item {
            Block(t("sec_free"), side) {
                Fact(t("k_waiting"), number(f.waiting)); Fact(t("f_skipped"), number(f.skipped)); Fact(t("k_session"), number(f.session))
                if (!f.available) Note(t("free_no_session"), warn = true)
                if (f.pause.isNotEmpty()) Note(listOfNotNull(f.pause, f.pauseUntil.takeIf { it > 0 }?.let { t("free_pause_until", moment(it)) }).joinToString(" · "), warn = true)
            }
        }
        item { Schedule(m, "free") }
        item { OldPc(m) }
    }
}

/** The hours of this very second, new every second. */
@Composable
fun live(rank: Rank, read: Long): Double = rank.live(read, clock(rank, read, 1000))

/** The time, new every [beat] milliseconds. */
@Composable
private fun clock(rank: Rank, read: Long, beat: Long = rank.beat): Long {
    val now by produceState(System.currentTimeMillis(), rank, read, beat) { while (true) { value = System.currentTimeMillis(); delay(beat) } }
    return now
}

@Composable
fun RankPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    val all = m.rank; val c = MaterialTheme.colorScheme; val context = LocalContext.current
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item { OldPc(m) }
        if (all == null) return@LazyColumn
        val views = listOfNotNull("all" to all, m.paidRank?.let { "paid" to it }, m.knownRank?.let { "known" to it })
        val (name, r) = views.firstOrNull { it.first == m.prefs.rankView } ?: views.first()
        if (views.size > 1) item { // a tap makes the countdown and the goals below about this line
            Column(side, Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
                views.forEachIndexed { i, (key, x) ->
                    SegmentedListItem(
                        selected = key == name, onClick = { m.set(m.prefs.copy(rankView = key), sync = false) },
                        shapes = ListItemDefaults.segmentedShapes(i, views.size),
                        colors = ListItemDefaults.segmentedColors(containerColor = c.surfaceContainerHigh),
                        leadingContent = { RadioButton(key == name, null) },
                        supportingContent = { Text(exactHours(live(x, m.read), x.decimals.coerceAtMost(RankDigits.PLAIN))) },
                    ) { Text(t("d_rank_$key")) }
                }
            }
        }
        item {
            val now = clock(r, m.read)
            val (big, fine) = exactTotal(r, m.read, now)
            Head(r.share(r.live(m.read, now)), big, t("d_per_day", number(r.perDay.toLong())), c.primaryContainer, c.onPrimaryContainer, c.primary, fine)
        }
        val learning = m.details?.obj("rank")?.optJSONObject("known")?.optInt("left_out") ?: 0
        if (learning > 0 || r.running > 0) item {
            Block("", side) {
                if (r.running > 0) Note(t("d_rank_now", r.running))
                if (learning > 0) Note(t("d_rank_learning", learning))
            }
        }
        if (r.steps.isNotEmpty()) item {
            Block(t("d_goals"), side) {
                r.steps.forEach { x -> Fact(listOf(x.name, "${number(x.hours.toLong())} h").filter { it.isNotEmpty() }.joinToString(" · "), x.days?.let(::span) ?: "–", if (x.beyond) c.error else Color.Unspecified) }
            }
        }
        m.party?.newest?.let { goal -> item {
            Column(side.fillMaxWidth(), horizontalAlignment = Alignment.CenterHorizontally) {
                TextButton({ open(Page.Party) }, shapes = ButtonDefaults.shapes()) { Text(reachedLine(goal), textAlign = TextAlign.Center) }
            }
        } }
        val places = m.details?.obj("rank")?.optJSONObject("ladder")?.let(::Places)
        if (places != null && places.own.isNotEmpty()) item {
            Block("", side) {
                places.own.forEach { x ->
                    Fact(t("d_area_${x.area}"), "#${number(x.place)}")
                    if (x.gain != null) Note(climb(x.gain, day(x.since)))
                }
            }
        }
        if (places != null && places.next.isNotEmpty()) item {
            var picked by rememberSaveable { mutableStateOf("") }
            val shown = places.of(picked)
            Block(if (places.areas.size > 1) t("d_places") else "${t("d_places")} · ${t("d_area_${places.area}")}", side) {
                if (places.areas.size > 1) Row(Modifier.fillMaxWidth(), Arrangement.spacedBy(ButtonGroupDefaults.ConnectedSpaceBetween)) {
                    val names = places.areas.keys.toList()
                    names.forEachIndexed { i, area ->
                        ToggleButton(
                            checked = area == shown.area, onCheckedChange = { picked = area }, modifier = Modifier.weight(1f).semantics { role = Role.RadioButton },
                            shapes = when (i) {
                                0 -> ButtonGroupDefaults.connectedLeadingButtonShapes()
                                names.lastIndex -> ButtonGroupDefaults.connectedTrailingButtonShapes()
                                else -> ButtonGroupDefaults.connectedMiddleButtonShapes()
                            },
                        ) { OneLine(t("d_area_$area")) }
                    }
                }
                shown.next.forEach { x -> Fact("#${number(x.place)}", x.days?.let { "≈ ${span(it)}" } ?: "–") }
                Note(if (shown.measured > 0) t("d_place_measured", day(shown.measured)) else t("d_place_estimated"))
            }
        }
        val ladder = m.details?.obj("rank")?.optJSONObject("ladder"); val known = ladder?.num("hours"); val ask = m.ladderAsk
        if (known != null || ask != null || r.steps.any { it.place > 0 }) item { // Steam Ladder asks for this link wherever its numbers show
            Column(side.fillMaxWidth(), horizontalAlignment = Alignment.CenterHorizontally) {
                if (known != null) Note(t("d_rank_ladder", moment(ladder.optLong("at")), exactHours(known)))
                if (ask != null) AskLadder(m, ask)
                if (known != null && m.has("ladder")) FilledTonalButton({ open(Page.Ladder) }, shapes = ButtonDefaults.shapes()) { Text(t("d_ladder_all")) }
                TextButton({ context.go("https://steamladder.com/") }, shapes = ButtonDefaults.shapes()) { Text("steamladder.com") }
            }
        }
    }
}

/** The PC asks Steam Ladder again; below it what is in the way of newer hours. [onlyLoad]: without the button that has the profile read again. */
@Composable
fun AskLadder(m: AppModel, ask: LadderAsk, onlyLoad: Boolean = false) {
    val busy = m.askingLadder || ask.busy
    val free by produceState(ask.left(m.read) == 0L, ask, m.read) { value = ask.left(m.read) == 0L; delay(ask.left(m.read)); value = true }
    if (ask.error.isNotEmpty() && !busy) Note(t("d_ladder_${ask.error}"), warn = true)
    // the numbers as they are there (PC v4.0.7); the PC of a patron never has the profile read again
    if (m.can("ladder_load")) FilledTonalButton({ m.askLadder(onlyLoad = true) }, enabled = free && !busy, shapes = ButtonDefaults.shapes()) { Text(t(if (busy) "d_ladder_asking" else "d_ladder_load")) }
    if (!onlyLoad && m.can("ladder_ask") && (ask.rereads || !m.can("ladder_load")) && !(busy && m.can("ladder_load"))) FilledTonalButton({ m.askLadder() }, enabled = free && !busy, shapes = ButtonDefaults.shapes()) { Text(t(if (busy) "d_ladder_asking" else "d_ladder_ask")) }
    val now = System.currentTimeMillis()
    if (!busy) when {
        !free && ask.wait > 15 -> Note(t("d_ladder_wait", clock((m.read + ask.wait * 1000L) / 1000)))
        !onlyLoad && ask.freshAt * 1000 > now -> Note(t("d_ladder_fresh", clock(ask.freshAt)))
    }
    if (ask.most > 0) Note(t("d_ladder_limit", number(ask.requests), number(ask.most)))
}

private fun climb(gain: Long, since: String) = when {
    gain > 0 -> t("d_place_up", number(gain), since)
    gain < 0 -> t("d_place_down", number(-gain), since)
    else -> t("d_place_same", since)
}

@Composable
fun EventsPage(m: AppModel, padding: PaddingValues) {
    val e = m.status?.events ?: return
    val c = MaterialTheme.colorScheme
    val total = e.optInt("items_total")
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item {
            Block(events(e), side) {
                if (total > 0) LinearWavyProgressIndicator({ e.optInt("items_earned").toFloat() / total }, Modifier.fillMaxWidth())
                e.optLong("ends").takeIf { it > 0 }?.let { Note(t("free_pause_until", moment(it))) }
            }
        }
        val all = e.list("events")
        if (all.isEmpty()) item { Note(t("d_ev_none"), modifier = side) }
        if (all.isNotEmpty()) item {
            Block(t("d_ev_dates"), side) { all.forEach { Fact(it.text("name"), "${day(it.optLong("start"))} – ${day(it.optLong("end"))}", if (it.optBoolean("now")) c.primary else Color.Unspecified) } }
        }
    }
}

/** The first five, on request all of them; a tap opens the game. */
@Composable
private fun Ranked(title: String, games: List<JSONObject>, open: (Page) -> Unit, value: (JSONObject) -> String) {
    var all by rememberSaveable(title) { mutableStateOf(false) }
    if (games.isNotEmpty()) Rows(title) {
        (if (all) games else games.take(5)).forEach { g ->
            row(g.text("name"), value(g)) { open(Page.GameInfo(g.optInt("appid"), g.text("name"))) }
        }
        if (games.size > 5) row(t(if (all) "d_less" else "d_more"), end = if (all) R.drawable.ic_expand_less else R.drawable.ic_expand_more) { all = !all }
    }
}

@Composable
fun LibraryPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    val lib = m.status ?: return
    val s = m.details?.obj("stats")?.takeIf { it.length() > 0 }
    val c = MaterialTheme.colorScheme
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        val source: LazyListScope.() -> Unit = {
            item {
                Block(t("lib_titles", number(lib.libraryTotal)), side) {
                    Note(t("lib_source", lib.librarySource.ifEmpty { "–" }))
                    if (m.can("library_reload")) FilledTonalButton({ m.act("library_reload") }, enabled = !lib.libraryLoading, shapes = ButtonDefaults.shapes()) { Text(t(if (lib.libraryLoading) "lib_loading" else "reload_library")) }
                }
            }
            item { OldPc(m) }
        }
        if (m.has("review") || m.friendsOn || m.friendAchOn || m.nightOn || m.has("news") || m.buyOn || m.paidOn || m.wishesOn || m.savesOn || m.shotsOn || m.roomOn || m.diaryOn || m.trophiesOn || m.pileOn || m.downloadsOn || m.goneOn || m.addonsOn || m.launchOn || m.playersOn || m.cloudOn || m.jotterOn || m.shopsOn || m.companionsOn || m.modsOn || m.levelOn || m.checkOn) item {
            Rows {
                if (m.has("news")) row(t("nw_title"), icon = R.drawable.ic_library_books) { open(Page.News()) }
                if (m.has("review")) row(t("rv_button"), icon = R.drawable.ic_history) { open(Page.Review()) }
                if (m.diaryOn) row(t("dy_title"), icon = R.drawable.ic_timer) { open(Page.Diary) }
                if (m.trophiesOn) row(t("tr_title"), icon = R.drawable.ic_trophy) { open(Page.Trophies) }
                if (m.pileOn) row(t("pl_title"), icon = R.drawable.ic_view_list) { open(Page.Pile) }
                if (m.downloadsOn) row(t("dn_title"), icon = R.drawable.ic_download) { open(Page.Downloads) }
                if (m.goneOn) row(t("go_title"), icon = R.drawable.ic_shopping_cart) { open(Page.Gone) }
                if (m.addonsOn) row(t("ad_title"), icon = R.drawable.ic_add) { open(Page.Addons) }
                if (m.launchOn) row(t("ln_title"), icon = R.drawable.ic_terminal) { open(Page.Launch) }
                if (m.playersOn) row(t("pn_title"), icon = R.drawable.ic_group) { open(Page.Players) }
                if (m.cloudOn) row(t("cf_title"), icon = R.drawable.ic_cloud) { open(Page.Cloud) }
                if (m.jotterOn) row(t("jo_title"), icon = R.drawable.ic_edit) { open(Page.Jotter) }
                if (m.shopsOn) row(t("os_title"), icon = R.drawable.ic_shopping_cart) { open(Page.Shops) }
                if (m.companionsOn) row(t("cp_title"), icon = R.drawable.ic_play_arrow) { open(Page.Companions) }
                if (m.modsOn) row(t("mo_title"), icon = R.drawable.ic_box) { open(Page.Mods) }
                if (m.friendsOn) row(t("fc_title"), icon = R.drawable.ic_group) { open(Page.Friends) }
                if (m.friendAchOn) row(t("fa_title"), icon = R.drawable.ic_trophy) { open(Page.FriendAch) }
                if (m.nightOn) row(t("ng_title"), icon = R.drawable.ic_event) { open(Page.Night) }
                if (m.paidOn) row(t("pay_title"), icon = R.drawable.ic_history) { open(Page.Paid) }
                if (m.wishesOn) row(t("wp_title"), icon = R.drawable.ic_shopping_cart) { open(Page.Wishes) }
                if (m.savesOn) row(t("sv_title"), icon = R.drawable.ic_library_books) { open(Page.Saves) }
                if (m.shotsOn) row(t("sh_title"), icon = R.drawable.ic_visibility) { open(Page.Shots) }
                if (m.roomOn) row(t("rm_title"), icon = R.drawable.ic_delete) { open(Page.Room) }
                if (m.levelOn) row(t("sl_title"), icon = R.drawable.ic_trophy) { open(Page.Level) }
                if (m.buyOn) row(t("buy_title"), icon = R.drawable.ic_shopping_cart) { open(Page.Buy) }
                if (m.checkOn) row(t("ck_title"), icon = R.drawable.ic_refresh) { open(Page.SteamCheck) }
            }
        }
        if (s == null) return@LazyColumn source()
        val v = s.obj("value"); val cur = v.text("currency").ifEmpty { "EUR" }
        item {
            val games = s.optInt("games"); val played = s.optInt("played")
            Head(if (games > 0) played.toFloat() / games else 0f, number(games), t("d_played_sub", number(played), number(s.optInt("unplayed"))), c.tertiaryContainer, c.onTertiaryContainer, c.onTertiaryContainer)
        }
        item {
            Block(t("d_buckets"), side) {
                val b = s.list("buckets")
                Bars(b.map { it.optInt("count") }, Modifier.fillMaxWidth().height(150.dp), c.primary, c.outlineVariant)
                Row(Modifier.fillMaxWidth(), Arrangement.spacedBy(5.dp)) {
                    b.forEach {
                        val from = it.optInt("from")
                        val label = if (it.text("key") == "never") "0" else if (it.isNull("to")) "$from+" else if (from <= 0) "<${it.optInt("to")}" else "$from–${it.optInt("to")}"
                        Text(label, Modifier.weight(1f), textAlign = TextAlign.Center, maxLines = 1, style = MaterialTheme.typography.labelMedium, color = c.onSurfaceVariant)
                    }
                }
                Text(t("d_buckets_unit"), Modifier.fillMaxWidth().padding(top = 4.dp), textAlign = TextAlign.Center, style = MaterialTheme.typography.bodySmall, color = c.onSurfaceVariant)
            }
        }
        item {
            Block(t("d_hours"), side, m.rank?.let { exactHours(live(it, m.read), it.decimals.coerceAtMost(2)) } ?: "${number((s.num("hours") ?: 0.0).toLong())} h") {
                Fact(t("d_nonstop"), t("d_days_n", number(((s.num("hours") ?: 0.0) / 24).toLong())))
                Fact(t("d_two_weeks"), "${hours(s.num("recent_hours") ?: 0.0)} h")
                Fact(t("d_avg"), "${hours(s.num("avg_hours") ?: 0.0)} h")
            }
        }
        if (v.optInt("priced") > 0) item {
            Block(t("d_value"), side, v.num("chosen")?.let { money(it, cur) }.orEmpty()) {
                for ((key, label) in listOf("regular" to "d_regular", "current" to "d_now", "lowest" to "d_lowest", "unplayed" to "d_shame", "per_hour" to "d_per_hour"))
                    v.num(key)?.let { Fact(t(label), money(it, cur)) }
                Fact(t("d_at_goal"), number(v.optInt("at_goal")))
            }
        }
        item { Ranked(t("d_top"), s.list("top"), open) { "${hours(it.num("hours") ?: 0.0)} h" } }
        item { Ranked(t("d_closest"), s.list("closest"), open) { "${money(it.num("per_hour") ?: 0.0, cur)} / h" } }
        item { Ranked(t("d_worst"), s.list("worst"), open) { "${money(it.num("per_hour") ?: 0.0, cur)} / h" } }
        source()
    }
}
