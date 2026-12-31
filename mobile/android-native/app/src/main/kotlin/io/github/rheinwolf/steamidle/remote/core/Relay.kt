package io.github.rheinwolf.steamidle.remote.core

import okhttp3.MediaType.Companion.toMediaType
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.RequestBody.Companion.toRequestBody
import org.json.JSONObject
import java.io.IOException
import java.net.URI
import java.security.GeneralSecurityException
import java.util.concurrent.TimeUnit
import javax.crypto.Cipher
import javax.crypto.spec.GCMParameterSpec
import javax.crypto.spec.SecretKeySpec

// Sealed letters on the road, through the user's own mailbox at Cloudflare.
// Same format as src/steam_idle/remote_relay.py, checked against tests/fixtures/shared/relay_vectors.json.

private const val INFO = "sia-relay-v1|"
private const val MAX_ANSWER = 1_100_000L

/** code: net | gone | out (this phone was signed off) | limit | offline | silent | key | http */
class RelayError(val code: String) : IOException(code)

/** The way to a PC, as `GET /api/v1/relay` tells it at home. */
data class RelayWay(val url: String, val access: String, val key: String) {
    fun json(): JSONObject = JSONObject().put("url", url).put("access", access).put("key", key)

    companion object {
        private val keyForm = Regex("^[-_A-Za-z0-9]{42}[AEIMQUYcgkosw048]$")
        private val urlForm = Regex("^[a-z]+://[-.A-Za-z0-9]+(:[1-9][0-9]{0,4})?$", RegexOption.IGNORE_CASE)

        fun of(j: JSONObject?): RelayWay? {
            if (j == null || !j.optBoolean("enabled", true)) return null
            val url = clean(j.text("url"))
            return RelayWay(url, j.text("access"), j.text("key")).takeIf { url.isNotEmpty() && keyForm.matches(it.access) && keyForm.matches(it.key) }
        }

        /** `https://host[:port]`, '' = not usable. Plain http only to this machine (tests). */
        fun clean(text: String): String {
            val raw = text.trim().removeSuffix("/").let { if (it.isNotEmpty() && "://" !in it) "https://$it" else it }
            if (!urlForm.matches(raw)) return ""
            val u = runCatching { URI(raw) }.getOrNull() ?: return ""
            val here = u.host == "127.0.0.1" || u.host == "localhost"
            return if (u.scheme.equals("https", true) || u.scheme.equals("http", true) && here) raw.lowercase() else ""
        }
    }
}

/** Keys of a pairing (HKDF, RFC 5869): a new pairing code makes new ones, so phones that were locked out stay outside. */
class RelayKeys(key: String, pairSecret: String) {
    private val prk = hmac(sha256(pairSecret.toByteArray()), B64.decode(key) ?: throw RelayError("key"))
    val up = hmac(prk, "${INFO}up".toByteArray() + 1)
    val down = hmac(prk, "${INFO}down".toByteArray() + 1)
}

object Letter {
    val ask = "ask".toByteArray()

    /** An answer only fits the letter it belongs to. */
    fun replyTo(letter: ByteArray) = "answer|".toByteArray() + letter.copyOfRange(1, 13)

    private fun gcm(mode: Int, key: ByteArray, nonce: ByteArray, bound: ByteArray) = Cipher.getInstance("AES/GCM/NoPadding").apply {
        init(mode, SecretKeySpec(key, "AES"), GCMParameterSpec(128, nonce))
        updateAAD(INFO.toByteArray() + bound)
    }

    /** 1 byte version + 12 bytes nonce + AES-256-GCM. */
    fun seal(key: ByteArray, content: String, bound: ByteArray, nonce: ByteArray = random(12)): ByteArray =
        byteArrayOf(1) + nonce + gcm(Cipher.ENCRYPT_MODE, key, nonce, bound).doFinal(content.toByteArray())

    fun open(key: ByteArray, letter: ByteArray, bound: ByteArray): JSONObject {
        if (letter.size < 29 || letter[0].toInt() != 1) throw RelayError("key")
        return try {
            JSONObject(String(gcm(Cipher.DECRYPT_MODE, key, letter.copyOfRange(1, 13), bound).doFinal(letter, 13, letter.size - 13)))
        } catch (_: GeneralSecurityException) {
            throw RelayError("key")
        } catch (_: org.json.JSONException) {
            throw RelayError("key")
        }
    }
}

object Relay {
    private val http = OkHttpClient.Builder().followRedirects(false).retryOnConnectionFailure(false) // a redirect would carry the key to another address
        .connectTimeout(20, TimeUnit.SECONDS).readTimeout(25, TimeUnit.SECONDS).callTimeout(25, TimeUnit.SECONDS).build()

    private fun problem(status: Int) = when (status) {
        401, 404 -> "gone"
        409 -> "key"
        410 -> "out"
        429 -> "limit"
        503 -> "offline"
        504 -> "silent"
        else -> if (status >= 500) "net" else "http"
    }

    private suspend fun post(way: RelayWay, letter: ByteArray): ByteArray {
        val request = Request.Builder().url("${way.url}/call").header("Authorization", "Bearer ${way.access}").header("User-Agent", "SteamIdleRemote")
            .post(letter.toRequestBody("application/octet-stream".toMediaType())).build()
        val answer = try {
            http.newCall(request).answer(MAX_ANSWER)
        } catch (_: IOException) {
            throw RelayError("net")
        }
        if (answer.code != 200) throw RelayError(problem(answer.code))
        return answer.body
    }

    /** Asks the PC through its box: HTTP status and content, as at home. Corrects a wrong clock once. [line]: the open one, if there is one; the PC may take [wait] seconds. */
    suspend fun call(way: RelayWay, secret: String, method: String, path: String, body: JSONObject?, clock: Long, line: Tunnel? = null, wait: Int = 0, onClock: (Long) -> Unit): Pair<Int, JSONObject> {
        val keys = RelayKeys(way.key, secret)
        var offset = clock
        for (again in listOf(true, false)) {
            val content = JSONObject().put("v", 1).put("t", now() + offset).put("m", method).put("p", path).putOpt("b", body)
            val letter = Letter.seal(keys.up, content.toString(), Letter.ask)
            val got = Letter.open(keys.down, line?.post(letter, (wait + 22) * 1000L) ?: post(way, letter), Letter.replyTo(letter))
            val status = got.optInt("s")
            if (status == 408 && again && got.has("t")) {
                offset = got.optLong("t") - now()
                onClock(offset)
                continue // was not carried out, so it may be sent again
            }
            return status to got.obj("b")
        }
        throw RelayError("key")
    }
}

fun now() = System.currentTimeMillis() / 1000
