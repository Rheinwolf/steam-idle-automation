package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

/** A place in Steam's ranking or a round number. [place] > 0: known from Steam Ladder. [beyond]: more than a person can play. */
data class RankStep(val hours: Double, val name: String, val place: Int, val days: Double?, val beyond: Boolean) {
    constructor(j: JSONObject) : this(j.num("hours") ?: 0.0, j.text("name"), j.optInt("place"), j.num("days"), j.optBoolean("beyond"))
}

/** All hours together. [running]: so many games add an hour per hour right now (PC v4.8.7+). [decimals]: as the PC program shows them (v5.1.1, up to 20 since v5.1.4).
 * [split]: from the fourth decimal on as hours, minutes, seconds, milliseconds ..., [rate] times a second (PC v5.1.4+). */
data class Rank(val total: Double, val perDay: Double, val reached: Double, val running: Int, val steps: List<RankStep>, val decimals: Int = 2, val split: Boolean = false, val rate: Int = 1) {
    constructor(j: JSONObject) : this(j.num("total_hours") ?: 0.0, j.num("per_day") ?: 0.0, j.num("reached") ?: 0.0, j.optInt("running"), j.list("steps").map(::RankStep), j.optInt("decimals", 2).coerceIn(0, RankDigits.MOST), j.optBoolean("split"), j.optInt("rate", 1).coerceIn(1, 30))

    /** The total of this very second. Without news from the PC the count stops after ten minutes: nobody knows then. */
    fun live(read: Long, now: Long = System.currentTimeMillis()) = total + running * ((now - read) / 1000.0).coerceIn(0.0, 600.0) / 3600

    /** Nanoseconds of this very moment, see [RankDigits]. */
    fun exact(read: Long, now: Long = System.currentTimeMillis()) = RankDigits.nanoseconds(total, running, ((now - read) / 1000.0).coerceIn(0.0, 600.0))

    /** Milliseconds between two updates of the big number. */
    val beat get() = if (split && decimals > RankDigits.PLAIN && running > 0) 1000L / rate else 1000L

    /** The next goal that is a round number, else the next at all. */
    val next get() = steps.firstOrNull { it.place == 0 } ?: steps.firstOrNull()

    /** How far it is from the last goal to the next one. */
    fun share(at: Double): Float = next?.takeIf { it.hours > reached }?.let { ((at - reached) / (it.hours - reached)).toFloat().coerceIn(0f, 1f) } ?: 0f
}
