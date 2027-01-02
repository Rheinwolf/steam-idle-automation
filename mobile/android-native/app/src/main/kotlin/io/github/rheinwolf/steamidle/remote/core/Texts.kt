package io.github.rheinwolf.steamidle.remote.core

import android.content.Context
import java.util.Locale

/** A dialect (v3.6.9): its name in itself and the language it belongs to, which fills its gaps. */
data class Dialect(val name: String, val of: String)

/** The texts of mobile/shared/strings, the same files the iPhone app reads. English fills gaps. */
object Texts {
    var locale: Locale = Locale.getDefault(); private set
    /** The language of the texts, e.g. `pt-BR` or `zh-CN`. */
    var language = "en"; private set
    /** Every dialect by its code. The phone does not know them and never suggests one: they have a list of their own in the settings. */
    var dialects = emptyMap<String, Dialect>(); private set
    private var own = emptyMap<String, String>()
    private var parent = emptyMap<String, String>()
    private var english = emptyMap<String, String>()
    private val slot = Regex("%(?:(\\d+)\\$)?([sd%])")

    /** The dialect that was picked in the settings, "" = the language of the phone. */
    fun dialect(context: Context): String = context.getSharedPreferences("texts", Context.MODE_PRIVATE).getString("dialect", "").orEmpty()
    fun speak(context: Context, dialect: String) {
        context.getSharedPreferences("texts", Context.MODE_PRIVATE).edit().putString("dialect", dialect).apply()
        load(context)
    }

    /** Where Portuguese is the one of Portugal. */
    private val portugal = setOf("AO", "CH", "CV", "FR", "GQ", "GW", "LU", "MO", "MZ", "PT", "ST", "TL")

    /** Where Spanish is the one of Latin America. */
    private val latin = setOf("419", "AR", "BO", "BR", "BZ", "CL", "CO", "CR", "CU", "DO", "EC", "GT", "HN", "MX", "NI", "PA", "PE", "PR", "PY", "SV", "US", "UY", "VE")

    /** What the app calls the language of [locale]: some are not the same in every country. */
    fun code(locale: Locale): String = when (locale.language) {
        "pt" -> if (locale.country in portugal) "pt-PT" else "pt-BR"
        "es" -> if (locale.country in latin) "es-419" else "es"
        "in" -> "id" // Android's old name for Indonesian
        "zh" -> if (locale.script == "Hant" || locale.country in setOf("TW", "HK", "MO")) "zh-TW" else "zh-CN"
        else -> locale.language
    }

    fun load(context: Context, locale: Locale = Locale.getDefault(), dialect: String = dialect(context)) {
        fun read(tag: String) = context.assets.open("strings/$tag.tsv").bufferedReader().useLines { lines ->
            lines.mapNotNull { l -> l.split('\t', limit = 2).takeIf { it.size == 2 }?.let { it[0] to it[1] } }.toMap()
        }
        val known = context.assets.list("strings").orEmpty().map { it.removeSuffix(".tsv") }
        val phone = code(locale)
        dialects = if ("dialects.txt" !in known) emptyMap() else context.assets.open("strings/dialects.txt").bufferedReader().useLines { lines ->
            lines.map { it.split('\t') }.filter { it.size == 3 && it[0] in known }.associate { (code, of, name) -> code to Dialect(name, of) }
        }
        val tag = dialects[phone]?.of ?: phone // a phone in a dialect gets the language it belongs to, not English
        val spoken = dialects[dialect]
        english = read("en")
        language = if (spoken != null) dialect else if (tag in known) tag else "en"
        own = if (language == "en") english else read(language)
        parent = if (spoken != null) read(spoken.of) else emptyMap()
        // numbers and dates as in that language: no phone knows how a dialect writes them
        this.locale = if (spoken == null || tag == spoken.of) locale else Locale.forLanguageTag(spoken.of)
    }

    fun get(key: String, args: Array<out Any?>): String {
        var next = 0
        return (own[key] ?: parent[key] ?: english[key] ?: key).replace(slot) { m ->
            if (m.groupValues[2] == "%") return@replace "%"
            val i = m.groupValues[1].toIntOrNull()?.minus(1) ?: next++
            args.getOrNull(i)?.toString() ?: m.value
        }
    }
}

fun t(key: String, vararg args: Any?): String = Texts.get(key, args)

private val rightToLeft = setOf("ar", "fa", "ur", "he", "iw")

/** Is the language written from right to left? */
val Texts.mirrored: Boolean get() = locale.language in rightToLeft

/** Keeps "2 d 3 h" in its order inside Arabic, Persian and Urdu, where it reads "d 3 h 2" otherwise. */
fun String.whole(): String =
    if (isEmpty() || !Texts.mirrored) this else "\u2066$this\u2069"
