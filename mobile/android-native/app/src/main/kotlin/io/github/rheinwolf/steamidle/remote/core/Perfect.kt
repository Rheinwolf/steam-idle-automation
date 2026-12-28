package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

/** A game that was at 100 %. [kind]: new (more achievements), gone (reset) or old (open since before the PC began to watch). [back] and [free] in Unix seconds, 0 = no. */
data class LostGame(val appid: Int, val name: String, val kind: String, val before: Int, val total: Int, val unlocked: Int, val at: Long, val back: Long, val free: Long, val muted: Boolean) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("name"), j.text("kind"), j.optInt("before"), j.optInt("total"), j.optInt("unlocked"), j.optLong("at"), j.optLong("back"), j.optLong("free"), j.optBoolean("muted"),
    )
    /** The achievements mode of the PC can still be told to take it. */
    val waits get() = back == 0L && free == 0L
}

/** "perfect" in the details of the PC (v3.2.0): games that lost their 100 %. [good]: when Steam answered last, in Unix seconds. */
data class Perfect(val on: Boolean, val count: Int, val open: Int, val good: Long, val busy: Boolean, val error: String, val again: String, val waitDays: Int, val games: List<LostGame>) {
    constructor(j: JSONObject) : this(
        j.optBoolean("on"), j.optInt("perfect"), j.optInt("open"), j.optLong("good"), j.optBoolean("busy"), j.text("error"), j.text("again"), j.optInt("wait_days"), j.list("games").map(::LostGame),
    )
    /** Until when the PC waits with [g], in Unix seconds; 0 = it waits for the person. */
    fun until(g: LostGame): Long = if (on && again == "wait" && g.kind != "old") g.at + waitDays * 86_400L else 0L
}
