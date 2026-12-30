package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// The own notes about the games, `GET /api/v1/jotter` (PC v3.5.5): where the person stopped, and what a game is worth. They are kept on the PC, the phone keeps nothing.

/** What the page wants to see. */
data class JotterAsk(val show: String = NOTED, val words: String = "") {
    fun query(offset: Int, limit: Int): Map<String, String> = SaveAsk(show, words).query(offset, limit)

    companion object { const val NOTED = "noted"; const val PINNED = "pinned"; const val RATED = "rated"; const val OPEN = "open"; const val ALL = "all"; val SHOWS = listOf(NOTED, PINNED, RATED, OPEN, ALL) }
}

/** How a rating looks; it always travels as 1 to 100, 0 = none. */
object Rating {
    val SCALES = listOf("stars", "ten", "hundred")
    private fun size(scale: String) = if (scale == "hundred") 1 else 10
    fun most(scale: String): Int = 100 / size(scale)
    /** The step a rating belongs to. It never becomes "none" by rounding. */
    fun step(rating: Int, scale: String): Int = if (rating <= 0) 0 else maxOf(1, (rating + size(scale) / 2) / size(scale))
    fun points(step: Int, scale: String): Int = step * size(scale)
    fun text(rating: Int, scale: String): String {
        val n = step(rating, scale)
        return if (n == 0) "" else if (scale == "stars") "★".repeat(n / 2) + (if (n % 2 > 0) "½" else "") else "$n/${most(scale)}"
    }
}

/** One game and what the person says about it. [at]: when that was changed last. [here]: it is in the library. [state]: from the pile of shame, "" = it does not know the game; [hand]: the person set it. */
data class JotterRow(
    val appid: Int, val name: String, val text: String, val rating: Int, val pin: Boolean, val at: Long, val minutes: Int, val here: Boolean, val state: String, val hand: Boolean,
) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("name"), j.text("text"), j.optInt("rating").coerceIn(0, 100), j.optBoolean("pin"), j.optLong("at"), j.optInt("minutes"), j.optBoolean("here", true),
        j.text("state").let { if (it in PileAsk.STATES) it else "" }, j.optBoolean("hand"),
    )

    val empty get() = text.isEmpty() && rating == 0 && !pin
    /** The first line with something in it. */
    val line get() = text.lineSequence().map { it.trim() }.firstOrNull { it.isNotEmpty() }.orEmpty()

    fun json() = JSONObject().put("appid", appid).put("name", name).put("text", text).put("rating", rating).put("pin", pin).put("at", at).put("minutes", minutes).put("here", here).put("state", state).put("hand", hand)

    /** Only what is different now, for `jot_set`; empty = nothing. [state]: null = as it is, "" = the PC decides. */
    fun changes(text: String, rating: Int, pin: Boolean, state: String?): Map<String, Any> = buildMap {
        if (text.trim() != this@JotterRow.text) put("text", text.trim())
        if (rating != this@JotterRow.rating) put("rating", rating)
        if (pin != this@JotterRow.pin) put("pin", pin)
        if (state != null && state != (if (hand) this@JotterRow.state else "")) put("state", state)
        if (isNotEmpty()) { put("appid", appid); put("seen", at) }
    }
}

/** One answer. [loaded]: the PC has read the notes. [average]: of all ratings, 0 = none. [max]: letters a note may have. */
class JotterPage(j: JSONObject) {
    val loaded = j.optBoolean("loaded"); val scale = j.text("scale").let { if (it in Rating.SCALES) it else Rating.SCALES[0] }
    val average = j.optInt("average").coerceIn(0, 100); val max = j.optInt("max", 2000)
    private val counts = j.optJSONObject("counts")
    fun count(show: String) = counts?.optInt(show) ?: 0
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::JotterRow)
}
