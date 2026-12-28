package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// The achievements of the friends, `GET /api/v1/friend_ach` (v3.2.6). Like the comparison of hours: the PC reads and counts, the phone keeps nothing.

/** What the page wants to see. Empty = as set on the PC. [has] (one game only): all, theirs, mine, both, nobody. */
data class AchAsk(
    val view: String = "", val by: String = "", val played: Boolean? = null, val with: String = "", val show: String = "all", val words: String = "", val appid: Int = 0, val has: String = "all",
) {
    fun query(offset: Int, limit: Int, opened: Boolean, again: Boolean = false): Map<String, String> = buildMap {
        if (view.isNotEmpty()) put("view", view)
        if (by.isNotEmpty()) put("by", by)
        if (played != null) put("played", if (played) "1" else "0")
        if (with.isNotEmpty()) put("with", with)
        if (view == FriendAsk.TOGETHER) put("show", show)
        if (view == GAME) { put("appid", "$appid"); put("has", has); put("lang", Texts.language) }
        if (words.isNotBlank()) put("q", words.trim())
        put("offset", "$offset"); put("limit", "$limit")
        if (opened) put("open", "1")
        if (again) put("again", "1")
    }

    companion object { const val GAME = "game" }
}

/** One person in the ranking; [me] has no name. [ahead]: more than I have, in what is counted. [place] 0 = does not count. */
data class AchPerson(
    val id: String, val name: String, val me: Boolean, val state: String, val place: Int, val unlocked: Int, val perfect: Int, val average: Double, val started: Int, val shared: Int, val ahead: Double,
) {
    constructor(j: JSONObject) : this(
        j.text("id"), j.text("name"), j.optBoolean("me"), FriendRow.stateOf(j), j.optInt("place"), j.optInt("unlocked"), j.optInt("perfect"), j.num("average") ?: 0.0, j.optInt("started"), j.optInt("shared"), j.num("ahead") ?: 0.0,
    )
    val profile get() = FriendRow.profile(id)
    fun value(by: String) = when (by) { "perfect" -> perfect.toDouble(); "average" -> average; else -> unlocked.toDouble() }
}

/** A game in the view "Game by game" ([owners], [best]) or beside one friend ([theirs]). [all]: how many achievements it has. */
data class AchGame(val appid: Int, val name: String, val all: Int, val mine: Int, val theirs: Int, val place: Int, val owners: Int, val best: String, val bestCount: Int, val bestId: String) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("name"), j.optInt("total_ach"), j.optInt("mine"), j.optInt("theirs"), j.optInt("place"), j.optInt("owners"), j.text("best"), j.optInt("best_count"), j.text("best_id"),
    )
}

/** One achievement. [mine] and [theirs]: null = not unlocked, 0 = unlocked but Steam does not say when. [secret]: the PC kept the text back. */
data class AchLine(val name: String, val text: String, val secret: Boolean, val percent: Double?, val mine: Long?, val theirs: Long?) {
    constructor(j: JSONObject) : this(j.text("name"), j.text("text"), j.optBoolean("secret"), j.num("percent")?.takeIf { it >= 0 }, time(j, "mine"), time(j, "theirs"))
    private companion object { fun time(j: JSONObject, key: String) = j.optLong(key, -1).takeIf { it >= 0 } }
}

/** A friend who owns the game, for the choice above the list. */
data class AchOwner(val id: String, val name: String, val unlocked: Int)

/** One answer: the whole state and one part of the list. */
class AchPage(j: JSONObject) {
    val view = j.text("view"); val by = j.text("by").let { if (it == "perfect" || it == "average") it else "unlocked" }; val played = j.optBoolean("played")
    val reading = FriendReading(j.obj("reading"))
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val counted = j.optInt("counted")
    val me = j.optJSONObject("me")?.let(::AchPerson); val above = j.optJSONObject("above")?.let(::AchPerson); val below = j.optJSONObject("below")?.let(::AchPerson)
    val friend = j.optJSONObject("friend")?.let { FriendRow.stateOf(it) to it.optLong("at") }
    val friendId = j.optJSONObject("friend")?.text("id").orEmpty(); val friendName = j.optJSONObject("friend")?.text("name").orEmpty()
    val common = j.optInt("common"); val more = j.optInt("more"); val less = j.optInt("less")
    val people = if (view == FriendAsk.FRIENDS) j.list("items").map(::AchPerson) else emptyList()
    val games = if (view == FriendAsk.GAMES || view == FriendAsk.TOGETHER) j.list("items").map(::AchGame) else emptyList()
    // one game
    val lines = if (view == AchAsk.GAME) j.list("items").map(::AchLine) else emptyList()
    val owners = j.list("friends").map { AchOwner(it.text("id"), it.text("name"), it.optInt("unlocked")) }
    val loading = j.optBoolean("loading"); val error = j.text("error").let { if (it.isEmpty() || it in setOf("key", "limit", "offline")) it else "unknown" }
    val all = j.optInt("all"); val mine = j.optInt("mine"); val theirs = j.optInt("theirs"); val both = j.optInt("both")
    val mineClosed = j.optBoolean("mine_closed"); val theirsClosed = j.optBoolean("theirs_closed")
}
