package io.github.rheinwolf.steamidle.remote.core

import kotlin.math.roundToLong

/**
 * The total playtime with up to 20 decimals (v5.1.4): the same rules as rank_digits.py of the PC program.
 * Whole nanoseconds, because a Double carries about eleven decimals only. No clock measures ps, fs and as: they are pure show.
 */
object RankDigits {
    const val MOST = 20
    const val PLAIN = 3
    const val HOUR = 3_600_000_000_000L
    private val units = listOf("ms", "µs", "ns", "ps", "fs", "as")

    /** [clock]: "21 min · 04 s", [small]: "318 ms · 052 µs". */
    data class Split(val hours: Long, val clock: String, val small: String)

    /** The start is rounded to microseconds: finer, a Double only has noise. */
    fun nanoseconds(hours: Double, running: Int = 0, seconds: Double = 0.0): Long =
        (hours * 3_600_000_000.0).coerceIn(0.0, 9e15).roundToLong() * 1000 +
            running.coerceIn(0, 1000) * (seconds.coerceIn(0.0, 86_400.0) * 1_000_000_000.0).roundToLong()

    /** How many units below a second belong to so many decimals: 4 to 6 end at ms ... 19 and 20 at as. */
    fun groups(decimals: Int) = ((decimals - 1) / 3).coerceIn(0, units.size)

    fun split(ns: Long, decimals: Int, show: () -> Int): Split {
        val rest = ns % HOUR
        val real = listOf(rest / 1_000_000 % 1000, rest / 1000 % 1000, rest % 1000)
        val small = units.take(groups(decimals)).mapIndexed { i, unit -> "${pad(real.getOrNull(i) ?: show().toLong(), 3)} $unit" }
        return Split(ns / HOUR, "${pad(rest / 60_000_000_000, 2)} min · ${pad(rest / 1_000_000_000 % 60, 2)} s", small.joinToString(" · "))
    }

    /** The decimals of the hours, digit by digit and never rounded up. */
    fun fraction(ns: Long, decimals: Int): String = buildString {
        var rest = ns % HOUR
        repeat(decimals) { append(rest * 10 / HOUR); rest = rest * 10 % HOUR }
    }

    private fun pad(n: Long, width: Int) = n.toString().padStart(width, '0')
}
