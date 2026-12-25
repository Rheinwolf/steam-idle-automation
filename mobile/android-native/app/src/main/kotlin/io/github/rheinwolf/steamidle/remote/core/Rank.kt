package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

/** A place in Steam's ranking or a round number. [place] > 0: known from Steam Ladder. [beyond]: more than a person can play. */
data class RankStep(val hours: Double, val name: String, val place: Int, val days: Double?, val beyond: Boolean) {
    constructor(j: JSONObject) : this(j.num("hours") ?: 0.0, j.text("name"), j.optInt("place"), j.num("days"), j.optBoolean("beyond"))
}

/** All hours together. [running]: so many games add an hour per hour right now (PC v4.8.7+). */
data class Rank(val total: Double, val perDay: Double, val reached: Double, val running: Int, val steps: List<RankStep>) {
    constructor(j: JSONObject) : this(j.num("total_hours") ?: 0.0, j.num("per_day") ?: 0.0, j.num("reached") ?: 0.0, j.optInt("running"), j.list("steps").map(::RankStep))

    /** The total of this very second. Without news from the PC the count stops after ten minutes: nobody knows then. */
    fun live(read: Long, now: Long = System.currentTimeMillis()) = total + running * ((now - read) / 1000.0).coerceIn(0.0, 600.0) / 3600

    /** The next goal that is a round number, else the next at all. */
    val next get() = steps.firstOrNull { it.place == 0 } ?: steps.firstOrNull()

    /** How far it is from the last goal to the next one. */
    fun share(at: Double): Float = next?.takeIf { it.hours > reached }?.let { ((at - reached) / (it.hours - reached)).toFloat().coerceIn(0f, 1f) } ?: 0f
}
