@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.MaterialShapes
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.runtime.withFrameNanos
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.PingLog
import io.github.rheinwolf.steamidle.remote.core.PingStats
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.t

private val side = Modifier.padding(horizontal = 16.dp)
private fun ms(v: Double?) = if (v == null) "–" else "${number(Math.round(v).coerceAtLeast(1))} ms"

/** Quick, slow, and very slow or no answer. */
@Composable
private fun tone(v: Double?): Color = MaterialTheme.colorScheme.run { if (v == null) error else when (PingLog.grade(v)) { in 1..3 -> primary; in 4..5 -> tertiary; else -> error } }

private fun remark(m: AppModel): String {
    if (m.pinging != null) return t("ping_wait")
    if (m.pings.run == 0) return t("ping_hint")
    val got = m.pings.result ?: return t("ping_none")
    return if (m.prefs.pingJokes) t("ping_j${PingLog.grade(got)}") else ""
}

/** The milliseconds: counting while the call is on its way, then the result. */
@Composable
private fun Time(m: AppModel, size: Int) {
    val since = m.pinging
    var now by remember { mutableLongStateOf(0L) }
    LaunchedEffect(since != null) { while (since != null) withFrameNanos { now = System.nanoTime() } }
    val quiet = since != null || m.pings.run == 0
    Text(if (since != null) ms((now - since).coerceAtLeast(0) / 1e6) else ms(m.pings.result), style = figure(size), maxLines = 1, color = if (quiet) MaterialTheme.colorScheme.onSurfaceVariant else tone(m.pings.result))
}

@Composable
private fun Go(m: AppModel) = Button(m::measure, enabled = m.pinging == null, shapes = ButtonDefaults.shapes()) {
    Sym(R.drawable.ic_network_ping)
    Spacer(Modifier.width(8.dp))
    Text(t("ping_go"))
}

/** On the first page: press, wait, read the milliseconds. A tap beside the button opens the page. */
@Composable
fun PingCard(m: AppModel, open: () -> Unit) {
    val c = MaterialTheme.colorScheme
    Surface(open, side.fillMaxWidth(), shape = MaterialTheme.shapes.extraLarge, color = c.surfaceContainerHigh) {
        Column(Modifier.padding(18.dp), Arrangement.spacedBy(10.dp)) {
            Row(horizontalArrangement = Arrangement.spacedBy(14.dp), verticalAlignment = Alignment.CenterVertically) {
                Badge(R.drawable.ic_network_ping, MaterialShapes.SoftBurst, c.primaryContainer, c.onPrimaryContainer, 48.dp)
                Column(Modifier.weight(1f)) {
                    Text(listOfNotNull(t("ping_title"), m.pings.shots.lastOrNull()?.reach?.label.takeIf { m.pinging == null }).joinToString(" · "), style = MaterialTheme.typography.titleMedium)
                    if (m.pings.run > 0 || m.pinging != null) Time(m, 28)
                    m.pings.down?.takeIf { m.pinging == null }?.let { Text("${t("ping_down")}: ${ms(it)}", style = MaterialTheme.typography.labelLarge) }
                }
                Go(m)
            }
            remark(m).takeIf { it.isNotEmpty() }?.let { Note(it) }
        }
    }
}

@Composable
fun PingPage(m: AppModel, padding: PaddingValues) {
    LaunchedEffect(m.ping) { m.loadPings() }
    val log = m.pings; val last = if (m.pinging == null) log.shots.lastOrNull() else null
    val kept = m.has("pings"); val c = MaterialTheme.colorScheme
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item {
            Surface(side.fillMaxWidth(), MaterialTheme.shapes.extraLargeIncreased, c.surfaceContainerHigh) {
                Column(Modifier.padding(24.dp), Arrangement.spacedBy(10.dp), Alignment.CenterHorizontally) {
                    Time(m, 56)
                    last?.reach?.let { Note(t("via_now", it.label)) }
                    if (last != null && log.down != null) {
                        Fact(t("ping_up"), ms(log.result), tone(log.result))
                        Fact(t("ping_down"), ms(log.down), tone(log.down))
                    }
                    remark(m).takeIf { it.isNotEmpty() }?.let { Text(it, textAlign = TextAlign.Center) }
                    if (!last?.problem.isNullOrEmpty()) Note(t(if (last.problem in setOf("key", "limit", "gone")) "road_${last.problem}" else "road_offline"), warn = true)
                    if (last != null && log.run > 1 && log.result != null) Note(t("ping_avg", log.run))
                    Go(m)
                }
            }
        }
        if (kept) item { History(m) }
        else if (log.shots.isNotEmpty()) item { Block(t("ping_history"), side) { Side("", log.shots.map { it.ms }, PingStats(log.shots.size, log.best, log.average, log.slowest)) } }
        item {
            Block(t("ping_what"), side) {
                Note(t("ping_what_text"))
                if (kept) Note(t("ping_both_text"))
                if (last?.reach == Reach.Cloudflare) Note(t("ping_far_text"))
            }
        }
        item {
            Rows(t("ping_options")) {
                choice(t("ping_count"), m.prefs.pingCount, Prefs.pingChoices.map { it to "$it" }) { m.set(m.prefs.copy(pingCount = it), sync = false) }
                if (kept) switch(t("ping_both"), m.prefs.pingBoth) { m.set(m.prefs.copy(pingBoth = it), sync = false) }
                switch(t("ping_jokes"), m.prefs.pingJokes) { m.set(m.prefs.copy(pingJokes = it), sync = false) }
            }
        }
    }
}

/** What the PC wrote down, split by direction. */
@Composable
private fun History(m: AppModel) = Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
    val p = m.prefs; val h = m.pingHistory
    LaunchedEffect(p.pingPeriod) { m.loadPings() }
    var all by remember { mutableStateOf(false) }
    Rows(t("ping_history")) {
        choice(t("ping_period"), p.pingPeriod, listOf("day" to t("ping_day"), "week" to t("ping_week"), "all" to t("ping_everything"))) { m.set(p.copy(pingPeriod = it), sync = false) }
        choice(t("ping_dir"), p.pingDir, listOf("both" to t("ping_dir_both"), "up" to t("ping_up"), "down" to t("ping_down"))) { m.set(p.copy(pingDir = it), sync = false) }
        if (h == null) return@Rows
        val rows = h.entries.filter { p.pingDir == "both" || it.down == (p.pingDir == "down") }.asReversed()
        if (!h.keep) note(t("ping_off"), warn = true)
        if (rows.isEmpty()) return@Rows note(t("ping_empty"))
        if (p.pingDir != "down" && h.up.count > 0) free { Side(t("ping_up"), h.entries.filter { !it.down }.map { it.ms }, h.up) }
        if (p.pingDir != "up" && h.down.count > 0) free { Side(t("ping_down"), h.entries.filter { it.down }.map { it.ms }, h.down) }
        row(t("ping_list"), t("ping_kept", number(h.total)), end = if (all) R.drawable.ic_expand_less else R.drawable.ic_expand_more) { all = !all }
        if (all) free {
            rows.take(50).forEach { Fact(listOf(moment(it.at / 1000), t(if (it.down) "ping_down" else "ping_up"), it.reach?.label.orEmpty(), it.name).filter { w -> w.isNotEmpty() }.joinToString(" · "), ms(it.ms), tone(it.ms)) }
        }
    }
}

@Composable
private fun Side(title: String, times: List<Double?>, stats: PingStats) = Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
    if (title.isNotEmpty()) Text(title, style = MaterialTheme.typography.titleMedium)
    val last = times.takeLast(30); val top = last.maxOf { it ?: 1.0 }.coerceAtLeast(1.0)
    Row(Modifier.fillMaxWidth().height(64.dp), Arrangement.spacedBy(3.dp), Alignment.Bottom) {
        last.forEach { v ->
            Box(Modifier.weight(1f, false).widthIn(max = 12.dp).fillMaxWidth().fillMaxHeight(if (v == null) 1f else (v / top).toFloat().coerceIn(0.06f, 1f)).clip(CircleShape).background(tone(v).copy(alpha = if (v == null) 0.35f else 1f)))
        }
    }
    Fact(t("ping_best"), ms(stats.best)); Fact(t("ping_mean"), ms(stats.mean)); Fact(t("ping_slowest"), ms(stats.slowest))
}
