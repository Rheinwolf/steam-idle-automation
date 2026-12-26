@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import android.os.Build
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Badge
import androidx.compose.material3.BadgedBox
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.LinearWavyProgressIndicator
import androidx.compose.material3.MaterialShapes
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.LifecycleResumeEffect
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.BuildConfig
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Back
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.watch.Step
import io.github.rheinwolf.steamidle.remote.watch.Updater

/** The newer version worth a mark, null = there is none or the user skipped it. */
@Composable
fun newVersion(m: AppModel): String? {
    val v by Updater.view.collectAsState()
    return v.update?.version?.takeIf { BuildConfig.UPDATER && it != m.prefs.updateSkip }
}

/** A dot on the settings while a newer version waits. */
@Composable
fun UpdateDot(m: AppModel, content: @Composable () -> Unit) = if (newVersion(m) == null) content() else BadgedBox({ Badge() }) { content() }

/** Whether Android lets the app install; looked at again after a visit to Android's own page. */
@Composable
internal fun allowed(): Boolean {
    val context = LocalContext.current
    var yes by remember { mutableStateOf(Updater.mayInstall(context)) }
    LifecycleResumeEffect(Unit) { yes = Updater.mayInstall(context); onPauseOrDispose { } }
    return yes
}

internal fun allowText() = t("upd_allow") + " " + t(if (Build.VERSION.SDK_INT >= 31) "upd_silent" else "upd_asks")

/** On top of "What's new": the newer version and the button that brings it. */
@Composable
fun UpdateCard(m: AppModel) {
    val context = LocalContext.current; val v by Updater.view.collectAsState(); val c = MaterialTheme.colorScheme
    val allowed = allowed()
    LaunchedEffect(Unit) { if (m.prefs.updateMode != "off") Updater.look(context, 60_000) }
    val u = v.update; val busy = v.step != Step.Rest
    val good = Modifier.padding(horizontal = 16.dp).fillMaxWidth().semantics { liveRegion = LiveRegionMode.Polite }
    if (u == null) return Surface(good, MaterialTheme.shapes.extraLarge, c.surfaceContainer) {
        Row(Modifier.padding(start = 18.dp, end = 10.dp, top = 8.dp, bottom = 8.dp), Arrangement.spacedBy(12.dp), Alignment.CenterVertically) {
            Column(Modifier.weight(1f)) {
                Text(t(if (busy) "upd_looking" else if (v.checked == 0L) "upd_title" else "upd_current"), style = MaterialTheme.typography.titleMedium)
                if (v.error.isNotEmpty()) Note(v.error, warn = true) else if (v.checked > 0) Note(t("upd_checked", moment(v.checked / 1000)))
            }
            TextButton({ Updater.look(context) }, enabled = !busy, shapes = ButtonDefaults.shapes()) { Text(t("upd_look")) }
        }
    }
    Surface(good, MaterialTheme.shapes.extraLarge, c.primaryContainer, c.onPrimaryContainer) {
        Column(Modifier.padding(18.dp), Arrangement.spacedBy(12.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(14.dp)) {
                Badge(R.drawable.ic_download, MaterialShapes.Cookie9Sided, c.primary, c.onPrimary)
                Column(Modifier.weight(1f)) {
                    Text(t("upd_new", u.version), style = MaterialTheme.typography.titleLarge)
                    Text(when (v.step) {
                        Step.Loading -> t("upd_loading", percent(v.part)); Step.Installing -> t("upd_installing"); Step.Looking -> t("upd_looking")
                        Step.Rest -> if (v.ready) t("upd_ready") else String.format(io.github.rheinwolf.steamidle.remote.core.Texts.locale, "%.1f MB", u.size / 1e6)
                    }, style = MaterialTheme.typography.bodyMedium)
                }
            }
            if (v.step == Step.Loading) LinearWavyProgressIndicator({ v.part }, Modifier.fillMaxWidth()) else if (v.step == Step.Installing) LinearWavyProgressIndicator(Modifier.fillMaxWidth())
            if (v.error.isNotEmpty()) Text(v.error, style = MaterialTheme.typography.bodyMedium)
            if (!allowed) Text(allowText(), style = MaterialTheme.typography.bodyMedium)
            FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                if (!allowed) Button({ Updater.askToAllow(context) }, shapes = ButtonDefaults.shapes()) { Text(t("allow")) }
                else Button({ Updater.get(context) }, enabled = !busy, shapes = ButtonDefaults.shapes()) { Text(t(if (v.ready) "upd_install" else "upd_get")) }
                if (!busy && m.prefs.updateSkip != u.version) OutlinedButton({ m.set(m.prefs.copy(updateSkip = u.version)) }, shapes = ButtonDefaults.shapes(), colors = ButtonDefaults.outlinedButtonColors(contentColor = c.onPrimaryContainer)) { Text(t("upd_skip")) }
            }
        }
    }
}

/** How the app keeps itself up to date. */
@Composable
fun UpdateSettings(m: AppModel, open: (Page) -> Unit) = Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
    val p = m.prefs; val context = LocalContext.current; val v by Updater.view.collectAsState(); val new = newVersion(m)
    val allowed = allowed()
    var more by remember { mutableStateOf(false) }
    fun put(p: Prefs) = m.set(p)
    if (p.updateMode == "auto" && !allowed) Hint(allowText(), t("allow"), Modifier.padding(horizontal = 16.dp)) { Updater.askToAllow(context) }
    Rows(t("upd_title")) {
        version(open, new)
        for (way in listOf("auto", "load", "tell", "off")) radio(t("upd_$way"), p.updateMode == way) { put(p.copy(updateMode = way)) }
        if (p.updateMode == "auto" && Build.VERSION.SDK_INT < 31) note(t("upd_asks"))
        row(t("upd_look"), v.error.ifEmpty { if (v.step == Step.Looking) t("upd_looking") else if (v.checked > 0) t("upd_checked", moment(v.checked / 1000)) else "" }, R.drawable.ic_refresh, end = 0) { Updater.look(context) }
        if (p.updateMode == "off") return@Rows
        row(t("ios_advanced"), end = if (more) R.drawable.ic_expand_less else R.drawable.ic_expand_more) { more = !more }
        if (!more) return@Rows
        choice(t("back_updates"), p.updateBack, Back.choices.map { it to t("back_updates_$it") }) { put(p.copy(updateBack = it)) }
        choice(t("upd_every"), p.updateHours, Prefs.updateChoices.map { it to if (it > 24) t("d_days_n", it / 24) else t("hours", it) }) { put(p.copy(updateHours = it)) }
        if (p.updateMode == "tell") return@Rows
        switch(t("upd_wifi"), p.updateWifi) { put(p.copy(updateWifi = it)) }
        if (p.updateMode != "auto") return@Rows
        choice(t("upd_when"), p.updateWhen, listOf("unused" to t("upd_unused"), "night" to t("upd_night"))) { put(p.copy(updateWhen = it)) }
        switch(t("upd_charging"), p.updateCharging) { put(p.copy(updateCharging = it)) }
        switch(t("upd_tell_after"), p.updateTellAfter) { put(p.copy(updateTellAfter = it)) }
    }
}
