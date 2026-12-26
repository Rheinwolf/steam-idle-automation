@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.IconButton
import androidx.compose.material3.IconButtonDefaults
import androidx.compose.material3.LinearWavyProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.BuildConfig
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Back
import io.github.rheinwolf.steamidle.remote.core.ChangeLogs
import io.github.rheinwolf.steamidle.remote.core.LogCache
import io.github.rheinwolf.steamidle.remote.core.LogEntry
import io.github.rheinwolf.steamidle.remote.core.LogLoader
import io.github.rheinwolf.steamidle.remote.core.MdLine
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.Versions
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

/** Which parts the page shows, behind the icon in the bar. */
@Composable
fun ChangeLogMenu(m: AppModel) = Box {
    var open by remember { mutableStateOf(false) }
    IconButton({ open = true }, shapes = IconButtonDefaults.shapes()) { Sym(R.drawable.ic_filter_list, label = t("ping_options")) }
    val p = m.prefs
    DropdownMenu(open, { open = false }, shape = MaterialTheme.shapes.large) {
        for ((label, on, next) in listOf(Triple("cl_others", p.logOthers, p.copy(logOthers = !p.logOthers)), Triple("cl_tests", p.logTests, p.copy(logTests = !p.logTests))))
            DropdownMenuItem({ Text(t(label)) }, { open = false; m.set(next, sync = false) }, trailingIcon = if (on) ({ Sym(R.drawable.ic_check) }) else null)
    }
}

/** Every version, newest first: the copy on this phone at once, the newest one as soon as GitHub answers. */
@Composable
fun ChangeLogPage(m: AppModel, padding: PaddingValues) {
    val context = LocalContext.current; val p = m.prefs
    var entries by remember { mutableStateOf(emptyList<LogEntry>()) }
    var unfinished by remember { mutableStateOf(emptySet<String>()) }
    var english by remember { mutableStateOf(false) }
    var offline by remember { mutableStateOf(false) }
    var loading by remember { mutableStateOf(true) }
    var query by rememberSaveable { mutableStateOf("") }
    var turned by rememberSaveable { mutableStateOf(emptyList<String>()) } // opened or closed by hand
    LaunchedEffect(p.logOthers, p.logTests) {
        loading = true
        val loader = LogLoader(context.filesDir)
        suspend fun show(cache: LogCache) {
            val (texts, en) = cache.texts(Texts.language)
            entries = withContext(Dispatchers.Default) { ChangeLogs.build(texts, "999999999.0.0", others = p.logOthers, tests = p.logTests) }
            english = en; unfinished = cache.unfinished
        }
        show(loader.stored())
        val (cache, failed) = loader.load(Texts.language, p.logOthers)
        show(cache)
        offline = failed; loading = false
    }
    var back by rememberSaveable { mutableStateOf("") } // the older version somebody asked for
    if (back.isNotEmpty()) BackDialog(back, p.updateBack) { back = "" }
    val words = query.trim()
    val shown = remember(entries, words) { if (words.isEmpty()) entries else entries.filter { it.matches(words) } }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(8.dp)) {
        if (BuildConfig.UPDATER && words.isEmpty()) item { UpdateCard(m) }
        item {
            Column(Modifier.padding(horizontal = 16.dp), Arrangement.spacedBy(8.dp)) {
                Search(query, t("cl_search")) { query = it }
                if (loading) LinearWavyProgressIndicator(Modifier.fillMaxWidth())
                if (offline) Note(t("cl_offline"), warn = true)
                if (english) Note(t("cl_english"))
                if (shown.isEmpty()) Note(t(if (loading) "cl_loading" else "cl_empty"))
            }
        }
        itemsIndexed(shown, key = { _, e -> e.version }) { i, e ->
            val open = words.isNotEmpty() || (i < 3) != (e.version in turned)
            Entry(e, open, m.status?.version, e.version in unfinished, { back = e.version }.takeIf { BuildConfig.UPDATER && Back.possible(e.version, BuildConfig.VERSION_NAME, unfinished) }) { if (words.isEmpty()) turned = if (e.version in turned) turned - e.version else turned + e.version }
        }
    }
}

@Composable
private fun Entry(e: LogEntry, open: Boolean, pc: String?, unfinished: Boolean, back: (() -> Unit)?, turn: () -> Unit) {
    val c = MaterialTheme.colorScheme; val own = BuildConfig.VERSION_NAME
    Surface(turn, Modifier.padding(horizontal = 16.dp).fillMaxWidth(), shape = MaterialTheme.shapes.extraLarge, color = c.surfaceContainer) {
        Column(Modifier.padding(18.dp), Arrangement.spacedBy(6.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                Text("v${e.version}", style = figure(22))
                Note(e.date, modifier = Modifier.weight(1f))
                Sym(if (open) R.drawable.ic_expand_less else R.drawable.ic_expand_more)
            }
            FlowRow(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                if (e.version == own) Mark(t("cl_installed"), c.primary)
                if (e.version == pc) Mark(t("cl_on_pc"), c.secondary)
                if (Versions.isNewer(e.version, own)) Mark(t("cl_new"), c.tertiary)
                if (unfinished) Mark("(${t("cl_preview")})", c.onSurfaceVariant)
            }
            if (!open) {
                e.parts.firstNotNullOfOrNull { ChangeLogs.lines(it.second).firstOrNull() }?.let { Text(it.spans.joinToString("") { s -> s.first }, maxLines = 2, overflow = TextOverflow.Ellipsis, color = c.onSurfaceVariant, style = MaterialTheme.typography.bodyMedium) }
                return@Column
            }
            if (e.parts.isEmpty()) Note(t("cl_nothing"))
            for ((kind, text) in e.parts) {
                ChangeLogs.title(kind, e.version).takeIf { it.isNotEmpty() }?.let { Text(it, Modifier.padding(top = 6.dp), color = c.primary, style = MaterialTheme.typography.titleMedium) }
                ChangeLogs.lines(text).forEach { Line(it) }
            }
            if (back != null) OutlinedButton(back, modifier = Modifier.padding(top = 6.dp), shapes = ButtonDefaults.shapes()) {
                Sym(R.drawable.ic_history); Text(t("back_btn", e.version), Modifier.padding(start = 8.dp))
            }
        }
    }
}

@Composable
private fun Mark(text: String, color: androidx.compose.ui.graphics.Color) = Text(text, color = color, style = MaterialTheme.typography.labelLarge)

@Composable
private fun Line(line: MdLine) {
    val head = line.kind.startsWith("h")
    val words = buildAnnotatedString {
        for ((piece, style) in line.spans) withStyle(when (style) {
            "b" -> SpanStyle(fontWeight = FontWeight.Bold)
            "i" -> SpanStyle(fontStyle = FontStyle.Italic)
            "code" -> SpanStyle(fontFamily = FontFamily.Monospace)
            else -> SpanStyle()
        }) { append(piece) }
    }
    Row(Modifier.padding(top = if (head) 6.dp else 0.dp), Arrangement.spacedBy(8.dp)) {
        if (line.kind == "li") Text("•", color = MaterialTheme.colorScheme.primary)
        Text(words, style = if (head) MaterialTheme.typography.titleMedium else MaterialTheme.typography.bodyMedium)
    }
}
