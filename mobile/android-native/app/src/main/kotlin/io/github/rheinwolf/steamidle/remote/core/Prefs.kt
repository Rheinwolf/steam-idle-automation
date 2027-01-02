package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONArray
import org.json.JSONObject
import java.util.Locale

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
    val notifyVersion: Boolean = true, // a new version of the program is finished (v4.0.2)
    /** how far the PC is, in the notification and as a chip in the status bar (Android 16+) */
    val liveUpdate: Boolean = true,
    /** what it is about, and what else is on it (v3.1.4): the stop button and the running clock of the next game */
    val livePlaytime: Boolean = true, val liveAchievements: Boolean = true, val liveFree: Boolean = false,
    val liveButton: Boolean = true, val liveClock: Boolean = true,
    /** live pages (v3.7.1): `on`, `home` (only on the direct way) or `off` = new numbers every so many seconds while the app is open; ask before anything is stopped; feel a tap */
    val realtime: String = "on",
    val refreshSeconds: Int = 3, val confirmStop: Boolean = false, val haptics: Boolean = true,
    /** `system`, `light` or `dark`; [wallpaper]: colours from the phone's wallpaper, else Google's blue */
    val scheme: String = "system", val wallpaper: Boolean = true,
    /** pictures of the games from Steam (v3.1.0), in the app and in the widgets */
    val covers: Boolean = true,
    /** The messenger. [chatNote]: `off`, `some`, `name` or `full`; [chatSecret] and [chatBurn] are what a new message starts with. */
    val chatNote: String = "name", val chatReceipts: Boolean = true, val chatSecret: Boolean = false, val chatBurn: Int = 0,
    val chatKeyDays: Int = 7, val chatKeepDays: Int = 0, val chatShots: Boolean = false,
    /** nothing of the chats to see in the list of recent apps (Android 13+) */
    val chatShade: Boolean = true,
    /** what this phone has in common with the devices that share their messenger settings (v2.9.5) */
    val chatSyncWhat: Set<String> = chatShared,
    /** and beyond the messenger, by topic (v2.9.7) */
    val chatSyncMore: Set<String> = topics,
    /** the last outage of each PC (its id) whose report was seen here */
    val netSeen: Map<String, Long> = emptyMap(),
    /** The newest reached goal that was looked at on this phone, for each PC (v3.0.7). */
    val partySeen: Map<String, Long> = emptyMap(),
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
    /** voice commands (v3.1.1): see [Voice.asks]; [voiceLang] is `app` or one of [Voice.languages]; [voiceLocal] keeps the voice on the phone if it can */
    val voiceButton: Boolean = true, val voiceAsk: String = "always", val voiceLang: String = "app", val voiceAuto: Boolean = true, val voiceLocal: Boolean = false,
) {
    fun json(): JSONObject = JSONObject()
        .put("start", start).put("overview", overview).put("hidden", JSONArray(hidden.sorted())).put("lastOpen", lastOpen).put("road", road)
        .put("pingCount", pingCount).put("pingJokes", pingJokes).put("pingBoth", pingBoth).put("pingDir", pingDir).put("pingPeriod", pingPeriod).put("pingId", pingId)
        .put("rankView", rankView).put("logOthers", logOthers).put("logTests", logTests).put("logLines", logLines).put("logSource", logSource).put("logEvery", logEvery).put("logFontSize", logFontSize.toDouble())
        .put("termReplay", termReplay).put("termSpeed", termSpeed).put("termColor", termColor).put("termWrap", termWrap)
        .put("live", live).put("liveRoad", liveRoad).put("roadMinutes", roadMinutes).put("liveAwake", liveAwake)
        .put("notifyGameFinished", notifyGameFinished).put("notifyModuleFinished", notifyModuleFinished).put("notifyStopped", notifyStopped)
        .put("notifyStandby", notifyStandby).put("notifyFreeClaimed", notifyFreeClaimed).put("notifyStarted", notifyStarted).put("notifyNews", notifyNews).put("notifyVersion", notifyVersion)
        .put("liveUpdate", liveUpdate).put("livePlaytime", livePlaytime).put("liveAchievements", liveAchievements).put("liveFree", liveFree)
        .put("liveButton", liveButton).put("liveClock", liveClock).put("realtime", realtime).put("refreshSeconds", refreshSeconds).put("confirmStop", confirmStop).put("haptics", haptics)
        .put("scheme", scheme).put("wallpaper", wallpaper).put("covers", covers)
        .put("chatNote", chatNote).put("chatReceipts", chatReceipts).put("chatSecret", chatSecret).put("chatBurn", chatBurn)
        .put("chatKeyDays", chatKeyDays).put("chatKeepDays", chatKeepDays).put("chatShots", chatShots).put("chatShade", chatShade)
        .put("chatSyncWhat", JSONArray(chatSyncWhat.sorted())).put("chatSyncMore", JSONArray(chatSyncMore.sorted())).put("chatSyncKnown", JSONArray(topics.sorted()))
        .put("netSeen", JSONObject(netSeen)).put("partySeen", JSONObject(partySeen)).put("netRead", JSONObject(netRead)).put("netIpAsk", netIpAsk).put("netIpShare", netIpShare)
        .put("updateMode", updateMode).put("updateHours", updateHours).put("updateWifi", updateWifi).put("updateWhen", updateWhen)
        .put("updateCharging", updateCharging).put("updateTellAfter", updateTellAfter).put("updateSkip", updateSkip).put("updateBack", updateBack)
        .put("nameFrom", nameFrom).put("nameOwn", nameOwn).put("nameMaker", nameMaker)
        .put("voiceButton", voiceButton).put("voiceAsk", voiceAsk).put("voiceLang", voiceLang).put("voiceAuto", voiceAuto).put("voiceLocal", voiceLocal)

    /** The settings as they travel to the other devices, see [Circle]. */
    fun shared(): Map<String, String> = common.associate { it.name to it.get(this) }
    /** What stays this phone's own. */
    fun kept(): Set<String> = chatShared - chatSyncWhat + common.map { it.name }.filter { '_' in it && it.substringBefore('_') !in chatSyncMore }

    /** With the shared values of [other], without those in [but]. */
    fun sharing(other: Prefs, but: Set<String> = emptySet()) = other.shared().entries.fold(this) { p, (name, text) -> if (name in but) p else p.with(name, text) ?: p }

    /** With a value another device has set. null: only a newer version, or another kind of device, knows what that is. */
    fun with(name: String, text: String): Prefs? = common.firstOrNull { it.name == name }?.set?.invoke(this, text)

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

    /** One setting that all devices can have in common: its name in the letters, its text, and the settings with another text. */
    private class Common(val name: String, val get: (Prefs) -> String, val set: (Prefs, String) -> Prefs?)

    companion object {
        private fun flag(name: String, get: (Prefs) -> Boolean, set: Prefs.(Boolean) -> Prefs) =
            Common(name, { if (get(it)) "1" else "0" }) { p, text -> when (text) { "1" -> p.set(true); "0" -> p.set(false); else -> null } }
        private fun <T> pick(name: String, of: Collection<T>, get: (Prefs) -> T, set: Prefs.(T) -> Prefs) =
            Common(name, { "${get(it)}" }) { p, text -> of.firstOrNull { "$it" == text }?.let { p.set(it) } }

        /**
         * The same names and texts as in `AppPrefs.swift` and `chat_options.py` (v2.9.7). Before the underscore stands the topic the
         * user can leave out. Never in here: design, colours and sizes, what belongs to this phone or to one PC, and anything secret.
         */
        private val common: List<Common> by lazy {
            listOf(
                pick("note", chatNotes, { it.chatNote }) { copy(chatNote = it) },
                flag("receipts", { it.chatReceipts }) { copy(chatReceipts = it) },
                flag("secret", { it.chatSecret }) { copy(chatSecret = it) },
                pick("burn", ChatClient.BURN, { it.chatBurn }) { copy(chatBurn = it) },
                pick("keep", chatKeeps, { it.chatKeepDays }) { copy(chatKeepDays = it) },
                pick("keys", ChatClient.KEY_DAYS, { it.chatKeyDays }) { copy(chatKeyDays = it) },
                flag("shots", { it.chatShots }) { copy(chatShots = it) },
                flag("shade", { it.chatShade }) { copy(chatShade = it) },
                flag("note_game", { it.notifyGameFinished }) { copy(notifyGameFinished = it) },
                flag("note_done", { it.notifyModuleFinished }) { copy(notifyModuleFinished = it) },
                flag("note_stop", { it.notifyStopped }) { copy(notifyStopped = it) },
                flag("note_standby", { it.notifyStandby }) { copy(notifyStandby = it) },
                flag("note_free", { it.notifyFreeClaimed }) { copy(notifyFreeClaimed = it) },
                flag("note_start", { it.notifyStarted }) { copy(notifyStarted = it) },
                flag("note_news", { it.notifyNews }) { copy(notifyNews = it) },
                flag("note_version", { it.notifyVersion }) { copy(notifyVersion = it) },
                flag("line_live", { it.live }) { copy(live = it) },
                flag("line_road", { it.liveRoad }) { copy(liveRoad = it) },
                pick("line_minutes", roadChoices, { it.roadMinutes }) { copy(roadMinutes = it) },
                flag("line_awake", { it.liveAwake }) { copy(liveAwake = it) },
                flag("island_on", { it.liveUpdate }) { copy(liveUpdate = it) },
                flag("island_play", { it.livePlaytime }) { copy(livePlaytime = it) },
                flag("island_ach", { it.liveAchievements }) { copy(liveAchievements = it) },
                flag("island_free", { it.liveFree }) { copy(liveFree = it) },
                flag("island_stop", { it.liveButton }) { copy(liveButton = it) },
                flag("island_clock", { it.liveClock }) { copy(liveClock = it) },
                pick("road_way", listOf("auto", "home", "only"), { it.road }) { copy(road = it) },
                pick("log_lines", logChoices, { it.logLines }) { copy(logLines = it) },
                pick("log_source", listOf("file", "app"), { it.logSource }) { copy(logSource = it) },
                pick("log_every", logPaces, { it.logEvery }) { copy(logEvery = it) },
                pick("log_replay", listOf("once", "always"), { it.termReplay }) { copy(termReplay = it) },
                pick("log_speed", listOf(60, 150, 400, 0), { it.termSpeed }) { copy(termSpeed = it) },
                pick("ping_count", pingChoices, { it.pingCount }) { copy(pingCount = it) },
                flag("ping_jokes", { it.pingJokes }) { copy(pingJokes = it) },
                flag("ping_both", { it.pingBoth }) { copy(pingBoth = it) },
                pick("ping_dir", listOf("both", "up", "down"), { it.pingDir }) { copy(pingDir = it) },
                pick("ping_period", listOf("day", "week", "all"), { it.pingPeriod }) { copy(pingPeriod = it) },
                flag("net_ask", { it.netIpAsk }) { copy(netIpAsk = it) },
                flag("net_share", { it.netIpShare }) { copy(netIpShare = it) },
                flag("news_others", { it.logOthers }) { copy(logOthers = it) },
                flag("news_tests", { it.logTests }) { copy(logTests = it) },
                pick("update_mode", listOf("off", "tell", "load", "auto"), { it.updateMode }) { copy(updateMode = it) },
                pick("update_hours", updateChoices, { it.updateHours }) { copy(updateHours = it) },
                flag("update_wifi", { it.updateWifi }) { copy(updateWifi = it) },
                pick("update_when", listOf("unused", "night"), { it.updateWhen }) { copy(updateWhen = it) },
                flag("update_charging", { it.updateCharging }) { copy(updateCharging = it) },
                flag("update_told", { it.updateTellAfter }) { copy(updateTellAfter = it) },
                pick("update_back", Back.choices, { it.updateBack }) { copy(updateBack = it) },
                pick("app_live", listOf("on", "home", "off"), { it.realtime }) { copy(realtime = it) },
                pick("app_refresh", paces, { it.refreshSeconds }) { copy(refreshSeconds = it) },
                flag("app_confirm", { it.confirmStop }) { copy(confirmStop = it) },
                pick("app_rank", rankViews, { it.rankView }) { copy(rankView = it) },
                flag("app_maker", { it.nameMaker }) { copy(nameMaker = it) },
                flag("voice_button", { it.voiceButton }) { copy(voiceButton = it) },
                pick("voice_ask", Voice.asks, { it.voiceAsk }) { copy(voiceAsk = it) },
                Common("voice_lang", { it.voiceLang.lowercase(Locale.ROOT) }) { p, text -> (Voice.languages.keys + "app").firstOrNull { it.lowercase(Locale.ROOT) == text }?.let { p.copy(voiceLang = it) } }, // no capitals on the way
                flag("voice_auto", { it.voiceAuto }) { copy(voiceAuto = it) },
                flag("voice_local", { it.voiceLocal }) { copy(voiceLocal = it) },
            )
        }
        /** What stands before the underscore, in the order of the settings. */
        val topics = linkedSetOf("note", "line", "island", "road", "log", "ping", "net", "news", "update", "app", "voice")
        /**
         * The topics the user shares. One that came with an update joins in when everything else is shared; whoever left something
         * out is not overruled, they find it in the settings.
         */
        private fun more(j: JSONObject): Set<String> {
            val chosen = topics.intersect(j.strings("chatSyncMore").toSet())
            val known = if (j.has("chatSyncKnown")) j.strings("chatSyncKnown").toSet() else topics - "voice" - "island"
            return if (chosen.containsAll(topics.intersect(known))) chosen + (topics - known) else chosen
        }
        val paces = (1..60).toList()
        val rankViews = listOf("all", "paid", "known")
        val roadChoices = listOf(5, 15, 30, 60)
        val pingChoices = listOf(1, 3, 5, 10)
        val chatNotes = listOf("off", "some", "name", "full")
        val chatKeeps = listOf(0, 1, 7, 30, 90, 365)
        val chatShared = linkedSetOf("note", "receipts", "secret", "burn", "keep", "keys", "shots", "shade", Circle.GROUPS)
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
                notifyNews = j.optBoolean("notifyNews", true), notifyVersion = j.optBoolean("notifyVersion", true),
                liveUpdate = j.optBoolean("liveUpdate", true), livePlaytime = j.optBoolean("livePlaytime", true), liveAchievements = j.optBoolean("liveAchievements", true),
                liveFree = j.optBoolean("liveFree"), liveButton = j.optBoolean("liveButton", true), liveClock = j.optBoolean("liveClock", true),
                realtime = one(j.text("realtime"), setOf("home", "off"), "on"),
                refreshSeconds = j.optInt("refreshSeconds", 3).coerceIn(1, 60), confirmStop = j.optBoolean("confirmStop"), haptics = j.optBoolean("haptics", true),
                scheme = one(j.text("scheme"), setOf("light", "dark"), "system"), wallpaper = j.optBoolean("wallpaper", true), covers = j.optBoolean("covers", true),
                chatNote = one(j.text("chatNote"), chatNotes, "name"), chatReceipts = j.optBoolean("chatReceipts", true), chatSecret = j.optBoolean("chatSecret"),
                chatBurn = one(j.optInt("chatBurn"), ChatClient.BURN, 0), chatKeyDays = one(j.optInt("chatKeyDays"), ChatClient.KEY_DAYS, 7),
                chatKeepDays = one(j.optInt("chatKeepDays"), chatKeeps, 0), chatShots = j.optBoolean("chatShots"), chatShade = j.optBoolean("chatShade", true),
                chatSyncWhat = if (j.has("chatSyncWhat")) chatShared.intersect(j.strings("chatSyncWhat").toSet()).let { if (!j.has("chatShade") && it.size == chatShared.size - 1) chatShared else it } else chatShared,
                chatSyncMore = if (j.has("chatSyncMore")) more(j) else topics,
                netSeen = numbers(j, "netSeen"), partySeen = numbers(j, "partySeen"), netRead = numbers(j, "netRead"), netIpAsk = j.optBoolean("netIpAsk", true), netIpShare = j.optBoolean("netIpShare", true),
                updateMode = one(j.text("updateMode"), setOf("off", "tell", "load"), "auto"), updateHours = one(j.optInt("updateHours"), updateChoices, 6),
                updateWifi = j.optBoolean("updateWifi", true), updateWhen = one(j.text("updateWhen"), setOf("night"), "unused"),
                updateCharging = j.optBoolean("updateCharging"), updateTellAfter = j.optBoolean("updateTellAfter", true), updateSkip = j.text("updateSkip"),
                updateBack = one(j.text("updateBack"), Back.choices, "stay"),
                nameFrom = one(j.text("nameFrom"), ThisPhone.ways, "model"), nameOwn = ThisPhone.clean(j.text("nameOwn")), nameMaker = j.optBoolean("nameMaker"),
                voiceButton = j.optBoolean("voiceButton", true), voiceAsk = one(j.text("voiceAsk"), Voice.asks, "always"), voiceLang = one(j.text("voiceLang"), Voice.languages.keys, "app"),
                voiceAuto = j.optBoolean("voiceAuto", true), voiceLocal = j.optBoolean("voiceLocal"),
            )
        }
    }
}
