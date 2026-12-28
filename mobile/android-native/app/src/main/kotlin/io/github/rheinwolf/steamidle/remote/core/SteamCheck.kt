package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// Does Steam still answer the PC as expected? `GET /api/v1/steamcheck` (PC v3.3.7). The PC asks Steam and sends every text in the language of the phone.

/** One question to Steam: what the PC asked, what became of it and what needs the answer. [good]: when everything was as expected for the last time, 0 = never. */
data class CheckRow(val id: String, val group: String, val name: String, val uses: String, val state: String, val text: String, val why: String, val tech: String, val slow: Boolean, val good: Long) {
    constructor(j: JSONObject) : this(j.text("id"), j.text("group"), j.text("name"), j.text("uses"), j.text("state"), j.text("text"), j.text("why"), j.text("tech"), j.optBoolean("slow"), j.optLong("good"))

    val fine get() = state in setOf("ok", "empty")
    /** Nobody asked: nothing to ask with, switched off, or not yet. */
    val skipped get() = state in setOf("nokey", "nologin", "off", "new")
    val changed get() = state == "changed"
}

/** One answer. [at] 0 = Steam has never been checked; while [running] the question [n] of [of] is on its way. */
class CheckPage(j: JSONObject) {
    val at = j.optLong("at"); val running = j.optBoolean("running"); val asking = j.text("asking"); val n = j.optInt("n"); val of = j.optInt("of")
    val good = j.optInt("good"); val changed = j.optInt("changed"); val trouble = j.optInt("trouble"); val skipped = j.optInt("skipped")
    val report = j.text("report"); val items = j.list("items").map(::CheckRow)
    private val names = j.optJSONObject("groups") ?: JSONObject()
    /** The rows under their headlines, in the PC's order. */
    val groups get() = items.groupBy { it.group }.map { (g, rows) -> names.text(g).ifEmpty { g } to rows }
}
