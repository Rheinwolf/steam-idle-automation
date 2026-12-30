package io.github.rheinwolf.steamidle.remote.core

import android.content.Context
import java.util.Locale

/** The texts of mobile/shared/strings, the same files the iPhone app reads. English fills gaps. */
object Texts {
    var locale: Locale = Locale.getDefault(); private set
    /** The language of the texts, e.g. `pt-BR` or `zh-CN`. */
    var language = "en"; private set
    private var own = emptyMap<String, String>()
    private var english = emptyMap<String, String>()
    private val slot = Regex("%(?:(\\d+)\\$)?([sd%])")

    fun load(context: Context, locale: Locale = Locale.getDefault()) {
        this.locale = locale
        fun read(tag: String) = context.assets.open("strings/$tag.tsv").bufferedReader().useLines { lines ->
            lines.mapNotNull { l -> l.split('\t', limit = 2).takeIf { it.size == 2 }?.let { it[0] to it[1] } }.toMap()
        }
        val known = context.assets.list("strings").orEmpty().map { it.removeSuffix(".tsv") }
        val tag = when (locale.language) {
            "pt" -> "pt-BR"
            "in" -> "id" // Android's old name for Indonesian
            "zh" -> if (locale.script == "Hant" || locale.country in setOf("TW", "HK", "MO")) "zh-TW" else "zh-CN"
            else -> locale.language
        }
        english = read("en")
        language = if (tag in known) tag else "en"
        own = if (language == "en") english else read(language)
    }

    fun get(key: String, args: Array<out Any?>): String {
        var next = 0
        return (own[key] ?: english[key] ?: key).replace(slot) { m ->
            if (m.groupValues[2] == "%") return@replace "%"
            val i = m.groupValues[1].toIntOrNull()?.minus(1) ?: next++
            args.getOrNull(i)?.toString() ?: m.value
        }
    }
}

fun t(key: String, vararg args: Any?): String = Texts.get(key, args)
