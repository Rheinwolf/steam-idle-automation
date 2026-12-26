package io.github.rheinwolf.steamidle.remote.core

import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import okhttp3.OkHttpClient
import okhttp3.Request
import org.json.JSONArray
import org.json.JSONObject
import java.io.IOException
import java.net.InetAddress
import java.net.NetworkInterface
import java.util.concurrent.TimeUnit

/** One address of a device. [kind]: the text `net_ip_…`, [net]: the name of the adapter. */
data class Address(val ip: String, val kind: String, val net: String = "")

/** The address the internet sees, and the [country] (two letters) it belongs to. */
data class PublicAddress(val ip: String, val country: String)

/** Which addresses this phone has (v5.2.3). The same rules as `own_addresses.py` of the PC program and the iPhone app. */
object Addresses {
    private const val TRACE = "https://www.cloudflare.com/cdn-cgi/trace" // says from which address one came, nothing else
    private val order = listOf("wifi", "lan", "home", "mobile", "vpn", "tailscale", "other")
    private val http by lazy { OkHttpClient.Builder().callTimeout(6, TimeUnit.SECONDS).build() }

    /** What stands behind an adapter. A VPN of Tailscale only shows by its address; mobile networks use the same range. */
    fun kind(name: String, ip: String = ""): String {
        val n = name.lowercase()
        fun starts(vararg with: String) = with.any(n::startsWith)
        return when {
            starts("rmnet", "ccmni", "pdp", "wwan", "seth") -> "mobile"
            starts("wlan", "swlan", "wl", "ap") -> "wifi"
            starts("tun", "tap", "ppp", "wg", "ipsec", "utun") -> if (carrier(ip) || ip.startsWith("fd7a:115c:a1e0:")) "tailscale" else "vpn"
            starts("eth", "en") -> "lan"
            else -> "other"
        }
    }

    private fun carrier(ip: String) = ip.split('.').mapNotNull { it.toIntOrNull() }.let { it.size == 4 && it[0] == 100 && it[1] in 64..127 }

    /**
     * One address for each adapter, IPv4 where there is a real one; 192.0.0.x only stands in for it. A phone keeps more
     * lines to its mobile network and hidden tunnels for calls over Wi-Fi: only the one for the internet counts.
     */
    fun tidy(found: List<Address>): List<Address> {
        val nets = found.groupBy { it.net }.filter { (name, rows) -> !name.startsWith("ipsec") || rows.any { '.' in it.ip } }
        val line = nets.filterValues { it[0].kind == "mobile" }.minWithOrNull(compareBy({ (_, rows) -> rows.none { '.' in it.ip } }, { it.key }))?.key
        return nets.filter { (name, rows) -> rows[0].kind != "mobile" || name == line }.values.flatMap { rows ->
            val (six, four) = rows.partition { ':' in it.ip }
            four.filter { !it.ip.startsWith("192.0.0.") }.ifEmpty { six.take(1) }.ifEmpty { four }
        }.sortedWith(compareBy({ order.indexOf(it.kind) }, { it.net })).take(12)
    }

    private fun useful(a: InetAddress) = !(a.isLoopbackAddress || a.isLinkLocalAddress || a.isAnyLocalAddress || a.isMulticastAddress)

    suspend fun mine(): List<Address> = withContext(Dispatchers.IO) {
        try {
            tidy(NetworkInterface.getNetworkInterfaces()?.toList().orEmpty().filter { it.isUp }.flatMap { net ->
                val name = net.name.removePrefix("v4-") // Android's own IPv4 beside a network that only has IPv6
                net.inetAddresses.toList().filter(::useful).map { a -> a.hostAddress.orEmpty().substringBefore('%').let { Address(it, kind(name, it), name) } }
            })
        } catch (_: IOException) { emptyList() } catch (_: NullPointerException) { emptyList() } // some phones throw this one from inside
    }

    fun trace(text: String): PublicAddress? {
        val said = text.lines().associate { it.substringBefore('=') to it.substringAfter('=', "").trim() }
        val ip = said["ip"]?.takeIf { it.length in 3..45 && Regex("[0-9a-fA-F.:]+").matches(it) } ?: return null
        return PublicAddress(ip, said["loc"]?.takeIf { Regex("[A-Z]{2}").matches(it) && it != "XX" }.orEmpty())
    }

    suspend fun public(): PublicAddress? = try {
        http.newCall(Request.Builder().url(TRACE).build()).answer(20_000).takeIf { it.code == 200 }?.let { trace(String(it.body)) }
    } catch (_: IOException) { null }

    /** What the PC is told; without an address it forgets this phone's. */
    fun letter(mine: List<Address>, public: PublicAddress?): JSONObject = JSONObject().put("do", "addresses")
        .put("addresses", JSONArray(mine.map { JSONObject().put("ip", it.ip).put("kind", it.kind) }))
        .put("public", public?.ip.orEmpty()).put("country", public?.country.orEmpty())
}

/** One time without internet. [verdict]: what Steam knew afterwards, the text `net_res_…`, or "" when it was too short to look. */
data class Outage(val start: Long, val end: Long, val seconds: Long, val verdict: String)

/** What the PC says about its internet: its addresses and when the line was gone, newest first. */
data class NetBook(
    val name: String, val addresses: List<Address>, val asks: Boolean, val public: PublicAddress?,
    val keep: Boolean, val total: Int, val seconds: Long, val longest: Long, val outages: List<Outage>,
) {
    constructor(j: JSONObject) : this(j.obj("pc"), j.obj("history"))
    private constructor(pc: JSONObject, h: JSONObject) : this(
        pc.text("name"), pc.list("addresses").map { Address(it.text("ip"), it.text("kind"), it.text("net")) }.filter { it.ip.isNotEmpty() },
        pc.optBoolean("public_on", true), pc.optJSONObject("public")?.let { PublicAddress(it.text("ip"), it.text("country")) }?.takeIf { it.ip.isNotEmpty() },
        h.optBoolean("keep", true), h.optInt("total"), h.optLong("seconds"), h.optLong("longest"),
        h.list("outages").map { Outage(it.optLong("start"), it.optLong("end"), it.optLong("seconds"), it.text("verdict").takeIf { v -> v in results }.orEmpty()) },
    )
    companion object { private val results = setOf("good", "partly", "unsure", "checking") }
}
