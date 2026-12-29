package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// Programs that start and end with the games, `GET /api/v1/companions` (PC v3.5.8). The phone sees names, never a file, and it can only switch one on or off.

/** One program. [scope]: "all" games, "but" = all except [games], "only" = these. [trouble]: why it could not start, "" = nothing is wrong. What a newer PC calls differently counts as harmless. */
data class Companion(
    val id: String, val name: String, val on: Boolean, val state: String, val trouble: String, val scope: String, val games: List<String>, val more: Int, val after: Boolean, val wait: Int, val end: String,
) {
    constructor(j: JSONObject) : this(
        j.text("id"), j.text("name"), j.optBoolean("on", true), j.text("state").let { if (it in STATES) it else "ready" }, j.text("trouble").let { if (it in WHATS) it else "" },
        j.text("scope").let { if (it in SCOPES) it else "all" }, j.optJSONArray("games")?.let { a -> (0 until a.length()).map { a.optString(it) } }.orEmpty().filter { it.isNotEmpty() }, maxOf(0, j.optInt("more")),
        j.text("when") == "stop", maxOf(0, j.optInt("wait")), j.text("end").let { if (it in ENDS) it else "close" },
    )

    companion object {
        val STATES = listOf("running", "waiting", "ready", "off", "failed"); val SCOPES = listOf("all", "but", "only"); val ENDS = listOf("leave", "close", "force")
        val WHATS = listOf("started", "there", "closed", "forced", "stays", "missing", "denied", "admin", "args", "broken")
        /** the person should see these in another colour */
        val BAD = WHATS.drop(4).toSet()
    }
}

/** What happened to a program. [game] "" = it was started by hand. */
data class CompanionPast(val at: Long, val name: String, val game: String, val what: String) {
    constructor(j: JSONObject) : this(j.optLong("at"), j.text("name"), j.text("game"), j.text("what"))
}

/** The whole answer. [auto]: the PC starts them by itself; not [watch]: its system does not say which game is running. */
class CompanionPage(j: JSONObject) {
    val loaded = j.optBoolean("loaded"); val auto = j.optBoolean("auto", true); val watch = j.optBoolean("watch", true)
    val items = j.list("items").map(::Companion).filter { it.id.isNotEmpty() }
    val past = j.list("past").map(::CompanionPast).filter { it.what in Companion.WHATS }
}
