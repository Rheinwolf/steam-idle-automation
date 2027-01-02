package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONArray
import org.json.JSONObject

// The whole ranking as Steam Ladder named it, `GET /api/v1/ladder` (PC v4.0.7). The PC has the list; the phone keeps nothing.

/** Which list, and the search in it. [area] "" = the one chosen on the PC. */
data class LadderList(val area: String = "", val words: String = "") {
    fun query(offset: Int, limit: Int): Map<String, String> = buildMap {
        if (area.isNotEmpty()) put("area", area)
        if (words.isNotBlank()) put("q", words.trim())
        put("offset", "$offset"); put("limit", "$limit")
    }
}

/** One player. [gap]: to the own hours, above 0 = ahead, null = the PC does not know them. [speed]: hours a day, null = not known yet. */
data class LadderRow(val place: Int, val id: String, val name: String, val hours: Double, val gap: Double?, val speed: Double?, val me: Boolean) {
    constructor(j: JSONObject) : this(j.optInt("place"), j.text("id"), j.text("name"), j.num("hours") ?: 0.0, j.num("gap"), j.num("speed"), j.optBoolean("me"))

    /** The Steam profile, "" = the PC did not say a Steam ID. */
    val profile get() = if (id.isNotEmpty() && id.all { it in '0'..'9' }) "https://steamcommunity.com/profiles/$id" else ""
}

/** One answer. [at] 0 = nothing known, [areas]: those with names, [names]: all of this area, [missing]: hours to the last of them, 0 = the own account is among them. */
class LadderPage(j: JSONObject) {
    val at = j.optLong("at"); val area = j.text("area"); val names = j.optInt("names"); val missing = j.num("missing") ?: 0.0
    val areas = (j.optJSONArray("areas") ?: JSONArray()).let { a -> Places.AREAS.filter { area -> (0 until a.length()).any { a.optString(it) == area } } }
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::LadderRow)
}
