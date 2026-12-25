@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.LinearWavyProgressIndicator
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.core.LoginInfo
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

/** Signs the PC in to Steam: one tap here, one in the Steam app; the PC gets the sign-in by itself. */
@Composable
fun SteamLogin(m: AppModel, modifier: Modifier = Modifier) {
    val login = m.status?.free?.login.orEmpty()
    if (login.isEmpty() || login == "off") return
    var info by remember { mutableStateOf<LoginInfo?>(null) }
    var mine by remember { mutableStateOf(false) }
    var openIt by remember { mutableStateOf(false) } // as soon as Steam's link is there
    val scope = rememberCoroutineScope(); val context = LocalContext.current
    val busy = info?.busy == true
    /** Only the Steam app may get the link: in a browser it would lead to nothing useful. */
    fun open(url: String) { if (!context.go(url, "com.valvesoftware.android.steam.community")) m.message = t("login_noapp") }

    LaunchedEffect(busy || login == "running") { // also when another phone started it
        while (busy || login == "running") {
            m.steamLogin()?.let { got ->
                info = got
                if (openIt && got.url.isNotEmpty()) { openIt = false; open(got.url) }
                if (got.state == "done") m.refresh()
            }
            delay(2000)
        }
    }
    fun start() = scope.launch {
        mine = true; openIt = true; info = LoginInfo("starting")
        if (!m.command("steam_login_start", quiet = true)) { info = null; openIt = false }
    }

    if (!busy && m.current?.encrypted == false) {
        if (login == "needed") Block(t("login_title"), modifier) { Note(t("login_plain"), warn = true) }
        return
    }
    val name = m.current?.name.orEmpty(); val i = info
    if (login == "ok" && !busy) return TextButton({ start() }, modifier = modifier, shapes = ButtonDefaults.shapes()) { Text(t("login_renew")) }
    Block(t("login_title"), modifier) {
        if (busy && i != null) {
            LinearWavyProgressIndicator(Modifier.fillMaxWidth())
            Note(t(when (i.state) { "code" -> "login_wait"; "scanned" -> "login_scanned"; "offline" -> "login_offline"; "finishing" -> "login_finishing"; else -> "login_starting" }))
            if (i.url.isNotEmpty()) Note(t("login_check", i.device), warn = true)
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                if (i.url.isNotEmpty()) Button({ open(i.url) }, modifier = Modifier.weight(1f, false), shapes = ButtonDefaults.shapes()) { Text(t(if (mine) "login_again" else "login_open")) }
                if (i.state != "finishing") OutlinedButton({ openIt = false; scope.launch { m.command("steam_login_cancel", quiet = true); m.steamLogin()?.let { info = it } } }, shapes = ButtonDefaults.shapes()) { Text(t("cancel")) }
            }
        } else {
            if (mine && i?.state == "done") Note(t("login_done", name))
            else if (login != "running") Note(t(if (login == "needed") "login_needed" else "login_none", name))
            if (mine && i?.state == "failed" && i.text.isNotEmpty()) Note(i.text, warn = true)
            if (login != "running" && !(mine && i?.state == "done")) Button({ start() }, shapes = ButtonDefaults.shapes()) { Text(t("login_open")) }
        }
    }
}
