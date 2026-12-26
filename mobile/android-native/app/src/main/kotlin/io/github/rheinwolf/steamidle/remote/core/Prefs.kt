package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONArray
import org.json.JSONObject

/** Settings of this app. A value nobody knows falls back to the recommended one. */
data class Prefs(
    /** `auto` (the only PC directly, else the overview), `overview`, `last` or the id of a PC */
    val start: String = "auto",
    /** off = no list of PCs and no arrow to it, the app always shows a PC */
    val overview: Boolean = true,
    /** left out of the overview, still paired and still reporting */
    val hidden: Set<String> = emptySet(),
    val lastOpen: String = "",
    /** how the PCs are reached: `auto`, `home` or `only` */
    val road: String = "auto",
    val pingCount: Int = 1, val pingJokes: Boolean = true, val pingBoth: Boolean = true,
    val pingDir: String = "both", val pingPeriod: String = "week",
    /** random name of this phone in the PC's history, '' until the first ping */
    val pingId: String = "",
    /** the page of all hours shows only the games that cost money */
    /** Which hours the page of the total is about: all, paid or known (those that count for Steam). */
    val rankView: String = "all",
    val logOthers: Boolean = false, val logTests: Boolean = false,
    /** the log: lines to load, 0 = everything; from the `file` or only what the `app` shows; new lines live (0), every so many seconds or by hand (-1) */
    val logLines: Int = 500, val logSource: String = "file", val logEvery: Int = 0,
    val logFontSize: Float = 11.5f, val termReplay: String = "once", val termSpeed: Int = 150,
    val termColor: String = "green", val termWrap: Boolean = true,
    /** keep a line open and hear news at once; [liveRoad] through the mailbox too, else look every [roadMinutes] */
    val live: Boolean = true, val liveRoad: Boolean = true, val roadMinutes: Int = 15, val liveAwake: Boolean = false,
    val notifyGameFinished: Boolean = true, val notifyModuleFinished: Boolean = true, val notifyStopped: Boolean = true,
    val notifyStandby: Boolean = true, val notifyFreeClaimed: Boolean = true, val notifyStarted: Boolean = false,
    val notifyNews: Boolean = true, // ready-made messages of the PC: Steam events, prices, …
    /** how far the PC is, in the notification and as a chip in the status bar (Android 16+) */
    val liveUpdate: Boolean = true,
    /** `system`, `light` or `dark`; [wallpaper]: colours from the phone's wallpaper, else Google's blue */
    val scheme: String = "system", val wallpaper: Boolean = true,
    /** The messenger. [chatNote]: `off`, `some`, `name` or `full`; [chatSecret] and [chatBurn] are what a new message starts with. */
    val chatNote: String = "name", val chatReceipts: Boolean = true, val chatSecret: Boolean = false, val chatBurn: Int = 0,
    val chatKeyDays: Int = 7, val chatKeepDays: Int = 0, val chatShots: Boolean = false,
    /** what this phone has in common with the devices that share their messenger settings (v2.9.5) */
    val chatSyncWhat: Set<String> = chatShared,
    /** the last outage of each PC (its id) whose report was seen here */
    val netSeen: Map<String, Long> = emptyMap(),
    /** the last outage of each PC that was marked as read here (v2.8.5) */
    val netRead: Map<String, Long> = emptyMap(),
    /** ask Cloudflare which address the internet sees; tell the PC which addresses this phone has */
    val netIpAsk: Boolean = true, val netIpShare: Boolean = true,
    /** updates of this app (v2.5.2): `off`, `tell`, `load` (and tell) or `auto`; looked for every [updateHours] */
    val updateMode: String = "auto", val updateHours: Int = 6, val updateWifi: Boolean = true,
    /** by itself only when nobody uses the app (`unused`) or also only at `night`, and only on the charger */
    val updateWhen: String = "unused", val updateCharging: Boolean = false, val updateTellAfter: Boolean = true,
    /** the version the user does not want */
    val updateSkip: String = "",
    /** updates after a downgrade (v2.7.5): `stay` off but tells, `quiet` or `keep` them as they are */
    val updateBack: String = "stay",
    /** what the PC calls this phone (v2.8.7): the `model` ([nameMaker]: with its maker), the name of the `system` or an `own` one */
    val nameFrom: String = "model", val nameOwn: String = "", val nameMaker: Boolean = false,
) {
    fun json(): JSONObject = JSONObject()
        .put("start", start).put("overview", overview).put("hidden", JSONArray(hidden.sorted())).put("lastOpen", lastOpen).put("road", road)
        .put("pingCount", pingCount).put("pingJokes", pingJokes).put("pingBoth", pingBoth).put("pingDir", pingDir).put("pingPeriod", pingPeriod).put("pingId", pingId)
        .put("rankView", rankView).put("logOthers", logOthers).put("logTests", logTests).put("logLines", logLines).put("logSource", logSource).put("logEvery", logEvery).put("logFontSize", logFontSize.toDouble())
        .put("termReplay", termReplay).put("termSpeed", termSpeed).put("termColor", termColor).put("termWrap", termWrap)
        .put("live", live).put("liveRoad", liveRoad).put("roadMinutes", roadMinutes).put("liveAwake", liveAwake)
        .put("notifyGameFinished", notifyGameFinished).put("notifyModuleFinished", notifyModuleFinished).put("notifyStopped", notifyStopped)
        .put("notifyStandby", notifyStandby).put("notifyFreeClaimed", notifyFreeClaimed).put("notifyStarted", notifyStarted).put("notifyNews", notifyNews)
        .put("liveUpdate", liveUpdate).put("scheme", scheme).put("wallpaper", wallpaper)
        .put("chatNote", chatNote).put("chatReceipts", chatReceipts).put("chatSecret", chatSecret).put("chatBurn", chatBurn)
        .put("chatKeyDays", chatKeyDays).put("chatKeepDays", chatKeepDays).put("chatShots", chatShots).put("chatSyncWhat", JSONArray(chatSyncWhat.sorted()))
        .put("netSeen", JSONObject(netSeen)).put("netRead", JSONObject(netRead)).put("netIpAsk", netIpAsk).put("netIpShare", netIpShare)
        .put("updateMode", updateMode).put("updateHours", updateHours).put("updateWifi", updateWifi).put("updateWhen", updateWhen)
        .put("updateCharging", updateCharging).put("updateTellAfter", updateTellAfter).put("updateSkip", updateSkip).put("updateBack", updateBack)
        .put("nameFrom", nameFrom).put("nameOwn", nameOwn).put("nameMaker", nameMaker)

    /** The messenger settings as they travel to the other devices, see [Circle]. */
    fun shared(): Map<String, String> {
        fun x(on: Boolean) = if (on) "1" else "0"
        return mapOf("note" to chatNote, "receipts" to x(chatReceipts), "secret" to x(chatSecret), "burn" to "$chatBurn", "keep" to "$chatKeepDays", "keys" to "$chatKeyDays", "shots" to x(chatShots))
    }

    /** With the shared values of [other], without those in [but]. */
    fun sharing(other: Prefs, but: Set<String> = emptySet()) = other.shared().entries.fold(this) { p, (name, text) -> if (name in but) p else p.with(name, text) ?: p }

    /** With a value another device has set. null: only a newer version knows what that is. */
    fun with(name: String, text: String): Prefs? {
        val on = when (text) { "1" -> true; "0" -> false; else -> null }; val n = text.toIntOrNull()?.takeIf { "$it" == text }
        return when (name) {
            "note" -> if (text in chatNotes) copy(chatNote = text) else null
            "receipts" -> on?.let { copy(chatReceipts = it) }
            "secret" -> on?.let { copy(chatSecret = it) }
            "shots" -> on?.let { copy(chatShots = it) }
            "burn" -> n?.takeIf { it in ChatClient.BURN }?.let { copy(chatBurn = it) }
            "keep" -> n?.takeIf { it in chatKeeps }?.let { copy(chatKeepDays = it) }
            "keys" -> n?.takeIf { it in ChatClient.KEY_DAYS }?.let { copy(chatKeyDays = it) }
            else -> null
        }
    }

    /** The PC to open when the app starts, null = the overview. [ids] are all paired PCs in their order. */
    fun startPc(ids: List<String>): String? {
        val shown = ids.filter { it !in hidden }
        if (!overview) return start.takeIf { it in ids } ?: lastOpen.takeIf { it in ids } ?: shown.firstOrNull() ?: ids.firstOrNull()
        return when (start) {
            "overview" -> null
            "last" -> lastOpen.takeIf { it in ids } ?: shown.singleOrNull()
            "auto" -> shown.singleOrNull() ?: ids.singleOrNull()
            else -> start.takeIf { it in ids } ?: shown.singleOrNull()
        }
    }

    /** Switches the overview. Without it there has to be a main PC: the one chosen before, else the [open] one. */
    fun withOverview(on: Boolean, ids: List<String>, open: String?): Prefs {
        val p = copy(overview = on)
        return if (on || start == "last" || start in ids) p else p.copy(start = open ?: p.startPc(ids) ?: "last")
    }

    companion object {
        val roadChoices = listOf(5, 15, 30, 60)
        val pingChoices = listOf(1, 3, 5, 10)
        val chatNotes = listOf("off", "some", "name", "full")
        val chatKeeps = listOf(0, 1, 7, 30, 90, 365)
        val chatShared = linkedSetOf("note", "receipts", "secret", "burn", "keep", "keys", "shots", Circle.GROUPS)
        val logChoices = listOf(100, 200, 500, 1000, 2000, 5000, 0)
        val logPaces = listOf(0, 3, 5, 15, -1)
        /** Until v2.7.3 it was any number from 20 to 1000. */
        private fun lines(n: Int) = if (n <= 0) 0 else logChoices.firstOrNull { it >= n } ?: 5000
        val updateChoices = listOf(1, 6, 12, 24, 168)

        private fun numbers(j: JSONObject, key: String): Map<String, Long> =
            j.optJSONObject(key)?.let { o -> o.keys().asSequence().associateWith { o.optLong(it) } }.orEmpty()

        fun of(j: JSONObject): Prefs {
            val d = Prefs()
            fun <T> one(value: T, of: Collection<T>, other: T) = if (value in of) value else other
            return Prefs(
                start = j.text("start").ifEmpty { "auto" }, overview = j.optBoolean("overview", true),
                hidden = j.optJSONArray("hidden")?.let { a -> (0 until a.length()).mapTo(HashSet()) { a.optString(it) } }.orEmpty(),
                lastOpen = j.text("lastOpen"), road = one(j.text("road"), setOf("home", "only"), "auto"),
                pingCount = one(j.optInt("pingCount"), pingChoices, 1), pingJokes = j.optBoolean("pingJokes", true), pingBoth = j.optBoolean("pingBoth", true),
                pingDir = one(j.text("pingDir"), setOf("up", "down"), "both"), pingPeriod = one(j.text("pingPeriod"), setOf("day", "all"), "week"),
                pingId = j.text("pingId").takeIf { Regex("^[a-z0-9]{4,16}$").matches(it) }.orEmpty(),
                rankView = one(j.text("rankView").ifEmpty { if (j.optBoolean("rankPaid")) "paid" else "" }, setOf("paid", "known"), "all"), logOthers = j.optBoolean("logOthers"), logTests = j.optBoolean("logTests"),
                logLines = lines(j.optInt("logLines", d.logLines)), logSource = one(j.text("logSource"), setOf("app"), "file"),
                logEvery = one(j.optInt("logEvery"), logPaces, 0),
                logFontSize = (j.num("logFontSize")?.toFloat() ?: d.logFontSize).coerceIn(8f, 18f),
                termReplay = one(j.text("termReplay"), setOf("always"), "once"), termSpeed = one(j.optInt("termSpeed", -1), setOf(0, 60, 400), 150),
                termColor = one(j.text("termColor"), setOf("amber", "white", "app"), "green"), termWrap = j.optBoolean("termWrap", true),
                live = j.optBoolean("live", true), liveRoad = j.optBoolean("liveRoad", true), roadMinutes = one(j.optInt("roadMinutes"), roadChoices, 15),
                liveAwake = j.optBoolean("liveAwake"),
                notifyGameFinished = j.optBoolean("notifyGameFinished", true), notifyModuleFinished = j.optBoolean("notifyModuleFinished", true),
                notifyStopped = j.optBoolean("notifyStopped", true), notifyStandby = j.optBoolean("notifyStandby", true),
                notifyFreeClaimed = j.optBoolean("notifyFreeClaimed", true), notifyStarted = j.optBoolean("notifyStarted"),
                notifyNews = j.optBoolean("notifyNews", true),
                liveUpdate = j.optBoolean("liveUpdate", true), scheme = one(j.text("scheme"), setOf("light", "dark"), "system"), wallpaper = j.optBoolean("wallpaper", true),
                chatNote = one(j.text("chatNote"), chatNotes, "name"), chatReceipts = j.optBoolean("chatReceipts", true), chatSecret = j.optBoolean("chatSecret"),
                chatBurn = one(j.optInt("chatBurn"), ChatClient.BURN, 0), chatKeyDays = one(j.optInt("chatKeyDays"), ChatClient.KEY_DAYS, 7),
                chatKeepDays = one(j.optInt("chatKeepDays"), chatKeeps, 0), chatShots = j.optBoolean("chatShots"),
                chatSyncWhat = if (j.has("chatSyncWhat")) chatShared.intersect(j.strings("chatSyncWhat").toSet()) else chatShared,
                netSeen = numbers(j, "netSeen"), netRead = numbers(j, "netRead"), netIpAsk = j.optBoolean("netIpAsk", true), netIpShare = j.optBoolean("netIpShare", true),
                updateMode = one(j.text("updateMode"), setOf("off", "tell", "load"), "auto"), updateHours = one(j.optInt("updateHours"), updateChoices, 6),
                updateWifi = j.optBoolean("updateWifi", true), updateWhen = one(j.text("updateWhen"), setOf("night"), "unused"),
                updateCharging = j.optBoolean("updateCharging"), updateTellAfter = j.optBoolean("updateTellAfter", true), updateSkip = j.text("updateSkip"),
                updateBack = one(j.text("updateBack"), Back.choices, "stay"),
                nameFrom = one(j.text("nameFrom"), ThisPhone.ways, "model"), nameOwn = ThisPhone.clean(j.text("nameOwn")), nameMaker = j.optBoolean("nameMaker"),
            )
        }
    }
}
