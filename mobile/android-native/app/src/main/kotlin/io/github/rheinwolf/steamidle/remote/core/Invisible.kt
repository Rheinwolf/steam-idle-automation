package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

/** "invisible" in the details of the PC (v3.2.9): what the Steam friends see while games idle.
 * [phase]: idle, hiding, hidden, back (the old status comes back in [left] seconds), showing or failed ([why]).
 * [sure]: Steam has confirmed the status. [skip]: the person wants to be seen until this run is over. */
data class Invisible(val on: Boolean, val phase: String, val status: String, val why: String, val sure: Boolean, val skip: Boolean, val left: Int) {
    constructor(j: JSONObject) : this(j.optBoolean("on"), j.text("phase"), j.text("status"), j.text("why"), j.optBoolean("sure"), j.optBoolean("skip"), j.optInt("left"))

    val hidden get() = phase == "hidden" || phase == "back"

    /** One or two sentences: the name of a text and what goes into its gap, "" = nothing. */
    val lines: List<Pair<String, String>> get() = when {
        phase == "failed" -> listOf("iv_why_${if (why in WHY) why else "open"}" to (if (why == "stuck") name else ""))
        hidden && status.isNotEmpty() -> listOfNotNull("iv_st_hidden" to name, if (phase == "back") "iv_st_back" to "$left" else if (sure) null else "iv_unsure" to "")
        phase != "idle" -> listOf("iv_st_busy" to "")
        else -> listOf((if (skip) "iv_st_skip" else "iv_st_idle") to "")
    }

    /** The text with the name of [status]; the odd ones (trade, play) are shown by Steam as online too. */
    private val name get() = "iv_s_${if (status in NAMES) status else "online"}"

    private companion object { val NAMES = listOf("invisible", "offline", "away", "busy"); val WHY = listOf("unknown", "refused", "open", "stuck") }
}
