package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

/** How the phone reaches the PC. */
enum class Reach {
    Home, Tailscale, Cloudflare, Direct;

    val api get() = name.lowercase()
    val label get() = when (this) { Home -> t("via_home"); Direct -> t("via_direct"); else -> name }

    companion object {
        private val local = listOf(".local", ".lan", ".home", ".internal", ".home.arpa", ".fritz.box")
        fun named(api: String) = entries.firstOrNull { it.api == api }

        /** [far] = through the mailbox at Cloudflare; otherwise the address of the PC tells the way. */
        fun of(host: String, far: Boolean): Reach {
            if (far) return Cloudflare
            val h = host.lowercase().trimStart('[', '.').trimEnd(']', '.')
            if (':' in h) return if (h.startsWith("fd7a:115c:a1e0:")) Tailscale else if (Regex("^(fc|fd|fe[89ab])").containsMatchIn(h)) Home else Direct
            val parts = h.split('.')
            val n = parts.mapNotNull { p -> p.takeIf { Regex("\\d{1,3}").matches(it) }?.toInt()?.takeIf { it < 256 } }
            if (parts.size == 4 && n.size == 4) return when {
                n[0] == 100 && n[1] in 64..127 -> Tailscale
                n[0] == 10 || n[0] == 172 && n[1] in 16..31 || n[0] == 192 && n[1] == 168 || n[0] == 169 && n[1] == 254 -> Home
                else -> Direct
            }
            if (h.endsWith(".ts.net")) return Tailscale
            return if (parts.size == 1 || local.any(h::endsWith)) Home else Direct
        }
    }
}

/** One measured round trip. [ms] null = no answer; [problem] = why the mailbox did not help. */
data class PingShot(val ms: Double?, val reach: Reach? = null, val problem: String = "")

/** The round trips since the PC was opened, oldest first. The last [run] of them belong to the last press; [down] is what the PC measured. */
data class PingLog(val shots: List<PingShot> = emptyList(), val run: Int = 0, val down: Double? = null) {
    fun begin() = copy(run = 0, down = null)
    fun add(s: PingShot) = copy(shots = (shots + s).takeLast(30), run = run + 1)

    /** The average of the last press, null when the PC did not answer. */
    val result: Double? get() = if (run == 0 || shots.last().ms == null) null else mean(shots.takeLast(run))
    val best get() = shots.mapNotNull { it.ms }.minOrNull()
    val slowest get() = shots.mapNotNull { it.ms }.maxOrNull()
    val average: Double? get() = mean(shots)
    private fun mean(l: List<PingShot>) = l.mapNotNull { it.ms }.takeIf { it.isNotEmpty() }?.average()

    companion object {
        /** 1 (very quick) to 6 (very slow): the text `ping_j…` and the colour. */
        fun grade(ms: Double) = 1 + listOf(30, 100, 250, 600, 1500).count { ms >= it }
    }
}

data class PingStats(val count: Int, val best: Double?, val mean: Double?, val slowest: Double?) {
    constructor(j: JSONObject) : this(j.optInt("count"), j.num("best"), j.num("mean"), j.num("slowest"))
}

/** [down]: timed by the PC (PC → phone → PC), otherwise by the phone. */
data class PingEntry(val at: Long, val ms: Double, val down: Boolean, val reach: Reach?, val name: String)

/** What the PC wrote down, oldest first. */
data class PingHistory(val keep: Boolean, val total: Int, val up: PingStats, val down: PingStats, val entries: List<PingEntry>) {
    constructor(j: JSONObject) : this(
        j.optBoolean("keep", true), j.optInt("total"), PingStats(j.obj("up")), PingStats(j.obj("down")),
        j.list("pings").filter { it.num("t") != null && it.num("ms") != null }
            .map { PingEntry(it.optLong("t"), it.optDouble("ms"), it.text("dir") == "down", Reach.named(it.text("way")), it.text("name")) },
    )
    companion object {
        /** Start of a period in milliseconds, 0 = everything. */
        fun since(period: String, now: Long) = when (period) { "day" -> now - 86_400_000L; "week" -> now - 7 * 86_400_000L; else -> 0 }
    }
}
