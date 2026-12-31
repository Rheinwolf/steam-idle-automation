@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.widthIn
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
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.core.LoginInfo
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

/** Signs the PC in to Steam; the PC gets the sign-in by itself. Steam only takes a code scanned from another screen (v3.7.3), so the PC shows it and this app leads there. */
@Composable
fun SteamLogin(m: AppModel, modifier: Modifier = Modifier) {
    val login = m.status?.free?.login.orEmpty()
    if (login.isEmpty() || login == "off") return
    var info by remember { mutableStateOf<LoginInfo?>(null) }
    var mine by remember { mutableStateOf(false) }
    var here by remember { mutableStateOf(false) } // the code on this phone, for a Steam app on a second one
    val scope = rememberCoroutineScope(); val context = LocalContext.current
    val busy = info?.busy == true
    /** Only the Steam app may get the link: it answers with its own scanner. In a browser it would lead to nothing useful. */
    fun open(url: String) { if (!context.go(url, "com.valvesoftware.android.steam.community")) m.message = t("login_noapp") }

    LaunchedEffect(busy || login == "running") { // also when another phone started it
        while (busy || login == "running") {
            m.steamLogin()?.let { got ->
                info = got
                if (got.state == "done") m.refresh()
            }
            delay(2000)
        }
    }
    fun start() = scope.launch {
        mine = true; here = false; info = LoginInfo("starting")
        if (!m.command("steam_login_start", quiet = true)) info = null
    }

    if (!busy && m.current?.encrypted == false) {
        if (login == "needed") Block(t("login_title"), modifier) { Note(t("login_plain"), warn = true) }
        return
    }
    val name = m.current?.name.orEmpty(); val i = info; val ends = m.status?.free?.endsIn() ?: 0
    if (login == "ok" && !busy && ends == 0) return TextButton({ start() }, modifier = modifier, shapes = ButtonDefaults.shapes()) { Text(t("login_renew")) }
    Block(t("login_title"), modifier) {
        if (busy && i != null) {
            LinearWavyProgressIndicator(Modifier.fillMaxWidth())
            Note(t(when (i.state) { "code" -> "login_wait"; "scanned" -> "login_scanned"; "offline" -> "login_offline"; "finishing" -> "login_finishing"; else -> "login_starting" }))
            val code = i.url.isNotEmpty() && i.state == "code"; val shown = here || !i.screen // a PC that shows nothing leaves it to the phone
            if (code && i.screen) Text(t("login_pc"))
            if (code && shown) {
                QrCode(i.url, Modifier.align(Alignment.CenterHorizontally).widthIn(max = 280.dp).fillMaxWidth(), "login_title")
                Note(t("login_here_hint"))
            }
            if (i.url.isNotEmpty()) Note(t("login_check", i.device), warn = true)
            FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                if (i.url.isNotEmpty() && (i.screen || !code)) Button({ open(i.url) }, shapes = ButtonDefaults.shapes()) { Text(t("login_again")) }
                if (code && !shown) OutlinedButton({ here = true }, shapes = ButtonDefaults.shapes()) { Text(t("login_here")) }
                if (i.state != "finishing") OutlinedButton({ scope.launch { m.command("steam_login_cancel", quiet = true); m.steamLogin()?.let { info = it } } }, shapes = ButtonDefaults.shapes()) { Text(t("cancel")) }
            }
        } else {
            if (mine && i?.state == "done") Note(t("login_done", name))
            else if (login == "ok") Note(t("login_ends", name, number(ends)), warn = true)
            else if (login != "running") Note(t(if (login == "needed") "login_needed" else "login_none", name))
            if (mine && i?.state == "failed" && i.text.isNotEmpty()) Note(i.text, warn = true)
            if (login != "running" && !(mine && i?.state == "done")) Button({ start() }, shapes = ButtonDefaults.shapes()) { Text(t("login_open")) }
        }
    }
}
