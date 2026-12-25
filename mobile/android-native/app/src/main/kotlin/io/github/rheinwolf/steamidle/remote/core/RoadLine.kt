package io.github.rheinwolf.steamidle.remote.core

import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.channels.Channel
import kotlinx.coroutines.withTimeoutOrNull
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.Response
import okhttp3.WebSocket
import okhttp3.WebSocketListener
import java.util.concurrent.TimeUnit

/**
 * The phone's line to the mailbox: it rings when the PC has news, and says when the PC's own line goes or comes back.
 * It never says what the news are; the phone fetches them sealed, as always.
 */
class RoadLine private constructor() : WebSocketListener() {
    private val words = Channel<String>(Channel.CONFLATED) // words that came meanwhile count as one, the last
    private val opened = CompletableDeferred<Int>() // HTTP status, 0 = no answer
    private lateinit var ws: WebSocket
    @Volatile private var heard = true
    @Volatile var closed = false; private set

    override fun onOpen(webSocket: WebSocket, response: Response) { opened.complete(response.code) }
    override fun onMessage(webSocket: WebSocket, text: String) { heard = true; if (text != "pong") words.trySend(text) }
    override fun onClosing(webSocket: WebSocket, code: Int, reason: String) { webSocket.close(1000, null); over() }
    override fun onClosed(webSocket: WebSocket, code: Int, reason: String) = over()
    override fun onFailure(webSocket: WebSocket, t: Throwable, response: Response?) { opened.complete(response?.code ?: 0); over() }
    private fun over() { closed = true; words.close() }
    fun close() { if (!closed) { over(); ws.cancel() } }

    /** The next word (`ring`, `pc:0`, `pc:1`), null = none within [patience] milliseconds, or the line is [closed]. Keeps the line warm. */
    suspend fun next(patience: Long): String? {
        var left = patience
        while (left > 0 && !closed) {
            val turn = minOf(left, BEAT)
            withTimeoutOrNull(turn) { words.receiveCatching() }?.let { return it.getOrNull() }
            left -= turn
            if (turn < BEAT) break
            if (!heard) { close(); break } // the last "ping" got no answer: the line is dead
            heard = false
            ws.send("ping")
        }
        return null
    }

    companion object {
        /** Often enough that no router forgets the line, seldom enough for the battery. */
        private const val BEAT = 4 * 60_000L
        private val http = OkHttpClient.Builder().connectTimeout(20, TimeUnit.SECONDS).readTimeout(0, TimeUnit.SECONDS).build()

        /** null = the box is of an older version and knows no such line. */
        suspend fun open(way: RelayWay): RoadLine? {
            val line = RoadLine()
            line.ws = http.newWebSocket(Request.Builder().url("${way.url}/phone").header("Authorization", "Bearer ${way.access}").header("User-Agent", "SteamIdleRemote").build(), line)
            val code = withTimeoutOrNull(25_000) { line.opened.await() } ?: 0
            if (code == 101) return line
            line.close()
            if (code == 404) return null
            throw RelayError("net")
        }
    }
}
