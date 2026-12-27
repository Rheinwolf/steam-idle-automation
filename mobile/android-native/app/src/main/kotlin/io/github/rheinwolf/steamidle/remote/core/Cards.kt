package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

/** A game that still has trading cards to give. [state]: running, warming or waiting. [warm] and [next] in minutes, null = the PC does not know. */
data class CardGame(val appid: Int, val name: String, val drops: Int, val hours: Double, val state: String, val warm: Int?, val next: Int?) {
    constructor(j: JSONObject) : this(j.optInt("appid"), j.text("name"), j.optInt("drops"), j.optDouble("hours", 0.0), j.text("state"), j.num("warm")?.toInt(), j.num("next")?.toInt())
}

/** A card that has arrived; [card] is empty when Steam did not say which one. */
data class CameCard(val at: Long, val appid: Int, val name: String, val card: String, val left: Int) {
    constructor(j: JSONObject) : this(j.optLong("at"), j.optInt("appid"), j.text("name"), j.text("card"), j.optInt("left"))
}

/** "cards" in the details of the PC (v3.0.4): every open trading card in one sweep. */
data class Cards(
    val on: Boolean, val stopping: Boolean, val paused: Boolean, val loading: Boolean, val loaded: Boolean, val ready: Boolean, val hold: Boolean, val error: String,
    val games: List<CardGame>, val count: Int, val drops: Int, val minutes: Int?, val arrived: Int, val came: List<CameCard>,
) {
    constructor(j: JSONObject) : this(
        j.optBoolean("on"), j.optBoolean("stopping"), j.optBoolean("paused"), j.optBoolean("loading"), j.optBoolean("loaded"), j.optBoolean("ready"), j.optBoolean("hold"), j.text("error"),
        j.list("games").map(::CardGame), j.optInt("count"), j.optInt("drops"), j.num("minutes")?.toInt(), j.optInt("arrived"), j.list("came").map(::CameCard),
    )
    /** The next card comes from this one. */
    val now get() = games.filter { it.state == "running" && it.next != null }.minByOrNull { it.next!! } ?: games.firstOrNull { it.state != "waiting" }
}
