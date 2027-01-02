@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import android.os.Build
import android.provider.Settings
import android.content.Intent
import androidx.activity.compose.LocalActivity
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.text.selection.SelectionContainer
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.MaterialShapes
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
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
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.LifecycleResumeEffect
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.BuildConfig
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Pairing
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.ThisPhone
import io.github.rheinwolf.steamidle.remote.core.short
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.watch.Watching
import io.github.rheinwolf.steamidle.remote.watch.Widgets
import io.github.rheinwolf.steamidle.remote.watch.mayNotify
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)
private val gap = Arrangement.spacedBy(16.dp)

private const val SOURCE = "https://github.com/Rheinwolf/steam-idle-automation"
private const val PRIVACY = "$SOURCE/blob/main/docs/PRIVACY-Android.md"

/** All paired PCs. */
@Composable
fun PcsPage(m: AppModel, padding: PaddingValues) {
    var all by remember { mutableStateOf(false) }
    val (hidden, shown) = m.pcs.partition { it.id in m.prefs.hidden }
    if (m.pcs.isEmpty()) return Box(Modifier.fillMaxSize().padding(padding).padding(32.dp), Alignment.Center) {
        Column(horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(24.dp)) {
            val c = MaterialTheme.colorScheme
            Badge(R.drawable.ic_computer, MaterialShapes.Cookie12Sided, c.primaryContainer, c.onPrimaryContainer, 160.dp)
            Text(t(if (m.oldApp) "pair_again" else "pcs_empty"), textAlign = TextAlign.Center, style = MaterialTheme.typography.bodyLarge)
            OutlinedButton(m::openDemo, shapes = ButtonDefaults.shapes()) { Text(t("ios_demo_start")) }
        }
    }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = gap) {
        item {
            Rows {
                for (pc in shown + if (all) hidden else emptyList())
                    row(pc.name, listOf("${pc.program} v${pc.version}".trim(), pc.address).joinToString(" · "), R.drawable.ic_computer) { m.open(pc.id) }
            }
        }
        if (hidden.isNotEmpty()) item {
            TextButton({ all = !all }, modifier = side, shapes = ButtonDefaults.shapes()) {
                Sym(if (all) R.drawable.ic_visibility_off else R.drawable.ic_visibility)
                Text(if (all) t("hidden_hide") else t("hidden_show", hidden.size), Modifier.padding(start = 8.dp))
            }
        }
    }
}

/** Settings of the app itself. */
@Composable
fun SettingsPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    val p = m.prefs; val context = LocalContext.current
    fun put(new: Prefs) = m.set(new)
    var naming by remember { mutableStateOf(false) }
    var system by remember { mutableStateOf(ThisPhone.system) }
    val phone = if (p.nameMaker) ThisPhone.full else ThisPhone.model
    LifecycleResumeEffect(Unit) { system = ThisPhone.system; onPauseOrDispose { } } // back from Android's own settings
    if (naming) {
        var name by remember { mutableStateOf(p.nameOwn) }
        AlertDialog(
            onDismissRequest = { naming = false }, title = { Text(t("name_own")) },
            text = { OutlinedTextField(name, { name = it.short(ThisPhone.LIMIT) }, placeholder = { Text(phone) }, singleLine = true) },
            confirmButton = { TextButton({ naming = false; ThisPhone.clean(name).let { put(p.copy(nameFrom = if (it.isEmpty()) "model" else "own", nameOwn = it)) } }) { Text(t("fleet_rename")) } },
            dismissButton = { TextButton({ naming = false }) { Text(t("cancel")) } },
        )
    }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = gap) {
        item {
            Rows(t("ios_look")) {
                choice(t("ios_scheme"), p.scheme, listOf("system" to t("scheme_system"), "light" to t("ios_scheme_light"), "dark" to t("ios_scheme_dark"))) { put(p.copy(scheme = it)) }
                if (Build.VERSION.SDK_INT >= 31) switch(t("wallpaper"), p.wallpaper) { put(p.copy(wallpaper = it)) }
                switch(t("ios_covers"), p.covers) { put(p.copy(covers = it)) }
            }
        }
        if (Texts.dialects.isNotEmpty()) item {
            val activity = LocalActivity.current
            Rows(t("dialects")) {
                note(t("dialects_hint"))
                choice(t("dialect"), if (Texts.language in Texts.dialects) Texts.language else "", listOf("" to t("scheme_system")) + Texts.dialects.map { (code, d) -> code to d.name }) {
                    Texts.speak(context, it); Widgets.sync(context); activity?.recreate()
                }
            }
        }
        item { WidgetRows() }
        item { val shares = shares(m); Rows { same(shares, open) } }
        item {
            Rows(t("ios_advanced")) {
                choice(t("now_title"), p.realtime, listOf("on", "home", "off").map { it to t("now_$it") }) { put(p.copy(realtime = it)) }
                note(t("now_hint"))
                slider(t("ios_refresh"), p.refreshSeconds.toFloat(), 1f..60f, 1f, { t("ios_seconds_n", it.toInt()) }) { put(p.copy(refreshSeconds = it.toInt())) }
                switch(t("ios_confirm_stop"), p.confirmStop) { put(p.copy(confirmStop = it)) }
                switch(t("ios_haptics"), p.haptics) { put(p.copy(haptics = it)) }
            }
        }
        item {
            Rows(t("start_title")) {
                switch(t("ov_show"), p.overview, t("ov_hint"), m::setOverview)
                note(t(if (p.overview) "start_hint" else "main_pc"))
                val pcs = m.pcs.map { it.id to if (p.overview) t("start_pc", m.label(it)) else m.label(it) }
                val all = if (p.overview) listOf("auto" to t("start_auto"), "overview" to t("start_overview"), "last" to t("start_last")) + pcs else pcs + ("last" to t("start_last"))
                val now = p.start.takeIf { s -> all.any { it.first == s } } ?: if (p.overview) "auto" else "last"
                all.forEach { (id, label) -> radio(label, id == now) { put(p.copy(start = id)) } }
            }
        }
        item {
            Rows(t("road_title")) {
                note(t("road_hint"))
                for (way in listOf("auto", "home", "only")) radio(t("road_$way"), p.road == way) { put(p.copy(road = way)) }
                m.pcs.forEach { about(it.name, t(if (it.relay == null) "road_none" else "road_ready")) }
            }
        }
        item {
            Rows(t("term_title")) {
                choice(t("term_replay"), p.termReplay, listOf("once" to t("term_once"), "always" to t("term_always"))) { put(p.copy(termReplay = it)) }
                choice(t("term_speed"), p.termSpeed, listOf(60 to t("term_slow"), 150 to t("term_normal"), 400 to t("term_fast"), 0 to t("term_instant"))) { put(p.copy(termSpeed = it)) }
                choice(t("term_color"), p.termColor, listOf("green", "amber", "white", "app").map { it to t("term_$it") }) { put(p.copy(termColor = it)) }
                choice(t("ios_log_lines"), p.logLines, logLineChoices()) { put(p.copy(logLines = it)) }
                choice(t("term_source"), p.logSource, logSourceChoices()) { put(p.copy(logSource = it)) }
                choice(t("term_new"), p.logEvery, logPaceChoices()) { put(p.copy(logEvery = it)) }
                slider(t("ios_log_size"), p.logFontSize, 8f..18f, 0.5f, { hours(it.toDouble()) }) { put(p.copy(logFontSize = it)) }
                switch(t("term_wrap"), p.termWrap) { put(p.copy(termWrap = it)) }
            }
        }
        item {
            Rows(t("name_title")) {
                note(t("name_hint"))
                radio("${t("name_model")}: $phone ${t("ios_recommended")}", p.nameFrom == "model") { put(p.copy(nameFrom = "model")) }
                radio("${t("name_sys")}: ${system.ifEmpty { t("name_none") }}", p.nameFrom == "system") { put(p.copy(nameFrom = "system")) }
                radio(t("name_own") + if (p.nameOwn.isEmpty()) "" else ": ${p.nameOwn}", p.nameFrom == "own") { naming = true }
                // it only counts for the model, not for a name (v2.9.3)
                val named = ThisPhone.of(p.nameFrom, p.nameOwn, system, "").isNotEmpty()
                switch(t("name_maker"), p.nameMaker, if (named) t("name_maker_off") else ThisPhone.full) { put(p.copy(nameMaker = it)) }
            }
        }
        item { VoiceSettings(p, ::put) }
        if (m.pcs.size > 1 && p.overview) item {
            Rows(t("shown_title")) {
                note(t("shown_hint"))
                m.pcs.forEach { pc -> switch(pc.name, pc.id !in p.hidden, pc.address) { on -> put(p.copy(hidden = if (on) p.hidden - pc.id else p.hidden + pc.id)) } }
            }
        }
        item { if (BuildConfig.UPDATER) UpdateSettings(m, open) else Rows { version(open) } }
        item {
            Rows(t("about")) {
                about(t("ios_what_title"), t("ios_what_text")); note(t("ios_terms_text")); note(t("ios_not_valve"))
                row(t("ios_demo_start"), t("ios_demo_hint"), R.drawable.ic_play_arrow) { m.openDemo() }
                row(t("ios_privacy"), icon = R.drawable.ic_verified_user) { context.go(PRIVACY) }
                row(t("ios_source"), icon = R.drawable.ic_terminal) { context.go(SOURCE) }
            }
        }
    }
}

/** The version of the app and, when there is a newer one, its number; both lead to "What's new". */
fun RowsScope.version(open: (Page) -> Unit, new: String? = null) =
    row(t("app_version", BuildConfig.VERSION_NAME), if (new == null) t("cl_title") else t("upd_new", new), if (new == null) R.drawable.ic_history else R.drawable.ic_download) { open(Page.ChangeLog) }

/** What belongs to the open PC. */
@Composable
fun PcSettingsPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    val pc = m.current ?: return
    val st = m.status
    var forget by remember { mutableStateOf(false) }
    val new = newVersion(m)
    if (forget) AlertDialog(
        onDismissRequest = { forget = false }, icon = { Sym(R.drawable.ic_delete) }, title = { Text(t("forget_pc")) }, text = { Text(t("forget_confirm", pc.name)) },
        confirmButton = { TextButton({ forget = false; m.forget(pc.id) }) { Text(t("remove"), color = MaterialTheme.colorScheme.error) } },
        dismissButton = { TextButton({ forget = false }) { Text(t("cancel")) } },
    )
    val told = syncNews(m)
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = gap) {
        if (st != null && m.can("set_playtime_slots")) item {
            Rows { slider(t("slots"), st.playtime.slots.coerceIn(1, 32).toFloat(), 1f..32f, 1f, { "${it.toInt()}" }) { m.act("set_playtime_slots", mapOf("value" to it.toInt())) } }
        }
        if (told) item { SyncNews(m) }
        item { Notify(m, pc) }
        st?.me?.let { me ->
            item {
                Rows(t("fleet_mine")) {
                    fact(t("fleet_mine"), t("fleet_role_${me.role}"))
                    note(t("fleet_roles"))
                    if (me.admin) row(t("fleet_title"), icon = R.drawable.ic_devices) { open(Page.Fleet) }
                }
            }
        }
        if (m.chatOn) item {
            Rows(t("ch_title")) {
                row(t("ch_title"), icon = R.drawable.ic_chat) { open(Page.Chats) }
                row(t("tab_settings"), icon = R.drawable.ic_tune) { open(Page.ChatSettings) }
            }
        }
        if (m.has("push") && m.can("push_on")) item { Push(m) }
        item {
            Rows(t("about")) {
                row(t("pc_program"), "${pc.program} v${st?.version ?: pc.version} · ${pc.address}", R.drawable.ic_computer, end = 0) { }
                m.reach?.let { note(t("via_now", it.label)) }
                row(t("net_group"), icon = R.drawable.ic_network_ping) { open(Page.Internet) }
                if (!pc.demo) if (pc.encrypted) note("🔒 ${t("enc_on")} · ${Pairing.pretty(pc.fp, 4)}") else note(t("enc_off"), warn = true)
                version(open, new)
            }
        }
        if (!m.prefs.overview) item { // the overview is switched off: its list lives here
            Rows(t("pcs_title")) {
                m.pcs.forEach { row(it.name, it.address, R.drawable.ic_computer, end = if (it.id == pc.id) R.drawable.ic_check else 0) { if (it.id != pc.id) m.open(it.id) } }
                row(t("add_pc"), icon = R.drawable.ic_add, end = 0) { open(Page.Pair) }
            }
        }
        item { Rows { row(t("forget_pc"), icon = R.drawable.ic_delete, warn = true, end = 0) { forget = true } } }
        // v3.1.5: at the bottom everything that can be set on the PC, and right above it whether all devices share their settings
        item { SyncHere(m, open) }
        if (m.has("settings")) item { Rows { row(t("pcset_title"), t("pcset_sub"), R.drawable.ic_tune) { open(Page.Options) } } }
        else if (m.ping != null && pc.encrypted && !pc.demo) item { Rows(t("pcset_title")) { note(t("pcset_old")) } }
    }
}

/** The notifications of this app itself: they arrive at once, over a line the app keeps open. */
@Composable
private fun Notify(m: AppModel, pc: Pc) = Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
    val p = m.prefs; val context = LocalContext.current; val scope = rememberCoroutineScope()
    var spared by remember { mutableStateOf(true) }
    var allowed by remember { mutableStateOf(true) }
    var busy by remember { mutableStateOf(false) }
    var more by remember { mutableStateOf(false) }
    LifecycleResumeEffect(Unit) { spared = Watching.spared(context); allowed = context.mayNotify; onPauseOrDispose { } } // back from Android's own page
    if (m.has("push")) LaunchedEffect(m.openId) { m.loadPush() }
    fun put(new: Prefs) = m.set(new)
    fun minutes(all: List<Int>) = all.map { it to t("minutes_n", it) }
    if (pc.notify && !allowed) Hint(t("notify_blocked"), t("allow"), side) {
        if (Build.VERSION.SDK_INT >= 26) context.go(Intent(Settings.ACTION_APP_NOTIFICATION_SETTINGS).putExtra(Settings.EXTRA_APP_PACKAGE, context.packageName)) else context.openAppSettings()
    }
    if (pc.notify && p.live && !spared) Hint(t("push_battery"), t("push_battery_allow"), side) { Watching.askToSpare(context) }
    Rows(t("notifications")) {
        switch(t("notifications"), pc.notify, "${t("push_own_text")} ${t("nt_direct")}") { on -> m.edit { it.copy(notify = on) } }
        if (!pc.notify) return@Rows
        if (m.push?.enabled == true) note(t("push_double"), warn = true)
        if (m.can("notify_test")) row(t("push_test"), icon = R.drawable.ic_notifications, end = 0) { if (!busy) scope.launch { busy = true; m.testNotify(); busy = false } }
    }
    if (!pc.notify) return@Column
    Rows(t("nt_what")) {
        switch(t("nt_free"), p.notifyFreeClaimed) { put(p.copy(notifyFreeClaimed = it)) }
        switch(t("nt_game"), p.notifyGameFinished) { put(p.copy(notifyGameFinished = it)) }
        switch(t("nt_done"), p.notifyModuleFinished) { put(p.copy(notifyModuleFinished = it)) }
        switch(t("nt_stopped"), p.notifyStopped) { put(p.copy(notifyStopped = it)) }
        switch(t("nt_standby"), p.notifyStandby) { put(p.copy(notifyStandby = it)) }
        switch(t("nt_started"), p.notifyStarted) { put(p.copy(notifyStarted = it)) }
        switch(t("nt_news"), p.notifyNews) { put(p.copy(notifyNews = it)) }
        switch(t("nt_version"), p.notifyVersion, t("nt_version_hint")) { put(p.copy(notifyVersion = it)) }
        switch(t("offline_alarm_text"), pc.offlineAlarm) { on -> m.edit { it.copy(offlineAlarm = on) } }
        if (pc.offlineAlarm) choice(t("offline_after"), pc.offlineMinutes, minutes(listOf(15, 30, 60, 120, 240))) { n -> m.edit { it.copy(offlineMinutes = n) } }
    }
    val at = m.push?.whenTo
    if (at != null && m.can("notify_when")) Rows(t("nt_when")) { // the PC collects, so this counts for all its phones
        fun say(key: String, value: Any) { scope.launch { m.command("notify_when", mapOf(key to value), quiet = true); m.loadPush() } }
        choice(t("nt_when"), at.way, listOf("calm", "every", "daily", "each").map { it to t("nt_way_$it") }) { say("way", it) }
        if (at.way == "calm") {
            choice(t("nt_quiet"), at.quiet, minutes(listOf(1, 5, 10, 15, 30, 60))) { say("quiet_minutes", it) }
            choice(t("nt_max"), at.most, minutes(listOf(15, 30, 60, 120, 240))) { say("max_minutes", it) }
        }
        if (at.way == "every") choice(t("nt_every"), at.every, minutes(listOf(15, 30, 60, 120, 240, 480))) { say("every_minutes", it) }
        if (at.way == "daily") choice(t("nt_hour"), at.hour, (0..23).map { it to "%d:00".format(it) }) { say("hour", it) }
        note(t("nt_when_hint"))
        if (at.versions.isEmpty() || !p.notifyVersion) return@Rows
        choice(t("nt_version"), at.versions, listOf("pace" to t("nt_ver_pace"), "daily" to t("nt_way_daily"), "each" to t("nt_way_each"))) { say("ver_way", it) }
        if (at.versions == "pace") choice(t("nt_ver_hours"), at.versionHours, listOf(1, 3, 6, 12, 24, 48).map { it to t("hours", it) }) { say("ver_hours", it) }
        if (at.versions == "daily") choice(t("nt_hour"), at.versionHour, (0..23).map { it to "%d:00".format(it) }) { say("ver_hour", it) }
    }
    Rows {
        row(t("ios_advanced"), end = if (more) R.drawable.ic_expand_less else R.drawable.ic_expand_more) { more = !more }
        if (!more) return@Rows
        switch(t("live_update"), p.liveUpdate, t("live_update_hint")) { put(p.copy(liveUpdate = it)) }
        if (p.liveUpdate) {
            switch(t("sec_playtime"), p.livePlaytime) { put(p.copy(livePlaytime = it)) }
            switch(t("sec_achievements"), p.liveAchievements) { put(p.copy(liveAchievements = it)) }
            switch(t("sec_free"), p.liveFree) { put(p.copy(liveFree = it)) }
            switch(t("lv_button"), p.liveButton) { put(p.copy(liveButton = it)) }
            switch(t("lv_clock"), p.liveClock) { put(p.copy(liveClock = it)) }
        }
        switch(t("push_live"), p.live, t("push_live_hint")) { put(p.copy(live = it)) }
        if (p.live) {
            switch(t("push_live_road"), p.liveRoad) { put(p.copy(liveRoad = it)) }
            choice(t("push_live_every"), p.roadMinutes, minutes(Prefs.roadChoices)) { put(p.copy(roadMinutes = it)) }
            switch(t("push_live_awake"), p.liveAwake) { put(p.copy(liveAwake = it)) }
        }
    }
}

/** The second way: the PC sends messages through the free app "ntfy". Hardly anybody needs it on Android, so it stays folded. */
@Composable
private fun Push(m: AppModel) {
    val context = LocalContext.current; val scope = rememberCoroutineScope()
    var busy by remember { mutableStateOf(false) }
    var open by remember { mutableStateOf(false) }
    val p = m.push
    fun act(name: String) { if (!busy) scope.launch { busy = true; m.pushAction(name); busy = false; delay(3000); m.loadPush() } }
    Rows {
        row(t("push_title"), t("nt_other_android"), end = if (open) R.drawable.ic_expand_less else R.drawable.ic_expand_more) { open = !open }
        if (!open) return@Rows
        if (p == null) return@Rows note("…")
        switch(t("push_enable"), p.enabled, t("push_hint")) { act(if (it) "push_on" else "push_off") }
        if (!p.enabled) return@Rows
        free {
            for (i in 1..3) Note(t("push_step$i"))
            if (p.topic.isEmpty()) Note(t("push_plain"), warn = true) else {
                Note(t("push_topic"))
                SelectionContainer { Text(listOfNotNull(p.topic, p.server.takeIf { it != "https://ntfy.sh" }).joinToString("\n"), style = MaterialTheme.typography.titleMedium) }
            }
            FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedButton({ context.go("https://play.google.com/store/apps/details?id=io.heckel.ntfy") }, shapes = ButtonDefaults.shapes()) { Text(t("push_get")) }
                if (p.topic.isNotEmpty()) OutlinedButton({ context.copy(p.topic); if (Build.VERSION.SDK_INT < 33) m.message = t("push_copied") }, shapes = ButtonDefaults.shapes()) { Text(t("push_copy")) }
                if (p.subscribe.startsWith("ntfy://")) OutlinedButton({ if (!context.go(p.subscribe)) m.message = t("push_get") }, shapes = ButtonDefaults.shapes()) { Text(t("push_open")) }
                Button({ act("push_test") }, enabled = !busy, shapes = ButtonDefaults.shapes()) { Text(t("push_test")) }
            }
            if (p.state.isNotEmpty()) Row { Note(p.state, warn = p.error.isNotEmpty()) }
        }
    }
}
