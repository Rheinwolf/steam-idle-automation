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
data class Places(val area: String, val measured: Long, val own: List<OwnPlace>, val next: List<NextPlace>, val areas: Map<String, Places> = emptyMap()) {
    constructor(j: JSONObject) : this(
        j.text("area"), j.optLong("measured"), j.list("ranks").map(::OwnPlace), j.list("next").map(::NextPlace),
        j.optJSONObject("areas")?.let { all -> AREAS.filter(all::has).associateWith { Places(all.getJSONObject(it)).copy(area = it) } }.orEmpty(),
    )

    /** The next places of another area (PC v3.0.0+): all of them are here already, nobody has to be asked. */
    fun of(area: String) = areas[area] ?: this

    companion object { val AREAS = listOf("country", "region", "world") }
}

/** The button of Steam Ladder (PC v3.0.0+), null = switched off there. The PC asks, the phone only shows it.
 * [wait]: seconds until it works again, [freshAt]: when Steam Ladder reads the hours again (0 = right away), [error]: how the last look went,
 * [requests] of [most] were sent in the last hour, [rereads]: the button may have the profile read again (off for patrons, PC v4.0.7). */
data class LadderAsk(val busy: Boolean, val error: String, val wait: Int, val freshAt: Long, val requests: Int = 0, val most: Int = 0, val rereads: Boolean = true) {
    constructor(j: JSONObject) : this(j.optBoolean("busy"), j.text("error"), j.optInt("wait"), j.optLong("fresh_at"), j.optInt("requests"), j.optInt("most"), j.optBoolean("rereads", true))

    /** Milliseconds until a tap works, when the PC said this at [read]. */
    fun left(read: Long, now: Long = System.currentTimeMillis()) = (wait * 1000L - (now - read)).coerceAtLeast(0)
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
