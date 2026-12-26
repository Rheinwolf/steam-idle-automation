package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject
import java.text.DateFormat
import java.text.SimpleDateFormat
import java.util.Date
import java.util.GregorianCalendar
import java.util.Locale

/** A day in the calendar of the PC, sent as `2026-12-14`. The phone may be in another time zone, so it is never turned into a moment. */
data class Day(val year: Int, val month: Int, val day: Int) : Comparable<Day> {
    override fun compareTo(other: Day) = compareValuesBy(this, other, { it.year }, { it.month }, { it.day })
    /** As the phone writes dates. */
    fun text(locale: Locale): String = DateFormat.getDateInstance(DateFormat.SHORT, locale).format(GregorianCalendar(year, month - 1, day, 12, 0).time)

    companion object {
        private val iso = Regex("(\\d{4})-(\\d\\d)-(\\d\\d)")
        fun of(text: String): Day? = iso.matchEntire(text)?.destructured?.let { (y, m, d) -> Day(y.toInt(), m.toInt(), d.toInt()) }
            ?.takeIf { it.month in 1..12 && it.day in 1..length(it.year, it.month) }
        fun length(year: Int, month: Int) = GregorianCalendar(year, month - 1, 1).getActualMaximum(GregorianCalendar.DAY_OF_MONTH)
        fun months(locale: Locale): List<String> = SimpleDateFormat("LLL", locale).let { f -> (0..11).map { f.format(Date(GregorianCalendar(2026, it, 15, 12, 0).timeInMillis)) } }
    }
}

/** One game with its seconds; [appid] 0 = the PC hides the names. */
data class Duty(val appid: Int, val name: String, val seconds: Long)

private fun JSONObject.duties(key: String) = list(key).map { Duty(it.optInt("appid"), it.text("name"), it.optLong("seconds")) }
private fun JSONObject.longs(key: String, size: Int = 0): List<Long> =
    optJSONArray(key)?.let { a -> (0 until a.length()).map { a.optLong(it) } }.orEmpty().let { if (size == 0) it else List(size) { i -> it.getOrElse(i) { 0L } } }

/** Steam's own look at the year. [state]: ready, loading (ask again), signin, none, network, changed. */
class SteamReplay(j: JSONObject) {
    val state = j.text("state").takeIf { it in states } ?: "changed"
    /** Steam's page, and never any other. */
    val page = j.text("page").takeIf { it.startsWith("https://store.steampowered.com/replay/") }
    val seconds = j.optLong("seconds"); val sessions = j.optInt("sessions"); val games = j.optInt("games"); val fresh = j.optInt("new_games")
    val achievements = j.num("achievements")?.toInt()
    val streak = j.optInt("streak")
    val months = j.longs("months")
    val top = j.duties("top")

    private companion object { val states = setOf("ready", "loading", "signin", "none", "network", "changed") }
}

/** The personnel file of the PC, `GET /api/v1/review` (v5.1.5). */
class YearReview(j: JSONObject) {
    val year = j.optInt("year")
    val years = j.longs("years").map { it.toInt() }
    val humor: Boolean; val moves: Boolean; val steam: Boolean; val compare: Boolean
    init {
        val o = j.obj("options")
        humor = o.optBoolean("humor", true); moves = o.optBoolean("animate", true); steam = o.optBoolean("steam"); compare = o.optBoolean("compare", true)
    }
    val since = Day.of(j.text("since")); val until = Day.of(j.text("until"))
    val fromLog = j.optBoolean("from_log")
    val seconds = j.optLong("seconds"); val clock = j.optLong("clock"); val factor = j.optDouble("factor", 0.0)
    val games = j.optInt("games"); val most = j.optInt("most"); val longest = j.optLong("longest")
    val days: Map<Day, Long> = j.obj("days").let { d -> d.keys().asSequence().mapNotNull { k -> Day.of(k)?.let { it to d.optLong(k) } }.toMap() }
    val bestDay = j.optJSONObject("best_day")?.let { b -> Day.of(b.text("day"))?.let { it to b.optLong("seconds") } }
    val hours = j.longs("hours", 24)
    val top = j.duties("top")
    val unlocked = j.optInt("unlocked"); val unlockedGames = j.optInt("unlocked_games")
    val unlockMonths = j.longs("unlock_months", 12)
    val unlockDay = j.optJSONObject("unlock_day")?.let { b -> Day.of(b.text("day"))?.let { it to b.optInt("count") } }
    val unlockRead = j.optInt("unlock_read"); val unlockTotal = j.optInt("unlock_total")
    val free = j.optInt("free")
    val replay = j.optJSONObject("replay")?.let(::SteamReplay)

    val asking get() = steam && (replay == null || replay.state == "loading")
    val empty get() = seconds == 0L && unlocked == 0 && free == 0
    val sheets get() = Sheet.entries.filter { it != Sheet.Replay || steam }

    /** The letter of reference: only sentences whose numbers exist. */
    fun letter(say: (key: String, args: List<Any>) -> String, hours: (Long) -> String, number: (Int) -> String, day: (Day) -> String): List<String> = buildList {
        fun line(key: String, vararg args: Any) { add(say(key, args.toList())) }
        if (this@YearReview.seconds > 0 && since != null && until != null) {
            line("rv_l_start", day(since), day(until))
            line("rv_l_hours", hours(this@YearReview.seconds), hours(clock))
            if (most > 1) line("rv_l_most", number(most))
            if (longest >= 3600) line("rv_l_long", hours(longest))
        } else line("rv_note_none")
        if (unlocked > 0) line("rv_l_unlocked", number(unlocked))
        if (free > 0) line("rv_l_free", number(free))
        if (this@YearReview.seconds > 0) line("rv_l_end")
    }

    /** A day on the time card: the share of the busiest day, or null when nothing was recorded yet or the day has not come. */
    fun share(day: Day): Float? = if (since == null || until == null || day < since || day > until) null else (days[day] ?: 0L).toFloat() / (days.values.maxOrNull() ?: 1L).coerceAtLeast(1L)
    fun unknown(day: Day) = since == null || day < since
}

/** The pages of the file, in their order. */
enum class Sheet { Cover, Card, Shift, Duty, Medal, Letter, Replay }
