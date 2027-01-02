package io.github.rheinwolf.steamidle.remote.core

import android.content.Context
import android.os.Build
import android.provider.Settings
import java.text.BreakIterator
import java.util.concurrent.TimeUnit
import kotlin.concurrent.thread

/**
 * How this phone introduces itself (v2.8.7): the model as it is sold ("Galaxy S24 Ultra", not "SM-S928B"), the name from
 * Android's settings or one of the user's own. Android only tells the number; assets/phones.txt knows the rest (packaging/gen_phone_models.py).
 */
object ThisPhone {
    const val LIMIT = 40
    /** where the name comes from; the first one is the recommended one */
    val ways = listOf("model", "system", "own")

    private var app: Context? = null
    @Volatile private var way = ways.first()
    @Volatile private var own = ""
    @Volatile private var maker = false

    fun load(context: Context) {
        app = context.applicationContext
        thread(name = "model") { model } // reading the list must not hold up the first page
    }

    fun use(p: Prefs) { way = p.nameFrom; own = p.nameOwn; maker = p.nameMaker }

    val name: String get() = of(way, own, system, shown)
    /** the model, with its maker in front if the user wants that */
    val shown: String get() = if (maker) full else model
    val full: String get() = withMaker(model, Build.MANUFACTURER.orEmpty())
    val model: String by lazy { model(Build.MODEL.orEmpty(), Build.DEVICE.orEmpty()) }

    /** The name in Android's settings, '' = none. */
    val system: String get() = app?.takeIf { Build.VERSION.SDK_INT >= 25 }
        ?.let { runCatching { Settings.Global.getString(it.contentResolver, Settings.Global.DEVICE_NAME) }.getOrNull() }?.let(::clean).orEmpty()

    fun of(way: String, own: String, system: String, model: String) = when (way) {
        "own" -> own.ifEmpty { model }
        "system" -> system.ifEmpty { model }
        else -> model
    }

    /** "Google Pixel 8". Some makers write themselves like "samsung" or "HUAWEI", some models already begin with theirs ("OnePlus 12"). */
    fun withMaker(model: String, manufacturer: String): String {
        val plain = manufacturer.trim().replace(Regex("(?i)( mobile| mobility)? limited$| global$"), "")
        val maker = when (plain.lowercase()) {
            "", "unknown" -> return model
            "lge" -> "LG"
            "sony ericsson" -> "Sony"
            else -> if (plain == plain.lowercase() || plain.length > 4 && plain == plain.uppercase()) plain.lowercase().replaceFirstChar { it.uppercase() } else plain
        }
        val own = model.startsWith(maker, true) || model.startsWith("Nokia", true) // Nokia's phones came from HMD
        return if (own) model else clean("$maker $model")
    }

    fun clean(text: String) = text.map { if (it.isISOControl()) ' ' else it }.joinToString("").trim().short(LIMIT).trim()

    fun model(number: String, device: String): String {
        val listed = runCatching { app?.assets?.open("phones.txt")?.bufferedReader()?.useLines { find(it, number, device) } }.getOrNull()
        return clean(listed ?: sold.firstNotNullOfOrNull(::property) ?: number).ifEmpty { "Android" }
    }

    /** A line is a name and its numbers. A number that several phones share has Android's code name behind it. */
    fun find(lines: Sequence<String>, number: String, device: String): String? {
        val both = "$number/$device"
        return lines.firstOrNull { l -> number in l && l.split('\t').drop(1).any { it == number || it == both } }?.substringBefore('\t')
    }

    /** Where makers write the name of a phone that is newer than the list: Xiaomi, Oppo and OnePlus, Vivo, Huawei and Honor. */
    private val sold = listOf("ro.product.marketname", "ro.vendor.oplus.market.name", "ro.vivo.market.name", "ro.config.marketing_name")
    private fun property(key: String): String? = runCatching {
        val p = ProcessBuilder("getprop", key).start()
        if (Build.VERSION.SDK_INT >= 26 && !p.waitFor(1, TimeUnit.SECONDS)) { p.destroy(); return null }
        p.inputStream.bufferedReader().use { it.readText() }.trim().ifEmpty { null }
    }.getOrNull()
}

/** At most [limit] long, and never with half an emoji at the end: one family is eleven characters to Kotlin. */
fun String.short(limit: Int): String {
    if (length <= limit) return this
    val signs = BreakIterator.getCharacterInstance().also { it.setText(this) }
    return substring(0, if (signs.isBoundary(limit)) limit else signs.preceding(limit).coerceAtLeast(0))
}

/** The first thing the eye reads as one sign, a whole emoji too. */
fun String.firstSign(): String = if (isEmpty()) "" else substring(0, BreakIterator.getCharacterInstance().also { it.setText(this) }.next())
