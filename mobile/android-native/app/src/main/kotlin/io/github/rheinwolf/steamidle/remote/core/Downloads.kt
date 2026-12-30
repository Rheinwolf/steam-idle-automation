package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// Steam's downloads, `GET /api/v1/downloads` (PC v3.4.6): what loads, what waits and why, and what was loaded. Names and sizes only, no folder comes to the phone.

/** One game that is not up to date, sizes in bytes. [share] in percent, -1 = Steam has not said yet how much it will be. [install]: new, not an update. [planned]: Steam wants to load it then, 0 = as soon as it can. */
data class LoadItem(val appid: Int, val name: String, val state: String, val need: Long, val have: Long, val share: Int, val install: Boolean, val planned: Long) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("name"), j.text("state").let { if (it in STATES) it else WAITING }, j.optLong("need"), j.optLong("have"), j.optInt("share", -1), j.optBoolean("install"), j.optLong("planned"),
    )

    companion object { const val RUNNING = "running"; const val HELD = "held"; const val WAITING = "waiting"; const val PAUSED = "paused"; val STATES = listOf(RUNNING, "unpacking", HELD, WAITING, PAUSED) }
}

/** One finished download. [secs] and [speed] (bytes a second) are 0 when nobody watched it. */
data class LoadDone(val appid: Int, val name: String, val at: Long, val size: Long, val install: Boolean, val secs: Long, val speed: Long) {
    constructor(j: JSONObject) : this(j.optInt("appid"), j.text("name"), j.optLong("at"), j.optLong("size"), j.optBoolean("install"), j.optLong("secs"), j.optLong("speed"))
}

/** One answer: what is open, Steam's own rules and one part of what was loaded. [way]: idling makes way until [until] at the latest. */
class LoadPage(j: JSONObject) {
    val on = j.optBoolean("on"); val loaded = j.optBoolean("loaded"); val bits = j.text("unit") == "bits"
    val error = j.text("error").let { if (it.isEmpty() || it == "nosteam") it else "failed" }
    val way = j.optBoolean("way"); val until = j.optLong("until")
    /** Steam may load while a game runs; its file does not always say so, and then it usually may not. */
    val allow = j.optBoolean("allow")
    /** Updates only between these two hours, null = always. */
    val hours = j.optJSONArray("hours")?.takeIf { it.length() == 2 }?.let { it.optInt(0) to it.optInt(1) }
    /** Bytes a second at most, 0 = no limit. */
    val limit = j.optLong("limit")
    val open = j.list("open").map(::LoadItem)
    private val sums = j.optJSONObject("sums") ?: JSONObject()
    val games = sums.optInt("games"); val need = sums.optLong("need"); val have = sums.optLong("have"); val speed = sums.optLong("speed"); val seconds = sums.optLong("seconds", -1)
    private val all = j.optJSONObject("all") ?: JSONObject()
    val allGames = all.optInt("games"); val allSize = all.optLong("size"); val bigName = all.text("name"); val bigSize = all.optLong("big")
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::LoadDone)
    /** Making way could help: something waits, and nothing loads yet. */
    val waits get() = open.any { it.state == LoadItem.HELD || it.state == LoadItem.WAITING }
    /** How soon the page asks again, in seconds: at once until the PC has looked, often while something is open. */
    val soon get() = if (on && !loaded && error.isEmpty()) 2 else if (on && (way || open.any { it.state != LoadItem.PAUSED })) 5 else 30
}

/** "35.2 MB/s" or "281 Mbit/s", as chosen at the PC. */
fun speedText(bytes: Long, bits: Boolean): String {
    if (!bits) return sizeText(bytes) + "/s"
    val v = bytes * 8 / 1_000_000.0
    return String.format(Texts.locale, if (v >= 10) "%.0f" else "%.1f", v) + " Mbit/s"
}
