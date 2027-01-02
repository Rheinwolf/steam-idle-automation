package io.github.rheinwolf.steamidle.remote.watch

import io.github.rheinwolf.steamidle.remote.core.asking
import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.ChangeLogs
import io.github.rheinwolf.steamidle.remote.core.ChatState
import io.github.rheinwolf.steamidle.remote.core.EventPage
import io.github.rheinwolf.steamidle.remote.core.NewMsg
import io.github.rheinwolf.steamidle.remote.core.Offline
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Refused
import io.github.rheinwolf.steamidle.remote.core.RemoteEvent
import io.github.rheinwolf.steamidle.remote.core.RoadError
import io.github.rheinwolf.steamidle.remote.core.SignedOut
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.core.Watch
import io.github.rheinwolf.steamidle.remote.core.short
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import kotlinx.coroutines.withTimeoutOrNull
import java.io.IOException
import java.util.concurrent.ConcurrentHashMap

/** The notification about one chat; [chat] is empty when it does not say which. */
data class Letter(val chat: String, val title: String, val text: String) {
    companion object {
        /** As much as the user wants to have on the lock screen. A secret message never shows its text. */
        fun of(s: ChatState, news: List<NewMsg>, note: String): List<Letter> = when {
            news.isEmpty() || note == "off" -> emptyList()
            note == "some" -> listOf(Letter("", t("ch_title"), if (news.size > 1) t("ch_note_many", news.size) else t("ch_note_one")))
            else -> news.groupBy { it.chat }.filterKeys { it in s.chats }.map { (chat, all) ->
                val msg = all.last().msg
                val from = listOf(s.title(msg.from), if (chat == msg.from) "" else s.title(chat)).filter { it.isNotEmpty() }.joinToString(" · ")
                if (note == "full" && !msg.secret) Letter(chat, from, msg.text.short(200))
                else Letter(chat, t("ch_title"), if (all.size > 1) "$from: ${t("ch_note_many", all.size)}" else t("ch_note_from", from))
            }
        }
    }
}

/** The notification about new versions of the program (v4.0.2), [versions] newest first. */
data class VersionNote(val versions: List<String>, val title: String, val text: String) {
    companion object {
        private const val LINES = 5

        /** [logs]: the change logs by kind. Without them it only says which version it is. */
        fun of(versions: List<String>, logs: Map<String, String>): VersionNote {
            val all = listOf("shared", "mobile", "python").map { ChangeLogs.parse(logs[it].orEmpty()) }
            fun gist(v: String) = all.firstNotNullOfOrNull { log -> log[v]?.let { ChangeLogs.gist(it.second) }?.ifEmpty { null } }.orEmpty()
            val newest = versions.first()
            if (versions.size == 1) return VersionNote(versions, t("upd_new", newest), gist(newest).ifEmpty { t("vn_tap") })
            val lines = versions.take(LINES).mapNotNull { v -> gist(v).ifEmpty { null }?.let { "v$v: $it" } }
            return VersionNote(versions, t("vn_many", versions.size, newest), if (lines.isEmpty()) t("vn_tap") else lines.joinToString("\n") + if (versions.size > LINES) "\n…" else "")
        }
    }
}

/** Fetches the news of the PCs and turns them into notifications. [connected]: could the phone reach a PC at all right now? [changed]: another device has set something here. [logs]: the change logs, for the one line in [release]. */
class News(
    private val store: Store, private val connected: (Pc) -> Boolean = { true }, private val ring: (pc: Pc, letter: Letter) -> Unit = { _, _ -> },
    private val changed: () -> Unit = {}, private val logs: suspend () -> Map<String, String> = { emptyMap() }, private val release: (note: VersionNote) -> Unit = {},
    private val show: (pc: Pc, id: Int, body: String, alarm: Boolean) -> Unit,
) {

    fun api(pc: Pc) = Api(pc) { work -> store.update(pc.id, work) }

    /** Every PC once, like a night porter on the round. */
    suspend fun checkAll() {
        val prefs = store.prefs()
        Api.use(prefs)
        for (pc in store.inView().filter { it.watched }) try { val api = api(pc); check(pc, prefs, api); settle(pc, api) } catch (_: IOException) { } // [check] has seen to the offline alarm
    }

    /** Fetches the news of one PC, shows them and keeps the offline alarm up to date. The error goes on to the caller. [hold] may break off the waiting, but nothing after it. */
    suspend fun check(pc: Pc, prefs: Prefs, api: Api = api(pc), wait: Int = 0, hold: suspend (suspend () -> EventPage) -> EventPage = { it() }): EventPage {
        val seen = store.watch(pc.id)
        try {
            val page = hold { api.events(seen.lastSeq, wait) }
            // First contact, or the PC program was restarted (lower number): remember, don't report old news.
            if (seen.lastSeq >= 0 && page.seq >= seen.lastSeq) for (e in page.events.filter { it.seq > seen.lastSeq }.let { if (page.single) it else together(it) }) wording(e, prefs)?.let { show(pc, e.seq, it, false) }
            if (seen.lastSeq < 0 || page.seq < seen.lastSeq || page.events.any { it.kind == "chat" && it.seq > seen.lastSeq }) unread += pc.id
            mind(pc, seen.copy(lastSeq = page.seq), true)
            if (pc.own) letters(pc, prefs, api)
            if (prefs.notifyVersion && seen.lastSeq >= 0) versions(if (page.seq >= seen.lastSeq) page.events.filter { it.seq > seen.lastSeq } else afresh(api))
            return page
        } catch (e: SignedOut) {
            show(pc, OUT, t("fleet_out_text", pc.name), true)
            throw e
        } catch (e: RoadError) {
            if (e.pcOffline) mind(pc, seen, false)
            throw e
        } catch (e: Offline) {
            mind(pc, seen, false)
            throw e
        } // wrong code, locked, …: the PC answered, so it is not offline; the app shows the reason
    }

    /** The PC program was restarted, often because it changed to the very version this is about: its new list names that version once more. */
    private suspend fun afresh(api: Api): List<RemoteEvent> = try { api.events(0).events } catch (_: IOException) { emptyList() }

    /** One message for all new versions, unless the user wants every one on its own. No version is told twice. */
    private suspend fun versions(events: List<RemoteEvent>) {
        val (single, rest) = events.filter { it.kind == "version" }.partition { it.single }
        val all = (single.map { it.names } + listOf(rest.flatMap { it.names })).map(store::untold).filter { it.isNotEmpty() }
        if (all.isEmpty()) return
        val texts = withTimeoutOrNull(LOGS) { logs() }.orEmpty()
        all.forEach { release(VersionNote.of(it, texts)) }
    }

    /** Fetches the letters of the messenger when the PC rang, and brings what still waits here. Not fetched now, it is tried again next time. */
    private suspend fun letters(pc: Pc, prefs: Prefs, api: Api) {
        try {
            val chat = withContext(Dispatchers.IO) { store.chat(pc.id).apply { tidy() } }
            if (pc.id in unread || chat.now.out.isNotEmpty()) {
                val asked = chat.now.asking
                val news = chat.sync(api.post)
                unread -= pc.id
                val new = withContext(Dispatchers.IO) { store.follow(pc.id) }
                val note = (new ?: prefs).chatNote // another device may have changed it just now
                Letter.of(chat.now, news.filter { looking != "${pc.id}|${it.chat}" }, note).forEach { ring(pc, it) }
                if (note != "off") (chat.now.asking - asked.toSet()).firstOrNull()?.let { ring(pc, Letter("", t("ch_title"), if (note == "some") t("ch_note_one") else t("ch_sync_ask", chat.now.title(it)))) }
                if (new != null) { if (new.road != prefs.road) Api.forgetWays(); changed() } // last, for it may end this very line
            }
        } catch (_: Refused) {
            unread -= pc.id // an older PC program, or the messenger is switched off there
        } catch (_: IOException) { }
    }

    /** Also a phone whose app is never opened gets its own key and keeps the way on the road up to date. */
    suspend fun settle(pc: Pc, api: Api) {
        val now = System.currentTimeMillis()
        if (now - (settled[pc.id] ?: 0) < SETTLE && (!pc.own || pc.told == Api.line())) return
        settled[pc.id] = now
        try {
            val ping = api.ping()
            api.settle(ping, api.status())
            if (ping.has("chat")) unread += pc.id // new letter keys, and the others learn that this phone can be written to
        } catch (_: IOException) { }
    }

    private fun mind(pc: Pc, seen: Watch, reachable: Boolean) {
        val now = System.currentTimeMillis()
        if (!reachable && !connected(pc)) { // flight mode: the clock of the alarm stands still
            if (seen.lastOkMs > 0 && !seen.alerted) store.save(pc.id, seen.copy(lastOkMs = now))
            return
        }
        val (next, note) = offlineStep(pc, seen, reachable, now)
        if (next != seen || reachable) store.save(pc.id, next)
        if (note != null) show(pc, OFFLINE, note, !reachable)
    }

    companion object {
        const val OFFLINE = -1
        const val OUT = -2
        private val unread = ConcurrentHashMap.newKeySet<String>()
        /** PC and chat that lie open in front of the user: no notification for those. */
        @Volatile var looking = ""
        private const val LOGS = 20_000L
        private const val SETTLE = 6 * 3_600_000L
        private val settled = ConcurrentHashMap<String, Long>()

        /**
         * The offline alarm as a pure rule: the new state and the text, or null when there is nothing to say.
         * Like a smoke detector: it beeps once when the PC goes quiet, and once more when it is back.
         */
        fun offlineStep(pc: Pc, seen: Watch, reachable: Boolean, now: Long): Pair<Watch, String?> {
            if (reachable) return seen.copy(lastOkMs = now, alerted = false) to if (seen.alerted && pc.offlineAlarm) t("n_back") else null
            if (!pc.offlineAlarm || seen.lastOkMs <= 0 || seen.alerted) return seen to null
            val minutes = (now - seen.lastOkMs) / 60_000
            return if (minutes < pc.offlineMinutes) seen to null else seen.copy(alerted = true) to t("n_offline", minutes)
        }

        /** What was fetched at once is told at once: one event for all free packages and one for all finished games, in the place of the last. */
        fun together(all: List<RemoteEvent>): List<RemoteEvent> = all.mapNotNull { e ->
            val same = if (e.kind in setOf("free_claimed", "game_finished")) all.filter { it.kind == e.kind } else listOf(e)
            when {
                same.size == 1 -> e
                e !== same.last() -> null
                else -> e.copy(count = same.sumOf { it.count.coerceAtLeast(1) }, names = same.flatMap { it.names.ifEmpty { listOf(it.name).filter(String::isNotEmpty) } }.distinct().take(NAMES))
            }
        }
        private const val NAMES = 10

        private fun named(text: String, e: RemoteEvent) = if (e.names.isEmpty()) text else "$text\n${e.names.joinToString(", ")}${if (e.count > e.names.size) " …" else ""}"

        /** The text for one event, or null when the user does not want to hear of it. */
        fun wording(e: RemoteEvent, p: Prefs = Prefs()): String? {
            val k = e.kind
            val module = when (k.substringBefore('_')) { "achievements" -> t("sec_achievements"); "free" -> t("sec_free"); else -> t("sec_playtime") }
            return when {
                k == "notice" -> if (p.notifyNews || e.test) e.text.ifEmpty { null } else null // worded by the PC program
                k == "game_finished" -> if (!p.notifyGameFinished) null else if (e.count > 1) named(t("n_games_many", e.count), e) else t("n_game_finished", e.name.ifEmpty { "${e.appid}" })
                k == "free_claimed" -> if (p.notifyFreeClaimed) named(t(if (e.count > 1) "n_free_many" else "n_free_claimed", e.count), e) else null
                k.endsWith("_finished") -> if (p.notifyModuleFinished) t("n_finished", module) else null
                k.endsWith("_stopped") -> if (p.notifyStopped) t("n_stopped", module) else null
                k.endsWith("_standby") -> if (p.notifyStandby) t("n_standby", module) else null
                k.endsWith("_started") -> if (p.notifyStarted) t("n_started", module) else null
                else -> null
            }
        }
    }
}
