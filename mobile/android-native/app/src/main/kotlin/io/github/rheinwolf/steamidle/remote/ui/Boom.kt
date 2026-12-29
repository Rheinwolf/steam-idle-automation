@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import android.os.SystemClock
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawingPadding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.LinearWavyProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Armed
import io.github.rheinwolf.steamidle.remote.core.Boom
import io.github.rheinwolf.steamidle.remote.core.Crash
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay

/** The one colour of this mode, in the light and the dark look: nobody should take it for another card. */
private val Fire = Color(0xFFC40000)
private val Ember = Color(0xFF7F0000)
private val Meadow = Color(0xFF1B7A35) // v3.0.2: nothing can happen
private val Forest = Color(0xFF0B4A1D)

fun gb(mb: Long): String = if (mb < 0) "–" else String.format(Texts.locale, "%.1f", mb / 1024.0)
fun timer(seconds: Long): String =
    if (seconds >= 3600) "%d:%02d:%02d".format(seconds / 3600, seconds / 60 % 60, seconds % 60) else "%d:%02d".format(seconds / 60, seconds % 60)

fun boomLine(b: Boom): String = when (b.phase) {
    "clearing" -> t("boom_clearing")
    "stopping" -> t("boom_stopping")
    else -> t("boom_live", number(b.running), number(b.count), number(b.failed), gb(b.freeMb))
}

fun crashFacts(c: Crash): String =
    t("boom_crash_facts", c.began, lasted(c.seconds), number(c.peak), number(c.total), if (c.freeMb < 0) "–" else "${gb(c.freeMb)} GB", c.last.ifEmpty { "–" })

fun boomWarning(a: Armed): String = when (a.what) {
    "real" -> t("boom_warning_real", number(a.count))
    "both" -> t("boom_warning_both", number(a.count), number(a.real))
    else -> t("boom_warning", number(a.count))
}

/** While it runs: numbers and the way out. After a crash: what the PC still managed to write down. */
@Composable
fun BoomNews(m: AppModel, b: Boom) {
    if (b.on) Card {
        Text(t("boom_name"), style = MaterialTheme.typography.titleMedium)
        Text(boomLine(b))
        LinearWavyProgressIndicator({ if (b.count > 0) b.running.toFloat() / b.count else 0f }, Modifier.fillMaxWidth(), color = Color.White, trackColor = Color.White.copy(alpha = 0.3f))
        if (b.phase != "stopping" && m.can("boom_stop")) White(t("boom_stop")) { m.act("boom_stop") }
    }
    val c = b.before?.takeIf { it.crashed && !b.on } ?: return
    Card {
        Text(t(if (c.rebooted) "boom_crash_pc" else "boom_crash_app"), style = MaterialTheme.typography.titleMedium)
        Text(crashFacts(c))
        if (m.can("boom_seen")) White(t("boom_seen")) { m.act("boom_seen") }
    }
}

/** The way in, at the very end of the first page. */
@Composable
fun BoomDoor(m: AppModel, b: Boom) {
    if (b.on || !b.ready || b.count == 0 || !m.can("boom_start")) return
    Surface(m::arm, Modifier.padding(horizontal = 16.dp).fillMaxWidth(), shape = MaterialTheme.shapes.extraLarge, color = Fire, contentColor = Color.White) {
        Row(Modifier.padding(18.dp), Arrangement.spacedBy(16.dp), Alignment.CenterVertically) {
            Sym(R.drawable.ic_warning, Modifier.size(28.dp))
            Column(Modifier.weight(1f)) {
                Text(t("boom_name"), style = MaterialTheme.typography.titleMedium)
                Text("${number(b.count)} × ${t("start")}", style = MaterialTheme.typography.bodyMedium)
            }
            Sym(R.drawable.ic_chevron_right)
        }
    }
}

/** The whole screen in red. "Start" is dead until the timer is over; the PC keeps its own timer and refuses anything earlier. */
@Composable
fun BoomAlarm(m: AppModel, a: Armed) = Dialog({ m.disarm() }, DialogProperties(usePlatformDefaultWidth = false, dismissOnClickOutside = false, decorFitsSystemWindows = false)) {
    var left by remember(a) { mutableStateOf(a.left(SystemClock.elapsedRealtime())) }
    LaunchedEffect(a) {
        while (true) {
            val now = SystemClock.elapsedRealtime()
            if (a.over(now)) { m.disarm(); break } // the PC has forgotten this key by now
            left = a.left(now)
            delay(200)
        }
    }
    Surface(Modifier.fillMaxSize(), color = Fire, contentColor = Color.White) {
        Column(Modifier.safeDrawingPadding().padding(24.dp)) {
            Column(Modifier.weight(1f).verticalScroll(rememberScrollState()), Arrangement.spacedBy(16.dp), Alignment.CenterHorizontally) {
                Sym(R.drawable.ic_warning, Modifier.size(64.dp))
                Text(boomWarning(a), Modifier.semantics { heading() }, style = MaterialTheme.typography.headlineSmallEmphasized, textAlign = TextAlign.Center)
                Text(timer(left), style = figure(72))
                Text(t("boom_text"), textAlign = TextAlign.Center, style = MaterialTheme.typography.titleMedium)
                if (a.real > 0) Text(t("boom_real_note"), textAlign = TextAlign.Center, style = MaterialTheme.typography.titleMedium)
                if (a.freeMb >= 0) Text(t("boom_ram", gb(a.needMb), gb(a.freeMb), gb(a.totalMb)), textAlign = TextAlign.Center)
                Text(t("boom_unproven"), textAlign = TextAlign.Center, style = MaterialTheme.typography.bodyMedium)
            }
            Column(Modifier.padding(top = 16.dp), Arrangement.spacedBy(8.dp), Alignment.CenterHorizontally) {
                Text(if (left > 0) t("boom_wait", timer(left)) else t("boom_open"), textAlign = TextAlign.Center)
                White(t("boom_go"), left == 0L) { m.disarm(go = true) }
                TextButton({ m.disarm() }, colors = ButtonDefaults.textButtonColors(contentColor = Color.White)) { Text(t("cancel")) }
            }
        }
    }
}

/** v3.0.2: the same screen in green, when the PC lets no phone start it. There is nothing to press but the way back. */
@Composable
fun BoomSpared(close: () -> Unit) = Dialog(close, DialogProperties(usePlatformDefaultWidth = false, dismissOnClickOutside = false, decorFitsSystemWindows = false)) {
    Surface(Modifier.fillMaxSize(), color = Meadow, contentColor = Color.White) {
        Column(Modifier.safeDrawingPadding().padding(24.dp)) {
            Column(Modifier.weight(1f).verticalScroll(rememberScrollState()), Arrangement.spacedBy(20.dp, Alignment.CenterVertically), Alignment.CenterHorizontally) {
                Sym(R.drawable.ic_verified_user, Modifier.size(112.dp))
                Text(t("boom_safe_title"), Modifier.semantics { heading() }, style = MaterialTheme.typography.displaySmallEmphasized, textAlign = TextAlign.Center)
                Text(t("boom_safe_text"), style = MaterialTheme.typography.titleLarge, textAlign = TextAlign.Center)
                Text(t("boom_safe_how"), style = MaterialTheme.typography.bodyMedium, textAlign = TextAlign.Center)
            }
            White(t("boom_safe_ok"), ink = Forest, click = close)
        }
    }
}

@Composable
private fun Card(content: @Composable () -> Unit) =
    Surface(Modifier.padding(horizontal = 16.dp).fillMaxWidth(), MaterialTheme.shapes.extraLarge, Fire, Color.White) {
        Column(Modifier.padding(18.dp), Arrangement.spacedBy(12.dp)) { content() }
    }

@Composable
private fun White(text: String, enabled: Boolean = true, ink: Color = Ember, click: () -> Unit) = Button(
    click, Modifier.fillMaxWidth().height(56.dp), enabled,
    colors = ButtonDefaults.buttonColors(Color.White, ink, ink, Color.White.copy(alpha = 0.6f)),
) { Text(text, style = MaterialTheme.typography.titleMedium) }
