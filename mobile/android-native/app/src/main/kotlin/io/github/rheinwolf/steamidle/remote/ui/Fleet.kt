@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import android.content.Intent
import android.graphics.Bitmap
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.LoadingIndicator
import androidx.compose.material3.MaterialShapes
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.FilterQuality
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import com.google.zxing.BarcodeFormat
import com.google.zxing.EncodeHintType
import com.google.zxing.qrcode.QRCodeWriter
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Invitation
import io.github.rheinwolf.steamidle.remote.core.Paired
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private fun way(name: String) = when (name) { "tailscale" -> "Tailscale"; "cloudflare" -> "Cloudflare"; "home" -> t("fleet_way_home"); else -> t("fleet_way_other") }
private fun lastSeen(p: Paired) = if (p.seen > 0) t("fleet_seen", moment(p.seen), way(p.way)) else t("fleet_never")
private val roles get() = listOf("read", "control", "admin").map { it to t("fleet_role_$it") }

/** Something about a phone that wants a yes first. */
private class Wish(val phone: Paired, val what: String, val text: String, val button: String)

/** All phones of this PC; only an admin phone gets here, and only an admin phone gets an answer. */
@Composable
fun FleetPage(m: AppModel, padding: PaddingValues) {
    val scope = rememberCoroutineScope()
    var wish by remember { mutableStateOf<Wish?>(null) }
    var renaming by remember { mutableStateOf<Paired?>(null) }
    LaunchedEffect(m.openId, m.status?.me?.role) { while (true) { m.loadFleet(); delay(if (m.fleet?.invite?.waiting == true) 3_000 else 10_000) } }
    fun act(what: String, p: Paired, vararg more: Pair<String, String>) { scope.launch { m.manage(what, p, *more) } }
    wish?.let { w ->
        AlertDialog(
            onDismissRequest = { wish = null }, title = { Text(w.phone.name) }, text = { Text(w.text) },
            confirmButton = { TextButton({ wish = null; if (w.what == "admin") act("role", w.phone, "role" to "admin") else act("remove", w.phone) }) { Text(w.button) } },
            dismissButton = { TextButton({ wish = null }) { Text(t("cancel")) } },
        )
    }
    renaming?.let { p ->
        var name by remember(p.id) { mutableStateOf(p.name) }
        AlertDialog(
            onDismissRequest = { renaming = null }, title = { Text(t("fleet_name")) }, text = { OutlinedTextField(name, { name = it.take(40) }, singleLine = true) },
            confirmButton = { TextButton({ renaming = null; act("rename", p, "name" to name) }) { Text(t("fleet_rename")) } },
            dismissButton = { TextButton({ renaming = null }) { Text(t("cancel")) } },
        )
    }
    val (phones, shared, invite) = m.fleet ?: return Box(Modifier.fillMaxSize().padding(padding).padding(32.dp), Alignment.Center) {
        if (m.fleetError.isEmpty()) LoadingIndicator() else Text(m.fleetError, textAlign = TextAlign.Center)
    }
    val me = m.current?.phone
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(16.dp)) {
        if (m.fleetError.isNotEmpty()) item { Rows { note(m.fleetError, warn = true) } }
        if (invite != null) item(key = "invite") { InviteRows(invite, { role, minutes, count -> scope.launch { m.invite(role, minutes, count) } }) { scope.launch { m.endInvite() } } }
        items(phones, { it.id }) { p ->
            Rows(if (p.id == me) "${p.name} (${t("fleet_me")})" else p.name) {
                note(listOf(lastSeen(p), p.facts).filter { it.isNotEmpty() }.joinToString("\n"))
                choice(t("fleet_mine"), p.role, roles) { role ->
                    if (role == "admin" && p.role != role) wish = Wish(p, "admin", t("fleet_admin_ask", p.name), t("fleet_role_admin")) else if (role != p.role) act("role", p, "role" to role)
                }
                row(t("fleet_rename"), end = 0) { renaming = p }
                row(t("fleet_remove"), warn = true, end = 0) { wish = Wish(p, "remove", t("fleet_remove_ask", p.name), t("fleet_remove")) }
            }
        }
        if (shared != null) item {
            Rows(t("fleet_shared")) {
                note(lastSeen(shared))
                fact(t("fleet_mine"), t("fleet_role_${shared.role}"))
                row(t("fleet_remove"), warn = true, end = 0) { wish = Wish(shared.copy(name = t("fleet_shared")), "remove", t("fleet_shared_ask"), t("fleet_remove")) }
            }
        }
        item { Rows { note(t("fleet_roles")) } }
    }
}

private val Invitation.waiting get() = link.isNotEmpty() && left > 0
private fun numbers(vararg all: Int, now: Int) = (all.toList() + now).distinct().sorted().map { it to number(it) }

/** Lets another phone in, from anywhere (v5.2.6): first how, then the QR code for it. */
@Composable
private fun InviteRows(i: Invitation, make: (String, Int, Int) -> Unit, end: () -> Unit) {
    var role by rememberSaveable(i.role) { mutableStateOf(i.role) }
    var minutes by rememberSaveable(i.minutes) { mutableIntStateOf(i.minutes) }
    var count by rememberSaveable(i.count) { mutableIntStateOf(i.count) }
    val context = LocalContext.current
    Rows(t("fleet_add")) {
        if (i.waiting) {
            free {
                QrCode(i.link, Modifier.align(Alignment.CenterHorizontally).widthIn(max = 320.dp).fillMaxWidth())
                Note(t("fleet_add_left", moment(i.until), number(i.left)))
                Note(t("fleet_add_scan"))
            }
            fact(t("fleet_add_role"), t("fleet_role_${i.role}"))
            row(t("fleet_add_send"), icon = R.drawable.ic_send, end = 0) {
                context.startActivity(Intent.createChooser(Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, i.link), null))
            }
            row(t("fleet_add_end"), warn = true, end = 0, act = end)
        } else {
            note(if (i.link.isEmpty()) t("fleet_add_hint") else t("fleet_add_used"))
            if (i.why.isNotEmpty()) return@Rows note(i.why, warn = true)
            choice(t("fleet_add_role"), role, roles.filter { it.first != "admin" }) { role = it }
            choice(t("fleet_add_minutes"), minutes, numbers(5, 10, 30, 60, 240, 1440, now = minutes)) { minutes = it }
            choice(t("fleet_add_count"), count, numbers(1, 2, 3, 5, 10, now = count)) { count = it }
            row(t("fleet_add_go"), icon = R.drawable.ic_qr_code_scanner, end = 0) { make(role, minutes, count) }
        }
    }
}

/** Dark on white in every theme, with the white border that cameras want. */
@Composable
fun QrCode(text: String, modifier: Modifier = Modifier) {
    val picture = remember(text) {
        val code = QRCodeWriter().encode(text, BarcodeFormat.QR_CODE, 0, 0, mapOf(EncodeHintType.MARGIN to 4))
        val dots = IntArray(code.width * code.height) { if (code[it % code.width, it / code.width]) 0xFF000000.toInt() else 0xFFFFFFFF.toInt() }
        Bitmap.createBitmap(dots, code.width, code.height, Bitmap.Config.ARGB_8888).asImageBitmap()
    }
    Image(picture, t("fleet_add"), modifier.aspectRatio(1f).clip(MaterialTheme.shapes.large), filterQuality = FilterQuality.None)
}

/** Somebody signed this phone off. No alarm: it says so and offers both ways out. */
@Composable
fun SignedOutPage(m: AppModel, padding: PaddingValues, pair: () -> Unit) {
    val pc = m.current ?: return
    val c = MaterialTheme.colorScheme
    Column(
        Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(padding).padding(32.dp), Arrangement.spacedBy(20.dp, Alignment.CenterVertically), Alignment.CenterHorizontally,
    ) {
        Badge(R.drawable.ic_devices, MaterialShapes.Cookie12Sided, c.tertiaryContainer, c.onTertiaryContainer, 144.dp)
        Text(t("fleet_out_title"), style = MaterialTheme.typography.headlineSmall, textAlign = TextAlign.Center)
        Text(t("fleet_out_text", pc.name), style = MaterialTheme.typography.bodyLarge, textAlign = TextAlign.Center)
        Button(pair, shapes = ButtonDefaults.shapes()) { Text(t("pair_title")) }
        TextButton({ m.forget(pc.id) }, shapes = ButtonDefaults.shapes()) { Text(t("forget_pc")) }
    }
}
