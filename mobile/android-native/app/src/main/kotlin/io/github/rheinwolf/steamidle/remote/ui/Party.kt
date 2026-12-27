@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import android.content.ClipData
import android.content.Context
import android.content.Intent
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.RectF
import android.graphics.Shader
import android.graphics.Typeface
import android.text.Layout
import android.text.StaticLayout
import android.text.TextPaint
import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ButtonGroupDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.ListItemDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.RadioButton
import androidx.compose.material3.SegmentedListItem
import androidx.compose.material3.Text
import androidx.compose.material3.ToggleButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.drawscope.rotate
import androidx.compose.ui.graphics.luminance
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.role
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.unit.dp
import androidx.core.content.FileProvider
import androidx.core.graphics.createBitmap
import androidx.core.graphics.withSave
import androidx.core.graphics.withTranslation
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Party
import io.github.rheinwolf.steamidle.remote.core.Reached
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import java.io.File
import java.util.Random

private val colours = intArrayOf(0xFF3DDC84.toInt(), 0xFF4AA8FF.toInt(), 0xFFFFC83D.toInt(), 0xFFFF6B81.toInt(), 0xFFB18CFF.toInt())
private const val FALL = 4200
private val side = Modifier.padding(horizontal = 16.dp)

fun goalText(g: Reached) = listOf(g.name, "${number(g.hours.toLong())} h").filter { it.isNotEmpty() }.joinToString(" · ")
fun reachedLine(g: Reached) = if (g.at > 0) t("pty_line", goalText(g), day(g.at)) else t("pty_line_old", goalText(g))
fun daysText(g: Reached) = if (g.tenths == 10L) t("pty_day") else
    t("pty_days", if (g.tenths % 10 == 0L) number(g.tenths / 10) else String.format(Texts.locale, "%,.1f", g.tenths / 10.0))

/** Everything that is written on the picture; "" = left out. */
class PartyWords(p: Party, g: Reached) {
    val head = t("pty_pic_total") + if (g.view == "all") "" else " · " + t("d_rank_${g.view}")
    val name = g.name
    val number = "${number(g.hours.toLong())} h"
    val days = if (p.days) t("pty_pic_days", daysText(g)) else ""
    val joke = if (p.humor) t("pty_joke_${g.joke}") else ""
    val facts = listOf(if (p.date && g.at > 0) day(g.at) else "", if (p.games && g.games > 0) t("pty_pic_games", number(g.games)) else "").filter { it.isNotEmpty() }.joinToString(" · ")
    val who = p.name
    val spoken get() = listOf(head, name, number, days, joke, facts, who).filter { it.isNotEmpty() }.joinToString(". ")
}

/** The picture to share, drawn on the phone. The same layout as in the PC program. */
fun partyPicture(what: PartyWords, form: Party.Form, dark: Boolean): Bitmap {
    val w = form.wide.toFloat(); val h = form.high.toFloat(); val unit = minOf(w, h) / 100; val mid = h / 2
    val ink = if (dark) 0xFFFFFFFF.toInt() else 0xFF12161D.toInt(); val muted = if (dark) 0xFF9AA4B2.toInt() else 0xFF5D6878.toInt(); val line = if (dark) 0xFF3DDC84.toInt() else 0xFF0B7A3B.toInt()
    val image = createBitmap(form.wide, form.high); val canvas = Canvas(image)
    val ground = if (dark) intArrayOf(0xFF1B2029.toInt(), 0xFF101319.toInt()) else intArrayOf(0xFFFFFFFF.toInt(), 0xFFEEF2F7.toInt())
    canvas.drawRect(0f, 0f, w, h, Paint().apply { shader = LinearGradient(0f, 0f, 0f, h, ground[0], ground[1], Shader.TileMode.CLAMP) })
    val dice = Random(20_000); val brush = Paint(Paint.ANTI_ALIAS_FLAG)
    repeat(46) { // only along the upper and the lower edge, the number stays alone
        val near = dice.nextFloat().let { it * it * 0.17f }
        val x = (0.02f + 0.96f * dice.nextFloat()) * w; val y = (if (dice.nextFloat() < 0.62f) near else 1 - near * 0.6f) * h
        val size = (0.8f + 0.7f * dice.nextFloat()) * unit
        brush.color = colours[dice.nextInt(colours.size)]; brush.alpha = 190
        canvas.withSave { translate(x, y); rotate(dice.nextFloat() * 360); drawRoundRect(RectF(-size / 2, -size / 4, size / 2, size / 4), size / 8, size / 8, brush) }
    }
    /** One centred text, made smaller until it fits; long sentences may take two lines. */
    fun write(text: String, top: Float, high: Float, size: Float, color: Int, bold: Boolean = false, italic: Boolean = false) {
        if (text.isEmpty()) return
        val wide = (w * 0.84f).toInt()
        val pen = TextPaint(Paint.ANTI_ALIAS_FLAG).apply { this.color = color; typeface = Typeface.create(Typeface.DEFAULT, if (bold) Typeface.BOLD else if (italic) Typeface.ITALIC else Typeface.NORMAL) }
        var pixels = size * unit; var block: StaticLayout
        do {
            pen.textSize = pixels
            block = StaticLayout.Builder.obtain(text, 0, text.length, pen, wide).setAlignment(Layout.Alignment.ALIGN_CENTER).setIncludePad(false).build()
            val fits = block.height <= high * unit + 1 && text.split(' ').all { pen.measureText(it) <= wide }
            pixels *= 0.94f
        } while (!fits && pixels > 12)
        canvas.withTranslation(w * 0.08f, top + (high * unit - block.height) / 2) { block.draw(this) }
    }
    write(what.head, mid - 31 * unit, 6f, 4f, muted)
    write(what.name, mid - 25 * unit, 8f, 5.4f, line, bold = true)
    write(what.number, mid - 17 * unit, 25f, 21f, ink, bold = true)
    brush.color = line
    canvas.drawRoundRect(RectF(w / 2 - 22 * unit, mid + 8.6f * unit, w / 2 + 22 * unit, mid + 9.4f * unit), 0.4f * unit, 0.4f * unit, brush)
    var top = 12f
    if (what.days.isNotEmpty()) { write(what.days, mid + top * unit, 7f, 5.2f, ink); top += 7.6f }
    if (what.joke.isNotEmpty()) { write(what.joke, mid + top * unit, 9f, 3.5f, muted, italic = true); top += 9.6f }
    write(what.facts, mid + top * unit, 6f, 3.3f, muted)
    write(what.who, h - 14.5f * unit, 6f, 4f, ink, bold = true)
    write("Steam Idle Automation", h - 8 * unit, 4f, 2.4f, muted)
    return image
}

/** Hands the picture to the app the person picks. Only the newest one stays in the cache. */
private suspend fun share(context: Context, image: Bitmap, name: String, text: String) {
    val uri = withContext(Dispatchers.IO) {
        val folder = File(context.cacheDir, "shared").apply { deleteRecursively(); mkdirs() }
        val file = File(folder, name).apply { outputStream().use { image.compress(Bitmap.CompressFormat.PNG, 100, it) } }
        FileProvider.getUriForFile(context, "${context.packageName}.files", file)
    }
    val send = Intent(Intent.ACTION_SEND).setType("image/png").putExtra(Intent.EXTRA_STREAM, uri).putExtra(Intent.EXTRA_TEXT, text).addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)
    send.clipData = ClipData.newRawUri(null, uri) // the share sheet shows the picture itself
    context.startActivity(Intent.createChooser(send, null))
}

@Composable
fun PartyPage(m: AppModel, padding: PaddingValues) {
    val party = m.party; val c = MaterialTheme.colorScheme; val context = LocalContext.current; val scope = rememberCoroutineScope()
    var picked by rememberSaveable { mutableStateOf(0.0) }
    var form by rememberSaveable { mutableStateOf("") }
    val fall = remember { Animatable(0f) }
    var fallen by rememberSaveable { mutableStateOf(false) }
    LaunchedEffect(party?.newest) {
        if (party == null) return@LaunchedEffect
        m.sawParty()
        if (party.animate && !fallen) fall.animateTo(1f, tween(FALL, easing = LinearEasing)) // stands still when the phone has animations off
        fallen = true
    }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        if (party == null) {
            item { OldPc(m) }
            if (m.details != null) item { Block("", side) { Note(t("pty_none")) } }
            return@LazyColumn
        }
        val goal = party.reached.firstOrNull { it.hours == picked } ?: party.newest ?: return@LazyColumn
        val shape = Party.Form.entries.firstOrNull { it.name == form } ?: party.form
        item {
            val dark = when (party.look) { "dark" -> true; "light" -> false; else -> c.surface.luminance() < 0.5f }
            val words = remember(party, goal, Texts.language) { PartyWords(party, goal) }
            val image = remember(words, shape, dark) { partyPicture(words, shape, dark) }
            Column(side.fillMaxWidth(), Arrangement.spacedBy(12.dp), Alignment.CenterHorizontally) {
                Box(Modifier.heightIn(max = 460.dp).aspectRatio(shape.wide.toFloat() / shape.high).clip(MaterialTheme.shapes.extraLarge)) {
                    Image(image.asImageBitmap(), words.spoken, Modifier.fillMaxSize())
                    if (fall.isRunning) Confetti({ fall.value }, Modifier.matchParentSize())
                }
                Row(Modifier.fillMaxWidth(), Arrangement.spacedBy(ButtonGroupDefaults.ConnectedSpaceBetween)) {
                    val all = Party.Form.entries
                    all.forEachIndexed { i, x ->
                        ToggleButton(
                            checked = x == shape, onCheckedChange = { form = x.name }, modifier = Modifier.weight(1f).semantics { role = Role.RadioButton },
                            shapes = when (i) {
                                0 -> ButtonGroupDefaults.connectedLeadingButtonShapes()
                                all.lastIndex -> ButtonGroupDefaults.connectedTrailingButtonShapes()
                                else -> ButtonGroupDefaults.connectedMiddleButtonShapes()
                            },
                        ) { Text(t("pty_form_${x.name.lowercase()}"), maxLines = 1) }
                    }
                }
                Button({ scope.launch { share(context, image, "steam-${goal.hours.toLong()}-h.png", t("pty_title", goalText(goal))) } }, shapes = ButtonDefaults.shapes()) {
                    Sym(R.drawable.ic_send, Modifier.heightIn(max = ButtonDefaults.IconSize)); Text("  " + t("pty_share"))
                }
            }
        }
        if (party.reached.size > 1) item {
            Column(side, Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
                party.reached.forEachIndexed { i, x ->
                    SegmentedListItem(
                        selected = x == goal, onClick = { picked = x.hours }, shapes = ListItemDefaults.segmentedShapes(i, party.reached.size),
                        colors = ListItemDefaults.segmentedColors(containerColor = c.surfaceContainerHigh), leadingContent = { RadioButton(x == goal, null) },
                    ) { Text(reachedLine(x)) }
                }
            }
        }
        item { Column(side.fillMaxWidth(), horizontalAlignment = Alignment.CenterHorizontally) { Note(t("pty_hint")) } }
    }
}

/** Falls once over the picture. It belongs to the page, not to the picture. */
@Composable
private fun Confetti(now: () -> Float, modifier: Modifier) = Canvas(modifier) {
    val at = now(); val dice = Random(7); val unit = maxOf(5.dp.toPx(), size.height / 90)
    repeat(90) {
        val x = dice.nextFloat(); val late = dice.nextFloat() * 0.35f; val fast = 1.1f + 0.6f * dice.nextFloat(); val sway = -0.05f + 0.1f * dice.nextFloat()
        val color = Color(colours[dice.nextInt(colours.size)]); val wide = (0.8f + 0.7f * dice.nextFloat()) * unit; val tilt = dice.nextFloat() * 360
        val y = (at - late) * fast * 1.15f - 0.05f; val middle = Offset((x + sway * y) * size.width, y * size.height)
        rotate(tilt + at * 18_000 * sway, middle) {
            drawRoundRect(color, middle - Offset(wide / 2, wide / 4), Size(wide, wide / 2), CornerRadius(wide / 8), alpha = if (at < 0.8f) 1f else ((1 - at) * 5).coerceIn(0f, 1f))
        }
    }
}
