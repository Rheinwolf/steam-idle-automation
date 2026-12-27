package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

/** What idling costs in electricity (PC v3.0.9+). The PC estimates it, the phone only shows it.
 * [main]: the period its owner wants to see first, [extraWatts]: what counts while the PC would be on anyway, null = never the case,
 * [around]: 30 days day and night, [perThousand]: 1,000 game hours. */
data class Cost(
    val currency: String, val main: String, val typical: Boolean, val since: Long, val watts: Double, val price: Double,
    val extraWatts: Double?, val around: Double, val perThousand: Double?, val periods: List<Period>,
) {
    data class Period(val key: String, val cost: Double, val kwh: Double)

    constructor(j: JSONObject) : this(
        j.text("currency").ifEmpty { "EUR" }, j.text("main"), j.optBoolean("typical"), j.optLong("since"), j.num("watts") ?: 0.0, j.num("price") ?: 0.0,
        j.num("extra_watts"), j.num("around") ?: 0.0, j.num("per_thousand"),
        KEYS.mapNotNull { key -> j.optJSONObject("periods")?.optJSONObject(key)?.let { Period(key, it.num("cost") ?: 0.0, it.num("kwh") ?: 0.0) } },
    )

    /** The amount for the headline. */
    val first get() = periods.firstOrNull { it.key == main } ?: periods.firstOrNull()

    companion object { val KEYS = listOf("today", "week", "month", "year", "all") }
}
