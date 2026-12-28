package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// What was paid for the games, `GET /api/v1/paid` (PC v3.3.0). The PC reads it from Steam and counts, the phone only shows it and keeps nothing.

/** What the page wants to see. [show]: all, refund = what Steam still takes back, unknown = no game found for it. */
data class PaidAsk(val show: String = ALL, val words: String = "") {
    fun query(offset: Int, limit: Int): Map<String, String> = buildMap {
        put("show", show)
        if (words.isNotBlank()) put("q", words.trim())
        put("offset", "$offset"); put("limit", "$limit")
    }

    companion object { const val ALL = "all"; const val REFUND = "refund"; const val UNKNOWN = "unknown"; val SHOWS = listOf(ALL, REFUND, UNKNOWN) }
}

/** One bought item. [of]: the game when it is called otherwise. [guess]: shared out of a cart. [perHour] below 0 = not known. [until]: Steam takes it back until then, 0 = no longer. */
data class PaidRow(
    val appid: Int, val name: String, val of: String, val at: Long, val kind: String, val cents: Long, val currency: String,
    val guess: Boolean, val back: Boolean, val extra: Boolean, val known: Boolean, val hours: Double, val perHour: Double, val until: Long,
) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("name"), j.text("of"), j.optLong("at"), j.text("kind"), j.optLong("cents"), j.text("currency").ifEmpty { "EUR" },
        j.optBoolean("guess"), j.optBoolean("back"), j.optBoolean("extra"), j.optBoolean("known", true), j.optDouble("hours", 0.0), j.optDouble("per_hour", -1.0), j.optLong("until"),
    )
}

/** One answer: the sums and one part of the list. [at]: when the PC read Steam's page, 0 = never. */
class PaidPage(j: JSONObject) {
    val at = j.optLong("at"); val running = j.optBoolean("running")
    val error = j.text("error").let { if (it.isEmpty() || it in errors) it else "net" }
    val currency = j.text("currency").ifEmpty { "EUR" }
    val spent = j.optLong("spent"); val refunded = j.optLong("refunded"); val games = j.optInt("games"); val unknown = j.optInt("unknown"); val refundable = j.optInt("refundable")
    val perHour = j.optDouble("per_hour", -1.0)
    val years = j.list("years").map { it.optInt("year") to it.optLong("cents") }
    val total = j.optInt("total"); val offset = j.optInt("offset")
    val items = j.list("items").map(::PaidRow)

    private companion object { val errors = setOf("login", "page", "net", "other") }
}
