package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.CheckPage
import io.github.rheinwolf.steamidle.remote.core.CheckRow
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)

/** `22 of 26 answers are as expected · different: 1` */
fun checkSum(p: CheckPage): String = if (p.at == 0L) t("ck_s_new") else listOfNotNull(
    t("ck_sum_good", number(p.good), number(p.good + p.changed + p.trouble)),
    if (p.changed > 0) t("ck_sum_changed", number(p.changed)) else null,
    if (p.trouble > 0) t("ck_sum_trouble", number(p.trouble)) else null,
    if (p.skipped > 0) t("ck_sum_skipped", number(p.skipped)) else null,
).joinToString(" · ")

/** The Steam check (v3.3.7): which question of the PC does Steam still answer as expected, and what needs it? */
@Composable
fun SteamCheckPage(m: AppModel, padding: PaddingValues) {
    var p by remember(m.openId) { mutableStateOf<CheckPage?>(null) }
    var round by remember { mutableIntStateOf(0) } // counts what was started from here: the page looks at once
    var one by remember { mutableStateOf<String?>(null) }
    val scope = rememberCoroutineScope(); val context = LocalContext.current; val owner = LocalLifecycleOwner.current
    fun tell(what: String, more: Map<String, Any> = emptyMap()) { scope.launch { if (m.command("check_$what", more, quiet = true)) round++ } }
    LaunchedEffect(m.openId, round, m.checkOn) {
        if (m.checkOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            val pulse = Pulse()
            while (true) { pulse.next { m.steamCheck() }?.let { p = it }; pulse.rest(if (p?.running == false) 60_000 else if (m.reach == Reach.Cloudflare) 6000 else 2000) }
        }
    }
    val page = p
    page?.items?.firstOrNull { it.id == one }?.let { r -> OneCheck(r, m.can("check_look") && !page.running, { one = null }) { one = null; tell("look", mapOf("probe" to r.id)) } }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding) {
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (page == null) return@Rows note("…")
                note(checkSum(page))
                if (page.running) {
                    free {
                        Note(if (page.n > 0) t("ck_step", number(page.n), number(page.of), page.asking) else t("ck_running"))
                        LinearProgressIndicator({ if (page.of > 0) (page.n - 1).coerceAtLeast(0).toFloat() / page.of else 0f }, Modifier.fillMaxWidth())
                    }
                    if (m.can("check_stop")) row(t("stop"), icon = R.drawable.ic_stop, end = 0) { tell("stop") }
                } else {
                    if (page.at > 0) note(t("ck_at", moment(page.at)))
                    if (m.can("check_look")) row(t("ck_look"), icon = R.drawable.ic_refresh, end = 0) { tell("look") }
                }
                if (page.at > 0 && page.report.isNotEmpty()) row(t("ck_copy"), icon = R.drawable.ic_content_copy, end = 0) { context.copy(page.report) }
            }
        }
        for ((title, rows) in page?.groups.orEmpty()) {
            item(key = "g:$title") { Text(title, side.padding(top = 12.dp, bottom = 4.dp), style = MaterialTheme.typography.titleSmall, color = MaterialTheme.colorScheme.primary) }
            items(rows, key = { it.id }) { r -> Checked(r) { one = r.id } }
        }
        item { Column(side.padding(top = 12.dp), Arrangement.spacedBy(8.dp)) { Note(t("ck_hint")); Note(t("ck_phone")) } }
    }
}

@Composable
private fun CheckRow.tint() = MaterialTheme.colorScheme.let { if (changed) it.error else if (fine || skipped) it.onSurfaceVariant else it.tertiary }
private val CheckRow.mark get() = if (fine) "✓" else if (changed) "✗" else if (skipped) "–" else "!"

/** One plain line: what is asked, and how Steam answers. */
@Composable
private fun Checked(r: CheckRow, open: () -> Unit) {
    val c = MaterialTheme.colorScheme
    Surface(onClick = open, color = c.surface) {
        Row(side.fillMaxWidth().padding(vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
            Column(Modifier.weight(1f)) {
                Text(r.name, style = MaterialTheme.typography.bodyLarge)
                Text(r.text + if (r.slow) " (${t("ck_slow_tag")})" else "", style = MaterialTheme.typography.bodyMedium, color = r.tint())
            }
            Text(r.mark, style = MaterialTheme.typography.bodyLarge, color = r.tint())
        }
    }
}

/** What the answer means, what needs it, and the question once more. */
@Composable
private fun OneCheck(r: CheckRow, may: Boolean, close: () -> Unit, go: () -> Unit) = AlertDialog(
    onDismissRequest = close, title = { Text(r.name) },
    text = {
        Column(Modifier.verticalScroll(rememberScrollState()), Arrangement.spacedBy(12.dp)) {
            Text(r.text, color = r.tint())
            if (r.why.isNotEmpty()) Text(r.why)
            Note(t("ck_col_uses") + ": " + r.uses)
            if (r.good > 0) Note(t("ck_col_good") + ": " + moment(r.good))
            if (r.tech.isNotEmpty()) Note(r.tech)
        }
    },
    confirmButton = { if (may) TextButton(go) { Text(t("ck_look")) } },
    dismissButton = { TextButton(close) { Text(t("back")) } },
)
