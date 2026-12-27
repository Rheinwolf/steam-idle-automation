package io.github.rheinwolf.steamidle.remote.watch

import android.content.Context
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.ColorMatrix
import android.graphics.ColorMatrixColorFilter
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.Path
import android.graphics.Rect
import android.graphics.RectF
import android.graphics.Shader
import android.graphics.Typeface
import android.util.LruCache
import coil3.SingletonImageLoader
import coil3.request.ImageRequest
import coil3.request.SuccessResult
import coil3.request.allowHardware
import coil3.toBitmap
import io.github.rheinwolf.steamidle.remote.core.Game
import io.github.rheinwolf.steamidle.remote.ui.hue
import io.github.rheinwolf.steamidle.remote.ui.Pictures
import io.github.rheinwolf.steamidle.remote.ui.initials
import io.github.rheinwolf.steamidle.remote.ui.portrait
import kotlinx.coroutines.withTimeoutOrNull
import kotlin.math.roundToInt

/** The small covers of the widget, drawn by hand because a widget knows no Compose. */
object Covers {
    private const val WIDE = 28; private const val HIGH = 42 // dp, as in widget_row.xml
    private val art = LruCache<Int, Bitmap>(24)

    /** [fill]: the cover is grey and fills with colour from the bottom, as far as the game has come. */
    suspend fun of(context: Context, game: Game, fill: Boolean): Bitmap {
        val dense = context.resources.displayMetrics.density.coerceAtMost(3f)
        val w = (WIDE * dense).roundToInt(); val h = (HIGH * dense).roundToInt()
        val picture = art[game.appid].takeIf { Pictures.on } ?: (steam(context, game.appid, w, h) ?: tile(game, w, h)).also { (b, keep) -> if (keep) art.put(game.appid, b) }.first
        return Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888).apply {
            val c = Canvas(this); val all = Rect(0, 0, w, h)
            c.clipPath(Path().apply { addRoundRect(RectF(all), 5 * dense, 5 * dense, Path.Direction.CW) })
            if (!fill) { c.drawBitmap(picture, null, all, Paint(Paint.FILTER_BITMAP_FLAG)); return@apply }
            c.drawBitmap(picture, null, all, Paint(Paint.FILTER_BITMAP_FLAG).apply { colorFilter = ColorMatrixColorFilter(ColorMatrix().apply { setSaturation(0f) }); alpha = 150 })
            c.clipRect(0f, h * (1 - game.progress), w.toFloat(), h.toFloat())
            c.drawBitmap(picture, null, all, Paint(Paint.FILTER_BITMAP_FLAG))
        }
    }

    /** From the same cache as in the app. A slow network must not hold up the numbers: then the initials stand in until next time. */
    private suspend fun steam(context: Context, appid: Int, w: Int, h: Int): Pair<Bitmap, Boolean>? = withTimeoutOrNull(4000) {
        for (url in portrait(appid)) {
            val got = SingletonImageLoader.get(context).execute(ImageRequest.Builder(context).data(url).size(w * 2, h * 2).allowHardware(false).build())
            if (got is SuccessResult) return@withTimeoutOrNull crop(got.image.toBitmap(), w, h) to true
        }
        null
    }

    private fun crop(b: Bitmap, w: Int, h: Int): Bitmap = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888).apply {
        val scale = maxOf(w.toFloat() / b.width, h.toFloat() / b.height); val across = b.width * scale; val down = b.height * scale
        Canvas(this).drawBitmap(b, null, RectF((w - across) / 2, (h - down) / 2, (w + across) / 2, (h + down) / 2), Paint(Paint.FILTER_BITMAP_FLAG))
    }

    private fun tile(game: Game, w: Int, h: Int): Pair<Bitmap, Boolean> = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888).apply {
        val hue = hue(game.name); val c = Canvas(this)
        c.drawPaint(Paint().apply { shader = LinearGradient(0f, 0f, 0f, h.toFloat(), Color.HSVToColor(floatArrayOf(hue, 0.55f, 0.62f)), Color.HSVToColor(floatArrayOf(hue, 0.65f, 0.3f)), Shader.TileMode.CLAMP) })
        val pen = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.WHITE; textAlign = Paint.Align.CENTER; textSize = w * 0.42f; typeface = Typeface.DEFAULT_BOLD }
        c.drawText(initials(game.name), w / 2f, h / 2f - (pen.ascent() + pen.descent()) / 2, pen)
    } to false
}
