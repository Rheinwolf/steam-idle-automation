@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import android.provider.Settings
import androidx.annotation.DrawableRes
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.interaction.collectIsDraggedAsState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.RowScope
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.selection.SelectionContainer
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.IconButton
import androidx.compose.material3.IconButtonDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.hapticfeedback.HapticFeedbackType
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.LocalHapticFeedback
import androidx.compose.ui.platform.LocalLayoutDirection
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.AnnotatedString
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.LayoutDirection
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.Conn
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.RowKind
import io.github.rheinwolf.steamidle.remote.core.Term
import io.github.rheinwolf.steamidle.remote.core.TermRow
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay

private val red = Color(0xFFFF6B6B); private val yellow = Color(0xFFFFC857); private val green = Color(0xFF3DDC84)
private fun mono(size: Float) = TextStyle(fontFamily = FontFamily.Monospace, fontSize = size.sp, lineHeight = (size * 1.35f).sp)

/** The log of the PC in a small terminal window: loading rushes through, afterwards it stays live. */
@Composable
fun LogPage(m: AppModel, padding: PaddingValues) {
    val context = LocalContext.current
    val calm = remember { Settings.Global.getFloat(context.contentResolver, Settings.Global.ANIMATOR_DURATION_SCALE, 1f) == 0f }
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(Unit) { m.openLog(calm) }
    LaunchedEffect(m.prefs.logEvery, m.current?.id) { owner.lifecycle.repeatOnLifecycle(Lifecycle.State.STARTED) { m.followLog(calm) } }
    val term = m.terminal
    val ink = when (m.prefs.termColor) { "amber" -> Color(0xFFFFB000); "white" -> Color(0xFFE8EDF2); "app" -> MaterialTheme.colorScheme.run { if (primary.luma > onPrimary.luma) primary else primaryContainer }; else -> Color(0xFF3DF56B) }
    val dim = ink.copy(alpha = 0.6f)
    var follow by remember { mutableStateOf(true) } // off while the user reads older lines
    val list = rememberLazyListState()
    val dragged by list.interactionSource.collectIsDraggedAsState()
    LaunchedEffect(dragged) { if (dragged) follow = false else if (!list.canScrollForward) follow = true }
    LaunchedEffect(list.isScrollInProgress) { if (!list.isScrollInProgress && !dragged && !list.canScrollForward) follow = true }
    LaunchedEffect(term.rows.lastOrNull()?.id, follow) { if (follow) list.scrollToItem(term.rows.size) }
    val feel = LocalHapticFeedback.current
    val shape = RoundedCornerShape(20.dp)
    val bar = Modifier.fillMaxWidth().background(Color.White.copy(alpha = 0.06f))

    CompositionLocalProvider(LocalLayoutDirection provides LayoutDirection.Ltr) { // a log runs from left to right in every language
        Column(Modifier.fillMaxSize().padding(horizontal = 12.dp).padding(padding).clip(shape).background(Color(0xFF05080B)).border(1.dp, ink.copy(alpha = 0.35f), shape)) {
            Row(bar.padding(start = 14.dp), Arrangement.spacedBy(7.dp), Alignment.CenterVertically) {
                for (c in listOf(red, yellow, green)) Box(Modifier.size(11.dp).background(c, CircleShape))
                Text("sia@${m.current?.name ?: "pc"}", Modifier.weight(1f), dim, textAlign = TextAlign.Center, maxLines = 1, overflow = TextOverflow.Ellipsis, style = mono(12.5f))
                LogMenu(m, ink) { follow = true; m.reloadLog(calm) }
                Key(R.drawable.ic_content_copy, t("term_copy"), ink, term.printed > 0) { context.copy(term.copy()); feel.performHapticFeedback(HapticFeedbackType.Confirm) }
                Key(if (follow) R.drawable.ic_pause else R.drawable.ic_vertical_align_bottom, t(if (follow) "term_pause" else "term_resume"), ink) { follow = !follow }
                Key(R.drawable.ic_refresh, t("term_reload"), ink, term.phase != Term.Loading) { follow = true; m.reloadLog(calm) }
            }
            BoxWithConstraints(Modifier.weight(1f).fillMaxWidth()) {
                val size = m.prefs.logFontSize; val wrap = m.prefs.termWrap
                // a monospaced letter is 0.6 of its size wide
                val longest = if (wrap) 0 else term.widest
                val width = maxOf(maxWidth, with(LocalDensity.current) { (size * 0.62f * longest).sp.toDp() } + 24.dp)
                Box(if (wrap) Modifier else Modifier.horizontalScroll(rememberScrollState())) {
                    SelectionContainer(Modifier.width(width).fillMaxHeight()) {
                        LazyColumn(Modifier.fillMaxSize(), list, PaddingValues(12.dp), verticalArrangement = Arrangement.spacedBy(2.dp)) {
                            items(term.rows, key = { it.id }) { Text(line(it, ink, dim), softWrap = wrap, style = mono(size)) }
                            item(key = "cursor") { Cursor(ink, size, calm) }
                        }
                    }
                }
            }
            Row(bar.padding(horizontal = 14.dp, vertical = 9.dp), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) { Foot(m, ink, dim) { m.reloadLog(calm) } }
        }
    }
}

/** What to load, right where one sees it: how many lines, from where and how the new ones come. */
@Composable
private fun LogMenu(m: AppModel, ink: Color, reload: () -> Unit) = Box {
    var open by remember { mutableStateOf(false) }
    val p = m.prefs
    TextButton({ open = true }, Modifier.semantics { contentDescription = t("ios_log_lines") }, contentPadding = PaddingValues(start = 8.dp, end = 2.dp)) {
        Text(if (p.logLines == 0) t("term_all") else "${p.logLines}", color = ink, maxLines = 1, style = mono(13f), fontWeight = FontWeight.Bold)
        Sym(R.drawable.ic_expand_more, Modifier.size(18.dp), tint = ink)
    }
    DropdownMenu(open, { open = false }, shape = MaterialTheme.shapes.large) {
        @Composable
        fun <T> part(title: String, now: T, all: List<Pair<T, String>>, set: (T) -> Unit) {
            Text(title, Modifier.padding(16.dp, 10.dp, 16.dp, 2.dp), MaterialTheme.colorScheme.primary, style = MaterialTheme.typography.labelLarge)
            for ((v, label) in all) DropdownMenuItem({ Text(label) }, { open = false; if (v != now) set(v) }, trailingIcon = if (v == now) ({ Sym(R.drawable.ic_check) }) else null)
        }
        part(t("ios_log_lines"), p.logLines, logLineChoices()) { m.set(p.copy(logLines = it), sync = false); reload() }
        part(t("term_new"), p.logEvery, logPaceChoices()) { m.set(p.copy(logEvery = it), sync = false) }
        part(t("term_source"), p.logSource, logSourceChoices()) { m.set(p.copy(logSource = it), sync = false); reload() }
    }
}

private fun <T> marked(all: List<Pair<T, String>>, best: T) = all.map { (v, label) -> v to if (v == best) "$label ${t("ios_recommended")}" else label }
fun logLineChoices() = marked(Prefs.logChoices.map { it to if (it == 0) t("term_all_long") else "$it" }, Prefs().logLines)
fun logSourceChoices() = marked(listOf("file" to t("term_src_file"), "app" to t("term_src_app")), Prefs().logSource)
fun logPaceChoices() = marked(Prefs.logPaces.map { it to logPace(it) }, Prefs().logEvery)
private fun logPace(every: Int) = when (every) { 0 -> t("term_now"); -1 -> t("term_by_hand"); else -> t("term_every_s", every) }

private val Color.luma get() = 0.299f * red + 0.587f * green + 0.114f * blue

@Composable
private fun Key(@DrawableRes icon: Int, label: String, ink: Color, on: Boolean = true, act: () -> Unit) =
    IconButton(act, enabled = on, shapes = IconButtonDefaults.shapes()) { Sym(icon, Modifier.size(20.dp), label, if (on) ink else ink.copy(alpha = 0.35f)) }

private fun line(row: TermRow, ink: Color, dim: Color): AnnotatedString = buildAnnotatedString {
    fun two(a: String, ca: Color, b: String, cb: Color, bold: Boolean = false) {
        withStyle(SpanStyle(ca)) { append(a) }
        withStyle(SpanStyle(cb, fontWeight = if (bold) FontWeight.Bold else null)) { append(b) }
    }
    when (row.kind) {
        RowKind.Command -> two("$ ", dim, row.text, ink, true)
        RowKind.Ok -> two("[ ok ] ", dim, row.text, ink)
        RowKind.Wait -> two("[wait] ", yellow, row.text, yellow)
        RowKind.Failed -> two("[fail] ", red, row.text, red)
        RowKind.Log -> {
            val up = row.text.uppercase()
            val time = if (row.text.indexOf("  ") == 8) 10 else 0
            two(row.text.take(time), dim, row.text.drop(time), if ("ERROR" in up || "FEHLER" in up) red else if ("WARN" in up) yellow else ink)
        }
    }
}

@Composable
private fun RowScope.Foot(m: AppModel, ink: Color, dim: Color, reload: () -> Unit) {
    val term = m.terminal; val style = mono(12.5f)
    when (term.phase) {
        Term.Live -> {
            val on = m.conn == Conn.Online
            Box(Modifier.size(8.dp).background(if (on) green else red, CircleShape))
            Text(if (!on) t("offline_banner") else if (m.prefs.logEvery == 0) t("term_live") else logPace(m.prefs.logEvery), color = ink, style = style, maxLines = 1, overflow = TextOverflow.Ellipsis)
            Spacer(Modifier.weight(1f))
            Text("${term.printed}", color = ink, style = style)
        }
        Term.Failed -> TextButton({ if (term.broken) m.resumeLog() else reload() }) { Text(t(if (term.broken) "term_go_on" else "term_reload"), color = ink, style = style, fontWeight = FontWeight.Bold) }
        else -> {
            val percent = term.percent
            Box(Modifier.weight(1f).height(9.dp).background(ink.copy(alpha = 0.15f))) { Box(Modifier.fillMaxHeight().fillMaxWidth((percent ?: 0) / 100f).background(ink)) }
            Text(if (percent == null) "…" else "$percent %", color = ink, style = style, fontWeight = FontWeight.Bold)
            if (term.goal > 0) Text("${term.printed}/${term.goal}", color = dim, style = style)
        }
    }
}

@Composable
private fun Cursor(ink: Color, size: Float, calm: Boolean) {
    var on by remember { mutableStateOf(true) }
    LaunchedEffect(calm) { while (!calm) { delay(500); on = !on } }
    Text("$ ▌", Modifier.clearAndSetSemantics { }, ink.copy(alpha = if (on) 1f else 0.35f), style = mono(size))
}
