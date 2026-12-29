package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// Games from other shops, `GET /api/v1/shops` (PC v3.5.6). The PC reads the files of its launchers; the phone keeps nothing.

/** What the page wants to see: all of them, those that are on Steam or its wishlist as well, or one of the other lists. */
data class OtherAsk(val show: String = ALL, val words: String = "") {
    fun query(offset: Int, limit: Int, opened: Boolean = false): Map<String, String> = SaveAsk(show, words).query(offset, limit) + if (opened) mapOf("open" to "1") else emptyMap()

    companion object {
        const val ALL = "all"; const val STEAM = "steam"; const val WISH = "wish"; const val ONLY = "only"; const val TWICE = "twice"; const val HERE = "here"
        val SHOWS = listOf(ALL, STEAM, WISH, ONLY, TWICE, HERE)
    }
}

/** One game. [appid]: the same game in the Steam library, [wish]: on the wishlist, 0 = neither. Not [sure]: only the names without the edition are the same. */
data class OtherRow(val name: String, val shops: List<String>, val here: Boolean, val minutes: Int, val appid: Int, val wish: Int, val sure: Boolean) {
    constructor(j: JSONObject) : this(
        j.text("name"), j.optJSONArray("shops")?.let { a -> (0 until a.length()).map { a.optString(it) } }.orEmpty().filter { it.isNotEmpty() }, j.optBoolean("here"), maxOf(0, j.optInt("minutes")),
        j.optInt("appid"), j.optInt("wish"), j.optBoolean("sure", true),
    )
}

/** What one launcher of the PC said. An unknown [state] of a newer PC counts as unreadable. */
data class Launcher(val name: String, val state: String, val games: Int) {
    constructor(j: JSONObject) : this(j.text("name"), j.text("state").let { if (it in STATES) it else STATES[2] }, j.optInt("games"))
    private companion object { val STATES = listOf("ok", "missing", "broken") }
}

/** One answer: the numbers and one part of the list. [at] 0 = nothing has been read yet. */
class OtherPage(j: JSONObject) {
    val at = j.optLong("at"); val running = j.optBoolean("running"); val failed = j.text("error").isNotEmpty()
    val launchers = j.list("launchers").map(::Launcher)
    private val counts = j.optJSONObject("counts")
    fun count(show: String) = counts?.optInt(show) ?: 0
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::OtherRow)
}
