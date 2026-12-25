@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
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
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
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
    LaunchedEffect(m.openId, m.status?.me?.role) { while (true) { m.loadFleet(); delay(10_000) } }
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
    val (phones, shared) = m.fleet ?: return Box(Modifier.fillMaxSize().padding(padding).padding(32.dp), Alignment.Center) {
        if (m.fleetError.isEmpty()) LoadingIndicator() else Text(m.fleetError, textAlign = TextAlign.Center)
    }
    val me = m.current?.phone
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(16.dp)) {
        if (m.fleetError.isNotEmpty()) item { Rows { note(m.fleetError, warn = true) } }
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
