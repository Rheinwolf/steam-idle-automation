@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.annotation.DrawableRes
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.text.TextAutoSize
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.Icon
import androidx.compose.material3.LocalContentColor
import androidx.compose.material3.LocalTextStyle
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.toShape
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.drawWithContent
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Rect
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.ColorFilter
import androidx.compose.ui.graphics.ColorMatrix
import androidx.compose.ui.graphics.drawscope.clipRect
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.layout.Layout
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Constraints
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.graphics.shapes.RoundedPolygon
import coil3.compose.AsyncImage
import io.github.rheinwolf.steamidle.remote.core.Demo
import io.github.rheinwolf.steamidle.remote.core.Game
import io.github.rheinwolf.steamidle.remote.core.Rank
import io.github.rheinwolf.steamidle.remote.core.RankDigits
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.firstSign
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.core.whole
import java.text.DateFormat
import java.text.DecimalFormatSymbols
import java.text.NumberFormat
import java.util.Currency
import java.util.Date
import kotlin.math.ceil
import kotlin.random.Random

@Composable
fun Sym(@DrawableRes id: Int, modifier: Modifier = Modifier, label: String? = null, tint: Color = LocalContentColor.current) =
    Icon(painterResource(id), label, modifier, tint)

/** An icon on one of Google's own shapes. */
@Composable
fun Badge(@DrawableRes icon: Int, shape: RoundedPolygon, color: Color, on: Color, size: Dp = 44.dp) =
    Box(Modifier.size(size).clip(shape.toShape()).background(color), Alignment.Center) { Sym(icon, Modifier.size(size * 0.55f), tint = on) }

/** Off ([io.github.rheinwolf.steamidle.remote.core.Prefs.covers]): nothing is asked of Steam's picture server, every game shows its initials. */
object Pictures { var on by mutableStateOf(true) }

private fun pictures(appid: Int, vararg files: String) = if (!Pictures.on || Demo.isDemo(appid)) emptyList() else files.map { "https://cdn.cloudflare.steamstatic.com/steam/apps/$appid/$it" }
fun portrait(appid: Int) = pictures(appid, "library_600x900.jpg", "header.jpg")
fun wide(appid: Int) = pictures(appid, "library_hero.jpg", "header.jpg")
fun small(appid: Int) = pictures(appid, "header.jpg", "capsule_184x69.jpg")

/** A picture from Steam; when it is missing the next one, at last the name. The invented games of the demo have none: their initials on a colour of their own. */
@Composable
fun Art(urls: List<String>, name: String, modifier: Modifier = Modifier, filter: ColorFilter? = null, seed: String = name) {
    if (urls.isEmpty()) return Tile(seed, name, modifier, filter != null)
    var at by remember(urls) { mutableIntStateOf(0) }
    Box(modifier.background(MaterialTheme.colorScheme.surfaceContainerHighest), Alignment.Center) {
        if (at < urls.size) {
            AsyncImage(urls[at], null, Modifier.fillMaxSize(), contentScale = ContentScale.Crop, colorFilter = filter, onError = { at++ })
        } else {
            Text(name, Modifier.padding(6.dp), style = MaterialTheme.typography.labelMedium, textAlign = TextAlign.Center, maxLines = 3, overflow = TextOverflow.Ellipsis)
        }
    }
}

/** Every name has a colour of its own, always the same. */
fun hue(seed: String): Float = seed.fold(0) { sum, c -> (sum * 31 + c.code) and 0xFFFF } % 360f
fun initials(name: String) = name.split(' ').filter { it.isNotEmpty() }.take(2).joinToString("") { it.firstSign() }.uppercase()

@Composable
private fun Tile(seed: String, name: String, modifier: Modifier, grey: Boolean) {
    val hue = remember(seed) { hue(seed) }
    val rich = if (grey) 0f else 1f
    Box(modifier.background(Brush.verticalGradient(listOf(Color.hsv(hue, 0.55f * rich, 0.62f), Color.hsv(hue, 0.65f * rich, 0.3f)))), Alignment.Center) {
        Text(initials(name), color = Color.White, style = MaterialTheme.typography.titleLarge)
    }
}

private val grey = ColorFilter.colorMatrix(ColorMatrix().apply { setToSaturation(0f) })

/** The cover fills with colour from the bottom, as far as the game has come. */
@Composable
fun FillCover(game: Game, modifier: Modifier = Modifier) {
    val fill by animateFloatAsState(game.progress, MaterialTheme.motionScheme.slowSpatialSpec(), label = "fill")
    val line = MaterialTheme.colorScheme.primary
    val urls = remember(game.appid) { portrait(game.appid) }
    Box(modifier) {
        Art(urls, game.name, Modifier.fillMaxSize(), grey)
        Box(Modifier.fillMaxSize().background(Color.Black.copy(alpha = 0.25f)))
        Art(urls, game.name, Modifier.fillMaxSize().drawWithContent {
            val y = size.height * (1 - fill)
            clipRect(top = y) { this@drawWithContent.drawContent() }
            if (fill > 0f && fill < 1f) drawLine(line, Offset(0f, y), Offset(size.width, y), 3.dp.toPx())
        })
    }
}

/** A tonal card with a title. */
@Composable
fun Block(title: String, modifier: Modifier = Modifier, trailing: String = "", content: @Composable ColumnScope.() -> Unit) =
    Surface(modifier.fillMaxWidth(), MaterialTheme.shapes.extraLarge, MaterialTheme.colorScheme.surfaceContainer) {
        Column(Modifier.padding(20.dp), Arrangement.spacedBy(12.dp)) {
            if (title.isNotEmpty()) Beside({ Text(title, style = MaterialTheme.typography.titleLarge) }) {
                Text(trailing, style = MaterialTheme.typography.titleMedium, color = MaterialTheme.colorScheme.primary)
            }
            content()
        }
    }

/** One line: what it is on the left, the value on the right. */
@Composable
fun Fact(label: String, value: String, color: Color = Color.Unspecified) =
    Beside({ Text(label, color = LocalContentColor.current.copy(alpha = 0.78f), style = MaterialTheme.typography.bodyLarge) }) {
        Text(value, color = color, style = MaterialTheme.typography.titleMedium)
    }

/**
 * A [label] at the start and its [value] at the end. A long value goes below the label: side by side it would take all the
 * room and leave the label one letter per line (v2.9.3).
 */
@Composable
fun Beside(label: @Composable () -> Unit, modifier: Modifier = Modifier, value: @Composable () -> Unit) =
    Layout(listOf(label, value), modifier.fillMaxWidth()) { (labels, values), limits ->
        val first = labels.single(); val second = values.single(); val room = limits.maxWidth; val loose = limits.copy(minWidth = 0, minHeight = 0)
        val gap = 12.dp.roundToPx(); val wide = second.maxIntrinsicWidth(Constraints.Infinity)
        val tight = wide > room * 0.45f || first.minIntrinsicWidth(Constraints.Infinity) + gap + wide > room // its longest word
        if (tight && first.maxIntrinsicWidth(Constraints.Infinity) + gap + wide > room) {
            val a = first.measure(loose); val b = second.measure(loose)
            layout(room, a.height + b.height) { a.placeRelative(0, 0); b.placeRelative(0, a.height) }
        } else {
            val b = second.measure(loose); val a = first.measure(loose.copy(maxWidth = (room - gap - b.width).coerceAtLeast(0)))
            val high = maxOf(a.height, b.height, limits.minHeight)
            layout(room, high) { a.placeRelative(0, (high - a.height) / 2); b.placeRelative(room - b.width, (high - b.height) / 2) }
        }
    }

/** How many games have how many hours, as bars. */
@Composable
fun Bars(counts: List<Int>, modifier: Modifier, color: Color, first: Color) {
    val most = (counts.maxOrNull() ?: 1).coerceAtLeast(1)
    Row(modifier, Arrangement.spacedBy(5.dp), Alignment.Bottom) {
        counts.forEachIndexed { i, n ->
            Box(Modifier.weight(1f).fillMaxHeight((n.toFloat() / most).coerceAtLeast(0.06f)).clip(MaterialTheme.shapes.small).background(if (i == 0) first else color))
        }
    }
}

fun stateLabel(s: String) = when (s) {
    "running", "queued", "done", "excluded", "waiting", "claiming", "cooldown", "claimed", "skipped" -> t("st_$s")
    else -> s
}

fun waitText(reason: String): String = when (reason) {
    "" -> ""
    "own_play" -> t("d_wait_own")
    "other_device" -> t("d_wait_device")
    "schedule" -> t("d_wait_schedule")
    "steam" -> t("d_wait_steam")
    "cards" -> t("cards_paused")
    "downloads" -> t("dn_wait")
    else -> t("state_standby")
}

fun number(v: Number): String = NumberFormat.getIntegerInstance(Texts.locale).format(v)
fun hours(h: Double): String = if (h >= 100) number(h) else String.format(Texts.locale, "%.1f", h)
/** The hours that count live, with the decimals chosen on the PC. */
fun exactHours(h: Double, decimals: Int = 2): String = String.format(Texts.locale, "%,.${decimals}f h", h).whole()
/** The big number of this very moment and the line below it for everything finer than a second. */
fun exactTotal(r: Rank, read: Long, now: Long): Pair<String, String> {
    if (r.decimals <= RankDigits.PLAIN) return exactHours(r.live(read, now), r.decimals) to ""
    val ns = r.exact(read, now)
    if (!r.split) return "${number(ns / RankDigits.HOUR)}${DecimalFormatSymbols.getInstance(Texts.locale).decimalSeparator}${RankDigits.fraction(ns, r.decimals)} h" to ""
    val s = RankDigits.split(ns, r.decimals) { if (r.running > 0) Random.nextInt(1000) else 0 }
    return "${number(s.hours)} h · ${s.clock}" to s.small
}
/** "3 days", or hours and minutes when it is less than one. */
fun span(days: Double): String = if (days >= 1) t("d_days_n", number(ceil(days).toLong())) else (days * 1440).toInt().let { m -> if (m >= 60) "${m / 60} h ${m % 60} min".whole() else "$m min" }
/** How long something lasted, in seconds: "41 s", "13 min", "2 h 5 min". */
fun lasted(seconds: Long): String = when {
    seconds < 60 -> "$seconds s"
    seconds < 3600 -> "${seconds / 60} min"
    seconds < 86400 -> "${seconds / 3600} h ${seconds / 60 % 60} min".whole()
    else -> t("d_days_n", seconds / 86400) + " ${seconds / 3600 % 24} h"
}
/** Minutes as "26 h 6 min", never in days: such numbers are compared with each other. */
fun hoursMinutes(minutes: Int): String = if (minutes < 60) "$minutes min" else "${number(minutes / 60)} h ${minutes % 60} min".whole()
/** Today only the time. */
fun recent(unix: Long): String = if (day(unix) == day(System.currentTimeMillis() / 1000)) clock(unix) else moment(unix)
/** A time the PC names in seconds, as the phone writes dates. */
fun moment(unix: Long): String = DateFormat.getDateTimeInstance(DateFormat.SHORT, DateFormat.SHORT, Texts.locale).format(Date(unix * 1000))
fun clock(unix: Long): String = DateFormat.getTimeInstance(DateFormat.SHORT, Texts.locale).format(Date(unix * 1000))
fun day(unix: Long): String = DateFormat.getDateInstance(DateFormat.MEDIUM, Texts.locale).format(Date(unix * 1000))
fun percent(p: Float) = "${Math.round(p * 100)} %"
/** A number without zeros at the end: "60", "0,373". */
fun upTo(v: Double, digits: Int): String = NumberFormat.getNumberInstance(Texts.locale).apply { maximumFractionDigits = digits }.format(v)
fun money(v: Double, currency: String): String =
    NumberFormat.getCurrencyInstance(Texts.locale).apply { runCatching { this.currency = Currency.getInstance(currency) } }.format(v)

/** hours, and minutes below one hour */
fun shortTime(h: Double): String = if (h < 1) t("minutes_n", Math.round(h * 60).toInt()) else t("hours", hours(h))
/** played time and goal; with a goal below one hour in minutes */
fun hoursOf(h: Double, goal: Double): String = if (goal < 1) "${shortTime(h)} / ${shortTime(goal)}" else t("hours_of", hours(h), hours(goal))

/** state, hours and achievements of a game in one line */
fun gameLine(g: Game): String = listOfNotNull(
    stateLabel(g.state).ifEmpty { null },
    g.hours?.let { h -> if ((g.targetHours ?: 0.0) > 0) hoursOf(h, g.targetHours!!) else t("hours", hours(h)) },
    if (g.achTotal > 0) t("ach_of", g.achUnlocked, g.achTotal) else null,
    g.detail.ifEmpty { null },
).joinToString(" · ")

/** The word on a button or a tab: with very large writing it gets a little smaller, before it would be cut off. */
@Composable
fun OneLine(text: String, style: TextStyle = LocalTextStyle.current) =
    Text(text, style = style, maxLines = 1, overflow = TextOverflow.Ellipsis, autoSize = TextAutoSize.StepBased(style.fontSize * 0.5f, style.fontSize, 0.5.sp))
