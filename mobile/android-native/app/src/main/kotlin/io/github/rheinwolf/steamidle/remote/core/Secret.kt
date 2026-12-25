package io.github.rheinwolf.steamidle.remote.core

import java.nio.ByteBuffer
import java.security.MessageDigest
import java.security.SecureRandom
import javax.crypto.Mac
import javax.crypto.spec.SecretKeySpec

// What the phone works out from the secret of its pairing. The PC does the same in remote_tls.py and remote_server.py.

const val API_VERSION = 1

fun sha256(data: ByteArray): ByteArray = MessageDigest.getInstance("SHA-256").digest(data)
/** The checksum of something too big for the memory, as text. */
fun sha256(data: java.io.InputStream): String = MessageDigest.getInstance("SHA-256").let { sum ->
    val piece = ByteArray(64 * 1024)
    while (true) { val n = data.read(piece); if (n < 0) break; sum.update(piece, 0, n) }
    sum.digest().hex()
}
fun hmac(key: ByteArray, data: ByteArray): ByteArray = Mac.getInstance("HmacSHA256").run { init(SecretKeySpec(key, algorithm)); doFinal(data) }
fun ByteArray.hex(): String = joinToString("") { "%02x".format(java.util.Locale.ROOT, it) }
fun ByteArray.b64(): String = B64.encode(this)
fun random(bytes: Int): ByteArray = ByteArray(bytes).also { SecureRandom().nextBytes(it) }

/** base64url without the padding; android.util.Base64 because java.util.Base64 needs Android 8. */
object B64 {
    private const val FLAGS = android.util.Base64.URL_SAFE or android.util.Base64.NO_WRAP or android.util.Base64.NO_PADDING
    fun encode(b: ByteArray): String = android.util.Base64.encodeToString(b, FLAGS)
    fun decode(s: String): ByteArray? = runCatching { android.util.Base64.decode(s, FLAGS) }.getOrNull()
}

object Secret {
    /** Proves that a new certificate comes from the PC the phone paired with. */
    fun certProof(secret: String, fp: String) = hmac(secret.toByteArray(), "sia-cert-v1|${fp.lowercase()}".toByteArray()).hex()

    /** One-time code (RFC 6238, SHA-256, 30 seconds, 8 digits). */
    fun otp(secret: String, atSeconds: Long): String {
        val mac = hmac(secret.toByteArray(), ByteBuffer.allocate(8).putLong(atSeconds / 30).array())
        val value = ByteBuffer.wrap(mac, mac.last().toInt() and 15, 4).int and 0x7fffffff
        return (value % 100_000_000).toString().padStart(8, '0')
    }

    /** By this the phone finds its PC again at a new address. */
    fun pcId(secret: String) = hmac(secret.toByteArray(), "sia-pc-id-v1".toByteArray()).hex().take(16)
}
