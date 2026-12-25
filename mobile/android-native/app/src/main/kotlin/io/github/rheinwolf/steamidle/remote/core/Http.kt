package io.github.rheinwolf.steamidle.remote.core

import kotlinx.coroutines.suspendCancellableCoroutine
import okhttp3.Call
import okhttp3.Callback
import okhttp3.OkHttpClient
import okhttp3.Response
import java.io.File
import java.io.IOException
import java.security.cert.CertificateException
import java.security.cert.X509Certificate
import javax.net.ssl.SSLContext
import javax.net.ssl.X509TrustManager
import kotlin.coroutines.resume
import kotlin.coroutines.resumeWithException

class Answer(val code: Int, val body: ByteArray, val tag: String = "")

/** Runs the call beside the screen; cancelling the coroutine hangs up. */
suspend fun Call.answer(most: Long = 16_000_000): Answer = suspendCancellableCoroutine { go ->
    go.invokeOnCancellation { cancel() }
    enqueue(object : Callback {
        override fun onFailure(call: Call, e: IOException) { if (go.isActive) go.resumeWithException(e) }
        override fun onResponse(call: Call, response: Response) {
            val got = runCatching {
                response.use { r ->
                    if (r.body.source().request(most + 1)) throw IOException("too large")
                    Answer(r.code, r.body.bytes(), r.header("ETag").orEmpty())
                }
            }
            if (go.isActive) got.fold(go::resume, go::resumeWithException)
        }
    })
}

/** Writes the answer into a file instead of the memory. */
suspend fun Call.save(to: File, most: Long, progress: (Long) -> Unit): Unit = suspendCancellableCoroutine { go ->
    go.invokeOnCancellation { cancel() }
    enqueue(object : Callback {
        override fun onFailure(call: Call, e: IOException) { if (go.isActive) go.resumeWithException(e) }
        override fun onResponse(call: Call, response: Response) {
            val done = runCatching {
                response.use { r ->
                    if (r.code != 200) throw IOException("HTTP ${r.code}")
                    to.outputStream().use { out ->
                        val piece = ByteArray(64 * 1024); var sum = 0L; val body = r.body.byteStream()
                        while (true) {
                            val n = body.read(piece)
                            if (n < 0) break
                            sum += n
                            if (sum > most) throw IOException("too large")
                            out.write(piece, 0, n); progress(sum)
                        }
                    }
                }
            }
            if (go.isActive) done.fold(go::resume, go::resumeWithException)
        }
    })
}

/**
 * The PC signs its certificate itself, so no authority can vouch for it. What counts is the fingerprint from the QR code:
 * exactly this certificate or none. [wanted] null = only look which one it is, before pairing or for a renewal with proof.
 */
class Pin(private val wanted: String?) : X509TrustManager {
    @Volatile var seen = ""; private set

    override fun checkServerTrusted(chain: Array<X509Certificate>, authType: String) {
        seen = sha256(chain[0].encoded).hex()
        if (wanted != null && !seen.equals(wanted, ignoreCase = true)) throw CertificateException("not the paired PC")
    }
    override fun checkClientTrusted(chain: Array<X509Certificate>, authType: String) = throw CertificateException()
    override fun getAcceptedIssuers(): Array<X509Certificate> = emptyArray()

    fun guard(client: OkHttpClient.Builder) = client.apply {
        val tls = SSLContext.getInstance("TLS").apply { init(null, arrayOf(this@Pin), null) }
        sslSocketFactory(tls.socketFactory, this@Pin)
        hostnameVerifier { _, _ -> true } // the PC's address changes, its certificate is the name
    }
}
