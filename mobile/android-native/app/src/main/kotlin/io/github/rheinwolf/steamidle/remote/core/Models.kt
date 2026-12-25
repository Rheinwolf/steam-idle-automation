package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONArray
import org.json.JSONObject

// The answers of the remote API v1 (docs/REMOTE_API.md). A missing field gets a harmless default, so older PCs keep working.

fun JSONObject.obj(key: String): JSONObject = optJSONObject(key) ?: JSONObject()
fun JSONObject.num(key: String): Double? = (opt(key) as? Number)?.toDouble()
fun JSONObject.text(key: String): String = if (isNull(key)) "" else optString(key)
fun JSONArray?.objects(): List<JSONObject> = if (this == null) emptyList() else (0 until length()).mapNotNull { optJSONObject(it) }
fun JSONObject.list(key: String): List<JSONObject> = optJSONArray(key).objects()

data class Game(
    val appid: Int, val name: String, val mode: String = "", val state: String = "", val hours: Double? = null,
    val targetHours: Double? = null, val progress: Float = 0f, val achUnlocked: Int = 0, val achTotal: Int = -1, val detail: String = "",
) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("name").ifEmpty { "${j.optInt("appid")}" }, j.text("mode"), j.text("state"), j.num("hours"),
        j.num("target_hours"), (j.num("progress") ?: 0.0).toFloat().coerceIn(0f, 1f), j.optInt("ach_unlocked"), j.optInt("ach_total", -1), j.text("detail"),
    )
    val running get() = state == "running"
}

data class Playtime(
    val running: Boolean, val standby: Boolean, val slots: Int, val active: Int, val open: Int, val done: Int, val total: Int,
    val progress: Float, val eta: String, val paused: String,
) {
    constructor(j: JSONObject) : this(
        j.optBoolean("running"), j.optBoolean("standby"), j.optInt("slots"), j.optInt("active"), j.optInt("open"), j.optInt("done"),
        j.optInt("total"), (j.num("progress") ?: 0.0).toFloat().coerceIn(0f, 1f), j.text("eta"), j.text("paused"),
    )
}

data class Achievements(val running: Boolean, val standby: Boolean, val open: Int, val unlocked: Int, val total: Int) {
    constructor(j: JSONObject) : this(j.optBoolean("running"), j.optBoolean("standby"), j.optInt("open_games"), j.optInt("unlocked"), j.optInt("total"))
    val progress get() = if (total > 0) unlocked.toFloat() / total else 0f
}

data class Free(val running: Boolean, val available: Boolean, val waiting: Int, val claimed: Int, val total: Int, val pause: String) {
    constructor(j: JSONObject) : this(
        j.optBoolean("running"), j.optBoolean("available", true), j.optInt("waiting"), j.optInt("claimed"), j.optInt("total"), j.text("pause_reason"),
    )
}

data class Status(
    val app: String, val version: String, val host: String, val libraryTotal: Int, val playtime: Playtime, val achievements: Achievements,
    val free: Free, val active: List<Game>, val tripwire: JSONObject?, val events: JSONObject?,
) {
    constructor(j: JSONObject) : this(
        j.text("app"), j.text("version"), j.text("host"), j.obj("library").optInt("total"), Playtime(j.obj("playtime")),
        Achievements(j.obj("achievements")), Free(j.obj("free")), j.list("active").map(::Game), j.optJSONObject("tripwire"), j.optJSONObject("steam_events"),
    )
}

enum class GameList(val api: String, val title: String, val filters: List<String>) {
    Playtime("playtime", "sec_playtime", listOf("all", "running", "open", "done")),
    Achievements("achievements", "sec_achievements", listOf("all", "open", "done", "checked", "skipped")),
    Free("free", "sec_free", listOf("all", "waiting", "claimed", "cooldown", "skipped")),
}
