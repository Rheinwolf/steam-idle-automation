package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// Steam's launch options, `GET /api/v1/launch` (PC v3.5.0). Only to read: they can start any program, so they are changed on the PC alone.

/** What the page wants to see: every game that has some, what waits to be written, or what looks like a slip. */
data class LaunchAsk(val show: String = WITH, val words: String = "") {
    fun query(offset: Int, limit: Int, opened: Boolean = false): Map<String, String> = SaveAsk(show, words).query(offset, limit) + if (opened) mapOf("open" to "1") else emptyMap()

    companion object { const val WITH = "set"; const val WAITING = "planned"; const val ODD = "odd"; val SHOWS = listOf(WITH, WAITING, ODD) }
}

/** One game. [planned] null = nothing waits, empty = the launch options will be removed. A hint this app does not know is left out. */
data class LaunchRow(val appid: Int, val name: String, val text: String, val planned: String?, val minutes: Int, val hints: List<String>) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("name"), j.text("text"), if (j.isNull("planned")) null else j.text("planned"), j.optInt("minutes"),
        j.optJSONArray("hints").let { a -> HINTS.filter { hint -> a != null && (0 until a.length()).any { a.optString(it) == hint } } },
    )

    companion object { val HINTS = listOf("quote", "twice", "command", "linux") }
}

/** One answer: the numbers and one part of the list. [at] 0 = the PC has not read Steam's file yet, [auto]: a change is written by itself as soon as Steam is closed. */
class LaunchPage(j: JSONObject) {
    val at = j.optLong("at"); val running = j.optBoolean("running"); val auto = j.optBoolean("auto", true)
    val error = j.text("error").let { if (it.isEmpty() || it in ERRORS) it else "nofile" }
    val games = j.optInt("games"); val using = j.optInt("using")
    private val counts = j.optJSONObject("counts")
    fun count(show: String) = counts?.optInt(show) ?: 0
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::LaunchRow)

    companion object { val ERRORS = listOf("nosteam", "noaccount", "nofile", "changed", "write", "running") }
}
