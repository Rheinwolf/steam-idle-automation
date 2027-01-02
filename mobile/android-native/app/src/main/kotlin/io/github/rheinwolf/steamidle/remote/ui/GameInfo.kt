@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.FilledTonalIconButton
import androidx.compose.material3.FilterChip
import androidx.compose.material3.IconButtonDefaults
import androidx.compose.material3.LinearWavyProgressIndicator
import androidx.compose.material3.MaterialShapes
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalUriHandler
import androidx.compose.ui.unit.dp
import coil3.compose.AsyncImage
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Game
import io.github.rheinwolf.steamidle.remote.core.num
import io.github.rheinwolf.steamidle.remote.core.obj
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.core.text
import kotlinx.coroutines.launch
import org.json.JSONObject

@Composable
fun GameInfoPage(m: AppModel, page: Page.GameInfo, padding: PaddingValues, back: () -> Unit, open: (Page) -> Unit) {
    var info by remember { mutableStateOf<JSONObject?>(null) }
    var list by remember { mutableStateOf<List<JSONObject>?>(null) }
    var show by rememberSaveable { mutableStateOf("all") }
    var hidden by rememberSaveable { mutableStateOf<Boolean?>(null) } // what the person did here, until the PC says it itself
    val work = rememberCoroutineScope()
    val live = m.status?.active?.firstOrNull { it.appid == page.appid && it.mode != "achievements" }
    Follow(page.appid, live?.state) { m.game(page.appid)?.let { info = it; hidden = null } }
    LaunchedEffect(page.appid, live?.state) { m.achievements(page.appid)?.let { list = it } }
    val row = live ?: info?.optJSONObject("playtime")?.let(::Game) ?: Game(page.appid, page.name)
    val c = MaterialTheme.colorScheme
    val links = LocalUriHandler.current; val context = LocalContext.current
    val store = "https://store.steampowered.com/app/${page.appid}/"
    LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(bottom = padding.calculateBottomPadding()), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item {
            Box(Modifier.fillMaxWidth().height(320.dp)) {
                Art(wide(page.appid), "", Modifier.fillMaxSize(), seed = page.name)
                Box(Modifier.fillMaxSize().background(Brush.verticalGradient(0f to Color.Black.copy(alpha = 0.35f), 0.3f to Color.Transparent, 0.45f to Color.Transparent, 1f to c.surface)))
                FilledTonalIconButton(back, modifier = Modifier.statusBarsPadding().padding(12.dp).size(48.dp), shapes = IconButtonDefaults.shapes()) { Sym(R.drawable.ic_arrow_back, label = t("back")) }
                if (!m.demo) FilledTonalIconButton({ context.share(store) }, modifier = Modifier.align(Alignment.TopEnd).statusBarsPadding().padding(12.dp).size(48.dp), shapes = IconButtonDefaults.shapes()) { Sym(R.drawable.ic_share, label = t("d_share")) }
                if (m.demo) DemoBanner(Modifier.align(Alignment.TopCenter).statusBarsPadding().padding(top = 16.dp))
                Column(Modifier.align(Alignment.BottomStart).padding(horizontal = 20.dp)) {
                    Text(page.name, style = MaterialTheme.typography.displaySmall)
                    Text(listOf(stateLabel(row.state), kind(info)).filter { it.isNotEmpty() }.joinToString(" · "), style = MaterialTheme.typography.titleMedium, color = c.primary)
                }
            }
        }
        item {
            Row(Modifier.padding(horizontal = 16.dp), Arrangement.spacedBy(8.dp)) {
                val h = ButtonDefaults.MediumContainerHeight
                if (m.can("game_toggle")) Button(
                    asking(row.running, page.name) { m.toggle(page.appid, it) }, modifier = Modifier.weight(1f).height(h), shapes = ButtonDefaults.shapesFor(h),
                    colors = if (row.running) ButtonDefaults.buttonColors(c.error, c.onError) else ButtonDefaults.buttonColors(),
                ) {
                    Sym(if (row.running) R.drawable.ic_stop else R.drawable.ic_play_arrow)
                    Spacer(Modifier.width(8.dp))
                    OneLine(t(if (row.running) "stop" else "start"), MaterialTheme.typography.titleMedium)
                }
                if (!m.demo) FilledTonalButton({ links.openUri(store) }, modifier = Modifier.weight(1f).height(h), shapes = ButtonDefaults.shapesFor(h)) {
                    Sym(R.drawable.ic_shopping_cart)
                    Spacer(Modifier.width(8.dp))
                    OneLine(t("d_store"), MaterialTheme.typography.titleMedium)
                }
            }
        }
        item {
            Surface(Modifier.padding(horizontal = 16.dp).fillMaxWidth(), MaterialTheme.shapes.extraLarge, c.primaryContainer) {
                Row(Modifier.padding(16.dp), Arrangement.spacedBy(18.dp), Alignment.CenterVertically) {
                    FillCover(row, Modifier.width(104.dp).height(156.dp).clip(MaterialTheme.shapes.large))
                    Column(Modifier.weight(1f), Arrangement.spacedBy(10.dp)) {
                        Row(verticalAlignment = Alignment.Bottom) {
                            Box(Modifier.weight(1f, fill = false)) { OneLine(hours(row.hours ?: 0.0), figure(44)) }
                            Text(" h", style = MaterialTheme.typography.titleLarge)
                        }
                        LinearWavyProgressIndicator({ row.progress }, Modifier.fillMaxWidth(), color = c.primary, trackColor = c.onPrimaryContainer.copy(alpha = 0.16f))
                        row.targetHours?.let { goal ->
                            Fact(t("d_goal"), shortTime(goal))
                            val left = goal - (row.hours ?: 0.0)
                            if (left > 0) Fact(t("d_left"), lasted((left * 3600).toLong()))
                        }
                        info?.num("recent_hours")?.takeIf { it > 0 }?.let { Fact(t("d_two_weeks"), "${hours(it)} h") }
                        info?.optJSONObject("playtime")?.optJSONObject("run")?.let { Fact(t("k_session"), lasted(it.optLong("elapsed"))) }
                    }
                }
            }
        }
        val away = hidden ?: info?.optBoolean("hidden") ?: false
        if (m.canHide && info?.has("hidden") == true) item {
            TextButton({ work.launch { if (m.hide(page.appid, !away)) hidden = !away } }, Modifier.padding(horizontal = 16.dp)) {
                Sym(if (away) R.drawable.ic_visibility else R.drawable.ic_visibility_off)
                Spacer(Modifier.width(8.dp))
                Text(t(if (away) "hide_back" else "hide_btn"))
            }
        }
        if (m.has("news")) item { Rows { row(t("nw_game"), icon = R.drawable.ic_library_books) { open(Page.News(page.appid, page.name)) } } }
        if (m.friendAchOn && (!list.isNullOrEmpty() || (info?.optJSONObject("achievements")?.optInt("ach_total") ?: 0) > 0))
            item { Rows { row(t("fa_title"), icon = R.drawable.ic_trophy) { open(Page.GameAch(page.appid, page.name)) } } }
        val p = info?.obj("price"); val cur = p?.text("currency").orEmpty().ifEmpty { "EUR" }
        if (p != null && (p.num("regular") ?: p.num("chosen")) != null) item {
            Block(t("d_price"), Modifier.padding(horizontal = 16.dp), p.num("per_hour")?.let { "${money(it, cur)} / h" }.orEmpty()) {
                for ((key, label) in listOf("current" to "d_now", "regular" to "d_regular", "lowest" to "d_lowest", "own" to "d_paid"))
                    p.num(key)?.let { Fact(t(label), money(it, cur), if (key == "current") c.primary else Color.Unspecified) }
                p.num("target_hours")?.let { Fact(t("d_zero_at"), "${hours(it)} h") }
            }
        }
        val b = info?.obj("beat")
        if (b != null && listOf("main", "extra", "full", "own").any { b.num(it) != null }) item {
            Block(t("d_length"), Modifier.padding(horizontal = 16.dp)) {
                for ((key, label) in listOf("main" to "d_beat_main", "extra" to "d_beat_extra", "full" to "d_beat_full", "own" to "d_own")) b.num(key)?.let { Fact(t(label), "${hours(it)} h") }
            }
        }
        val race = info?.obj("chase"); val players = race?.optJSONArray("players")
        if (players != null && players.length() > 0) item {
            Block(t("d_chase"), Modifier.padding(horizontal = 16.dp)) {
                race.num("pace")?.let { Fact(t("d_chase_pace"), "${hours(it)} h") }
                for (i in 0 until players.length()) players.optJSONObject(i)?.let { Rival(it) }
            }
        }
        val proton = info?.obj("proton"); val tier = proton?.text("tier")
        if (tier in setOf("native", "platinum", "gold", "silver", "bronze", "borked")) item {
            Block("ProtonDB", Modifier.padding(horizontal = 16.dp), t("d_proton_$tier")) { Note(t("d_reports", number(proton!!.optInt("reports")))) }
        }
        val sum = info?.optJSONObject("achievements"); val kept = sum?.optInt("protected") ?: 0
        val all = list
        if (!all.isNullOrEmpty()) item {
            val got = all.count { it.optBoolean("unlocked") }
            val known = all.any { !it.isNull("unlocked") } // without a sign-in the PC only knows what there is to get
            Block(t("sec_achievements"), Modifier.padding(horizontal = 16.dp), if (known) "$got / ${all.size}" else "${all.size}") {
                if (known) {
                    LinearWavyProgressIndicator({ got.toFloat() / all.size }, Modifier.fillMaxWidth())
                    Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp)) {
                        for (what in listOf("all", "got", "open")) FilterChip(show == what, { show = what }, { Text(t("d_ach_$what")) })
                    }
                }
                if (kept > 0) Note(t("d_protected", kept))
                all.filter { !known || show == "all" || (show == "got") == it.optBoolean("unlocked") }.forEach { key(it.text("name")) { Achievement(it) } }
            }
        } else if (sum != null && sum.optInt("ach_total") > 0) item {
            Block(t("sec_achievements"), Modifier.padding(horizontal = 16.dp), "${sum.optInt("ach_unlocked")} / ${sum.optInt("ach_total")}") {
                LinearWavyProgressIndicator({ sum.optInt("ach_unlocked").toFloat() / sum.optInt("ach_total") }, Modifier.fillMaxWidth())
                if (all != null) Note(t("d_ach_none"))
            }
        }
    }
}

private fun kind(info: JSONObject?) = info?.text("kind").let { if (it in setOf("free", "app", "tool", "demo", "family")) t("d_kind_$it") else "" }

/** One player of the catch-up calculator (v3.0.8): name, hours, and when he is passed in each case the PC sends. */
@Composable
private fun Rival(p: JSONObject) = Column(verticalArrangement = Arrangement.spacedBy(4.dp)) {
    val c = MaterialTheme.colorScheme
    Beside({ Text(p.text("name").ifEmpty { "–" }, style = MaterialTheme.typography.titleMedium) }) { Text("${hours(p.num("hours") ?: 0.0)} h", style = MaterialTheme.typography.titleMedium) }
    val cases = p.optJSONArray("cases")
    for (i in 0 until (cases?.length() ?: 0)) {
        val case = cases!!.optJSONObject(i) ?: continue
        val name = case.text("case"); val kind = case.text("kind"); val days = case.num("days")
        if (name !in setOf("still", "same", "nonstop")) continue // of a newer PC
        val value = if (days != null) "≈ ${span(days)}" else if (kind in setOf("passed", "keeps", "grows", "unknown")) t("d_chase_$kind") else continue
        Fact(t("d_chase_$name"), value, if (kind == "passed") c.primary else if (kind == "keeps" || kind == "grows") c.error else Color.Unspecified)
    }
}

@Composable
private fun Achievement(a: JSONObject) {
    val c = MaterialTheme.colorScheme
    val done = a.optBoolean("unlocked")
    val rare = done && (a.num("percent") ?: 100.0) < 10 // worldwide
    var seen by remember { mutableStateOf(false) }
    val covered = a.optBoolean("hidden") && !done && !seen
    Surface({ if (covered) seen = true }, color = Color.Transparent) {
        Row(Modifier.fillMaxWidth(), Arrangement.spacedBy(14.dp), Alignment.CenterVertically) {
            val icon = a.text(if (done) "icon" else "icon_locked").ifEmpty { a.text("icon") }
            if (icon.startsWith("https://") && !covered && Pictures.on) AsyncImage(icon, null, Modifier.size(44.dp).clip(MaterialTheme.shapes.medium).then(if (rare) Modifier.border(2.dp, c.tertiary, MaterialTheme.shapes.medium) else Modifier))
            else if (done) Badge(R.drawable.ic_trophy, MaterialShapes.Cookie9Sided, c.tertiaryContainer, c.onTertiaryContainer)
            else Badge(R.drawable.ic_lock, MaterialShapes.Circle, c.surfaceContainerHighest, c.onSurfaceVariant)
            Column(Modifier.weight(1f)) {
                Text(if (covered) t("d_ach_hidden") else a.text("display").ifEmpty { a.text("name") }, style = MaterialTheme.typography.titleMedium)
                Text(if (covered) t("d_tap_reveal") else a.text("desc").ifEmpty { if (a.optBoolean("hidden")) t("d_ach_hidden") else "" }, color = c.onSurfaceVariant, style = MaterialTheme.typography.bodyMedium)
                if (done && a.optLong("time") > 0) Text(moment(a.optLong("time")), color = c.primary, style = MaterialTheme.typography.labelMedium)
            }
            a.num("percent")?.let { Text("${hours(it)} %", color = if (rare) c.tertiary else c.onSurfaceVariant, style = MaterialTheme.typography.labelLarge) }
        }
    }
}
