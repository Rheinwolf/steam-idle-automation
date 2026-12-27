package io.github.rheinwolf.steamidle.remote.watch

import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.ApiError
import io.github.rheinwolf.steamidle.remote.core.Offline
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.RelayError
import io.github.rheinwolf.steamidle.remote.core.RelayWay
import io.github.rheinwolf.steamidle.remote.core.RoadLine
import io.github.rheinwolf.steamidle.remote.core.Status
import io.github.rheinwolf.steamidle.remote.core.Store
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Job
import kotlinx.coroutines.async
import kotlinx.coroutines.channels.Channel
import kotlinx.coroutines.coroutineScope
import kotlinx.coroutines.currentCoroutineContext
import kotlinx.coroutines.ensureActive
import kotlinx.coroutines.launch
import kotlinx.coroutines.supervisorScope
import kotlinx.coroutines.withTimeoutOrNull

/**
 * The line to one PC. At home the PC holds the request until something happens; on the road the mailbox rings.
 * Every round reads the PC and the settings afresh, so a change needs no restart. Cancelling hangs up.
 */
class Line(
    private val store: Store, private val news: News, private val id: String,
    private val hold: Int = 240, private val pauses: List<Int> = listOf(5, 15, 30, 60, 120, 300), private val second: Long = 1000,
    private val glances: Glances? = null, private val onChange: (Line) -> Unit = {},
) {
    var name = ""; private set
    /** null = not known yet */
    var ok: Boolean? = null; private set
    /** How far the PC is, for the Live Update; only read when that is wanted. */
    var status: Status? = null; private set

    private val pokes = Channel<Unit>(Channel.CONFLATED)
    private var road: RoadLine? = null
    private var roadOf: RelayWay? = null
    private var mayWait = false
    private var fails = 0

    /** Something changed, or the user opened the app: do not sleep on. */
    fun poke() { fails = 0; pokes.trySend(Unit) }

    suspend fun run() {
        try {
            while (true) {
                try {
                    round()
                } catch (e: CancellationException) {
                    throw e
                } catch (_: Exception) {
                    sleep(60) // a surprise must not end the line for good
                }
            }
        } finally {
            hangUp()
        }
    }

    private fun hangUp() { road?.close(); road = null }
    private suspend fun sleep(seconds: Int) { withTimeoutOrNull(seconds * second) { pokes.receive() } }
    private fun pause() = pauses[minOf(fails++, pauses.lastIndex)]
    private fun tell(now: Boolean) { if (ok != now) { ok = now; if (!now) status = null; onChange(this) } }

    private suspend fun round() {
        val prefs = store.prefs()
        val pc = store.inView().firstOrNull { it.id == id }
        if (pc == null || !pc.watched) return sleep(60)
        name = pc.name
        Api.use(prefs)
        val api = news.api(pc)
        val asked = mayWait && store.watch(id).lastSeq >= 0
        var fine = true
        try {
            val page = try {
                news.check(pc, prefs, api, if (asked) hold else 0) { ask -> unlessChanged(prefs, ask) }
            } catch (_: Changed) {
                mayWait = false // the next round looks at once, with the new settings
                return
            }
            fails = 0
            tell(true)
            news.settle(pc, api)
            val asks = glances?.wants(id) == true
            val fresh = if (prefs.liveUpdate || asks) try { api.status() } catch (_: ApiError) { null } else null
            if (asks && fresh != null) glances.seen(id, fresh)
            val seen = if (prefs.liveUpdate) fresh ?: status else null
            if (seen != status) { status = seen; onChange(this) }
            if (!api.far) {
                hangUp()
                mayWait = true
                // It should have waited and did not: an older PC program, or too many phones wait already.
                if (asked && page.wait == 0) sleep(60)
                return
            }
        } catch (e: Offline) {
            fine = false
            tell(false)
            glances?.lost(id, e)
        } catch (e: ApiError) {
            tell(false)
            glances?.lost(id, e)
            return sleep(300) // wrong code, locked, …: only the user can help
        }
        mayWait = false
        val way = store.pcs().firstOrNull { it.id == id }?.relay // [News.settle] may just have learned a new one
        if (way != roadOf) hangUp()
        if (way == null || !api.far && road == null || !prefs.liveRoad) {
            hangUp()
            return sleep(if (fine) prefs.roadMinutes * 60 else pause())
        }
        try {
            if (road?.closed != false) { road = RoadLine.open(way); roadOf = way }
        } catch (_: RelayError) {
            return sleep(pause())
        }
        val line = road ?: return sleep(prefs.roadMinutes * 60) // an old mailbox
        // Fetched anyway after a while, in case a ring got lost. The first word says whether the PC is there.
        val word = listen(line, (if (fine) ANYWAY else pause()) * second)
        if (word == "pc:0") tell(false)
        if (line.closed) {
            road = null
            Api.forgetWays() // another network, maybe home
            sleep(pause())
        }
    }

    /** A PC at home holds the question for minutes. Settings the user changes meanwhile count at once, not only after that. */
    private suspend fun <T> unlessChanged(prefs: Prefs, ask: suspend () -> T): T = supervisorScope {
        val answer = async { ask() }
        val watch = launch { do pokes.receive() while (store.prefs().shared() == prefs.shared()); answer.cancel() }
        try {
            answer.await()
        } catch (_: CancellationException) {
            currentCoroutineContext().ensureActive()
            throw Changed()
        } finally {
            watch.cancel()
        }
    }
    private class Changed : Exception()

    private suspend fun listen(line: RoadLine, patience: Long): String? = coroutineScope {
        val word = async { line.next(patience) }
        val poke = launch { pokes.receive(); word.cancel() }
        try {
            word.await()
        } catch (_: CancellationException) {
            currentCoroutineContext().ensureActive()
            null
        } finally {
            poke.cancel()
        }
    }

    private companion object { const val ANYWAY = 600 }
}

/** Whoever else wants to know how far a PC is: the widgets. */
interface Glances {
    fun wants(pc: String): Boolean
    suspend fun seen(pc: String, status: Status)
    suspend fun lost(pc: String, why: ApiError)
}

/** One [Line] per PC that may notify. */
class Desk(private val store: Store, private val news: News, private val scope: CoroutineScope, private val glances: Glances? = null, private val onChange: (List<Line>) -> Unit) {
    private val lines = LinkedHashMap<String, Pair<Line, Job>>()

    @Synchronized fun sync() {
        val ids = store.inView().filter { it.watched }.map { it.id }.toSet()
        lines.keys.minus(ids).forEach { lines.remove(it)?.second?.cancel() }
        for (id in ids) lines[id]?.first?.poke() ?: Line(store, news, id, glances = glances) { tell() }.let { lines[id] = it to scope.launch { it.run() } }
        tell()
    }
    @Synchronized private fun tell() = onChange(lines.values.map { it.first })
}
