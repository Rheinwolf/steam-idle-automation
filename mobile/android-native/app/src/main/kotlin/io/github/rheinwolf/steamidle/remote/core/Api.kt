package io.github.rheinwolf.steamidle.remote.core

import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import kotlinx.coroutines.withTimeoutOrNull
import okhttp3.HttpUrl.Companion.toHttpUrl
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.RequestBody.Companion.toRequestBody
import org.json.JSONObject
import java.io.IOException
import java.net.DatagramPacket
import java.net.DatagramSocket
import java.net.InetAddress
import java.util.concurrent.ConcurrentHashMap
import java.util.concurrent.TimeUnit

/** Why a call failed, so the screen can say it in the user's words. */
sealed class ApiError(text: String) : IOException(text)
open class Offline(text: String = "offline") : ApiError(text)

/** The way through the mailbox failed too. code: see [RelayError] */
class RoadError(val code: String) : Offline(code) {
    /** Only these say something about the PC; the others are about the mailbox. */
    val pcOffline get() = code in setOf("offline", "silent", "net")
}

/** [serverTime]: lets the app correct its clock. [otp] false: this PC takes no one-time codes. */
class WrongCode(val serverTime: Long?, val otp: Boolean) : ApiError("auth")
class Locked : ApiError("locked")
class TooNew : ApiError("api")

/** The PC showed another certificate than the paired one and could not prove it is its own. The user has to pair again. */
class WrongCert(val seen: String) : ApiError("cert")
class Refused(val code: Int, text: String) : ApiError(text)

private class Way(val far: Boolean, val until: Long)

/**
 * The remote API v1 of one PC (docs/REMOTE_API.md).
 *
 * Only the paired certificate is accepted; for a renewed one the PC has to show a proof made with the pairing secret.
 * With a secret every call carries a one-time code instead of the pairing code. A PC that does not answer is looked for
 * in the home network, or asked through the mailbox. A command is never sent twice.
 */
class Api(
    private var pc: Pc,
    private val onPin: (String) -> Unit = {},
    private val onHost: (String) -> Unit = {},
) {
    private val secret get() = pc.secret

    companion object {
        /** `auto`, `home` (never through the mailbox) or `only` (never directly). */
        @Volatile var roadMode = "auto"
        private const val WAY_FOR = 60_000L
        private const val SEARCH_PAUSE = 60_000L
        private val ways = ConcurrentHashMap<String, Way>()
        private val looking = ConcurrentHashMap.newKeySet<String>()
        private val clocks = ConcurrentHashMap<String, Long>()
        private val oldPcs = ConcurrentHashMap.newKeySet<String>() // no one-time codes: they get the pairing code
        private val searched = ConcurrentHashMap<String, Long>()
        private val beside = CoroutineScope(SupervisorJob() + Dispatchers.IO)
        private val http = OkHttpClient.Builder().retryOnConnectionFailure(false).connectTimeout(6, TimeUnit.SECONDS).build()

        /** true = through the mailbox, false = directly, null = not known yet */
        fun wayOf(pc: Pc): Boolean? = when {
            pc.relay == null || pc.secret.isEmpty() || roadMode == "home" -> null
            roadMode == "only" -> true
            else -> ways[pc.secret]?.far
        }

        /** The phone may be in another network now: look again. */
        fun forgetWays() = ways.clear()

        /** Looks at the PC's certificate, only for showing it to the user before pairing. */
        suspend fun probe(host: String, port: Int): String {
            val pin = Pin(null)
            val ping = Ping(Api(Pc("", host, port, fp = "x")).once("GET", "ping", auth = false, pin = pin))
            if (ping.api > API_VERSION) throw TooNew()
            return pin.seen
        }

        /** Asks the home network which address the PC with this [secret] has now. */
        suspend fun discover(secret: String, port: Int, target: String = "255.255.255.255", patience: Int = 2000): String? = withContext(Dispatchers.IO) {
            val id = Secret.pcId(secret)
            runCatching {
                DatagramSocket().use { s ->
                    s.broadcast = true
                    val ask = "SIA-DISCOVER/1".padEnd(64).toByteArray() // at least as big as the answer
                    s.send(DatagramPacket(ask, ask.size, InetAddress.getByName(target), port))
                    val end = System.currentTimeMillis() + patience
                    while (true) {
                        s.soTimeout = (end - System.currentTimeMillis()).toInt().coerceAtLeast(1)
                        val got = DatagramPacket(ByteArray(2048), 2048)
                        s.receive(got) // throws when the time is over
                        val j = runCatching { JSONObject(String(got.data, 0, got.length)) }.getOrNull()
                        if (j?.optInt("sia") == 1 && j.text("id") == id) return@use got.address.hostAddress
                    }
                    @Suppress("UNREACHABLE_CODE") null
                }
            }.getOrNull()
        }
    }

    // ---- questions and commands ----
    suspend fun ping(): Ping = Ping(call("GET", "ping", auth = false)).also { if (it.api > API_VERSION) throw TooNew() }
    suspend fun status() = Status(call("GET", "status"))
    suspend fun details() = call("GET", "details")
    suspend fun game(appid: Int) = call("GET", "game", mapOf("appid" to "$appid"))
    suspend fun achievements(appid: Int) = call("GET", "achievements", mapOf("appid" to "$appid")).list("items")
    suspend fun games(list: GameList, filter: String, query: String, offset: Int = 0, limit: Int = 50): Pair<Int, List<Game>> {
        val j = call("GET", "games", mapOf("list" to list.api, "filter" to filter, "q" to query, "offset" to "$offset", "limit" to "$limit"))
        return j.optInt("total") to j.list("items").map(::Game)
    }
    /** [n] lines after number [after], without it the newest ones. */
    suspend fun log(n: Int, after: Int? = null) = LogPage(call("GET", "log", mapOf("page" to "1", "n" to "$n") + if (after == null) emptyMap() else mapOf("after" to "$after")))
    suspend fun push() = PushInfo(call("GET", "push"))
    suspend fun steamLogin() = LoginInfo(call("GET", "steam_login"))
    suspend fun road(): RelayWay? = RelayWay.of(call("GET", "relay"))
    suspend fun pairingSecret() = call("GET", "pairing").text("secret")
    suspend fun pings(since: Long, limit: Int = 200) = PingHistory(call("GET", "pings", mapOf("since" to "$since", "limit" to "$limit")))
    /** Brings measurements to the PC, gives a mark back or asks for one. */
    suspend fun sendPings(body: JSONObject) = call("POST", "pings", body = body)
    /** News since [since]. With [wait] (seconds) the PC answers as soon as there is some; only the direct way waits. */
    suspend fun events(since: Int, wait: Int = 0) = EventPage(call("GET", "events", mapOf("since" to "${since.coerceAtLeast(0)}"), wait = wait))
    /** Runs a command and returns the PC's own words. */
    suspend fun action(name: String, extra: Map<String, Any> = emptyMap()): String =
        call("POST", "action", body = JSONObject(extra).put("action", name)).text("message")

    /** The next call goes through the mailbox. */
    val far get() = wayOf(pc) == true

    // ---- which way ----
    private fun fresh(w: Way?) = w != null && w.until > System.currentTimeMillis()
    private fun remember(far: Boolean) { ways[secret] = Way(far, System.currentTimeMillis() + WAY_FOR) }

    private suspend fun call(method: String, path: String, query: Map<String, String> = emptyMap(), body: JSONObject? = null, auth: Boolean = true, wait: Int = 0): JSONObject {
        val way = pc.relay
        suspend fun near() = near(method, path, query, body, auth, wait)
        if (way == null || secret.isEmpty() || roadMode == "home") return near()
        suspend fun far() = far(way, method, path, query, body)
        val known = ways[secret]
        if (roadMode == "only" || known?.far == true) {
            if (roadMode != "only" && !fresh(known)) beside.launch { lookNear() }
            return try { far() } catch (e: RoadError) { ways.remove(secret); throw e }
        }
        // Before a command it has to be sure who answers.
        if (!fresh(known) && !knock()) {
            try {
                return far().also { remember(true) }
            } catch (e: RoadError) {
                if (!lookNear()) throw e // the PC may just have a new address at home
            } catch (e: Refused) {
                remember(true) // the PC did answer
                throw e
            }
        }
        return try {
            near()
        } catch (e: ApiError) {
            if (e !is Offline && e !is WrongCert) throw e
            ways.remove(secret)
            if (method != "GET") throw e
            far()
        }
    }

    /** One round trip with a stopwatch, over the way every call takes right now; true = through the mailbox. */
    suspend fun timedPing(): Pair<Double, Boolean> {
        suspend fun stop(work: suspend () -> Unit): Double { val t = System.nanoTime(); work(); return (System.nanoTime() - t) / 1e6 }
        val way = pc.relay.takeIf { secret.isNotEmpty() && roadMode != "home" }
        val known = ways[secret]
        var direct = way == null || roadMode != "only" && known?.far != true
        if (direct && way != null && !fresh(known)) direct = knock()
        if (direct) {
            try {
                return stop { pinned("GET", "ping", auth = false) } to false
            } catch (e: ApiError) {
                if (way == null || e !is Offline && e !is WrongCert) throw e
                ways.remove(secret)
            }
        }
        try {
            val ms = stop { far(way!!, "GET", "ping") }
            if (roadMode != "only" && ways[secret] == null) remember(true)
            return ms to true
        } catch (e: RoadError) {
            ways.remove(secret)
            throw e
        }
    }

    /** Does the PC answer directly? Quick, so the way through the mailbox starts soon. */
    private suspend fun knock(): Boolean {
        val ok = withTimeoutOrNull(2500) { try { pinned("GET", "ping", auth = false); true } catch (_: IOException) { false } } == true
        if (ok) remember(false)
        return ok
    }

    /** Back home? Runs beside the calls through the mailbox. */
    private suspend fun lookNear(): Boolean {
        if (!looking.add(secret)) return false
        try {
            if (knock() || findMoved() && knock()) return true
            if (ways[secret]?.far == true) remember(true)
            return false
        } finally {
            looking.remove(secret)
        }
    }

    private suspend fun far(way: RelayWay, method: String, path: String, query: Map<String, String> = emptyMap(), body: JSONObject? = null): JSONObject {
        val url = "http://x/api/v1/$path".toHttpUrl().newBuilder().apply { query.forEach { (k, v) -> addQueryParameter(k, v) } }.build()
        val full = url.encodedPath + (url.encodedQuery?.let { "?$it" } ?: "")
        val (code, json) = try {
            Relay.call(way, secret, method, full, body, clocks[way.url] ?: 0) { clocks[way.url] = it }
        } catch (e: RelayError) {
            throw RoadError(e.code)
        }
        if (code == 401 || code == 408) throw RoadError("key")
        return checked(code, json)
    }

    // ---- the direct way ----
    private suspend fun near(method: String, path: String, query: Map<String, String>, body: JSONObject?, auth: Boolean, wait: Int): JSONObject = try {
        authed(method, path, query, body, auth, wait)
    } catch (e: Offline) {
        if (!findMoved()) throw e
        authed(method, path, query, body, auth, wait)
    }

    private suspend fun authed(method: String, path: String, query: Map<String, String>, body: JSONObject?, auth: Boolean, wait: Int): JSONObject = try {
        pinned(method, path, query, body, auth, wait)
    } catch (e: WrongCode) {
        if (!auth || !otp) throw e
        if (e.serverTime == null || !e.otp) oldPcs.add(pc.base)
        else {
            val offset = e.serverTime - now()
            if (Math.abs(offset - (clocks[pc.base] ?: 0)) < 20) throw e // the clock is fine: really refused
            clocks[pc.base] = offset
        }
        pinned(method, path, query, body, auth, wait)
    }

    private suspend fun pinned(method: String, path: String, query: Map<String, String> = emptyMap(), body: JSONObject? = null, auth: Boolean = true, wait: Int = 0): JSONObject = try {
        once(method, path, query, body, auth, wait)
    } catch (e: WrongCert) {
        if (secret.isEmpty()) throw e
        val fp = renewed(e.seen)
        pc = pc.copy(fp = fp)
        onPin(fp)
        once(method, path, query, body, auth, wait)
    }

    /** The PC has a new certificate: accept it only with a valid proof made with the pairing secret. */
    private suspend fun renewed(seen: String): String {
        val pin = Pin(null)
        val j = once("GET", "cert", auth = false, pin = pin)
        val good = pin.seen.isNotEmpty() && j.text("fingerprint").equals(pin.seen, true) &&
            java.security.MessageDigest.isEqual(j.text("proof").lowercase().toByteArray(), Secret.certProof(secret, pin.seen).toByteArray())
        if (!good) throw WrongCert(pin.seen.ifEmpty { seen })
        return pin.seen
    }

    private suspend fun findMoved(): Boolean {
        if (secret.isEmpty() || pc.port <= 0) return false
        val t = System.currentTimeMillis()
        if (t - (searched[secret] ?: 0) < SEARCH_PAUSE) return false
        searched[secret] = t
        val host = discover(secret, pc.port) ?: return false
        if (host == pc.host) return false
        pc = pc.copy(host = host)
        onHost(host)
        return true
    }

    private val otp get() = secret.isNotEmpty() && pc.base !in oldPcs
    internal fun ticket() = if (otp) "SIA-OTP ${Secret.otp(secret, now() + (clocks[pc.base] ?: 0))}" else "Bearer ${pc.token}"

    private suspend fun once(
        method: String, path: String, query: Map<String, String> = emptyMap(), body: JSONObject? = null, auth: Boolean = true, wait: Int = 0, pin: Pin = Pin(pc.fp),
    ): JSONObject {
        val client = http.newBuilder().readTimeout(wait + 12L, TimeUnit.SECONDS).callTimeout(wait + 24L, TimeUnit.SECONDS)
        if (pc.encrypted) pin.guard(client)
        val url = try {
            "${pc.base}/api/v1/$path".toHttpUrl().newBuilder()
        } catch (_: IllegalArgumentException) {
            throw Offline("address")
        }
        query.forEach { (k, v) -> url.addQueryParameter(k, v) }
        if (wait > 0) url.addQueryParameter("wait", "$wait")
        val request = Request.Builder().url(url.build()).header("Accept", "application/json").header("Connection", "close")
        if (auth) request.header("Authorization", ticket())
        if (method == "POST") request.post((body ?: JSONObject()).toString().toByteArray().toRequestBody("application/json".toMediaType()))
        val got = try {
            client.build().newCall(request.build()).answer()
        } catch (e: IOException) {
            if (pc.encrypted && pin.seen.isNotEmpty() && !pin.seen.equals(pc.fp, true) && pc.fp != "x") throw WrongCert(pin.seen)
            throw Offline(e.toString())
        }
        val json = withContext(Dispatchers.Default) { runCatching { JSONObject(String(got.body)) }.getOrElse { JSONObject() } }
        if (got.code == 401) throw WrongCode(json.num("time")?.toLong(), json.optBoolean("otp", true))
        return checked(got.code, json)
    }

    private fun checked(code: Int, json: JSONObject): JSONObject {
        if (code == 429) throw Locked()
        if (code >= 400) throw Refused(code, json.text("error").ifEmpty { "HTTP $code" })
        if (!json.optBoolean("ok", true)) throw Refused(code, json.text("error"))
        return json
    }
}
