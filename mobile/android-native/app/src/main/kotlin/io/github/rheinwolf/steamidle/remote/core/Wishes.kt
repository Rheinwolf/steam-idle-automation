package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// The wishlist with today's prices and the own wishes, `GET /api/v1/wishes` (PC v3.3.3). The PC asks Steam and decides what fits, the phone only shows it and keeps nothing.

/** What the page wants to see. [show]: all, sale, fits = a wish or a rule is met today, own = with a wish of its own. */
data class WishAsk(val show: String = ALL, val words: String = "") {
    fun query(offset: Int, limit: Int): Map<String, String> = buildMap {
        put("show", show)
        if (words.isNotBlank()) put("q", words.trim())
        put("offset", "$offset"); put("limit", "$limit")
    }

    companion object { const val ALL = "all"; const val SALE = "sale"; const val FITS = "fits"; const val OWN = "own"; val SHOWS = listOf(ALL, SALE, FITS, OWN) }
}

/** What one game may cost: at most [most] cents of [currency], from [cut] % off, at its lowest price; one of them is enough. [mute]: never a word about it. */
data class Wish(val most: Long = 0, val currency: String = "", val cut: Int = 0, val low: Boolean = false, val mute: Boolean = false) {
    val empty get() = most <= 0 && cut <= 0 && !low && !mute
    fun body(appid: Int): Map<String, Any> = mapOf("appid" to appid, "most" to most, "cut" to cut, "low" to low, "mute" to mute)

    companion object {
        const val MAX_CENTS = 1_000_000L

        /** What somebody typed, "9,99" as well as "9.99"; nothing at all is 0, null = no price. */
        fun cents(typed: String): Long? {
            val text = typed.trim().replace(',', '.')
            if (text.isEmpty()) return 0
            if (!Regex("\\d{0,6}(\\.\\d{0,2})?").matches(text) || text == ".") return null
            val (whole, part) = "$text.".split('.')
            return (whole.ifEmpty { "0" }.toLong() * 100 + part.padEnd(2, '0').toLong()).takeIf { it <= MAX_CENTS }
        }

        fun percent(typed: String): Int? = if (typed.isBlank()) 0 else typed.trim().toIntOrNull()?.takeIf { it in 0..100 }
    }
}

/** One game of the wishlist. [price] in cents, [text] and [was] as Steam writes them, [until]: when the sale ends, 0 = not known. [low] 0 = nobody knows its lowest price. */
data class WishRow(
    val appid: Int, val name: String, val price: Long, val text: String, val was: String, val cut: Int, val free: Boolean, val until: Long, val currency: String,
    val low: Long, val lowEver: Boolean, val lowAt: Long, val lowSince: Long, val why: String, val wish: Wish,
) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("name"), j.optLong("price"), j.text("text"), j.text("was"), j.optInt("cut"), j.optBoolean("free"), j.optLong("until"), j.text("currency"),
        j.optLong("lowest"), j.text("low_kind") == "ever", j.optLong("low_at"), j.optLong("low_since"), j.text("why"),
        Wish(j.optLong("most"), j.text("most_in"), j.optInt("wish_cut"), j.optBoolean("wish_low"), j.optBoolean("mute")),
    )
}

/** One answer: the counts and one part of the list. [at]: when the PC last had prices, 0 = never. */
class WishPage(j: JSONObject) {
    val at = j.optLong("at"); val running = j.optBoolean("running")
    val error = j.text("error").let { if (it.isEmpty() || it in errors) it else "net" }
    val currency = j.text("currency").ifEmpty { "EUR" }
    val games = j.optInt("games"); val sale = j.optInt("sale"); val fits = j.optInt("fits"); val own = j.optInt("own")
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::WishRow)

    private companion object { val errors = setOf("net", "empty", "noid") }
}
