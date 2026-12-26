@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.annotation.DrawableRes
import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.LoadingIndicator
import androidx.compose.material3.MaterialShapes
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.platform.LocalLayoutDirection
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.LayoutDirection
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Net
import io.github.rheinwolf.steamidle.remote.core.NetLine
import io.github.rheinwolf.steamidle.remote.core.NetReport
import io.github.rheinwolf.steamidle.remote.core.t

/** What the first page says about the PC's internet, null = nothing worth a card. A finished report stays for a day or until it was [read]. */
fun netCard(n: Net, now: Long = System.currentTimeMillis() / 1000, read: Boolean = false): String? = when {
    n.state == "offline" -> t("net_state_offline", lasted(n.seconds))
    n.state == "checking" -> t("net_checking")
    n.report?.done == true && !read && now - n.report.end < 86_400 -> t(n.report.title)
    else -> null
}

@Composable
fun NetCard(n: Net, text: String, open: (NetReport) -> Unit, read: (NetReport) -> Unit, more: () -> Unit) {
    val c = MaterialTheme.colorScheme
    val report = n.report?.takeIf { it.done && n.state == "online" }
    val body: @Composable () -> Unit = {
        Row(Modifier.padding(16.dp).semantics { liveRegion = LiveRegionMode.Polite }, Arrangement.spacedBy(16.dp), Alignment.CenterVertically) {
            when {
                n.state == "checking" -> LoadingIndicator(Modifier.size(44.dp))
                report == null -> Badge(R.drawable.ic_wifi_off, MaterialShapes.Cookie6Sided, c.tertiary, c.onTertiary)
                else -> Badge(face(report), MaterialShapes.Cookie6Sided, c.primary, c.onPrimary)
            }
            Column(Modifier.weight(1f)) {
                Text(t("net_title"), style = MaterialTheme.typography.titleMedium)
                Text(text, style = MaterialTheme.typography.bodyMedium)
            }
            if (report != null) Sym(R.drawable.ic_chevron_right)
        }
    }
    val m = Modifier.padding(horizontal = 16.dp).fillMaxWidth()
    if (report != null) Surface({ open(report) }, m, shape = MaterialTheme.shapes.extraLarge, color = c.surfaceContainerHigh) {
        Column {
            body()
            FlowRow(Modifier.fillMaxWidth().padding(start = 8.dp, end = 8.dp, bottom = 8.dp), Arrangement.End) {
                TextButton(more) { Text(t("net_hist")) }
                TextButton({ read(report) }) { Sym(R.drawable.ic_check, Modifier.size(18.dp)); Spacer(Modifier.width(6.dp)); Text(t("net_read")) }
            }
        }
    }
    else Surface(m, MaterialTheme.shapes.extraLarge, c.tertiaryContainer, content = body)
}

@DrawableRes private fun face(r: NetReport) = when (r.verdict) { "good" -> R.drawable.ic_check; "partly" -> R.drawable.ic_warning; else -> R.drawable.ic_visibility_off }

/** The board about an outage: it lies over the app once, when the PC is back and has compared everything with Steam. Its button marks it as read, a tap beside it only puts it away. */
@Composable
fun NetBoard(r: NetReport, read: () -> Unit, close: () -> Unit) = Dialog(close, DialogProperties(usePlatformDefaultWidth = false)) {
    val c = MaterialTheme.colorScheme
    val bad = r.verdict == "partly"
    Surface(Modifier.padding(20.dp).widthIn(max = 480.dp), MaterialTheme.shapes.extraLargeIncreased, c.surfaceContainerHigh) {
        Column(Modifier.verticalScroll(rememberScrollState()).padding(24.dp), Arrangement.spacedBy(20.dp), Alignment.CenterHorizontally) {
            Badge(face(r), if (bad) MaterialShapes.Slanted else MaterialShapes.Sunny, if (bad) c.errorContainer else c.primary, if (bad) c.onErrorContainer else c.onPrimary, 88.dp)
            Column(horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(6.dp)) {
                Text(t(r.title), Modifier.semantics { heading() }, style = MaterialTheme.typography.headlineSmallEmphasized, textAlign = TextAlign.Center)
                if (r.sub.isNotEmpty()) Text(t(r.sub), color = c.onSurfaceVariant, textAlign = TextAlign.Center)
            }
            Tracks(r)
            Column(Modifier.fillMaxWidth(), Arrangement.spacedBy(12.dp)) { r.lines.forEach { Point(it) } }
            Button(read, ButtonDefaults.shapes(), Modifier.fillMaxWidth().height(56.dp)) { Text(t("net_read"), style = MaterialTheme.typography.titleMedium) }
        }
    }
}

/** The whole story as a picture: the line of the internet has a hole, the line of the games has none. */
@Composable
private fun Tracks(r: NetReport) = Surface(Modifier.fillMaxWidth(), MaterialTheme.shapes.extraLarge, MaterialTheme.colorScheme.surfaceContainerLowest) {
    val c = MaterialTheme.colorScheme
    val drawn = remember { Animatable(0f) }
    LaunchedEffect(Unit) { drawn.animateTo(1f, tween(1400, 250, FastOutSlowInEasing)) }
    Column(Modifier.padding(18.dp), Arrangement.spacedBy(10.dp)) {
        Text(t("net_off_for", lasted(r.seconds)), Modifier.fillMaxWidth(), style = MaterialTheme.typography.titleMedium, textAlign = TextAlign.Center)
        Track(R.drawable.ic_wifi_off, c.error, true) { drawn.value }
        Track(R.drawable.ic_play_arrow, c.primary, false) { drawn.value }
        Row(Modifier.fillMaxWidth().padding(start = 36.dp)) {
            Text(clock(r.start), Modifier.weight(1f), color = c.onSurfaceVariant, style = MaterialTheme.typography.labelLarge, textAlign = TextAlign.Center)
            Text(clock(r.end), Modifier.weight(1f), color = c.onSurfaceVariant, style = MaterialTheme.typography.labelLarge, textAlign = TextAlign.Center)
        }
    }
}

@Composable
private fun Track(@DrawableRes icon: Int, color: Color, hole: Boolean, drawn: () -> Float) =
    Row(Modifier.clearAndSetSemantics { }, Arrangement.spacedBy(12.dp), Alignment.CenterVertically) {
        val line = MaterialTheme.colorScheme.primary; val flip = LocalLayoutDirection.current == LayoutDirection.Rtl
        Sym(icon, tint = color)
        Canvas(Modifier.weight(1f).height(24.dp)) {
            val y = size.height / 2; val w = 6.dp.toPx(); val upTo = drawn()
            fun x(share: Float) = if (flip) size.width * (1 - share) else size.width * share
            fun part(from: Float, to: Float, paint: Color, dots: PathEffect? = null) {
                val end = minOf(to, upTo)
                if (end > from) drawLine(paint, Offset(x(from), y), Offset(x(end), y), if (dots == null) w else w / 2, StrokeCap.Round, dots)
            }
            if (!hole) part(0.02f, 0.98f, line)
            else {
                part(0.02f, 0.25f, line); part(0.75f, 0.98f, line)
                part(0.31f, 0.70f, color, PathEffect.dashPathEffect(floatArrayOf(1f, 10.dp.toPx())))
                for (at in listOf(0.25f, 0.75f)) if (upTo >= at) drawCircle(color, 6.dp.toPx(), Offset(x(at), y))
            }
        }
    }

@Composable
private fun Point(l: NetLine) = Row(Modifier.semantics(mergeDescendants = true) { }, Arrangement.spacedBy(12.dp), Alignment.CenterVertically) {
    val c = MaterialTheme.colorScheme
    val (icon, color) = when (l.mark) {
        "ok" -> R.drawable.ic_check_circle to c.primary
        "missing" -> R.drawable.ic_warning to c.error
        "waiting" -> R.drawable.ic_history to c.tertiary
        "info" -> R.drawable.ic_refresh to c.secondary
        else -> R.drawable.ic_visibility_off to c.onSurfaceVariant
    }
    Sym(icon, tint = color)
    Text(t(l.key, number(l.count)), Modifier.weight(1f), style = MaterialTheme.typography.bodyLarge)
}
