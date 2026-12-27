package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONArray
import org.json.JSONObject
import kotlin.math.roundToInt

/** The last thing a PC said, boiled down to what a widget shows (v3.1.0). Kept on the phone, so that the widget also has something to say without the PC. */
data class Glance(
    /** When the PC said so, and when it was last asked. 0 = never. */
    val time: Long, val tried: Long,
    /** Why the last question got no answer: '' = it did, [OFF] or a sentence for the user. */
    val trouble: String,
    val playtime: Playtime, val achievements: Achievements, val free: Free, val games: List<Game>,
    /** this phone may start and stop things there */
    val may: Boolean,
) {
    constructor(s: Status, now: Long) : this(now, now, "", s.playtime, s.achievements, s.free, s.active, s.me?.may("playtime_start") != false)
    constructor(j: JSONObject) : this(
        j.optLong("time"), j.optLong("tried"), j.text("trouble"), Playtime(j.obj("playtime")), Achievements(j.obj("achievements")), Free(j.obj("free")),
        j.list("games").map(::Game), j.optBoolean("may"),
    )

    val known get() = time > 0

    /** In the words of the PC, so that the same classes can read it again. */
    fun json(): JSONObject = JSONObject().put("time", time).put("tried", tried).put("trouble", trouble).put("may", may)
        .put("playtime", playtime.run {
            JSONObject().put("running", running).put("standby", standby).put("slots", slots).put("active", active).put("open", open).put("done", done).put("total", total)
                .put("progress", progress.toDouble()).put("eta", eta).put("eta_sub", etaSub).put("paused", paused)
        })
        .put("achievements", achievements.run {
            JSONObject().put("running", running).put("standby", standby).put("slots", slots).put("active", active).put("open_games", open).put("unlocked", unlocked)
                .put("total", total).put("eta", eta).put("paused", paused)
        })
        .put("free", free.run { JSONObject().put("running", running).put("available", available).put("waiting", waiting).put("claimed", claimed).put("total", total) })
        .put("games", JSONArray(games.map { g ->
            JSONObject().put("appid", g.appid).put("name", g.name).put("mode", g.mode).put("state", g.state).put("hours", g.hours).put("target_hours", g.targetHours)
                .put("progress", g.progress.toDouble()).put("ach_unlocked", g.achUnlocked).put("ach_total", g.achTotal)
        }))

    /** What somebody who looks at the widget would notice. The clock alone does not count. */
    fun face(): List<Any> = listOf(
        trouble, may, playtime.running, playtime.standby, playtime.paused, (playtime.progress * 1000).roundToInt(), playtime.done, playtime.total, playtime.eta, playtime.active,
        achievements.running, achievements.paused, achievements.unlocked, achievements.total, achievements.eta, free.running, free.waiting, free.claimed,
    ) + games.map { "${it.appid} ${it.mode} ${(it.progress * 100).roundToInt()}" }

    /** Something began or ended: worth showing at once. */
    fun turned(old: Glance) = (trouble.isEmpty() != old.trouble.isEmpty()) || playtime.running != old.playtime.running || achievements.running != old.achievements.running ||
        free.running != old.free.running || games.map { it.appid }.toSet() != old.games.map { it.appid }.toSet()

    companion object {
        const val OFF = "off"
        val none = Glance(JSONObject())
        /** No answer: the numbers from before stay, with their time. */
        fun without(old: Glance?, why: String, now: Long) = (old ?: none).copy(tried = now, trouble = why)
    }
}

/** How one widget looks and what it shows. Every widget on the home screen has its own. */
data class WidgetLook(
    /** `auto` = the main PC, or the id of a PC */
    val pc: String = "auto",
    /** `playtime`, `achievements`, `free` or `all` */
    val part: String = "playtime",
    val covers: Boolean = true, val button: Boolean = true,
    /** `system`, `light` or `dark` */
    val scheme: String = "system",
    val wallpaper: Boolean = true,
    /** how much of the wallpaper shines through, in percent; size of the writing in percent */
    val clear: Int = 0, val size: Int = 100,
    /** at most so many games, 0 = none */
    val games: Int = 8,
    /** `soon` = nearly done first, `far` = the other way round, `pc` = as the PC lists them */
    val order: String = "soon",
    /** beside a game: `share`, `hours` or `left` */
    val value: String = "share",
    /** the covers fill with colour as far as the game has come */
    val fill: Boolean = true,
    val name: Boolean = true, val eta: Boolean = true, val time: Boolean = true, val refresh: Boolean = true,
    /** minutes between two questions to the PC, 0 = never by itself; [spare]: not while the battery is low */
    val every: Int = 30, val spare: Boolean = true,
    /** what a tap opens: the matching `page` or the start page of the PC (`home`) */
    val tap: String = "page",
) {
    fun json(): JSONObject = JSONObject().put("pc", pc).put("part", part).put("covers", covers).put("button", button).put("scheme", scheme).put("wallpaper", wallpaper)
        .put("clear", clear).put("size", size).put("games", games).put("order", order).put("value", value).put("fill", fill).put("name", name).put("eta", eta).put("time", time)
        .put("refresh", refresh).put("every", every).put("spare", spare).put("tap", tap)

    /** The games of this part in the wanted order, all of them. */
    fun pick(g: Glance): List<Game> {
        val mine = if (part == "all" || part == "free") emptyList() else g.games.filter { it.mode.ifEmpty { "playtime" } == part }
        return when (order) { "soon" -> mine.sortedByDescending { it.progress }; "far" -> mine.sortedBy { it.progress }; else -> mine }
    }

    companion object {
        val parts = listOf("playtime", "achievements", "free", "all")
        val orders = listOf("soon", "far", "pc")
        val values = listOf("share", "hours", "left")
        val paces = listOf(15, 30, 60, 180, 360, 0)

        fun of(j: JSONObject): WidgetLook {
            val d = WidgetLook()
            fun <T> one(value: T, of: Collection<T>, other: T) = if (value in of) value else other
            return WidgetLook(
                pc = j.text("pc").ifEmpty { "auto" }, part = one(j.text("part"), parts, d.part), covers = j.optBoolean("covers", true), button = j.optBoolean("button", true),
                scheme = one(j.text("scheme"), setOf("light", "dark"), "system"), wallpaper = j.optBoolean("wallpaper", true),
                clear = j.optInt("clear").coerceIn(0, 100), size = j.optInt("size", 100).coerceIn(80, 140), games = j.optInt("games", d.games).coerceIn(0, 12),
                order = one(j.text("order"), orders, d.order), value = one(j.text("value"), values, d.value), fill = j.optBoolean("fill", true),
                name = j.optBoolean("name", true), eta = j.optBoolean("eta", true), time = j.optBoolean("time", true), refresh = j.optBoolean("refresh", true),
                every = one(j.optInt("every", d.every), paces, d.every), spare = j.optBoolean("spare", true), tap = one(j.text("tap"), setOf("home"), "page"),
            )
        }
    }
}

/** What fits into a widget of so many dp: the numbers first, then as many games as there is room for. */
data class WidgetPlan(
    val shape: Shape, val rows: Int, val line: Boolean, val eta: Boolean, val foot: Boolean,
    /** How wide the numbers may get, and what still has room beside them in a [Shape.Strip]. */
    val room: Int, val words: Boolean = true, val look: Boolean = true, val play: Boolean = true,
) {
    enum class Shape { Strip, Tall, Wide }

    companion object {
        /** [count]: games there are, [scale]: how much larger than usual the writing is. */
        fun of(width: Int, height: Int, look: WidgetLook, count: Int, scale: Float = 1f): WidgetPlan {
            val most = minOf(count, look.games)
            val row = if (look.covers) maxOf(46f, 34 * scale) else 34 * scale
            if (height < 100) {
                val free = width - 38 - 64 * scale
                val play = look.button && free >= 100; val again = look.refresh && free >= 190
                return WidgetPlan(Shape.Strip, 0, true, false, false, if (free >= 45) (64 * scale).toInt() else width - 50, words = free >= 45, look = again, play = play)
            }
            // edges, the line with the buttons, the big number and the bar are always there
            var left = height - (24 + 34 + 40 * scale + 14)
            fun take(want: Boolean, high: Float) = (want && left >= high).also { if (it) left -= high }
            val line = take(true, 17 * scale); val eta = take(look.eta, 17 * scale); val foot = take(look.time, 17 * scale)
            if (width >= 280 && height < 260 && most > 0)
                return WidgetPlan(Shape.Wide, ((height - 24) / row).toInt().coerceIn(1, most), line, eta, foot, (width - 44) * 5 / 11)
            return WidgetPlan(Shape.Tall, ((left - 8) / row).toInt().coerceIn(0, most), line, eta, foot, width - 32)
        }
    }
}
