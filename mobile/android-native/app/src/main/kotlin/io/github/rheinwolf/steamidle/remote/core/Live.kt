package io.github.rheinwolf.steamidle.remote.core

import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import kotlinx.coroutines.withContext
import kotlinx.coroutines.withTimeoutOrNull
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.Response
import okhttp3.WebSocket
import okhttp3.WebSocketListener
import okio.ByteString
import okio.ByteString.Companion.toByteString
import org.json.JSONObject
import java.nio.ByteBuffer
import java.util.concurrent.ConcurrentHashMap
import java.util.concurrent.TimeUnit
import java.util.concurrent.atomic.AtomicLong
import kotlin.coroutines.AbstractCoroutineContextElement
import kotlin.coroutines.CoroutineContext

// Live pages (v3.7.1), docs/REMOTE_API.md, "Live pages": the PC answers when something has changed, and only says what.

/** Everything asked inside of it is a live question. [waits]: the PC may wait for a change, otherwise it answers at once. */
class Live(val waits: Boolean) : AbstractCoroutineContextElement(Live) {
    companion object Key : CoroutineContext.Key<Live> {
        const val HOME = 15 // seconds; not longer, so that a phone that leaves the house notices it soon
        const val ROAD = 45
        /** `on`, `home` (not through the mailbox) or `off`. */
        @Volatile var mode = "on"

        private class Had(val rev: String, val json: JSONObject)
        private const val PAGES = 24
        private val had = object : LinkedHashMap<String, Had>(PAGES, 0.75f, true) {
            override fun removeEldestEntry(eldest: MutableMap.MutableEntry<String, Had>?) = size > PAGES
        }

        /** What the phone has after [answer], see tests/fixtures/shared/live_vectors.json. */
        fun put(have: JSONObject, answer: JSONObject): JSONObject {
            val out = JSONObject()
            if (!answer.optBoolean("all")) {
                val drop = answer.strings("drop").toSet()
                have.keys().forEach { if (it !in drop) out.put(it, have.get(it)) }
            }
            val part = answer.obj("part")
            part.keys().forEach { out.put(it, part.get(it)) }
            return out
        }
    }

    /** The next question will be answered with the next change. */
    @Volatile var follows = false; private set

    /** One question: [ask] gets what has to go with it, and says what came back. */
    suspend fun through(key: String, wait: Int, ask: suspend (Map<String, String>) -> JSONObject): JSONObject {
        val old = synchronized(had) { had[key] }
        val seconds = if (waits && old != null) wait else 0
        val got = ask(mapOf("known" to (old?.rev ?: "0"), "wait" to "$seconds"))
        val rev = got.text("rev")
        if (rev.isEmpty() || !got.has("part")) return got // an older PC, or it has no place left to wait
        val now = put(old?.json ?: JSONObject(), got)
        synchronized(had) { had[key] = Had(rev, now) }
        follows = wait > 0
        return now
    }
}

/** The rhythm of one page: it asks, and asks again as soon as the answer is there, because the PC waits for the next change. */
class Pulse {
    private var begun = false
    /** The PC waits for the next change by itself. */
    var follows = false; private set
    private var asked = 0L

    suspend fun <T> next(work: suspend () -> T): T {
        if (Live.mode == "off") { follows = false; return work() }
        val live = Live(begun && follows)
        begun = true
        asked = System.nanoTime()
        return withContext(live) { work() }.also { follows = live.follows }
    }

    /** [millis]: how long to wait where the PC cannot do it. */
    suspend fun rest(millis: Long) {
        if (!follows) return delay(millis)
        val left = LEAST - (System.nanoTime() - asked) / 1_000_000
        if (left > 0) delay(left) // no answer may make this a race
    }

    private companion object { const val LEAST = 900L }
}

/**
 * A line to the mailbox that stays open as long as a page is looked at. Letters travel over it the same way as to `/call`,
 * but Cloudflare counts twenty of them as one request.
 */
class Tunnel private constructor() : WebSocketListener() {
    private val opened = CompletableDeferred<Int>() // HTTP status, 0 = no answer
    private val waiting = ConcurrentHashMap<Long, CompletableDeferred<ByteArray>>()
    private val number = AtomicLong(System.nanoTime())
    private lateinit var ws: WebSocket
    // the clock on the wall: nanoTime stands still while the phone sleeps, and a dead line would look fresh
    @Volatile private var used = System.currentTimeMillis()
    @Volatile private var heard = System.currentTimeMillis()
    @Volatile var closed = false; private set

    override fun onOpen(webSocket: WebSocket, response: Response) { opened.complete(response.code) }

    override fun onMessage(webSocket: WebSocket, text: String) {
        heard = System.currentTimeMillis()
        if (text == "pc:0") fail("offline")
    }

    override fun onMessage(webSocket: WebSocket, bytes: ByteString) {
        heard = System.currentTimeMillis()
        if (bytes.size < 9) return
        val call = waiting.remove(bytes.substring(0, 8).asByteBuffer().long) ?: return
        when (bytes[8].toInt()) {
            0 -> call.complete(bytes.substring(9).toByteArray())
            1 -> call.completeExceptionally(RelayError("key"))
            else -> call.completeExceptionally(RelayError("offline"))
        }
    }

    override fun onClosing(webSocket: WebSocket, code: Int, reason: String) { webSocket.close(1000, null); over(if (code == 4003) "out" else "net") }
    override fun onClosed(webSocket: WebSocket, code: Int, reason: String) = over(if (code == 4003) "out" else "net")
    override fun onFailure(webSocket: WebSocket, t: Throwable, response: Response?) { opened.complete(response?.code ?: 0); over("net") }

    private fun fail(code: String) { for (id in waiting.keys.toList()) waiting.remove(id)?.completeExceptionally(RelayError(code)) }
    private fun over(code: String) { closed = true; fail(code) }
    fun close() { if (!closed) { over("net"); ws.cancel() } }

    suspend fun post(letter: ByteArray, patience: Long): ByteArray {
        val id = number.incrementAndGet(); val answer = CompletableDeferred<ByteArray>()
        waiting[id] = answer
        used = System.currentTimeMillis()
        try {
            if (closed || !ws.send(ByteBuffer.allocate(8 + letter.size).putLong(id).put(letter).array().toByteString())) throw RelayError("net")
            if (closed) throw RelayError("net") // it went over between the two
            return withTimeoutOrNull(patience) { answer.await() } ?: throw RelayError("silent")
        } finally {
            waiting.remove(id)
            used = System.currentTimeMillis()
        }
    }

    /** Asks every [BEAT] seconds whether the line still lives (that wakes nobody at Cloudflare), and hangs up when nobody looks any more. */
    private suspend fun watch() {
        while (!closed) {
            val asked = System.currentTimeMillis()
            if (!ws.send("ping")) break
            delay(BEAT * 1000)
            if (heard < asked || waiting.isEmpty() && System.currentTimeMillis() - used > QUIET * 1000) break
        }
        close()
    }

    companion object {
        private const val BEAT = 15L
        private const val QUIET = 30L
        private const val OLD_FOR = 10 * 60_000L // a box from before v3.7.1
        private const val SHUT_FOR = 60_000L
        private val http = OkHttpClient.Builder().followRedirects(false).connectTimeout(15, TimeUnit.SECONDS).readTimeout(0, TimeUnit.SECONDS).build()
        private val beside = CoroutineScope(SupervisorJob() + Dispatchers.IO)
        private val lines = ConcurrentHashMap<RelayWay, Tunnel>()
        private val not = ConcurrentHashMap<RelayWay, Long>()
        private val one = Mutex()

        /** The line that is open already, for what is asked beside the page. */
        fun ready(way: RelayWay): Tunnel? = lines[way]?.takeIf { !it.closed && System.currentTimeMillis() - it.heard in 0 until 2 * BEAT * 1000 }

        fun closeAll() { not.clear(); lines.values.toList().forEach { it.close() }; lines.clear() }

        /** Opens one if need be. null = there is none for now, the letter goes to `/call` as ever, which also says why. */
        suspend fun of(way: RelayWay): Tunnel? = ready(way) ?: one.withLock {
            ready(way)?.let { return it }
            if ((not[way] ?: 0) > System.currentTimeMillis()) return null
            lines.remove(way)?.close() // asleep for too long
            val line = Tunnel()
            line.ws = http.newWebSocket(Request.Builder().url("${way.url}/live").header("Authorization", "Bearer ${way.access}").header("User-Agent", "SteamIdleRemote").build(), line)
            val code = try {
                withTimeoutOrNull(15_000) { line.opened.await() } ?: 0
            } catch (e: CancellationException) {
                line.close()
                throw e
            }
            if (code != 101) {
                line.close()
                not[way] = System.currentTimeMillis() + if (code == 404) OLD_FOR else SHUT_FOR
                return null
            }
            lines[way] = line
            beside.launch { line.watch() }
            line
        }
    }
}
