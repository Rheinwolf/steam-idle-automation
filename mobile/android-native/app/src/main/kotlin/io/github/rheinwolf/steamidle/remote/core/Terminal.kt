package io.github.rheinwolf.steamidle.remote.core

import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.coroutineScope
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import org.json.JSONObject
import java.io.IOException

/** A numbered piece of the PC's log, oldest line first. [run] changes when the PC program starts again; '' = a PC before v4.8.6. */
class LogPage(
    val lines: List<String>, val to: Int = 0, val start: Int = 0, val end: Int = 0, val run: String = "",
    /** `file` or `app` = where the lines come from, '' = a PC before v5.1.2; [size] in bytes and [level] belong to the file */
    val src: String = "", val size: Long = 0, val level: String = "",
) {
    constructor(j: JSONObject) : this(
        j.optJSONArray("lines")?.let { a -> (0 until a.length()).map { a.optString(it) }.reversed() }.orEmpty(),
        j.optInt("to"), j.optInt("start"), j.optInt("end"), j.text("run"),
        j.text("src"), j.optLong("size"), j.text("level"),
    )
}

enum class Term { Idle, Loading, Live, Failed }
enum class RowKind { Command, Ok, Wait, Failed, Log }
data class TermRow(val id: Int, val kind: RowKind, val text: String)

/** Asks for [n] lines after number [after], null = the newest. The PC may take up to [wait] seconds until there is a new one. */
fun interface LogFetch { suspend fun get(n: Int, after: Int?, wait: Int): LogPage }

/**
 * The log as a terminal. It loads the real log piece by piece and lets it rush through; every status line says something
 * measured, and the percentage counts lines. iPhone: `mobile/ios-native/SIARemote/Core/Terminal.swift`.
 */
class LogTerminal(private val clock: () -> Long = System::currentTimeMillis, private val pauses: List<Long> = PAUSES) {
    val rows = mutableStateListOf<TermRow>()
    var phase by mutableStateOf(Term.Idle); private set
    /** Lines on the screen and lines wanted; 0 wanted = not known yet. */
    var printed by mutableIntStateOf(0); private set
    var goal by mutableIntStateOf(0); private set
    val percent: Int? get() = if (phase == Term.Live) 100 else if (goal > 0) minOf(100, printed * 100 / goal) else null

    private val waiting = ArrayDeque<TermRow>()
    private var bell = CompletableDeferred<Unit>()
    private var count = 0
    private var next = 0
    private var stop = 0 // the load ends before this line
    private var step = 0 // and asks for so many at once
    private var roof = 0 // after a loss the pieces stay small for a while: a size that does not get through is not tried again right away
    private var began = 0L
    private var speed = 0
    /** The line broke in the middle, and [resume] goes on at the same line. */
    var broken by mutableStateOf(false); private set
    private var amount = 0 // for a PC without numbers: always the same, so the overlap is found
    private var run = ""
    private var pumping = false
    private var visit = 0
    private var keep = KEEP

    /** The widest line in letters; wide signs (Japanese, emoji) count twice. */
    var widest by mutableIntStateOf(0); private set

    fun known() = rows.filter { it.kind == RowKind.Log }.map { it.text }

    fun reset() {
        visit++; widest = 0
        rows.clear(); waiting.clear(); printed = 0; goal = 0; next = 0; stop = 0; broken = false; run = ""; phase = Term.Idle
    }

    /** [lines]: how many, 0 = everything. [speed]: lines per second, 0 = at once. [facts] is asked after the first answer, when the way is known. Cancelling stops it. */
    suspend fun load(lines: Int, speed: Int, facts: (LogPage) -> List<String>, reason: (Exception) -> String, fetch: LogFetch) {
        reset()
        began = clock(); this.speed = speed
        val wanted = if (lines > 0) lines else Int.MAX_VALUE
        amount = minOf(wanted, OLD)
        keep = if (lines > 0) maxOf(KEEP, 2 * lines) else KEEP_ALL
        work(reason) {
            put(RowKind.Command, "load last protocol")
            var asked = began
            val head = again(reason) { asked = clock(); fetch.get(1, null, 0) }
            val ms = clock() - asked
            facts(head).forEach { put(RowKind.Ok, it) }
            put(RowKind.Ok, t("term_answer", ms))
            if (head.run.isEmpty()) {
                val all = again(reason) { fetch.get(amount, null, 0) }.lines
                goal = all.size
                put(RowKind.Ok, t("term_found", goal, goal))
                all.forEach { put(RowKind.Log, it) }
            } else {
                goal = minOf(wanted, head.end - head.start)
                put(RowKind.Ok, t("term_found", head.end - head.start, goal))
                run = head.run
                next = head.end - goal
                stop = head.end
                step = minOf(most, FIRST); roof = most
                pieces(reason, fetch)
            }
        }
    }

    /** Goes on where the line broke, if it is [broken]. Cancelling stops it. */
    suspend fun resume(reason: (Exception) -> String, fetch: LogFetch) {
        if (!broken) return
        broken = false
        work(reason) { pieces(reason, fetch) }
    }

    /** Lines per question at most: ten questions for a small log, so the bar moves. */
    private val most get() = ((goal + 9) / 10).coerceIn(25, 2000)

    private suspend fun pieces(reason: (Exception) -> String, fetch: LogFetch) {
        while (next < stop) {
            var asked = 0L
            val piece = again(reason) { asked = clock(); fetch.get(minOf(step, stop - next), next, 0) }
            if (piece.run != run || piece.to <= next) return // started again meanwhile: follow() notices
            piece.lines.forEach { put(RowKind.Log, it) }
            next = piece.to
            val took = clock() - asked
            if (took > 5000) smaller() else if (took < 2000) { roof = minOf(most, roof + LEAST); step = minOf(roof, step * 2) }
        }
    }

    private fun smaller() { step = maxOf(minOf(most, LEAST), step / 2); roof = step }

    /** Asks until there is an answer. A line that stays away for all [pauses] is an error. */
    private suspend fun again(reason: (Exception) -> String, ask: suspend () -> LogPage): LogPage {
        var tries = 0
        while (true) {
            try {
                return ask().also { if (tries > 0) put(RowKind.Ok, t("term_back", goal - (stop - next))) }
            } catch (e: IOException) {
                if (!e.passes || tries >= pauses.size) throw e
                if (tries == 0) put(RowKind.Wait, t("term_gone", reason(e)))
                smaller() // a smaller piece gets through a bad line sooner
                delay(pauses[tries++])
            }
        }
    }

    private suspend fun work(reason: (Exception) -> String, load: suspend () -> Unit) = coroutineScope {
        val mine = visit
        phase = Term.Loading
        pumping = speed > 0
        // a huge log rushes faster, the show never takes much longer than [SHOW] seconds
        val pump = if (pumping) launch { pump(mine) { ms -> maxOf(speed, goal / SHOW) * ms / 1000.0 } } else null
        try {
            load()
            while (waiting.isNotEmpty()) delay(20)
            goal = printed
            put(RowKind.Ok, t("term_done", printed, String.format(Texts.locale, "%.1f", (clock() - began) / 1000.0)))
            phase = Term.Live
        } catch (e: CancellationException) {
            throw e
        } catch (e: IOException) {
            broken = next < stop && e.passes
            put(RowKind.Failed, t("term_failed", reason(e)))
            phase = Term.Failed
        } finally {
            pump?.cancel()
            if (mine == visit) { pumping = false; show(waiting.size) }
        }
    }

    /**
     * Stays with the log: the PC answers in the moment it writes the next line. [every]: seconds between two looks, 0 = live.
     * [pause]: the shortest time between two questions in ms. Ends with false when the PC program was started again (load anew),
     * with true when somebody else loads.
     */
    suspend fun live(every: Int, pause: () -> Long, calm: Boolean, fetch: LogFetch): Boolean = coroutineScope {
        if (phase != Term.Live) return@coroutineScope true
        val mine = visit
        pumping = !calm
        // what came at once trickles out within half a second
        val pump = if (pumping) launch { pump(mine) { ms -> maxOf(1.0, waiting.size * ms / 500.0) } } else null
        try {
            while (true) {
                val began = clock()
                val wait = if (every == 0) WAIT else 0
                val got = follow(wait, fetch)
                if (mine != visit) return@coroutineScope true
                if (got == null) return@coroutineScope false
                val took = clock() - began
                // nothing new, and yet the PC did not wait: an older one, or too many phones wait there already
                val asks = wait > 0 && (got > 0 || got == 0 && took >= wait * 500L)
                delay(((if (asks) pause() else if (every > 0) every * 1000L else SLOW) - took).coerceAtLeast(if (asks) 0 else 200))
            }
            @Suppress("UNREACHABLE_CODE") true
        } finally {
            pump?.cancel()
            if (mine == visit) { pumping = false; show(waiting.size) }
        }
    }

    /** Adds what is new and says how much, -1 = the PC did not answer, null = the PC program was started again, load anew. */
    suspend fun follow(wait: Int, fetch: LogFetch): Int? {
        if (phase != Term.Live) return 0
        val mine = visit
        val got = try {
            if (run.isEmpty()) fetch.get(amount, null, 0) else fetch.get(OLD, next, wait)
        } catch (_: IOException) {
            return -1 // the footer shows that the PC is away
        }
        if (mine != visit) return 0
        if (got.run != run) return null
        val new = news(if (run.isEmpty()) known() + waiting.filter { it.kind == RowKind.Log }.map { it.text } else emptyList(), got.lines)
        new.forEach { put(RowKind.Log, it) }
        next = got.to
        return new.size
    }

    /** Text for the clipboard: the newest lines that fit into [room] letters, and says in the terminal how many. */
    fun copy(room: Int = ROOM): String {
        val all = known()
        var left = room
        val fit = all.takeLastWhile { left -= it.length + 1; left >= 0 }
        put(RowKind.Ok, t("term_copied", fit.size))
        return fit.joinToString("\n")
    }

    /** Shows what waits; [due] = how many lines after so many milliseconds. It goes by the clock, so a slow phone is not late. */
    private suspend fun pump(mine: Int, due: (Long) -> Double) {
        var last = clock(); var owed = 0.0
        while (mine == visit) {
            if (waiting.isEmpty()) { bell = CompletableDeferred(); bell.await(); last = clock() - TICK; owed = 0.0 }
            val now = clock()
            owed += due(now - last); last = now
            if (owed >= 1) { show(owed.toInt()); owed -= owed.toInt() }
            delay(TICK)
        }
    }

    private fun put(kind: RowKind, text: String) {
        waiting += TermRow(++count, kind, text)
        if (pumping) bell.complete(Unit) else show(waiting.size)
    }

    private fun show(n: Int) {
        val out = List(minOf(n, waiting.size)) { waiting.removeFirst() }
        if (out.isEmpty()) return
        rows += out
        printed += out.count { it.kind == RowKind.Log }
        widest = maxOf(widest, out.maxOf { r -> 8 + r.text.codePoints().map { if (it > 0x2E7F) 2 else 1 }.sum() })
        if (rows.size > keep + keep / 10) rows.removeRange(0, rows.size - keep)
    }

    companion object {
        /** Milliseconds between two tries when the line breaks while loading; after the last one the load stops and can go on later. */
        val PAUSES = listOf(500L, 1000, 2000, 4000, 8000, 15_000)
        /** Lines of the first piece. Quick answers make the pieces grow, slow or lost ones make them shrink, never below [LEAST]. */
        private const val FIRST = 500
        private const val LEAST = 50
        const val KEEP = 2000
        /** Lines on the screen when everything is wanted; the log of the PC is split long before. */
        const val KEEP_ALL = 150_000
        /** What a PC before v5.1.2 gives at once. */
        const val OLD = 1000
        private const val SHOW = 12
        private const val TICK = 33L
        /** Seconds the PC may wait for the next line; the mailbox gives up after 20. */
        const val WAIT = 8
        private const val SLOW = 3000L
        /** Android's clipboard takes less than one megabyte. */
        private const val ROOM = 250_000
        /** For a PC without numbers: what [now] has after the end of [known]. */
        fun news(known: List<String>, now: List<String>): List<String> {
            var n = minOf(known.size, now.size)
            while (n > 0 && known.takeLast(n) != now.take(n)) n--
            return now.drop(n)
        }
    }
}
