package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONArray
import org.json.JSONObject

// The answers of the remote API v1 (docs/REMOTE_API.md). A missing field gets a harmless default, so older PCs keep working.

fun JSONObject.obj(key: String): JSONObject = optJSONObject(key) ?: JSONObject()
fun JSONObject.num(key: String): Double? = (opt(key) as? Number)?.toDouble()
fun JSONObject.text(key: String): String = if (isNull(key)) "" else optString(key)
fun JSONArray?.objects(): List<JSONObject> = if (this == null) emptyList() else (0 until length()).mapNotNull { optJSONObject(it) }
fun JSONObject.list(key: String): List<JSONObject> = optJSONArray(key).objects()

data class Ping(val app: String, val version: String, val api: Int, val name: String, val capabilities: Set<String>) {
    constructor(j: JSONObject) : this(
        j.text("app"), j.text("version"), j.optInt("api", 1), j.text("name"),
        j.optJSONArray("capabilities")?.let { a -> (0 until a.length()).mapTo(HashSet()) { a.optString(it) } }.orEmpty(),
    )
    /** Buttons are shown only for what the PC announces (nothing announced = old PC, show all). */
    fun can(action: String) = capabilities.isEmpty() || "action:$action" in capabilities
    fun has(what: String) = what in capabilities
}

/** State and channel of the messages through ntfy. [topic] is empty when the line is not encrypted. */
data class PushInfo(val enabled: Boolean, val topic: String, val server: String, val subscribe: String, val state: String, val error: String, val whenTo: WhenTo? = null) {
    constructor(j: JSONObject) : this(
        j.optBoolean("enabled"), j.text("topic"), j.text("server"), j.text("subscribe"), j.text("state"), j.text("error"), j.optJSONObject("when")?.let(::WhenTo),
    )
}

/** One by one or combined: the PC (v2.9.6+) collects for all its phones. [versions]: the same for new versions of the program, empty = an older PC (v4.0.2). */
data class WhenTo(val way: String, val quiet: Int, val most: Int, val every: Int, val hour: Int, val versions: String = "", val versionHours: Int = 6, val versionHour: Int = 18) {
    constructor(j: JSONObject) : this(j.text("way"), j.optInt("quiet_minutes", 5), j.optInt("max_minutes", 60), j.optInt("every_minutes", 60), j.optInt("hour", 18), j.text("ver_way"), j.optInt("ver_hours", 6), j.optInt("ver_hour", 18))
}

/** The Steam sign-in the PC hands to this phone. [url] is empty until Steam has answered; [screen] = the PC shows the code itself (v3.7.3). */
data class LoginInfo(val state: String = "idle", val url: String = "", val device: String = "", val text: String = "", val screen: Boolean = false) {
    constructor(j: JSONObject) : this(
        j.text("state").ifEmpty { "idle" }, j.text("url").takeIf { steam.matches(it) }.orEmpty(), j.text("device"), j.text("text"), j.optBoolean("screen"),
    )
    val busy get() = state !in setOf("idle", "done", "failed")
    private companion object { val steam = Regex("^https://s\\.team/q/\\d{1,4}/\\d{1,20}$") } // only ever Steam's own sign-in
}

data class RemoteEvent(val seq: Int, val kind: String, val appid: Int = 0, val name: String = "", val text: String = "", val count: Int = 0, val names: List<String> = emptyList(), val test: Boolean = false, val single: Boolean = false) {
    constructor(j: JSONObject) : this(
        j.optInt("seq"), j.text("kind"), j.optInt("appid"), j.text("name"), j.text("text"), j.optInt("count"),
        j.optJSONArray("names")?.let { a -> List(a.length()) { a.optString(it) }.filter(String::isNotEmpty) }.orEmpty(), // PC v2.9.6+
        j.optBoolean("test"), j.optBoolean("single"),
    )
}

/** [wait]: seconds the PC was ready to wait for news, 0 = it answered at once. [single]: the user wants every message on its own. */
data class EventPage(val seq: Int, val events: List<RemoteEvent>, val wait: Int, val single: Boolean = false) {
    constructor(j: JSONObject) : this(j.optInt("seq"), j.list("events").map(::RemoteEvent), j.optInt("wait"), j.optBoolean("single"))
}

data class Game(
    val appid: Int, val name: String, val mode: String = "", val state: String = "", val hours: Double? = null,
    val targetHours: Double? = null, val progress: Float = 0f, val achUnlocked: Int = 0, val achTotal: Int = -1, val detail: String = "",
) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("name").ifEmpty { "${j.optInt("appid")}" }, j.text("mode"), j.text("state"), j.num("hours"),
        j.num("target_hours"), (j.num("progress") ?: 0.0).toFloat().coerceIn(0f, 1f), j.optInt("ach_unlocked"), j.optInt("ach_total", -1), j.text("detail"),
    )
    val running get() = state == "running"
}

/** [etaAll], [etaAllSub], [coming] and [progressAll] count what Free Packages still brings (v3.7.2); empty while nothing is to come and on an older PC. */
data class Playtime(
    val running: Boolean, val standby: Boolean, val slots: Int, val active: Int, val open: Int, val done: Int, val total: Int,
    val progress: Float, val eta: String, val etaSub: String, val paused: String,
    val etaAll: String = "", val etaAllSub: String = "", val coming: Int = 0, val progressAll: Float = 0f,
) {
    constructor(j: JSONObject) : this(
        j.optBoolean("running"), j.optBoolean("standby"), j.optInt("slots"), j.optInt("active"), j.optInt("open"), j.optInt("done"),
        j.optInt("total"), (j.num("progress") ?: 0.0).toFloat().coerceIn(0f, 1f), j.text("eta").whole(), j.text("eta_sub"), j.text("paused"),
        j.text("eta_all").whole(), j.text("eta_all_sub"), j.optInt("coming"), (j.num("progress_all") ?: 0.0).toFloat().coerceIn(0f, 1f),
    )
}

data class Achievements(
    val running: Boolean, val standby: Boolean, val slots: Int, val active: Int, val open: Int, val unlocked: Int, val total: Int, val eta: String, val paused: String,
) {
    constructor(j: JSONObject) : this(
        j.optBoolean("running"), j.optBoolean("standby"), j.optInt("slots"), j.optInt("active"), j.optInt("open_games"), j.optInt("unlocked"),
        j.optInt("total"), j.text("eta").whole(), j.text("paused"),
    )
    val progress get() = if (total > 0) unlocked.toFloat() / total else 0f
}

/** [login]: '' (older PC), off, ok, none, needed or running. [loginEnds]: when a sign-in ends that cannot renew itself any more, 0 = all is well (v3.7.3). */
data class Free(
    val running: Boolean, val available: Boolean, val waiting: Int, val claimed: Int, val skipped: Int, val total: Int, val session: Int,
    val pause: String, val pauseUntil: Long, val login: String, val loginEnds: Long = 0,
) {
    constructor(j: JSONObject) : this(
        j.optBoolean("running"), j.optBoolean("available", true), j.optInt("waiting"), j.optInt("claimed"), j.optInt("skipped"),
        j.optInt("total"), j.optInt("claimed_session"), j.text("pause_reason"), j.optLong("pause_until"), j.text("login"), j.optLong("login_ends"),
    )
    /** Hours until then, at least 1; 0 = nothing to warn about. */
    fun endsIn(now: Long = System.currentTimeMillis()): Int {
        val left = loginEnds - now / 1000.0
        return if (loginEnds > 0 && left > 0 && login == "ok") maxOf(1, Math.round(left / 3600).toInt()) else 0
    }
}

/** One line of the check list after an outage: [mark] is ok, waiting, missing, unsure or info, [key] the name of its text. */
data class NetLine(val mark: String, val key: String, val count: Int)

/** What came of an outage of the PC's internet: how long it was gone and what arrived at Steam. The PC words it, the phone translates. */
data class NetReport(val id: Long, val start: Long, val end: Long, val seconds: Long, val done: Boolean, val verdict: String, val title: String, val sub: String, val lines: List<NetLine>) {
    constructor(j: JSONObject) : this(
        j.optLong("id"), j.optLong("start"), j.optLong("end"), j.optLong("seconds"), j.text("state") == "done", j.text("verdict"), j.text("title"), j.text("sub"),
        j.optJSONArray("lines")?.let { a -> (0 until a.length()).mapNotNull { a.optJSONArray(it) } }.orEmpty().map { NetLine(it.optString(0), it.optString(1), it.optInt(2)) },
    )
}

/** [state]: off, online, offline or checking. [board]: the user wants to see the report over the app once. */
data class Net(val state: String, val seconds: Long, val board: Boolean, val report: NetReport?) {
    constructor(j: JSONObject) : this(j.text("state"), j.optLong("seconds"), j.optBoolean("board", true), j.optJSONObject("report")?.let(::NetReport))
}

/** What this phone is to the PC and what it may do there; a PC before v2.5.7 does not say. */
data class Me(val id: String, val role: String, val login: Boolean, val log: Boolean, val road: String, val friends: Boolean = false, val friendAch: Boolean = false, val paid: Boolean = false, val wishes: Boolean = false, val saves: Boolean = false, val level: Boolean = false, val check: Boolean = false, val shots: Boolean = false, val room: Boolean = false, val diary: Boolean = false, val trophies: Boolean = false, val pile: Boolean = false, val downloads: Boolean = false, val gone: Boolean = false, val addons: Boolean = false, val launch: Boolean = false, val players: Boolean = false, val cloud: Boolean = false, val jotter: Boolean = false, val shops: Boolean = false, val companions: Boolean = false, val mods: Boolean = false, val night: Boolean = false) {
    constructor(j: JSONObject) : this(j.text("id"), j.text("role"), j.optBoolean("login", true), j.optBoolean("log", true), j.text("road").ifEmpty { "-" }, j.optBoolean("friends"), j.optBoolean("friend_ach"), j.optBoolean("paid"), j.optBoolean("wishes"), j.optBoolean("saves"), j.optBoolean("level"), j.optBoolean("steam_check"), j.optBoolean("shots"), j.optBoolean("room"), j.optBoolean("diary"), j.optBoolean("trophies"), j.optBoolean("pile"), j.optBoolean("downloads"), j.optBoolean("gone"), j.optBoolean("addons"), j.optBoolean("launch"), j.optBoolean("players"), j.optBoolean("cloud"), j.optBoolean("jotter"), j.optBoolean("shops"), j.optBoolean("companions"), j.optBoolean("mods"), j.optBoolean("night"))
    val admin get() = role == "admin"
    fun may(action: String) = role != "read" && (login || !action.startsWith("steam_login"))
}

/** A paired phone, as an admin phone sees it. */
data class Paired(val id: String, val name: String, val facts: String, val role: String, val seen: Long, val way: String) {
    constructor(j: JSONObject) : this(
        j.text("id"), j.text("name"), listOf(j.text("model").takeIf { it != j.text("name") }.orEmpty(), j.text("os"), j.text("app").let { if (it.isEmpty()) "" else "v$it" }).filter { it.isNotEmpty() }.joinToString(" · "),
        j.text("role"), j.optLong("seen"), j.text("way"),
    )
}

/** The QR code with which an admin phone lets another one in (v2.8.8); [link] is empty while there is none, [why] says why there can be none. */
data class Invitation(val why: String, val link: String, val role: String, val until: Long, val left: Int, val minutes: Int, val count: Int) {
    constructor(j: JSONObject) : this(j.text("why"), j.text("link"), j.text("role").ifEmpty { "control" }, j.optLong("until"), j.optInt("left"), j.optInt("minutes", 10), j.optInt("count", 1))
}

/** [shared]: everybody who comes in with the shared pairing code, null while nobody does. [invite]: null on a PC before v2.8.8. */
data class Fleet(val phones: List<Paired>, val shared: Paired?, val invite: Invitation?) {
    constructor(j: JSONObject) : this(j.list("phones").map(::Paired), Paired(j.obj("shared")).takeIf { it.seen > 0 }, j.optJSONObject("invite")?.let(::Invitation))
}

data class Status(
    val app: String, val os: String, val version: String, val host: String, val libraryTotal: Int, val libraryLoading: Boolean, val librarySource: String,
    val playtime: Playtime, val achievements: Achievements,
    val free: Free, val active: List<Game>, val tripwire: JSONObject?, val events: JSONObject?,
    val net: Net?, val me: Me?, val boom: Boom?, val lists: JSONObject?, val hidden: Int = 0, val sale: Sale? = null,   // hidden: games the PC leaves out of its lists (v3.2.2)
) {
    constructor(j: JSONObject) : this(
        j.text("app"), j.text("os"), j.text("version"), j.text("host"), j.obj("library").optInt("total"), j.obj("library").optBoolean("loading"),
        j.obj("library").text("source"), Playtime(j.obj("playtime")),
        Achievements(j.obj("achievements")), Free(j.obj("free")), j.list("active").map(::Game), j.optJSONObject("tripwire"), j.optJSONObject("steam_events"),
        j.optJSONObject("net")?.let(::Net), j.optJSONObject("me")?.let(::Me),
        j.optJSONObject("boom")?.let(::Boom), j.optJSONObject("lists"), j.optInt("hidden"), j.optJSONObject("sale")?.let(::Sale),
    )

    /** v3.0.3: the filter this list begins with, as set on the PC. A PC before that does not say. */
    fun startFilter(l: GameList) = lists?.text(l.api)?.takeIf { it in l.filters } ?: "all"
}

/** v3.2.5: the PC is listing the inventory on the market, piece by piece. [why]: pause, rest, full, held or "" while one goes out. [open]: listings
 *  that still wait for the owner's confirmation in the Steam app, null = not counted; from [limit] on the PC waits. Seconds: [next], [left], [pause]. */
data class Sale(val done: Int, val total: Int, val held: Boolean, val why: String, val next: Long, val left: Long, val open: Int?, val limit: Int, val pause: Double) {
    constructor(j: JSONObject) : this(
        j.optInt("done"), j.optInt("total"), j.optBoolean("held"), j.text("why"), j.optLong("next"), j.optLong("left"),
        if (j.isNull("open")) null else j.optInt("open"), j.optInt("limit"), j.optDouble("pause", 10.0),
    )
    val slower get() = STEPS.firstOrNull { it > pause }
    val faster get() = STEPS.lastOrNull { it < pause }

    companion object {
        /** What minus and plus go through; every other number is set on the settings page. */
        val STEPS = listOf(2, 5, 10, 15, 20, 30, 45, 60, 90, 120, 180, 300, 600)
    }
}

/** v2.6.6: the self-destruct mode of the PC. [phase] is "", clearing, running or stopping. [phone]: may a phone start it? (PC v3.0.2; before that it always could) */
data class Boom(val phase: String, val ready: Boolean, val count: Int, val running: Int, val failed: Int, val freeMb: Long, val phone: Boolean, val before: Crash?) {
    constructor(j: JSONObject) : this(j.text("phase"), j.optBoolean("ready"), j.optInt("count"), j.optInt("running"), j.optInt("failed"), j.optLong("ram_free_mb", -1), j.optBoolean("phone", true), j.optJSONObject("before")?.let(::Crash))
    val on get() = phase.isNotEmpty()
}

/** What the PC's crash log still knows about the last time. */
data class Crash(val crashed: Boolean, val rebooted: Boolean, val began: String, val seconds: Long, val peak: Int, val total: Int, val last: String, val freeMb: Long) {
    constructor(j: JSONObject) : this(j.optBoolean("crashed"), j.optBoolean("rebooted"), j.text("began"), j.optLong("seconds"), j.optInt("peak"), j.optInt("total"), j.text("last"), j.optLong("ram_free_mb", -1))
}

/** The PC's answer to "arm": a key that works only after [seconds] and is forgotten [open] seconds later. [at] = this phone's own clock in ms.
 *  [what] (PC v3.0.2): idle, real or both; [real] of the games really start. */
data class Armed(val token: String, val seconds: Long, val open: Long, val count: Int, val needMb: Long, val freeMb: Long, val totalMb: Long, val what: String, val real: Int, val at: Long) {
    constructor(j: JSONObject, at: Long) : this(
        j.text("token"), j.optLong("seconds", 120).coerceAtLeast(120), j.optLong("open", 600), j.optInt("count"), j.optLong("need_mb"), j.optLong("ram_free_mb", -1), j.optLong("ram_total_mb", -1), j.text("what"), j.optInt("real"), at,
    )
    /** Seconds until "Start" works, rounded up. */
    fun left(now: Long) = ((at + seconds * 1000 - now + 999) / 1000).coerceIn(0, seconds)
    fun over(now: Long) = now - at > (seconds + open) * 1000
}

enum class GameList(val api: String, val title: String, val filters: List<String>) {
    Playtime("playtime", "sec_playtime", listOf("all", "running", "open", "done")),
    Achievements("achievements", "sec_achievements", listOf("all", "open", "done", "checked", "skipped")),
    Free("free", "sec_free", listOf("all", "waiting", "claimed", "cooldown", "skipped")),
}
