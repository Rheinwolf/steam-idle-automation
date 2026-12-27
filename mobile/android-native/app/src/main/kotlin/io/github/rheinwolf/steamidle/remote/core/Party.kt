package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

/** A goal of the total playtime that is behind. [at]: Unix seconds, 0 = nobody knows. [view]: all, paid or known games. */
data class Reached(val hours: Double, val name: String, val at: Long, val total: Double, val games: Int, val view: String) {
    constructor(j: JSONObject) : this(j.num("hours") ?: 0.0, j.text("name"), j.optLong("at"), j.num("total") ?: 0.0, j.optInt("games"), j.text("view").ifEmpty { "all" })

    /** Days without a break, in tenths and never rounded up. */
    val tenths get() = (hours / 24 * 10 + 1e-6).toLong()
    /** Always the same one for the same goal, and the same as on the PC. */
    val joke get() = (hours / 5000).toInt() % 3
}

/** The party at a goal (PC v3.0.7+): the PC decides when, the phone only shows it. */
data class Party(val reached: List<Reached>, val animate: Boolean, val humor: Boolean, val form: Form, val look: String, val name: String, val date: Boolean, val days: Boolean, val games: Boolean) {
    enum class Form(val wide: Int, val high: Int) { Wide(1920, 1080), Square(1080, 1080), Story(1080, 1920) }

    constructor(j: JSONObject) : this(j, j.optJSONObject("picture") ?: JSONObject())
    private constructor(j: JSONObject, p: JSONObject) : this(
        j.list("reached").map(::Reached).filter { it.hours > 0 }, j.optBoolean("animate", true), j.optBoolean("humor", true),
        Form.entries.firstOrNull { it.name.lowercase() == p.text("form") } ?: Form.Wide, p.text("look"), p.text("name"),
        p.optBoolean("date", true), p.optBoolean("days", true), p.optBoolean("games", true),
    )

    /** The one that was reached last. */
    val newest get() = reached.maxWithOrNull(compareBy({ it.at }, { it.hours }))

    /** The newest one, unless it was [seen] or is older than two weeks. */
    fun fresh(seen: Long, now: Long = System.currentTimeMillis() / 1000) = newest?.takeIf { it.at > seen && it.at > now - 14 * 86_400 }
}
