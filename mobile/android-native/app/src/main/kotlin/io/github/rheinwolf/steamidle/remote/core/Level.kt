package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// The Steam level and the cheapest way to the next one, `GET /api/v1/level` (PC v3.3.5). The PC asks Steam and does the sums; nothing is ever bought.

/** Badge levels to make for one badge: [more] of them for [cents], which takes [pieces] cards. [current]: its prices are young enough to buy by them. */
data class LevelRow(val key: String, val appid: Int, val name: String, val foil: Boolean, val level: Int, val more: Int, val cents: Int, val pieces: Int, val current: Boolean) {
    constructor(j: JSONObject) : this(j.text("key"), j.optInt("appid"), j.text("name"), j.optBoolean("foil"), j.optInt("level"), j.optInt("more"), j.optInt("cost"), j.optInt("pieces"), j.optBoolean("current"))
}

/** One answer: the level, the way to [goal] and one part of the list. [at] 0 = Steam has never been asked, [cardsAt] 0 = the badges have never been read. */
class LevelPage(j: JSONObject) {
    val at = j.optLong("at"); val running = j.optBoolean("running")
    val error = j.text("error").let { if (it.isEmpty() || it in errors) it else "net" }
    val level = j.optInt("level"); val xp = j.optInt("xp"); val into = j.optInt("into"); val span = maxOf(1, j.optInt("span", 100))
    val gained = j.optInt("gained"); val days = j.optInt("days"); val on = j.text("on")
    val goal = j.optInt("goal"); val need = j.optInt("need"); val steps = j.optInt("steps"); val free = j.optInt("free"); val cents = j.optInt("cost"); val reaches = j.optInt("reaches")
    val held = j.optBoolean("held"); val unpriced = j.optInt("unpriced"); val opened = j.optInt("opened")
    val friends = j.optInt("friends"); val showcases = j.optInt("showcases"); val booster = j.optInt("booster")
    val badges = j.optInt("badges"); val cardsXp = j.optInt("cards_xp"); val foilXp = j.optInt("foil_xp"); val otherXp = j.optInt("other_xp"); val rare = j.text("rare"); val rarePeople = j.optInt("rare_people")
    val login = j.optBoolean("login"); val job = j.text("job"); val done = j.optInt("done"); val of = j.optInt("of"); val wait = j.optInt("wait")
    val trouble = j.text("trouble").let { if (it.isEmpty() || it in troubles) it else "unknown" }
    val cardsAt = j.optLong("cards_at"); val currency = j.text("currency").ifEmpty { "EUR" }
    val total = j.optInt("total"); val offset = j.optInt("offset"); val items = j.list("items").map(::LevelRow)
    /** Reasons and how many badges each holds back, null = the PC is too old to say. */
    val out: List<Pair<String, Int>>? = j.optJSONObject("out")?.let { o -> OUT.map { it to o.optInt(it) }.filter { it.second > 0 } }
    val left get() = maxOf(0, span - into)
    val reading get() = job.isNotEmpty()
    /** The PC is still at it: ask again soon. */
    val busy get() = running || reading

    companion object {
        private val errors = setOf("nokey", "noid", "key", "net", "private"); private val troubles = setOf("login", "limit", "offline", "refused", "unknown", "changed")
        /** Why a badge is left out of the list (PC v3.7.5), as the PC sorts them. */
        val OUT = listOf("drops", "foil", "level", "skipped", "dear", "sale")
        const val NEXT = "next"; const val TEN = "ten"; const val OWN = "own"; val GOALS = listOf(NEXT, TEN, OWN); const val TOP = 5000

        /** The next level that ends in 0. */
        fun ten(level: Int) = (level / 10 + 1) * 10
        /** Which of [GOALS] a goal is. */
        fun kind(goal: Int, level: Int) = when (goal) { level + 1 -> NEXT; ten(level) -> TEN; else -> OWN }
        /** A typed level, null = none. */
        fun typed(words: String): Int? = words.trim().toIntOrNull()?.takeIf { it in 1..TOP }
    }
}
