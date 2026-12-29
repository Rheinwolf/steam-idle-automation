package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// The pile of shame, `GET /api/v1/pile` (PC v3.4.4): which games still wait, and how long that takes. The PC works it out, the phone keeps nothing.

/** What the page wants to see. [show]: next = what to finish next, one of the states, or all. */
data class PileAsk(val show: String = NEXT, val words: String = "") {
    fun query(offset: Int, limit: Int): Map<String, String> = SaveAsk(show, words).query(offset, limit)

    companion object {
        const val NEXT = "next"; const val ALL = "all"; const val STALLED = "stalled"; const val DONE = "done"
        val STATES = listOf("new", "going", STALLED, DONE, "full", "dropped", "endless"); val SHOWS = listOf(NEXT) + STATES + ALL
        /** What a person can say about a game; "" = the PC decides again. */
        val MARKS = listOf(DONE, "full", "dropped", "endless", STALLED, "new")
        /** Still to be played. */
        val OPEN = setOf("new", "going", STALLED)
    }
}

/** One game. [own], [need] and [left] in minutes: [need] 0 and [left] -1 = nobody knows. [guess]: the options at the PC assume the time. [hand]: the person set the state. [share] in percent, -1 = unknown. */
data class PileRow(
    val appid: Int, val name: String, val state: String, val hand: Boolean, val own: Int, val need: Int, val guess: Boolean, val left: Int, val share: Int, val last: Long, val lately: Boolean, val idled: Boolean,
) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("name"), j.text("state").let { if (it in PileAsk.STATES) it else PileAsk.STALLED }, j.optBoolean("hand"), j.optInt("own"), j.optInt("need"), j.optBoolean("guess"),
        j.optInt("left", -1), j.optInt("share", -1), j.optLong("last"), j.optBoolean("lately"), j.optBoolean("hidden"),
    )
    val open get() = state in PileAsk.OPEN
}

/** One answer: the pile in numbers and one part of the list. [until]: seconds until it is gone at [pace] minutes a week, -1 = never. */
class PilePage(j: JSONObject) {
    val loaded = j.optBoolean("loaded"); val running = j.optBoolean("running"); val failed = j.optBoolean("failed")
    private val counts = j.optJSONObject("counts")
    fun count(show: String) = counts?.optInt(show) ?: 0
    val share = j.optInt("share"); val order = j.text("order").let { if (it in ORDERS) it else ORDERS[0] }
    private val pile = j.optJSONObject("pile") ?: JSONObject()
    val games = pile.optInt("games"); val left = pile.optInt("left"); val unknown = pile.optInt("unknown"); val pace = pile.optInt("pace"); val until = pile.optLong("until", -1)
    /** The first day of the comparison, "" = there is none yet, and how many games more than then. */
    val since = j.optJSONObject("trend")?.text("since").orEmpty(); val more = j.optJSONObject("trend")?.optInt("games") ?: 0
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::PileRow)
    /** The PC still counts: ask again soon. */
    val busy get() = running || (!loaded && !failed)

    companion object { val ORDERS = listOf("near", "short", "old", "long") }
}
