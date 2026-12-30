package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// The play diary, `GET /api/v1/diary` (PC v3.4.1): what was really played, without the idling. The phone only shows it and keeps nothing.

/** What the page wants to see. [show]: one of the four lists. [period]: the days up to today; the library belongs to none. */
data class DiaryAsk(val show: String = GAMES, val period: String = WEEK, val words: String = "") {
    fun query(offset: Int, limit: Int): Map<String, String> = SaveAsk(show, words).query(offset, limit) + mapOf("period" to period)

    companion object {
        const val GAMES = "games"; const val DAYS = "days"; const val SESSIONS = "sessions"; const val LIBRARY = "library"; val SHOWS = listOf(GAMES, DAYS, SESSIONS, LIBRARY)
        const val TODAY = "today"; const val WEEK = "week"; const val MONTH = "month"; const val YEAR = "year"; const val ALL = "all"; val PERIODS = listOf(TODAY, WEEK, MONTH, YEAR, ALL)
    }
}

/** One line of any of the lists; what a list does not have stays 0. [day]: "2026-12-29", [total], [idled] and [own] in minutes, [own] -1 = unknown. */
data class DiaryRow(
    val appid: Int, val name: String, val seconds: Long, val sessions: Int, val longest: Long, val start: Long, val end: Long, val day: String, val total: Int, val idled: Int, val own: Int,
) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("name"), j.optLong("seconds"), j.optInt("sessions"), j.optLong("longest"), j.optLong("start"), j.optLong("end"), j.text("day"),
        j.optInt("total_min"), j.optInt("idled"), j.optInt("own", -1),
    )
    val id get() = "$appid/$start/$day"
}

/** One answer: the sums and one part of the list. [on]: the PC notes, [watch]: it can tell which game runs, [before] -1 = the diary does not reach that far back. */
class DiaryPage(j: JSONObject) {
    val on = j.optBoolean("on"); val watch = j.optBoolean("watch", true); val loaded = j.optBoolean("loaded"); val running = j.optBoolean("running"); val failed = j.optBoolean("failed")
    val now = j.optLong("now"); val since = j.optLong("since"); val idleSince = j.optLong("idle_since")
    val playing = j.list("playing").map(::DiaryRow)
    private val sum = j.optJSONObject("sum") ?: JSONObject()
    val seconds = sum.optLong("seconds"); val days = sum.optInt("days"); val longest = sum.optLong("longest"); val before = sum.optLong("before", -1)
    private val counts = j.optJSONObject("counts")
    fun count(show: String) = counts?.optInt(show) ?: 0
    private val library = j.optJSONObject("library")
    val libraryTotal = library?.optInt("total") ?: 0; val libraryIdled = library?.optInt("idled") ?: 0
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::DiaryRow)
    /** The PC still adds up the library: ask again soon. */
    val busy get() = running || (!loaded && !failed)
}
