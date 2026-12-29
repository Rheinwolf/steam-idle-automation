package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// The game night with friends, `GET /api/v1/night` (PC v3.6.7). The PC reads and counts, the phone only shows it and keeps nothing.

/** What the page wants to see. [with]: the friends who play, null = the group of the PC. An empty choice = as set on the PC. */
data class NightAsk(val with: List<String>? = null, val kind: String = "", val show: String = "", val played: String = "", val sort: String = "", val words: String = "") {
    /** [roll]: draw a game as well, [text]: the list as text for a chat. */
    fun query(offset: Int, limit: Int, opened: Boolean = false, roll: Boolean = false, text: Boolean = false): Map<String, String> = buildMap {
        if (with != null) put("with", with.joinToString(",").ifEmpty { "none" }) // an empty word would get lost on the way
        for ((key, value) in listOf("kind" to kind, "show" to show, "played" to played, "sort" to sort)) if (value.isNotEmpty()) put(key, value)
        if (words.isNotBlank()) put("q", words.trim())
        put("offset", "$offset"); put("limit", "$limit")
        if (opened) put("open", "1") // the PC may read what this group lacks
        if (roll) put("roll", "1")
        if (text) put("text", "1")
    }

    companion object {
        const val ANY = "any"
        val STATES = listOf("all", "share", "buy")
        val KINDS = listOf(ANY, "online", "coop", "versus", "couch", "lan"); val SHOWS = listOf(ANY) + STATES
        val PLAYED = listOf(ANY, "new", "known"); val SORTS = listOf("played", "fresh", "liked", "name", "price")
    }
}

/** A friend who may be ticked. [unknown]: Steam does not show the games, so this person does not count. */
data class NightFriend(val id: String, val name: String, val state: String, val chosen: Boolean) {
    constructor(j: JSONObject) : this(j.text("id"), j.text("name"), FriendRow.stateOf(j), j.optBoolean("chosen"))
    val unknown get() = state == "private"
}

data class NightGroup(val name: String, val ids: List<String>) {
    constructor(j: JSONObject) : this(j.text("name"), j.optJSONArray("ids").let { a -> (0 until (a?.length() ?: 0)).map { a!!.optString(it) } })
}

/** One game. [state]: all have it, share = one copy is enough, buy = somebody lacks it. [missing]: who, "" = me. [reviews] percent, -1 = unknown. */
data class NightGame(val appid: Int, val name: String, val state: String, val missing: List<String>, val free: Boolean, val minutes: Int, val reviews: Int, val price: String, val cut: Int) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("name"), j.text("state").let { if (it in NightAsk.STATES) it else "all" }, j.optJSONArray("missing").let { a -> (0 until (a?.length() ?: 0)).map { a!!.optString(it) } },
        j.optBoolean("free"), j.optInt("minutes"), j.optInt("reviews", -1), j.text("price"), j.optInt("cut"),
    )
}

/** One answer: the friends, the numbers and one part of the list. [most]: so many friends at once. */
class NightPage(j: JSONObject) {
    val kind = one(j, "kind", NightAsk.KINDS); val show = one(j, "show", NightAsk.SHOWS); val played = one(j, "played", NightAsk.PLAYED); val sort = one(j, "sort", NightAsk.SORTS)
    val people = j.list("people").map(::NightFriend); val groups = j.list("groups").map(::NightGroup); val most = j.optInt("most", 20)
    private val counts = j.optJSONObject("counts")
    fun count(state: String) = counts?.optInt(state) ?: 0
    val left = j.optInt("left")
    private val reading = j.obj("reading")
    val running = reading.optBoolean("running"); val step = reading.text("step"); val done = reading.optInt("done"); val todo = reading.optInt("total")
    val error = reading.text("error").let { if (it.isEmpty() || it in errors) it else "unknown" }
    val drawn = j.optJSONObject("drawn")?.let(::NightGame); val text = j.text("text")
    val total = j.optInt("total"); val offset = j.optInt("offset"); val items = j.list("items").map(::NightGame)
    val chosen get() = people.filter { it.chosen }
    /** Name of the saved group that is ticked right now, "" = none. */
    val group get() = chosen.map { it.id }.toSet().let { ids -> groups.firstOrNull { ids.isNotEmpty() && it.ids.toSet() == ids }?.name.orEmpty() }

    private companion object {
        val errors = setOf("key", "closed", "limit", "offline")
        fun one(j: JSONObject, key: String, all: List<String>) = j.text(key).takeIf { it in all } ?: all[0]
    }
}
