package io.github.rheinwolf.steamidle.remote.core

import androidx.core.net.toUri
import org.json.JSONObject

/** One paired PC, as it lies in the phone's safe. */
data class Pc(
    val id: String, val host: String, val port: Int = Pairing.PORT, val token: String = "", val name: String = host,
    val app: String = "", val os: String = "", val version: String = "", val notify: Boolean = true,
    /** SHA-256 of the PC's certificate (hex), '' = plain HTTP. */
    val fp: String = "",
    /** Checks a renewed certificate and makes the one-time codes. */
    val secret: String = "",
    /** Tell me when the PC was there and then stays away for [offlineMinutes]. */
    val offlineAlarm: Boolean = true, val offlineMinutes: Int = 30,
    /** The way to this PC on the road, learned from it at home. */
    val relay: RelayWay? = null,
    /** This phone's own secret for this PC; the [Store] makes it. The PC gets it once and gives the number [phone] for it (v4.9.5). */
    val key: String = "", val phone: String = "",
    /** The PC said that this phone was signed off: nobody asks it any more until it is paired again. */
    val gone: Boolean = false,
    /** What the PC said about [relay] when it was fetched; when that changes, it is fetched again. */
    val road: String = "",
    /** How this phone introduced itself there ([Api.line]); when that changes, it does so again. */
    val told: String = "",
) {
    /** Only exists in the app, see [Demo]. */
    val demo get() = host == Demo.HOST
    /** Where it is, for the user. */
    val address get() = if (demo) t("ios_demo_banner") else "$host:$port"
    /** The user wants to hear of it, and it would answer. */
    val watched get() = notify && !gone
    /** The PC tells this phone from the others. */
    val own get() = phone.isNotEmpty()
    /** Signs the calls and seals the letters: the phone's own secret, or the shared one from the pairing. */
    val sign get() = if (own) key else secret
    val encrypted get() = fp.isNotEmpty()
    val base get() = "${if (encrypted) "https" else "http"}://${if (':' in host) "[$host]" else host}:$port"
    val program get() = if (app.isEmpty() && os.isEmpty()) "" else t("app_desktop") + if (os.isEmpty()) "" else " ($os)"

    fun json(): JSONObject = JSONObject()
        .put("id", id).put("host", host).put("port", port).put("token", token).put("name", name).put("app", app).put("os", os)
        .put("version", version).put("notify", notify).put("fp", fp).put("secret", secret)
        .put("offlineAlarm", offlineAlarm).put("offlineMinutes", offlineMinutes).putOpt("relay", relay?.json())
        .put("key", key).put("phone", phone).put("gone", gone).put("road", road).put("told", told)

    companion object {
        fun of(j: JSONObject) = Pc(
            j.text("id"), j.text("host"), j.optInt("port", Pairing.PORT), j.text("token"), j.text("name").ifEmpty { j.text("host") },
            j.text("app"), j.text("os"), j.text("version"), j.optBoolean("notify", true), j.text("fp"), j.text("secret"),
            j.optBoolean("offlineAlarm", true), j.optInt("offlineMinutes", 30).coerceIn(15, 24 * 60), RelayWay.of(j.optJSONObject("relay")),
            j.text("key"), j.text("phone"), j.optBoolean("gone"), j.text("road"), j.text("told"),
        )
    }
}

/** What a QR code or the typed fields say. [https] null = only an address was typed. [invite]: pair through the mailbox (v5.1.0). */
data class PairTarget(
    val host: String, val port: Int, val token: String, val https: Boolean? = null, val fp: String = "", val secret: String = "", val invite: RelayWay? = null,
) {
    fun pc() = Pc("", host, port, token, fp = fp, secret = secret)
}

object Pairing {
    const val PORT = 8765

    /** "abcd-efgh " -> "ABCDEFGH" */
    fun code(raw: String) = raw.uppercase().filter { it in 'A'..'Z' || it in '0'..'9' }

    /**
     * `https://<ip>:<port>/?t=<code>&fp=<fingerprint>&s=<secret>`, or `host:port` with the [code] typed beside it.
     * `https://<mailbox>/#a=<access>&i=<key>` is an invitation, which works from anywhere.
     */
    fun parse(text: String, code: String = ""): PairTarget? {
        val raw = text.trim()
        if (raw.isEmpty()) return null
        val named = "://" in raw
        val uri = (if (named) raw else "http://$raw").toUri()
        val host = uri.host?.removeSurrounding("[", "]").orEmpty()
        if (uri.scheme?.lowercase() !in setOf("http", "https") || host.isEmpty()) return null
        fun query(key: String) = runCatching { uri.getQueryParameter(key) }.getOrNull().orEmpty()
        val hidden = uri.encodedFragment.orEmpty().split('&').associate { it.substringBefore('=') to it.substringAfter('=', "") }
        if (named && "i" in hidden) {
            val box = JSONObject().put("url", "${uri.scheme}://${uri.encodedAuthority}").put("access", hidden["a"]).put("key", hidden["i"])
            return RelayWay.of(box)?.let { PairTarget(host, uri.port, "", https = true, invite = it) }
        }
        val token = code(query("t").ifEmpty { code })
        if (token.isEmpty()) return null
        val fp = fingerprint(query("fp"))
        val https = if (fp.isNotEmpty()) true else if (named) uri.scheme.equals("https", true) else null
        return PairTarget(host, uri.port.takeIf { it in 1..65535 } ?: PORT, token, https, fp, query("s").trim())
    }

    fun fingerprint(b64: String): String = B64.decode(b64.trim())?.takeIf { it.size == 32 }?.hex().orEmpty()

    /** `AB12 CD34 …`, grouped as the PC shows it. */
    fun pretty(fp: String, groups: Int = 8) = fp.uppercase().take(groups * 4).chunked(4).joinToString(" ")
}
