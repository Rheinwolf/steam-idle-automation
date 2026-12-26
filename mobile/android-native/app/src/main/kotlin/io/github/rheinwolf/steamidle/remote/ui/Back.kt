@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import android.os.SystemClock
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.LinearWavyProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.DialogProperties
import io.github.rheinwolf.steamidle.remote.BuildConfig
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Back
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.watch.BackView
import io.github.rheinwolf.steamidle.remote.watch.Step
import io.github.rheinwolf.steamidle.remote.watch.Updater
import kotlinx.coroutines.delay

/** Back to an older version (v5.1.3): the warning, which cannot be skipped for a while, then the way there. */
@Composable
fun BackDialog(version: String, updates: String, close: () -> Unit) {
    val context = LocalContext.current; val c = MaterialTheme.colorScheme
    val going by Updater.back.collectAsState(); val v = going?.takeIf { it.version == version }
    val swaps = Back.swaps(version); val allowed = allowed()
    val open = rememberSaveable { SystemClock.elapsedRealtime() + Back.WAIT_SECONDS * 1000 }
    var left by remember { mutableStateOf(Back.WAIT_SECONDS) }
    LaunchedEffect(open) { do { left = ((open - SystemClock.elapsedRealtime() + 999) / 1000).toInt().coerceIn(0, Back.WAIT_SECONDS); delay(200) } while (left > 0) }
    // the user said no to Android's own question: the dialog goes too
    var began by remember { mutableStateOf(false) }
    LaunchedEffect(v == null) { if (v != null) began = true else if (began) close() }
    val busy = v != null && v.step != Step.Rest
    fun leave() { Updater.backClosed(); close() }
    AlertDialog(
        onDismissRequest = { if (!busy) leave() },
        properties = DialogProperties(dismissOnClickOutside = false),
        icon = { Sym(if (v?.saved.isNullOrEmpty()) R.drawable.ic_warning else R.drawable.ic_download, tint = if (v?.saved.isNullOrEmpty()) c.error else c.primary) },
        title = { Text(if (v?.saved.isNullOrEmpty()) t("back_head", BuildConfig.VERSION_NAME, version) else t("back_ready", version)) },
        text = {
            Column(Modifier.verticalScroll(rememberScrollState()), Arrangement.spacedBy(12.dp)) {
                if (v == null) {
                    for (key in Back.warnings(version)) Text(warning(key, version), color = if (key == "back_gone" || key == "back_data") c.error else c.onSurfaceVariant)
                    if (swaps) Text("${t("back_updates")}: ${t("back_updates_$updates")}", color = c.onSurfaceVariant)
                    if (swaps && !allowed) Text(allowText())
                } else if (v.saved.isNotEmpty()) steps(v).forEachIndexed { i, text ->
                    Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) { Text("${i + 1}", style = figure(22), color = c.primary); Text(text, Modifier.weight(1f)) }
                } else if (v.error.isNotEmpty()) Text(v.error, color = c.error)
                else {
                    Text(when (v.step) { Step.Loading -> t("upd_loading", percent(v.part)); Step.Installing -> t("upd_installing"); else -> t("back_looking", version) })
                    if (v.step == Step.Loading) LinearWavyProgressIndicator({ v.part }, Modifier.fillMaxWidth()) else LinearWavyProgressIndicator(Modifier.fillMaxWidth())
                }
            }
        },
        confirmButton = {
            val red = ButtonDefaults.buttonColors(c.error, c.onError)
            if (v == null) {
                if (swaps && !allowed) Button({ Updater.askToAllow(context) }, shapes = ButtonDefaults.shapes()) { Text(t("allow")) }
                else Button({ Updater.back(context, version) }, enabled = left == 0, shapes = ButtonDefaults.shapes(), colors = red) { Text(t("back_next") + if (left > 0) " ($left)" else "") }
            } else if (v.saved.isNotEmpty()) Button({ Updater.uninstall(context) }, shapes = ButtonDefaults.shapes(), colors = red) { Text(t("back_remove")) }
            else if (v.error.isNotEmpty()) Button({ Updater.back(context, version) }, shapes = ButtonDefaults.shapes()) { Text(t("back_retry")) }
        },
        dismissButton = { if (!busy) TextButton({ leave() }, shapes = ButtonDefaults.shapes()) { Text(t("cancel")) } },
    )
}

private fun warning(key: String, version: String) = when (key) {
    "back_gone" -> t(key, version, Back.FREE)
    "back_note" -> t(key, BuildConfig.VERSION_NAME)
    else -> t(key, version)
}

private fun steps(v: BackView) = listOf(t(if (v.web) "back_step_web" else "back_step_file", v.saved), t("back_step_remove"), t("back_step_open"))
