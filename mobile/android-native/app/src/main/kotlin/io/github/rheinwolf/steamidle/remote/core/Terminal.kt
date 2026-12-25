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
class LogPage(val lines: List<String>, val to: Int = 0, val start: Int = 0, val end: Int = 0, val run: String = "") {
    constructor(j: JSONObject) : this(
        j.optJSONArray("lines")?.let { a -> (0 until a.length()).map { a.optString(it) }.reversed() }.orEmpty(),
        j.optInt("to"), j.optInt("start"), j.optInt("end"), j.text("run"),
    )
}

enum class Term { Idle, Loading, Live, Failed }
enum class RowKind { Command, Ok, Failed, Log }
data class TermRow(val id: Int, val kind: RowKind, val text: String)

/**
 * The log as a terminal. It loads the real log piece by piece and lets it rush through; every status line says something
 * measured, and the percentage counts lines. iPhone: `mobile/ios-native/SIARemote/Core/Terminal.swift`.
 */
class LogTerminal(private val clock: () -> Long = System::currentTimeMillis) {
    val rows = mutableStateListOf<TermRow>()
    var phase by mutableStateOf(Term.Idle); private set
    /** Lines on the screen and lines wanted; 0 wanted = not known yet. */
    var printed by mutableIntStateOf(0); private set
    var goal by mutableIntStateOf(0); private set
    val percent: Int? get() = if (phase == Term.Live) 100 else if (goal > 0) minOf(100, printed * 100 / goal) else null
    val text get() = known().joinToString("\n")

    private val waiting = ArrayDeque<TermRow>()
    private var bell = CompletableDeferred<Unit>()
    private var count = 0
    private var next = 0
    private var run = ""
    private var pumping = false

    private fun known() = rows.filter { it.kind == RowKind.Log }.map { it.text }

    fun reset() {
        rows.clear(); waiting.clear(); printed = 0; goal = 0; next = 0; run = ""; phase = Term.Idle
    }

    /** [speed]: lines per second, 0 = at once. [facts] is asked after the first answer, when the way is known. Cancelling stops it. */
    suspend fun load(lines: Int, speed: Int, facts: () -> List<String>, reason: (Exception) -> String, fetch: suspend (n: Int, after: Int?) -> LogPage) = coroutineScope {
        reset()
        val began = clock()
        phase = Term.Loading
        pumping = speed > 0
        val pump = if (pumping) launch { pump(speed) } else null
        put(RowKind.Command, "load last protocol")
        try {
            val head = fetch(1, null)
            val ms = clock() - began
            facts().forEach { put(RowKind.Ok, it) }
            put(RowKind.Ok, t("term_answer", ms))
            if (head.run.isEmpty()) {
                val all = fetch(lines, null).lines
                goal = all.size
                put(RowKind.Ok, t("term_found", goal, goal))
                all.forEach { put(RowKind.Log, it) }
            } else {
                goal = minOf(lines, head.end - head.start)
                put(RowKind.Ok, t("term_found", head.end - head.start, goal))
                run = head.run
                next = head.end - goal
                val step = maxOf(25, (goal + 9) / 10)
                while (next < head.end) {
                    val piece = fetch(minOf(step, head.end - next), next)
                    if (piece.run != run || piece.to <= next) break // started again meanwhile: follow() notices
                    piece.lines.forEach { put(RowKind.Log, it) }
                    next = piece.to
                }
            }
            while (waiting.isNotEmpty()) delay(20)
            goal = printed
            put(RowKind.Ok, t("term_done", printed, String.format(Texts.locale, "%.1f", (clock() - began) / 1000.0)))
            phase = Term.Live
        } catch (e: CancellationException) {
            throw e
        } catch (e: IOException) {
            put(RowKind.Failed, t("term_failed", reason(e)))
            phase = Term.Failed
        } finally {
            pumping = false
            pump?.cancel()
            show(waiting.size)
        }
    }

    /** Adds what is new. false = the PC program was started again, load anew. */
    suspend fun follow(lines: Int, fetch: suspend (n: Int, after: Int?) -> LogPage): Boolean {
        if (phase != Term.Live) return true
        val got = try {
            if (run.isEmpty()) fetch(lines, null) else fetch(200, next)
        } catch (_: IOException) {
            return true // the footer shows that the PC is away
        }
        if (got.run != run) return false
        news(if (run.isEmpty()) known() else emptyList(), got.lines).forEach { put(RowKind.Log, it) }
        next = got.to
        return true
    }

    private suspend fun pump(speed: Int) {
        while (true) {
            if (waiting.isEmpty()) { bell = CompletableDeferred(); bell.await() }
            show(maxOf(1, speed / 30))
            delay(1000L / 30)
        }
    }

    private fun put(kind: RowKind, text: String) {
        waiting += TermRow(++count, kind, text)
        if (pumping) bell.complete(Unit) else show(waiting.size)
    }

    private fun show(n: Int) {
        val out = List(minOf(n, waiting.size)) { waiting.removeFirst() }
        rows += out
        printed += out.count { it.kind == RowKind.Log }
        if (rows.size > KEEP) rows.removeRange(0, rows.size - KEEP)
    }

    companion object {
        const val KEEP = 2000
        /** For a PC without numbers: what [now] has after the end of [known]. */
        fun news(known: List<String>, now: List<String>): List<String> {
            var n = minOf(known.size, now.size)
            while (n > 0 && known.takeLast(n) != now.take(n)) n--
            return now.drop(n)
        }
    }
}
