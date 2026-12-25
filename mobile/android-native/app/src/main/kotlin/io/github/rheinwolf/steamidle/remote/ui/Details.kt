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
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.material3.CircularWavyProgressIndicator
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.ListItemDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Slider
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.PcModel
import io.github.rheinwolf.steamidle.remote.core.list
import io.github.rheinwolf.steamidle.remote.core.num
import io.github.rheinwolf.steamidle.remote.core.obj
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.core.text

private val side = Modifier.padding(horizontal = 16.dp)

/** The ring and the big number on top of a detail page. */
@Composable
private fun Head(part: Float, value: String, below: String, color: Color, on: Color, ring: Color) =
    Surface(side.fillMaxWidth(), MaterialTheme.shapes.extraLargeIncreased, color, on) {
        Row(Modifier.padding(24.dp), Arrangement.spacedBy(22.dp), Alignment.CenterVertically) {
            Box(contentAlignment = Alignment.Center) {
                CircularWavyProgressIndicator({ part }, Modifier.size(116.dp), color = ring, trackColor = on.copy(alpha = 0.16f))
                Text(percent(part), style = figure(22))
            }
            Column {
                Text(value, style = figure(38), maxLines = 1)
                Text(below, style = MaterialTheme.typography.bodyLarge)
            }
        }
    }

@Composable
fun PlaytimePage(m: PcModel, padding: PaddingValues, open: (Page) -> Unit) {
    val p = m.status?.playtime ?: return
    val c = MaterialTheme.colorScheme
    var slots by remember(p.slots) { mutableStateOf(p.slots.toFloat()) }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item { Head(p.progress, p.eta.ifEmpty { "–" }, waitText(p.paused).ifEmpty { t("k_eta") }, c.primaryContainer, c.onPrimaryContainer, c.primary) }
        item {
            Block(t("slots"), side, "${slots.toInt()}") {
                Slider(slots, { slots = it }, valueRange = 1f..32f, onValueChangeFinished = { m.act("set_playtime_slots", mapOf("value" to slots.toInt())) })
            }
        }
        item {
            Block(t("sec_library"), side) {
                Fact(t("k_active"), "${p.active} / ${p.slots}"); Fact(t("k_open"), number(p.open)); Fact(t("f_done"), "${number(p.done)} / ${number(p.total)}")
            }
        }
        val games = m.status?.active.orEmpty().filter { it.mode != "achievements" }
        item {
            Column(side, Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
                Text(t("active_title"), Modifier.padding(8.dp), style = MaterialTheme.typography.titleLarge)
                games.forEachIndexed { i, g -> GameRow(g, i, games.size) { open(Page.GameInfo(g.appid, g.name)) } }
            }
        }
    }
}

@Composable
fun LibraryPage(m: PcModel, padding: PaddingValues, open: (Page) -> Unit) {
    val s = m.details?.obj("stats") ?: return
    val c = MaterialTheme.colorScheme
    val v = s.obj("value"); val cur = v.text("currency").ifEmpty { "EUR" }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item {
            val games = s.optInt("games"); val played = s.optInt("played")
            Head(if (games > 0) played.toFloat() / games else 0f, number(games), t("d_played_sub", number(played), number(s.optInt("unplayed"))), c.tertiaryContainer, c.onTertiaryContainer, c.tertiary)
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
            }
        }
        item {
            Block(t("d_hours"), side, "${number((s.num("hours") ?: 0.0).toLong())} h") {
                Fact(t("d_nonstop"), t("d_days_n", number(((s.num("hours") ?: 0.0) / 24).toLong())))
                Fact(t("d_two_weeks"), "${hours(s.num("recent_hours") ?: 0.0)} h")
                Fact(t("d_avg"), "${hours(s.num("avg_hours") ?: 0.0)} h")
            }
        }
        item {
            Block(t("d_value"), side, v.num("chosen")?.let { money(it, cur) }.orEmpty()) {
                for ((key, label) in listOf("regular" to "d_regular", "lowest" to "d_lowest", "unplayed" to "d_shame", "per_hour" to "d_per_hour"))
                    v.num(key)?.let { Fact(t(label), money(it, cur)) }
            }
        }
    }
}
