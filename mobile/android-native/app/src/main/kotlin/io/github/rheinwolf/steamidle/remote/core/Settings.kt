package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONArray
import org.json.JSONObject

/**
 * The settings of the program on the PC (v2.9.8). The PC describes every option in the language of this phone, with its limits and its
 * recommendation; this app only draws them. So an option that is new on the PC appears here without an update.
 */
data class Option(
    val key: String, val kind: String, val name: String, val hint: String,
    /** Why it cannot be changed from here: "pc", "admin", "look" or "long"; empty when it can. */
    val lock: String,
    /** false: another option makes this one do nothing right now. */
    val on: Boolean,
    /** As the PC sent it: Boolean, Number, String or a list of them. */
    val value: Any?, val default: Any?, val defaultText: String,
    val low: Double, val high: Double, val digits: Int,
    val choices: List<Pair<Any, String>>,
    /** Of something secret, only this ever arrives: is there one? */
    val stored: Boolean, val warn: Boolean,
    /** v3.1.6: builds the running list anew, so it waits here until "Save" is pressed. */
    val save: Boolean = false,
    /** v3.1.7: a button that moves, adds or removes a block of Playtime ("up", "down", "add", "drop", "gone"): it only puts [value] into the drafts. */
    val step: String = "",
) {
    constructor(j: JSONObject) : this(
        j.text("key"), j.text("kind"), j.text("name").ifEmpty { j.text("text") }, if (j.text("kind") == "pc") j.text("text") else j.text("hint"), j.text("lock"), j.optBoolean("on", true),
        plain(j.opt("value")), plain(j.opt("default")), j.text("default_text"), j.num("low") ?: 0.0, j.num("high") ?: 0.0, j.optInt("digits"),
        j.list("choices").mapNotNull { c -> c.opt("v")?.let { it to c.text("text") } }, j.optBoolean("set"), j.optBoolean("warn"), j.optBoolean("save"),
        if (j.text("kind") == "action") j.text("step") else "", // of a number, "step" is how far one press goes
    )

    /** Can this app draw it so that it can be changed? A kind that a later PC invents can only be looked at. */
    val open get() = lock.isEmpty() && on && kind in KINDS
    /** Not a setting: a button of the PC's window ("action", v3.1.5), or what of the page exists only there ("pc"). */
    val button get() = kind == "action"
    val recommended get() = kind !in WITHOUT_DEFAULT && same(value, default)
    val several get() = value as? List<*> ?: emptyList<Any>()
    val text get() = value as? String ?: ""

    /** The number that somebody typed, null when it does not fit. A comma and a point both count as the decimal sign, so a whole number has neither. */
    fun read(typed: String): Number? {
        val v: Number = typed.trim().map { c -> if (c.isDigit()) Character.digit(c, 10).digitToChar() else c }.joinToString("") // ٣ is a 3 as well
            .let { if (digits > 0) it.replace(',', '.').replace('٫', '.').toDoubleOrNull() else it.toLongOrNull() } ?: return null
        return v.takeIf { it.toDouble() in low..high }
    }

    companion object {
        /**
         * What waits for "Save" once [key] is changed as well. Who picks another new plan starts from its beginning: what was changed in
         * the new plan before it belongs to a plan that never came to be.
         */
        fun waiting(now: Map<String, Any>, key: String, value: Any): Map<String, Any> =
            (if (key == "plan_active" && now[key].toString().startsWith("new:")) now.filterKeys { !it.startsWith("plan.") } else now) + (key to value)

        private val KINDS = setOf("switch", "number", "choice", "multi", "text", "ids", "words")
        private val WITHOUT_DEFAULT = setOf("text", "ids", "words", "secret", "note")

        private fun plain(v: Any?): Any? = when (v) { JSONObject.NULL -> null; is JSONArray -> (0 until v.length()).map { v.opt(it) }; else -> v }

        /** 4 and 4.0 are the same number, but `true` is not 1. */
        fun same(a: Any?, b: Any?): Boolean = when {
            a is Number && b is Number -> a.toDouble() == b.toDouble()
            a is List<*> && b is List<*> -> a.size == b.size && a.indices.all { same(a[it], b[it]) }
            else -> a == b
        }
    }
}

class OptionSection(val title: String, val hint: String, val advanced: Boolean, val options: List<Option>) {
    constructor(j: JSONObject) : this(j.text("title"), j.text("hint"), j.optBoolean("advanced"), j.list("items").map(::Option))
}

/** One page of the settings. [more]: the window on the PC has tables, sign-ins or buttons there as well. */
class OptionPage(val key: String, val title: String, val hint: String, val change: Boolean, val sections: List<OptionSection>, val more: Boolean) {
    constructor(j: JSONObject) : this(j.text("key"), j.text("title"), j.text("hint"), j.optBoolean("change"), j.list("sections").map(::OptionSection), j.optBoolean("rest"))
}

/** The menu: areas with their pages, and how many pages only admin phones see. */
class OptionMenu(val change: Boolean, val hidden: Int, val areas: List<Pair<String, List<Pair<String, String>>>>) {
    constructor(j: JSONObject) : this(j.optBoolean("change"), j.optInt("hidden"), j.list("areas").map { a -> a.text("title") to a.list("groups").map { it.text("key") to it.text("title") } })
}

/** What a search found, page by page. */
class OptionHits(val pages: List<Triple<String, String, List<Option>>>, val more: Boolean) {
    constructor(j: JSONObject) : this(j.list("found").map { Triple(it.text("key"), it.text("title"), it.list("items").map(::Option)) }, j.optBoolean("more"))

    /** The same hits with the values of a page that has just changed. */
    fun with(page: OptionPage): OptionHits {
        val now = page.sections.flatMap { it.options }.filter { it.key.isNotEmpty() }.associateBy { it.key }
        return OptionHits(pages.map { (key, title, all) -> Triple(key, title, if (key == page.key) all.map { now[it.key] ?: it } else all) }, more)
    }
}

/** The PC has changed it ([page] is how it looks now), or asks first ([ask]). [open]: which of the values sent along are not saved yet. */
class OptionAnswer(val ask: String, val message: String, val page: OptionPage?, val open: Set<String> = emptySet()) {
    constructor(j: JSONObject) : this(j.text("ask"), j.text("message"), if (j.has("sections")) OptionPage(j) else null,
        j.optJSONArray("open")?.let { all -> (0 until all.length()).map { all.optString(it) }.toSet() } ?: emptySet())
}
