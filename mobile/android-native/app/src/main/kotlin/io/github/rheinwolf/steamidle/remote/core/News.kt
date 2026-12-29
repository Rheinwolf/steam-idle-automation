package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONObject

const val NEWS_PAGE = 40

/** What the list of the news shows; [appid] 0 = all games. iPhone: `News.swift`. */
data class NewsAsk(val appid: Int = 0, val view: String = "all", val unread: Boolean = false, val stars: Boolean = false, val words: String = "")

/** One post about a game of the PC (v3.2.4). [kind]: `patch`, `news` or `press`. */
data class NewsPost(
    val appid: Int, val game: String, val id: String, val title: String, val date: Long, val kind: String, val source: String,
    val text: String, val url: String, val read: Boolean, val star: Boolean,
) {
    constructor(j: JSONObject) : this(
        j.optInt("appid"), j.text("game"), j.text("id"), j.text("title"), j.optLong("date"), j.text("kind").ifEmpty { "news" }, j.text("source"),
        j.text("text"), j.text("url").takeIf { it.startsWith("https://") }.orEmpty(), j.optBoolean("read"), j.optBoolean("star"),
    )
}

/** The posts that were loaded so far, and how far the PC is with asking Steam. */
data class NewsPage(
    val items: List<NewsPost>, val total: Int, val unread: Int, val press: Boolean, val games: Int, val read: Int, val running: Boolean,
    val done: Int, val all: Int, val error: String, val star: Boolean,
) {
    constructor(j: JSONObject) : this(
        j.list("items").map(::NewsPost), j.optInt("total"), j.optInt("unread"), j.optBoolean("press"), j.optInt("games"), j.optInt("read"), j.optBoolean("running"),
        j.optInt("done"), j.optInt("all"), j.text("error"), j.optBoolean("star"),
    )

    /** This is the next piece of [first]. A new post on the PC moves the pieces, so nothing may come twice. */
    fun after(first: NewsPage?) = copy(items = (first?.items.orEmpty() + items).distinctBy { it.id })

    /** The same list once more, [first] is what the phone had: what was loaded behind this piece stays, else reading further down would jump back. */
    fun again(first: NewsPage?, ask: NewsAsk): NewsPage {
        val old = first?.items.orEmpty(); val end = old.indexOfLast { it.id == items.lastOrNull()?.id }
        return copy(items = (items + old.drop(if (end < 0) items.size else end + 1).filter { !ask.unread || !it.read }).distinctBy { it.id }.take(total))
    }

    fun marked(id: String, on: Boolean): NewsPage {
        val p = items.firstOrNull { it.id == id } ?: return this
        if (p.read == on) return this
        return copy(items = items.map { if (it.id == id) it.copy(read = on) else it }, unread = (unread + if (on) -1 else 1).coerceAtLeast(0))
    }

    fun starred(appid: Int, on: Boolean) = copy(items = items.map { if (it.appid == appid) it.copy(star = on) else it })

    /** What stands below the list: the round that runs, a problem, or how many games the PC has asked for so far. */
    val line get() = if (running) t("nw_reading", (done + 1).coerceAtMost(all), all) else if (error in setOf("net", "busy", "changed")) t("nw_err_$error") else if (read < games) t("nw_progress", read, games) else ""
}

/** One whole post. The blocks are plain text; nothing in them is ever run or loaded. */
class NewsText(j: JSONObject) {
    data class Block(val kind: String, val text: String)
    val post = NewsPost(j)
    val blocks = j.optJSONArray("blocks")?.let { a -> (0 until a.length()).mapNotNull { i -> a.optJSONArray(i)?.let { Block(it.optString(0), it.optString(1)) } } }.orEmpty().filter { it.text.isNotBlank() }
    val cut = j.optBoolean("cut")
    val opens = j.optBoolean("open_reads", true)
}
