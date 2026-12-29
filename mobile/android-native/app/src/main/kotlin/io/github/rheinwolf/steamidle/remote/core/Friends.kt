package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// The comparison with friends, `GET /api/v1/friends` (v3.2.1). The PC reads and counts, the phone only shows it and keeps nothing.

/** What the page wants to see. Empty = as set on the PC. [show] (one friend only): all, ahead = I have more hours, behind = the friend has. */
data class FriendAsk(val view: String = "", val by: String = "", val played: Boolean? = null, val with: String = "", val show: String = "all", val words: String = "") {
    fun query(offset: Int, limit: Int, opened: Boolean): Map<String, String> = buildMap {
        if (view.isNotEmpty()) put("view", view)
        if (by.isNotEmpty()) put("by", by)
        if (played != null) put("played", if (played) "1" else "0")
        if (with.isNotEmpty()) { put("with", with); put("show", show) }
        if (words.isNotBlank()) put("q", words.trim())
        put("offset", "$offset"); put("limit", "$limit")
        if (opened) put("open", "1") // the PC may read again what is too old
    }

    companion object { const val FRIENDS = "friends"; const val GAMES = "games"; const val TOGETHER = "together" }
}

/** How far the PC is. [at]: when it read the own hours, 0 = never. [open] friends show their hours, [closed] do not. */
data class FriendReading(val running: Boolean, val done: Int, val total: Int, val error: String, val at: Long, val open: Int, val closed: Int) {
    constructor(j: JSONObject) : this(
        j.optBoolean("running"), j.optInt("done"), j.optInt("total"), j.text("error").let { if (it.isEmpty() || it in errors) it else "unknown" }, j.optLong("at"), j.optInt("open"), j.optInt("closed"),
    )
    private companion object { val errors = setOf("key", "closed", "limit", "offline") }
}

/** One person in the ranking; [me] has no name. [ahead]: minutes more than I have. [place] 0 = does not count, the hours are unknown. */
data class FriendRow(
    val id: String, val name: String, val me: Boolean, val state: String, val place: Int, val minutes: Int, val recent: Int, val games: Int, val shared: Int, val ahead: Int,
) {
    constructor(j: JSONObject) : this(
        j.text("id"), j.text("name"), j.optBoolean("me"), stateOf(j), j.optInt("place"), j.optInt("minutes"), j.optInt("recent"), j.optInt("games"), j.optInt("shared"), j.optInt("ahead"),
    )
    /** Steam's page of this person, and never any other. */
    val profile get() = profile(id)

    companion object {
        private val states = setOf("new", "ok", "private", "no_hours", "error")
        fun stateOf(j: JSONObject) = j.text("state").takeIf { it in states } ?: "error"
        private val steamId = Regex("7656119\\d{10}")
        fun profile(id: String) = if (steamId.matches(id)) "https://steamcommunity.com/profiles/$id" else null
    }
}

/** A game in the view "Game by game" ([owners], [best]) or beside one friend ([theirs]). Everything in minutes. */
data class FriendGame(val appid: Int, val name: String, val mine: Int, val theirs: Int, val place: Int, val owners: Int, val best: String, val bestMinutes: Int) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("name"), j.optInt("mine"), j.optInt("theirs"), j.optInt("place"), j.optInt("owners"), j.text("best"), j.optInt("best_minutes"),
    )
}

/** One answer: the whole state and one part of the list. */
class FriendPage(j: JSONObject) {
    val view = j.text("view"); val by = j.text("by").ifEmpty { "total" }; val played = j.optBoolean("played")
    val reading = FriendReading(j.obj("reading"))
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val counted = j.optInt("counted")
    val me = j.optJSONObject("me")?.let(::FriendRow); val above = j.optJSONObject("above")?.let(::FriendRow); val below = j.optJSONObject("below")?.let(::FriendRow)
    /** One friend: the state of what the PC has and since when, or null when the PC does not know this friend (any more). */
    val friend = j.optJSONObject("friend")?.let { FriendRow.stateOf(it) to it.optLong("at") }
    val common = j.optInt("common"); val more = j.optInt("more"); val less = j.optInt("less")
    val people = if (view == FriendAsk.FRIENDS) j.list("items").map(::FriendRow) else emptyList()
    val games = if (view == FriendAsk.FRIENDS) emptyList() else j.list("items").map(::FriendGame)
}

/** The list with the part from [offset] on. A new beginning keeps what was loaded behind it; nobody is in it twice, also when the order changed in between. */
fun <T, K> joined(old: List<T>, got: List<T>, offset: Int, total: Int, key: (T) -> K): List<T> =
    (if (offset == 0) got + old.drop(got.size) else old.take(offset) + got).distinctBy(key).take(total)
