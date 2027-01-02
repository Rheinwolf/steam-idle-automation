@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.spring
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.pager.HorizontalPager
import androidx.compose.foundation.pager.PagerState
import androidx.compose.foundation.pager.rememberPagerState
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.TextAutoSize
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.LoadingIndicator
import androidx.compose.material3.LocalContentColor
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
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
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Rect
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.TransformOrigin
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.hapticfeedback.HapticFeedbackType
import androidx.compose.ui.platform.LocalHapticFeedback
import androidx.compose.ui.platform.LocalUriHandler
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.selected
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextMeasurer
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.drawText
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.rememberTextMeasurer
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.TextUnit
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Day
import io.github.rheinwolf.steamidle.remote.core.Duty
import io.github.rheinwolf.steamidle.remote.core.Sheet
import io.github.rheinwolf.steamidle.remote.core.SteamReplay
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.YearReview
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlin.math.PI
import kotlin.math.absoluteValue
import kotlin.math.cos
import kotlin.math.sin
import kotlin.math.sqrt

// Paper looks the same by day and by night, so this page brings its own colours.
private val Ink = Color(0xFF1F2A44); private val Faded = Color(0xFF5B657D); private val Line = Color(0xFFC9CCD2)
private val Paper = Color(0xFFF3F2EC); private val Card = Color(0xFFDFE7E1)
private val Folder = Color(0xFF3F7277); private val FolderDark = Color(0xFF2C5358)
private val Red = Color(0xFFC23A2E); private val Marker = Color(0xFFF3D64A); private val Night = Color(0xFF2F4A86)
private val registers = mapOf(
    Sheet.Cover to Paper, Sheet.Card to Card, Sheet.Shift to Color(0xFFB9D2E6), Sheet.Duty to Color(0xFFF0C98F),
    Sheet.Medal to Color(0xFFE7B3A8), Sheet.Letter to Color(0xFFD6CDEA), Sheet.Replay to Color(0xFFBFE0D0),
)
private fun typed(size: Int) = TextStyle(fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Bold, fontSize = size.sp)

private fun span(seconds: Long) = hours(seconds / 3600.0)
private fun Day.text() = text(Texts.locale)

/** The personnel file of the PC: a folder with registers on top, one sheet per page. */
@Composable
fun ReviewPage(m: AppModel, padding: PaddingValues, first: Sheet = Sheet.Cover) {
    var year by rememberSaveable { mutableIntStateOf(0) } // 0 = the PC chooses
    var shown by remember { mutableStateOf<YearReview?>(null) }
    LaunchedEffect(year) {
        while (true) { // Steam may take a while, and so may a PC that has just woken up
            m.review(year)?.let { shown = it }
            val got = shown
            if (got != null && !got.asking && (year == 0 || got.year == year)) break
            delay(3000)
        }
    }
    val r = shown ?: return Box(Modifier.fillMaxSize(), Alignment.Center) { LoadingIndicator(Modifier.size(72.dp)) }
    val pager = rememberPagerState(r.sheets.indexOf(first).coerceAtLeast(0)) { r.sheets.size }
    CompositionLocalProvider(LocalContentColor provides Ink) {
        Column(Modifier.fillMaxSize().padding(start = 8.dp, end = 8.dp, bottom = padding.calculateBottomPadding() - 8.dp).clip(RoundedCornerShape(24.dp)).background(Folder)) {
            Registers(r, pager)
            HorizontalPager(pager, Modifier.weight(1f), PaddingValues(start = 10.dp, end = 10.dp, bottom = 10.dp), pageSpacing = 12.dp, verticalAlignment = Alignment.Top) { i ->
                val sheet = r.sheets[i]
                Column(
                    Modifier.fillMaxSize().leaf(pager, i, r.moves).shadow(4.dp, RoundedCornerShape(6.dp)).background(if (sheet == Sheet.Card) Card else Paper)
                        .verticalScroll(rememberScrollState()).padding(horizontal = 20.dp, vertical = 22.dp),
                    Arrangement.spacedBy(16.dp),
                ) {
                    if (sheet != Sheet.Cover) Text(t(if (sheet == Sheet.Letter) "rv_letter_title" else title(sheet)), Modifier.semantics { heading() }, style = typed(24))
                    when (sheet) {
                        Sheet.Cover -> Cover(r, year != 0 && year != r.year) { year = it }
                        Sheet.Card -> TimeCard(r)
                        Sheet.Shift -> Shifts(r)
                        Sheet.Duty -> if (r.top.isEmpty()) Small(t("rv_note_none")) else Duties(r.top)
                        Sheet.Medal -> Medals(r)
                        Sheet.Letter -> Letter(r, pager.settledPage == i)
                        Sheet.Replay -> Replay(r)
                    }
                }
            }
        }
    }
}

private fun title(s: Sheet) = "rv_tab_${s.name.lowercase()}"

/** The page turns like a leaf that hangs at its left edge. */
private fun Modifier.leaf(pager: PagerState, page: Int, moves: Boolean) = if (!moves) this else graphicsLayer {
    val away = (pager.currentPage - page + pager.currentPageOffsetFraction).coerceIn(-1f, 1f)
    if (away > 0f) { transformOrigin = TransformOrigin(0f, 0.5f); rotationY = -38f * away; cameraDistance = 14f * density; alpha = 1f - away }
    else { val s = 1f - 0.06f * away.absoluteValue; scaleX = s; scaleY = s }
}

@Composable
private fun Registers(r: YearReview, pager: PagerState) {
    val scope = rememberCoroutineScope(); val scroll = rememberScrollState()
    LaunchedEffect(pager.targetPage, scroll.maxValue) {
        if (scroll.maxValue in 1 until Int.MAX_VALUE) scroll.animateScrollTo(scroll.maxValue * pager.targetPage / (r.sheets.size - 1).coerceAtLeast(1))
    }
    Row(Modifier.fillMaxWidth().horizontalScroll(scroll).padding(start = 14.dp, end = 14.dp, top = 12.dp), Arrangement.spacedBy(4.dp), Alignment.Bottom) {
        r.sheets.forEachIndexed { i, sheet ->
            val on = pager.targetPage == i; val color = registers.getValue(sheet)
            Box(
                Modifier.height(48.dp).padding(top = if (on) 0.dp else 6.dp).clip(RoundedCornerShape(topStart = 12.dp, topEnd = 12.dp))
                    .background(if (on) color else Color(color.red * 0.84f, color.green * 0.84f, color.blue * 0.84f))
                    .clickable(role = Role.Tab) { scope.launch { if (r.moves) pager.animateScrollToPage(i) else pager.scrollToPage(i) } }
                    .semantics { selected = on }.padding(horizontal = 14.dp),
                Alignment.Center,
            ) { Text(if (sheet == Sheet.Cover) "${r.year}" else t(title(sheet)), fontWeight = if (on) FontWeight.Bold else FontWeight.Medium, maxLines = 1, style = MaterialTheme.typography.labelLarge) }
        }
    }
}

// ---- small things on paper ----

@Composable
private fun Small(text: String, modifier: Modifier = Modifier) = Text(text, modifier, color = Faded, style = MaterialTheme.typography.bodyMedium)

@Composable
private fun Entry(label: String, value: String, modifier: Modifier = Modifier) = Column(modifier) {
    Text(label, color = Faded, style = MaterialTheme.typography.bodySmall)
    Text(value, style = MaterialTheme.typography.titleLarge)
}

@Composable
private fun Entries(vararg all: Pair<String, String>) = all.toList().chunked(2).forEach { two ->
    Row(Modifier.fillMaxWidth(), Arrangement.spacedBy(16.dp)) { two.forEach { (label, value) -> Entry(t(label), value, Modifier.weight(1f)) }; if (two.size == 1) Spacer(Modifier.weight(1f)) }
}

private fun DrawScope.write(measure: TextMeasurer, text: String, at: Offset, style: TextStyle) {
    val laid = measure.measure(text, style)
    drawText(laid, topLeft = at - Offset(laid.size.width / 2f, laid.size.height / 2f))
}

/** Twelve bars with their numbers on top. */
@Composable
private fun Months(values: List<Long>, color: Color, most: Color, label: (Long) -> String) {
    val names = remember(Texts.locale) { Day.months(Texts.locale) }; val peak = (values.maxOrNull() ?: 0L).coerceAtLeast(1L)
    val tiny = TextAutoSize.StepBased(6.sp, 11.sp, 0.5.sp)
    Row(Modifier.fillMaxWidth(), Arrangement.spacedBy(3.dp)) {
        names.forEachIndexed { i, name ->
            val v = values.getOrElse(i) { 0L }
            Column(Modifier.weight(1f), horizontalAlignment = Alignment.CenterHorizontally) {
                Column(Modifier.height(132.dp), Arrangement.Bottom, Alignment.CenterHorizontally) {
                    if (v > 0) {
                        Text(label(v), maxLines = 1, softWrap = false, autoSize = tiny)
                        Box(Modifier.fillMaxWidth(0.72f).height((110f * v / peak).coerceAtLeast(2f).dp).clip(RoundedCornerShape(topStart = 3.dp, topEnd = 3.dp)).background(if (v == peak) most else color))
                    }
                }
                HorizontalDivider(color = Line)
                Text(name, color = Faded, maxLines = 1, softWrap = false, autoSize = tiny)
            }
        }
    }
}

/** The games as a list, marked with a yellow pen as far as their hours go. */
@Composable
private fun Duties(top: List<Duty>) = top.forEachIndexed { i, d ->
    Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(10.dp)) {
        Text("${i + 1}.", Modifier.widthIn(min = 26.dp), color = Faded, style = typed(14))
        if (d.appid > 0) Art(small(d.appid), "", Modifier.size(64.dp, 30.dp).clip(RoundedCornerShape(4.dp)))
        Column(Modifier.weight(1f)) {
            Row(Modifier.fillMaxWidth()) {
                Text(d.name.ifEmpty { t("rv_game_n", i + 1) }, Modifier.weight(1f), maxLines = 1, overflow = TextOverflow.Ellipsis, style = MaterialTheme.typography.titleMedium)
                Text("${span(d.seconds)} h", Modifier.padding(start = 8.dp), style = MaterialTheme.typography.bodyLarge)
            }
            Box(Modifier.padding(top = 3.dp).fillMaxWidth((d.seconds.toFloat() / top[0].seconds.coerceAtLeast(1)).coerceIn(0.02f, 1f)).height(6.dp).clip(RoundedCornerShape(2.dp)).background(Marker))
        }
    }
}

// ---- the sheets ----

@Composable
private fun ColumnScope.Cover(r: YearReview, waiting: Boolean, choose: (Int) -> Unit) {
    var open by remember { mutableStateOf(false) }
    Row {
        Column(Modifier.weight(1f)) {
            Text(t("rv_file"), Modifier.semantics { heading() }, style = typed(18))
            Box {
                Row(if (r.years.size > 1) Modifier.clip(RoundedCornerShape(8.dp)).clickable(onClickLabel = t("rv_year")) { open = true } else Modifier, verticalAlignment = Alignment.CenterVertically) {
                    Text("${r.year}", color = Red, style = typed(50))
                    if (waiting) LoadingIndicator(Modifier.size(36.dp), color = Red) else if (r.years.size > 1) Sym(R.drawable.ic_expand_more, tint = Red)
                }
                DropdownMenu(open, { open = false }) { r.years.forEach { y -> DropdownMenuItem({ Text("$y") }, { open = false; choose(y) }, trailingIcon = if (y == r.year) ({ Sym(R.drawable.ic_check) }) else null) } }
            }
        }
        Portrait(Modifier.padding(top = 10.dp).size(104.dp, 128.dp).rotate(3f))
    }
    val since = r.since?.text() ?: "–"
    for ((label, value) in listOf("rv_name" to t("rv_name_value"), "rv_dept" to t("rv_dept_value"), "rv_since" to since)) Column {
        Text(t(label), color = Faded, style = MaterialTheme.typography.bodySmall)
        Text(value, style = typed(18))
        HorizontalDivider(Modifier.padding(top = 4.dp), color = Line)
    }
    Column {
        Text(t("rv_hours_big", span(r.seconds)), style = figure(44).copy(color = Ink), maxLines = 1, autoSize = TextAutoSize.StepBased(20.sp, 44.sp))
        Small(t("rv_hours_sub"))
        if (r.clock > 0) Small(t("rv_clock_sub", span(r.clock)))
    }
    Coffee(Modifier.align(Alignment.End).padding(end = 12.dp).size(84.dp))
    HorizontalDivider(color = Line)
    Small(if (r.seconds == 0L) t("rv_note_none") else t("rv_note_since", since) + if (r.fromLog) " " + t("rv_note_log") else "")
}

/** The employee: a screen with tired eyes and the moon behind it, held by a paper clip. */
@Composable
private fun Portrait(modifier: Modifier) = Canvas(modifier) {
    val u = size.width / 128f
    fun box(x: Float, y: Float, w: Float, h: Float, color: Color, round: Float = 0f) = drawRoundRect(color, Offset(x * u, y * u), Size(w * u, h * u), CornerRadius(round * u))
    box(-2f, 1f, 132f, 158f, Color(0x22000000), 3f); box(0f, 0f, 128f, 156f, Color.White, 2f)
    box(8f, 8f, 112f, 122f, Color(0xFF26365E))
    box(84f, 17f, 22f, 22f, Color(0xFFF6E7B0), 11f); box(78f, 14f, 20f, 20f, Color(0xFF26365E), 10f)
    box(57f, 95f, 14f, 14f, Color(0xFF8A93A6)); box(39f, 107f, 50f, 6f, Color(0xFFAAB2C2), 3f)
    box(24f, 43f, 80f, 54f, Color(0xFFCFD5DF), 6f); box(29f, 48f, 70f, 44f, Color(0xFF16324A), 3f)
    val pen = Stroke(3 * u, cap = StrokeCap.Round); val glow = Color(0xFF8FE3D0)
    for (x in listOf(47f, 81f)) { // half closed eyes
        drawLine(glow, Offset((x - 7) * u, 65 * u), Offset((x + 7) * u, 65 * u), 3 * u, StrokeCap.Round)
        drawArc(glow, 20f, 140f, false, Offset((x - 6) * u, 60 * u), Size(12 * u, 12 * u), style = pen)
    }
    drawArc(glow, 20f, 140f, false, Offset(57 * u, 74 * u), Size(14 * u, 8 * u), style = pen)
    val wire = Stroke(3 * u); val steel = Color(0xFF9AA3B2)
    drawRoundRect(steel, Offset(20 * u, -14 * u), Size(13 * u, 40 * u), CornerRadius(6 * u), wire)
    drawRoundRect(steel, Offset(23 * u, -7 * u), Size(7 * u, 29 * u), CornerRadius(4 * u), wire)
}

@Composable
private fun Coffee(modifier: Modifier) = Canvas(modifier) {
    for ((grow, alpha, turn) in listOf(Triple(0f, 0.24f, 20f to 310f), Triple(2.5f, 0.14f, 80f to 250f), Triple(-3f, 0.1f, 200f to 200f))) {
        val s = size.width / 2 - 6.dp.toPx() + grow.dp.toPx()
        drawArc(Color(0xFF7A4E26).copy(alpha = alpha), -turn.first, -turn.second, false, center - Offset(s, s), Size(2 * s, 2 * s), style = Stroke(3.dp.toPx()))
    }
}

/** A row per month, a hole per day; the more hours, the bigger the hole. */
@Composable
private fun TimeCard(r: YearReview) {
    val names = remember(Texts.locale) { Day.months(Texts.locale) }; val measure = rememberTextMeasurer(); val word = typed(12)
    Canvas(Modifier.fillMaxWidth().aspectRatio(1f)) {
        val left = 40.dp.toPx(); val step = (size.width - left) / 31; val row = size.height / 13; val ring = step * 0.4f
        for (d in listOf(1, 5, 10, 15, 20, 25, 31)) write(measure, "$d", Offset(left + (d - 0.5f) * step, row * 0.4f), word.copy(color = Faded, fontSize = 10.sp))
        // with very large writing the names would lie on each other and on the first days: then they take the room there is
        val fit = names.map { measure.measure(it, word, maxLines = 1).size }.minOf { minOf((left - 4.dp.toPx()) / it.width, row * 1.25f / it.height) }.coerceAtMost(1f)
        for (month in 1..12) {
            val y = row * (month + 0.5f)
            val laid = measure.measure(names[month - 1], word.copy(color = Ink, fontSize = word.fontSize * fit, lineHeight = TextUnit.Unspecified), maxLines = 1)
            drawText(laid, topLeft = Offset(0f, y - laid.size.height / 2))
            for (d in 1..Day.length(r.year, month)) {
                val day = Day(r.year, month, d); val c = Offset(left + (d - 0.5f) * step, y)
                val share = r.share(day)
                if (r.unknown(day)) drawLine(Ink.copy(alpha = 0.24f), c + Offset(-ring / 2, ring / 2), c + Offset(ring / 2, -ring / 2), 1.dp.toPx())
                else if (share != null) hole(c, ring, share)
            }
        }
    }
    val mark = Modifier.size(12.dp)
    FlowRow(Modifier.fillMaxWidth(), Arrangement.spacedBy(6.dp), itemVerticalAlignment = Alignment.CenterVertically) {
        Canvas(mark) { drawLine(Ink.copy(alpha = 0.4f), Offset(size.width * 0.3f, size.height * 0.7f), Offset(size.width * 0.7f, size.height * 0.3f), 1.dp.toPx()) }
        Small(t("rv_card_none")); Spacer(Modifier.weight(1f))
        Small(t("rv_card_less"))
        for (share in listOf(0.03f, 0.25f, 0.6f, 1f)) Canvas(mark) { hole(center, size.width * 0.4f, share) }
        Small(t("rv_card_more"))
    }
    Entries("rv_best_day" to (r.bestDay?.let { (day, s) -> t("rv_day_hours", span(s), day.text()) } ?: "–"), "rv_days_worked" to number(r.days.size))
}

private fun DrawScope.hole(at: Offset, ring: Float, share: Float) {
    drawCircle(Ink.copy(alpha = 0.28f), ring, at, style = Stroke(0.8.dp.toPx()))
    if (share > 0) drawCircle(FolderDark, ring * (0.38f + 0.66f * sqrt(share)), at)
}

/** The day as a clock with 24 hours, blue at night and yellow by day. */
@Composable
private fun ColumnScope.Shifts(r: YearReview) {
    val measure = rememberTextMeasurer(); val word = typed(13).copy(color = Ink)
    Small(t("rv_shift_hint"))
    Canvas(Modifier.align(Alignment.CenterHorizontally).widthIn(max = 420.dp).fillMaxWidth().aspectRatio(1f)) {
        val edge = size.width / 2; val outer = edge * 0.86f; val inner = outer * 0.39f; val peak = (r.hours.maxOrNull() ?: 0L).coerceAtLeast(1L)
        fun piece(hour: Int, radius: Float, color: Color) {
            val from = hour * 15f - 90 + 1.1f
            drawPath(Path().apply {
                arcTo(Rect(center, inner), from, 12.8f, true); arcTo(Rect(center, radius), from + 12.8f, -12.8f, false); close()
            }, color)
        }
        for (hour in 0..23) {
            piece(hour, outer, Ink.copy(alpha = 0.07f))
            val reach = inner + (outer - inner) * r.hours[hour] / peak
            if (reach > inner + 0.5f) piece(hour, reach, if (hour < 6 || hour >= 22) Night else Color(0xFFD9BF42))
            if (hour % 3 == 0) { val a = (hour * 15 - 90) * PI / 180; write(measure, "$hour", center + Offset((cos(a) * edge * 0.94).toFloat(), (sin(a) * edge * 0.94).toFloat()), word) }
        }
        val moon = inner * 0.4f
        drawCircle(Night, moon, center); drawCircle(Paper, moon * 0.87f, center + Offset(moon * 0.46f, -moon * 0.33f))
    }
    Entries(
        "rv_most" to (if (r.most > 0) number(r.most) else "–"), "rv_factor" to (if (r.clock > 0) "× " + String.format(Texts.locale, "%.1f", r.factor) else "–"),
        "rv_longest" to (if (r.longest > 0) "${span(r.longest)} h" else "–"), "rv_games" to number(r.games),
    )
}

@Composable
private fun Medals(r: YearReview) {
    Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(16.dp)) {
        Box(Modifier.size(128.dp, 156.dp)) {
            Canvas(Modifier.fillMaxSize()) {
                val c = Offset(size.width / 2, size.width / 2); val u = size.width / 150
                for (side in listOf(-1, 1)) drawPath(Path().apply {
                    moveTo(c.x, c.y + 20 * u); lineTo(c.x + side * 52 * u, c.y + 92 * u); lineTo(c.x + side * 28 * u, c.y + 88 * u); lineTo(c.x + side * 12 * u, c.y + 104 * u); close()
                }, Color(0xFFA93228))
                drawPath(Path().apply {
                    for (i in 0 until 48) { val a = 2 * PI * i / 48; val s = (if (i % 2 == 1) 74 else 66) * u; val x = c.x + (s * cos(a)).toFloat(); val y = c.y + (s * sin(a)).toFloat(); if (i == 0) moveTo(x, y) else lineTo(x, y) }
                    close()
                }, Red)
                drawCircle(Paper, 54 * u, c)
            }
            Box(Modifier.size(128.dp), Alignment.Center) { Text(number(r.unlocked), Modifier.width(80.dp), style = figure(30).copy(textAlign = TextAlign.Center), maxLines = 1, autoSize = TextAutoSize.StepBased(12.sp, 30.sp)) }
        }
        Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
            Text(t("rv_unlocked"), style = MaterialTheme.typography.titleMedium)
            Entry(t("rv_unlock_day"), r.unlockDay?.let { (day, n) -> t("rv_unlock_value", number(n), day.text()) } ?: "–")
            Entry(t("rv_unlock_games"), number(r.unlockedGames))
        }
    }
    Months(r.unlockMonths, Color(0xFFD98A7F), Red, ::number)
    Small(t("rv_unlock_read", number(r.unlockRead), number(r.unlockTotal)))
    Entry(t("rv_free"), number(r.free))
}

@Composable
private fun Letter(r: YearReview, here: Boolean) {
    if (!r.humor) return Entries("rv_hours_sub" to span(r.seconds), "rv_most" to number(r.most), "rv_games" to number(r.games), "rv_unlocked" to number(r.unlocked), "rv_free" to number(r.free))
    r.letter({ key, args -> t(key, *args.toTypedArray()) }, ::span, { number(it) }, { it.text() }).forEach { Text(it, style = MaterialTheme.typography.bodyLarge) }
    Row(Modifier.fillMaxWidth(), Arrangement.spacedBy(12.dp), Alignment.Bottom) {
        Column(Modifier.weight(1f)) {
            Canvas(Modifier.size(150.dp, 62.dp)) { // a signature nobody can read, as it should be
                val u = size.width / 184; val y = 60 * u; val x = 4 * u
                val pen = Path().apply {
                    moveTo(x, y); cubicTo(x + 24 * u, y - 58 * u, x + 38 * u, y + 20 * u, x + 56 * u, y - 10 * u)
                    cubicTo(x + 70 * u, y - 36 * u, x + 72 * u, y + 14 * u, x + 92 * u, y - 6 * u); cubicTo(x + 106 * u, y - 22 * u, x + 112 * u, y + 10 * u, x + 170 * u, y - 12 * u)
                }
                drawPath(pen, Color(0xFF2B4FA8), style = Stroke(2.2.dp.toPx(), cap = StrokeCap.Round))
            }
            HorizontalDivider(color = Line)
            Small(t("rv_sign"))
        }
        if (!r.empty) Stamp(r, here)
    }
}

/** Comes down hard when the page is turned up, once each time. */
@Composable
private fun Stamp(r: YearReview, here: Boolean) {
    val down = remember { Animatable(if (r.moves) 0f else 1f) }; val feel = LocalHapticFeedback.current
    LaunchedEffect(here) {
        if (!r.moves) return@LaunchedEffect
        if (!here) { down.snapTo(0f); return@LaunchedEffect }
        delay(350)
        launch { delay(140); feel.performHapticFeedback(HapticFeedbackType.LongPress) }
        down.animateTo(1f, spring(Spring.DampingRatioMediumBouncy, Spring.StiffnessMedium))
    }
    Column(
        Modifier.graphicsLayer { val s = 2.4f - 1.4f * down.value; scaleX = s; scaleY = s; alpha = (down.value * 0.86f).coerceIn(0f, 0.86f); rotationZ = -9f }
            .border(3.dp, Red, RoundedCornerShape(8.dp)).padding(6.dp).border(1.dp, Red, RoundedCornerShape(5.dp)).padding(horizontal = 10.dp, vertical = 6.dp).widthIn(max = 130.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Text(t("rv_stamp"), color = Red, style = typed(18), maxLines = 1, autoSize = TextAutoSize.StepBased(9.sp, 18.sp))
        Text("${r.year + 1}", color = Red, style = typed(14))
    }
}

/** Steam's own look at the year, next to what the PC recorded. */
@Composable
private fun Replay(r: YearReview) {
    val s = r.replay; val links = LocalUriHandler.current
    if (s?.state == "ready") Numbers(r, s)
    else {
        if (r.asking) LoadingIndicator(Modifier.size(56.dp), color = Folder)
        Text(t("rv_rp_${s?.state ?: "loading"}"), style = MaterialTheme.typography.bodyLarge)
    }
    s?.page?.let { page ->
        Button({ runCatching { links.openUri(page) } }, colors = ButtonDefaults.buttonColors(Folder, Color.White), shapes = ButtonDefaults.shapes()) { Text(t("rv_rp_open")) }
    }
}

@Composable
private fun Numbers(r: YearReview, s: SteamReplay) {
    Column {
        // unlock times come from Steam and count from 1 January, so they are no number of the PC
        listOf(
            Triple("", t("rv_name_value"), "Steam"), Triple("rv_rp_from", r.since?.text() ?: "–", Day(r.year, 1, 1).text()), Triple("rv_rp_hours", span(r.seconds), span(s.seconds)),
            Triple("rv_rp_games", number(r.games), number(s.games)), Triple("rv_rp_ach", "–", s.achievements?.let { number(it) } ?: "–"),
        ).forEachIndexed { i, (label, ours, theirs) ->
            Row(Modifier.fillMaxWidth().padding(vertical = 7.dp), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                Small(if (label.isEmpty()) "" else t(label), Modifier.weight(1.2f))
                for (value in if (r.compare) listOf(ours, theirs) else listOf(theirs))
                    Text(value, Modifier.weight(1f), textAlign = TextAlign.End, fontWeight = if (i == 1) FontWeight.Normal else FontWeight.Bold, style = if (i < 2) MaterialTheme.typography.bodyMedium else MaterialTheme.typography.titleMedium)
            }
            HorizontalDivider(color = Line)
        }
    }
    Entries("rv_rp_streak" to number(s.streak), "rv_rp_sessions" to number(s.sessions), "rv_rp_new" to number(s.fresh))
    if (s.months.isNotEmpty()) { Small(t("rv_rp_months")); Months(s.months, Folder, FolderDark) { number(it / 3600) } }
    if (s.top.isNotEmpty()) { Small(t("rv_rp_top")); Duties(s.top) }
    Small(t("rv_rp_note"))
}
