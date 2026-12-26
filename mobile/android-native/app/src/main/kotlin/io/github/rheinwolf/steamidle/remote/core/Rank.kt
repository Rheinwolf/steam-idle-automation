package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

/** A place in Steam's ranking or a round number. [place] > 0: known from Steam Ladder. [beyond]: more than a person can play. */
data class RankStep(val hours: Double, val name: String, val place: Int, val days: Double?, val beyond: Boolean) {
    constructor(j: JSONObject) : this(j.num("hours") ?: 0.0, j.text("name"), j.optInt("place"), j.num("days"), j.optBoolean("beyond"))
}

/** One place on Steam Ladder and how many were gained (PC v2.9.2+). [gain] null = nothing to compare with yet. */
data class OwnPlace(val area: String, val place: Long, val gain: Long?, val since: Long) {
    constructor(j: JSONObject) : this(j.text("area"), j.optLong("place"), if (j.isNull("gain")) null else j.optLong("gain"), j.optLong("since"))
}

data class NextPlace(val place: Long, val days: Double?) {
    constructor(j: JSONObject) : this(j.optLong("place"), j.num("days"))
}

/** The own places and the next ones, also far below the named players. [measured]: since when the PC knows the real climb, 0 = estimated. */
data class Places(val area: String, val measured: Long, val own: List<OwnPlace>, val next: List<NextPlace>) {
    constructor(j: JSONObject) : this(j.text("area"), j.optLong("measured"), j.list("ranks").map(::OwnPlace), j.list("next").map(::NextPlace))
}

/** All hours together. [running]: so many games add an hour per hour right now (PC v2.4.9+). [decimals]: as the PC program shows them (v2.7.3, up to 20 since v2.7.6).
 * [split]: from the fourth decimal on as hours, minutes, seconds, milliseconds ..., [rate] times a second (PC v2.7.6+). */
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
