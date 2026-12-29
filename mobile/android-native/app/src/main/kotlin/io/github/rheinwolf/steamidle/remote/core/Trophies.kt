package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// The trophy cabinet, `GET /api/v1/trophies` (PC v3.4.3): the rarest achievements of the whole library. The PC asks Steam; the phone keeps nothing.

/** What the page wants to see. [own]: only games without the help of the program, null = as the PC has it. [game]: only this one, 0 = all. */
data class TrophyAsk(val show: String = RAREST, val own: Boolean? = null, val game: Int = 0, val words: String = "") {
    fun query(offset: Int, limit: Int, opened: Boolean = false): Map<String, String> = SaveAsk(show, words).query(offset, limit) + buildMap {
        if (own != null) put("own", if (own) "1" else "0")
        if (game > 0) put("game", "$game")
        if (opened) put("open", "1")
    }

    companion object { const val RAREST = "rarest"; const val GAMES = "games"; const val NEWS = "news"; val SHOWS = listOf(RAREST, GAMES, NEWS) }
}

/** One achievement, or in the list of games one game; what a list does not have stays 0. [rarest] -1 = Steam has no numbers for any of them. */
data class TrophyRow(
    val id: String, val appid: Int, val title: String, val game: String, val text: String, val percent: Double, val at: Long, val unlocked: Int, val of: Int, val points: Int, val rare: Int, val rarest: Double,
) {
    constructor(j: JSONObject) : this(
        j.text("id").ifEmpty { j.text("appid") }, j.optInt("appid"), j.text("title"), j.text("game").ifEmpty { j.text("name") }, j.text("text"), j.optDouble("percent", 0.0), j.optLong("at"),
        j.optInt("unlocked"), j.optInt("of"), j.optInt("points"), j.optInt("rare"), j.optDouble("rarest", -1.0),
    )
}

/** One answer: the sums and one part of the list. [at] 0 = Steam has never been asked, [steps]: up to how many percent, and how many there are. */
class TrophyPage(j: JSONObject) {
    val at = j.optLong("at"); val running = j.optBoolean("running"); val done = j.optInt("done"); val todo = j.optInt("todo")
    val error = j.text("error").let { if (it.isEmpty() || it in errors) it else "net" }
    val own = j.optBoolean("own")
    val unlocked = j.optInt("unlocked"); val points = j.optInt("points"); val perfect = j.optInt("perfect"); val leftOut = j.optInt("left_out")
    val steps = j.list("steps").map { it.optInt("to") to it.optInt("n") }
    private val counts = j.optJSONObject("counts")
    fun count(show: String) = counts?.optInt(show) ?: 0
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::TrophyRow)

    private companion object { val errors = setOf("nokey", "noid", "nogames", "key", "net", "limit", "changed", "private") }
}
