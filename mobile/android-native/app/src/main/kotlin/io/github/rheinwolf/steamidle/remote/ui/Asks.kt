@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import android.Manifest
import android.app.Activity
import android.content.ActivityNotFoundException
import android.content.ClipData
import android.content.ClipboardManager
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.Build
import android.provider.Settings
import androidx.activity.compose.LocalActivity
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts.RequestPermission
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import androidx.core.app.ActivityCompat
import androidx.core.net.toUri
import androidx.lifecycle.compose.LifecycleResumeEffect
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.watch.allowed
import io.github.rheinwolf.steamidle.remote.watch.mayUseHome

/** Android's question for a permission, or its settings page once Android no longer asks. */
class Ask(val granted: Boolean, val ask: () -> Unit)

@Composable
fun rememberAsk(permission: String, answered: (Boolean) -> Unit = {}): Ask {
    val context = LocalContext.current; val activity = LocalActivity.current
    var granted by remember { mutableStateOf(context.allowed(permission)) }
    LifecycleResumeEffect(permission) { granted = context.allowed(permission); onPauseOrDispose { } }
    var could = false
    val launcher = rememberLauncherForActivityResult(RequestPermission()) { ok ->
        granted = ok
        if (!ok && !could && activity?.mayExplain(permission) == false) context.openAppSettings()
        answered(ok)
    }
    return Ask(granted) { could = activity?.mayExplain(permission) == true || !context.asked(permission); launcher.launch(permission) }
}

private fun Activity.mayExplain(p: String) = ActivityCompat.shouldShowRequestPermissionRationale(this, p)

/** false for the very first question: a "no" to that must not throw the user into the settings. */
private fun Context.asked(permission: String): Boolean {
    val seen = getSharedPreferences("asked", Context.MODE_PRIVATE)
    return seen.getBoolean(permission, false).also { if (!it) seen.edit().putBoolean(permission, true).apply() }
}

fun Context.openAppSettings() = go(Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.fromParts("package", packageName, null)))

/** Opens a link; false when no app takes it. [app]: only this app may. */
fun Context.go(link: String, app: String? = null) = go(Intent(Intent.ACTION_VIEW, link.toUri()).setPackage(app))
fun Context.go(intent: Intent): Boolean = try {
    startActivity(intent)
    true
} catch (_: ActivityNotFoundException) { false } catch (_: SecurityException) { false }

/** Android's own sheet: to another app, or into the clipboard. */
fun Context.share(link: String) = go(Intent.createChooser(Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, link), null))

fun Context.copy(text: String) = getSystemService(ClipboardManager::class.java).setPrimaryClip(ClipData.newPlainText("Steam Idle", text))

/** Android 17 keeps apps out of the home network until the user agrees; says why and asks. */
@Composable
fun HomeNetworkCard(modifier: Modifier = Modifier, answered: (Boolean) -> Unit = {}) {
    if (Build.VERSION.SDK_INT < 37) return
    val ask = rememberAsk(Manifest.permission.ACCESS_LOCAL_NETWORK, answered)
    if (!ask.granted) Hint(t("net_ask"), t("allow"), modifier, ask.ask)
}

/** Something the user should do, with the button for it. */
@Composable
fun Hint(text: String, button: String, modifier: Modifier = Modifier, act: () -> Unit) {
    val c = MaterialTheme.colorScheme
    Surface(modifier.fillMaxWidth(), MaterialTheme.shapes.extraLarge, c.tertiaryContainer) {
        Column(Modifier.padding(20.dp), Arrangement.spacedBy(12.dp)) {
            Text(text, style = MaterialTheme.typography.bodyLarge)
            Button(act, colors = ButtonDefaults.buttonColors(c.tertiary, c.onTertiary), shapes = ButtonDefaults.shapes()) { Text(button) }
        }
    }
}

/** Asks once for notifications, as soon as a PC is there that could send some. */
@Composable
fun AskForNotifications(wanted: Boolean, answered: () -> Unit) {
    if (Build.VERSION.SDK_INT < 33) return
    val context = LocalContext.current
    val launcher = rememberLauncherForActivityResult(RequestPermission()) { if (it) answered() }
    LaunchedEffect(wanted) {
        if (wanted && context.mayUseHome && !context.allowed(Manifest.permission.POST_NOTIFICATIONS) && !context.asked(Manifest.permission.POST_NOTIFICATIONS)) launcher.launch(Manifest.permission.POST_NOTIFICATIONS)
    }
}
