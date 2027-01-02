package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

// Missing trading cards, `/api/v1/buy` (PC v3.2.7+). The PC reads badges and prices and makes the addresses of Steam's pages.
// Nobody but the person buys: the phone only opens the page, the button on it stands at Steam.

/** How many sets and cards, and about how much; null = not every price is known. */
data class BuySum(val sets: Int, val pieces: Int?, val cents: Int?) {
    constructor(j: JSONObject) : this(j.optInt("sets"), j.whole("pieces"), j.whole("cost"))
}

/**
 * How far the PC is with the prices of the whole list, which it reads bit by bit in the background (PC v3.9.8+). [state]: off, never, run, wait, held,
 * rest or done; [why] it waits: busy, offline, limit, login or failed. [left] in minutes, [until] when it goes on, 0 = unknown.
 */
data class BuyRound(val state: String, val why: String, val done: Int, val total: Int, val failed: Int, val left: Int, val until: Long) {
    constructor(j: JSONObject) : this(j.text("state"), j.text("why"), j.optInt("done"), j.optInt("total"), j.optInt("failed"), j.optInt("left"), j.optLong("until"))
    /** It goes on by itself. */
    val alive get() = state == "run" || state == "wait"
    /** Sets that were not asked for yet. */
    val open get() = maxOf(0, total - done - failed)
}

/** One set. [at]: when its price was read, 0 = unknown. [failed]: Steam gave no usable answer. [need] cards are missing up to level [target], null = unknown. [nowhere]: that many of them nobody sells. [take]: part of the PC's suggestion. [xp]: what its badges bring (PC v4.0.1+). */
data class BuySet(
    val key: String, val appid: Int, val name: String, val foil: Boolean, val level: Int, val target: Int, val have: Int, val total: Int, val hours: Double?,
    val need: Int?, val cents: Int?, val nowhere: Int, val current: Boolean, val opened: Long, val take: Boolean, val at: Long, val failed: Boolean, val xp: Int,
) {
    constructor(j: JSONObject) : this(
        j.text("key"), j.optInt("appid"), j.text("name"), j.optBoolean("foil"), j.optInt("level"), j.optInt("target"), j.optInt("have"), j.optInt("total"), j.num("hours"),
        j.whole("need"), j.whole("cost"), j.optInt("nowhere"), j.optBoolean("current"), j.optLong("opened"), j.optBoolean("take"), j.optLong("at"), j.optBoolean("failed"), j.optInt("xp"),
    )
}

/**
 * What the whole list brings (PC v4.0.1+). [cents] counts only what is known: [open] sets have no price yet. [short]: sets with a card nobody sells. [made]: complete already.
 * [cards] of [games] games still drop for nothing, and with luck they complete [full] sets.
 */
data class BuyGain(
    val sets: Int, val xp: Int, val cents: Int, val open: Int, val short: Int, val made: Int, val madeXp: Int, val cards: Int, val games: Int, val full: Int, val fullXp: Int,
) {
    constructor(j: JSONObject) : this(
        j.optInt("sets"), j.optInt("xp"), j.optInt("cost"), j.optInt("open"), j.optInt("short"), j.optInt("made"), j.optInt("made_xp"), j.optInt("cards"), j.optInt("games"), j.optInt("full"), j.optInt("full_xp"),
    )
}

/** The way to the [next] Steam level (PC v4.0.1+): [left] XP or [badges] badges, their cards for [cents], null = not every price is known. [reaches]: the level after the whole list. */
data class BuySteam(val level: Int, val xp: Int, val next: Int, val left: Int, val badges: Int, val cents: Int?, val reaches: Int) {
    constructor(j: JSONObject) : this(j.optInt("level"), j.optInt("xp"), j.optInt("next"), j.optInt("left"), j.optInt("badges"), j.whole("cost"), j.optInt("reaches"))
}

data class BuyCard(val name: String, val owned: Int, val need: Int, val cents: Int?, val gone: Boolean) {
    constructor(j: JSONObject) : this(j.text("name"), j.optInt("owned"), j.optInt("need"), j.whole("cost"), j.optBoolean("gone"))
}

/** One answer: how far the PC is, its suggestion, and a part of the list or the cards of one set. [job]: "", load or prices. [at] 0 = never read. */
class BuyList(j: JSONObject) {
    val job = j.text("job"); val done = j.optInt("done"); val total = j.optInt("total"); val wait = j.optInt("wait")
    val error = j.text("error").let { if (it.isEmpty() || it in errors) it else "unknown" }
    val at = j.optLong("at"); val currency = j.text("currency").ifEmpty { "EUR" }
    val sets = j.optInt("sets"); val library = j.optBoolean("library", true); val suggest = BuySum(j.obj("suggest"))
    val rows = j.optInt("rows"); val items = j.list("items").map(::BuySet)
    val set = j.optJSONObject("set")?.let(::BuySet); val cards = j.list("cards").map(::BuyCard)
    val round = BuyRound(j.obj("round"))
    /** What the numbers are for and how the list is sorted, "" = an older PC, which knows only one way. */
    val goal = j.text("goal"); val order = j.text("order")
    val gain = j.optJSONObject("gain")?.let(::BuyGain); val steam = j.optJSONObject("steam")?.let(::BuySteam)
    val busy get() = job.isNotEmpty()

    /** The keys of every set there is, null while [seen] is only a part of them. A set that is complete leaves the list, and nobody could take its tick away any more. */
    fun whole(words: String, seen: List<BuySet>): List<String>? = if (busy || error.isNotEmpty() || at == 0L || words.isNotBlank() || seen.size < rows) null else seen.map { it.key }

    companion object {
        /** set: what the next badge of a set lacks; level: everything up to the badge level of the options. */
        val GOALS = listOf("set", "level")
        val ORDERS = listOf("fewest", "cheap", "played", "name")
        private val errors = setOf("login", "limit", "offline", "refused", "unknown", "changed")
    }
}

/** One of Steam's pages with the right numbers filled in. */
data class BuySheet(val url: String, val pieces: Int, val cents: Int, val keys: List<String>)

/** What the PC put together. Not [ready]: the prices of the sets in [missing] have to be asked first. */
class BuyBasket(j: JSONObject) {
    val ready = j.optBoolean("ready"); val currency = j.text("currency").ifEmpty { "EUR" }
    val missing = j.optJSONArray("missing")?.let { a -> List(a.length()) { a.optString(it) } }.orEmpty()
    /** Only Steam's own page for buying several items, and never any other address. */
    val pages = j.list("pages").map { p -> BuySheet(p.text("url"), p.optInt("pieces"), p.optInt("cost"), p.optJSONArray("keys")?.let { a -> List(a.length()) { a.optString(it) } }.orEmpty()) }
        .filter { it.url.startsWith(STEAM) }
    val pieces get() = pages.sumOf { it.pieces }
    val cents get() = pages.sumOf { it.cents }
    val sets get() = pages.flatMap { it.keys }.distinct().size

    /** The sets that are through once page [at] is open. One that goes on over the next page is not. */
    fun through(at: Int): List<String> { val later = pages.drop(at + 1).flatMap { it.keys }; return pages.getOrNull(at)?.keys.orEmpty().filter { it !in later } }

    companion object { const val STEAM = "https://steamcommunity.com/market/multibuy?" }
}

private fun JSONObject.whole(key: String): Int? = if (isNull(key)) null else optInt(key)
