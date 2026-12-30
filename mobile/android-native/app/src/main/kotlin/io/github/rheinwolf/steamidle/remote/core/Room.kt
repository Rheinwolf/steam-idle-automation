package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// Room on full drives, `GET /api/v1/room` (PC v3.4.0). Names, sizes and dates only: no folder comes to the phone, and nothing is uninstalled from here.

/** What the page wants to see. [show]: picks = what makes the room, could = everything that might go, all = every installed game. [drive] "" = all of them. */
data class RoomAsk(val show: String = PICKS, val drive: String = "", val words: String = "") {
    fun query(offset: Int, limit: Int): Map<String, String> = SaveAsk(show, words).query(offset, limit) + if (drive.isEmpty()) emptyMap() else mapOf("drive" to drive)

    companion object { const val PICKS = "picks"; const val COULD = "could"; const val ALL = "all"; val SHOWS = listOf(PICKS, COULD, ALL) }
}

/** One drive. [low]: below the limit set at the PC, [need]: bytes missing up to [goal], [left]: folders without a game, [picks] games would bring [gain]. */
data class RoomDrive(val name: String, val total: Long, val free: Long, val low: Boolean, val goal: Long, val need: Long, val left: Long, val picks: Int, val gain: Long) {
    constructor(j: JSONObject) : this(j.text("name"), j.optLong("total"), j.optLong("free"), j.optBoolean("low"), j.optLong("goal"), j.optLong("need"), j.optLong("left"), j.optInt("picks"), j.optLong("gain"))
    /** Bytes that are still missing with everything suggested gone. */
    val short get() = maxOf(0L, need - left - gain)
}

/** One installed game. [minutes] -1 = unknown, [backup] -1 = unknown and 0 = none, [keep]: why it stays, "" = it might go. */
data class RoomRow(val appid: Int, val name: String, val size: Long, val drive: String, val played: Long, val minutes: Int, val lately: Boolean, val idled: Boolean, val pick: Boolean, val keep: String, val backup: Long) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("name"), j.optLong("size"), j.text("drive"), j.optLong("played"), j.optInt("minutes", -1), j.optBoolean("lately"), j.optBoolean("idled"),
        j.optBoolean("pick"), j.text("keep").let { if (it.isEmpty() || it in KEEPS) it else "never" }, j.optLong("backup", -1),
    )
    /** The person said so, and may take it back. */
    val never get() = keep == "never"

    companion object { val KEEPS = setOf("tool", "running", "updating", "never", "recent", "fresh", "hours", "small") }
}

/** One answer: the drives, the counts and one part of the list. [on]: the PC warns by itself, [loaded]: it has read Steam's folders. */
class RoomPage(j: JSONObject) {
    val on = j.optBoolean("on"); val loaded = j.optBoolean("loaded"); val running = j.optBoolean("running")
    val error = j.text("error").let { if (it.isEmpty() || it == "nosteam" || it == "stopped") it else "failed" }
    val drives = j.list("drives").map(::RoomDrive)
    private val counts = j.optJSONObject("counts")
    fun count(show: String) = counts?.optInt(show) ?: 0
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::RoomRow)
    /** The PC is still at it: ask again soon. */
    val busy get() = running || (!loaded && error.isEmpty())
}
