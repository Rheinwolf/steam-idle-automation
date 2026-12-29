package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// How many people are playing the games of the library, `GET /api/v1/players` (PC v3.5.2). The PC asks Steam; the phone keeps nothing.

/** What the page wants to see: all of them, one state, the games that wake up or fall asleep, or what was noticed lately. */
data class PlayersAsk(val show: String = ALL, val words: String = "") {
    fun query(offset: Int, limit: Int, opened: Boolean = false): Map<String, String> = SaveAsk(show, words).query(offset, limit) + if (opened) mapOf("open" to "1") else emptyMap()

    companion object {
        const val ALL = "all"; const val NEWS = "news"; const val UNKNOWN = "unknown"
        val STATES = listOf("crowd", "alive", "tiny", "alone", "empty", UNKNOWN); val MOODS = listOf("wake", "fall"); val SHOWS = listOf(ALL) + STATES + MOODS + NEWS
    }
}

/** One game. [n] players, -1 = Steam does not count it; [usual] -1 = not known yet; [peak] the highest number the PC has seen, at [peakAt], 0 = none.
 *  In the list of what is new [state] is wake or fall. */
data class PlayersRow(val appid: Int, val name: String, val state: String, val mood: String, val n: Int, val usual: Int, val peak: Int, val peakAt: Long, val at: Long, val minutes: Int) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("name"), j.text("state").let { if (it in PlayersAsk.STATES || it in PlayersAsk.MOODS) it else PlayersAsk.UNKNOWN }, j.text("mood").let { if (it in PlayersAsk.MOODS) it else "" },
        j.optInt("n", -1), j.optInt("usual", -1), j.optInt("peak"), j.optLong("peak_at"), j.optLong("at"), j.optInt("minutes"),
    )
    val id get() = "$appid/$state/${if (state in PlayersAsk.MOODS) at else 0}"
    /** Percent above or below the usual number. */
    val change get() = if (usual > 0 && n >= 0) Math.round((n - usual) * 100.0 / usual).toInt() else null
}

/** One answer: the numbers and one part of the list. [at] 0 = Steam has never been asked, [waiting]: far from usual, a second look decides. */
class PlayersPage(j: JSONObject) {
    val at = j.optLong("at"); val running = j.optBoolean("running"); val done = j.optInt("done"); val todo = j.optInt("todo")
    val error = j.text("error").let { if (it.isEmpty() || it in errors) it else "net" }
    val players = j.optLong("players"); val waiting = j.optInt("waiting")
    private val counts = j.optJSONObject("counts")
    fun count(show: String) = counts?.optInt(show) ?: 0
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::PlayersRow)

    private companion object { val errors = setOf("nogames", "net", "limit", "changed") }
}
