package io.github.rheinwolf.steamidle.remote.core

import android.os.Build
import io.github.rheinwolf.steamidle.remote.BuildConfig
import kotlinx.coroutines.delay
import org.json.JSONArray
import org.json.JSONObject
import java.text.SimpleDateFormat
import java.util.Date
import java.util.GregorianCalendar
import java.util.Locale
import kotlin.math.ceil
import kotlin.math.floor
import kotlin.math.round

private fun j(vararg all: Pair<String, Any?>) = JSONObject().apply { for ((k, v) in all) put(k, plain(v)) }
private fun plain(v: Any?): Any = when (v) { null -> JSONObject.NULL; is Collection<*> -> JSONArray(v.map(::plain)); else -> v }
private fun Boolean.n(yes: Int) = if (this) yes else 0

/**
 * The demo: a PC that only exists inside the app. It answers the same questions as a real PC (docs/REMOTE_API.md) with
 * invented games, so everybody, Google's reviewers too, can try every page without the PC program. It is openly offered
 * on the first page and in the settings, and a banner says "Demo". Nothing leaves the phone.
 * iPhone: `mobile/ios-native/SIARemote/Core/Demo.swift`; a new question has to be answered in both.
 */
class Demo(private val clock: () -> Long = System::currentTimeMillis) {
    companion object {
        const val ID = "demo"
        /** ".invalid" can never be a real address (RFC 2606): even a mistake could not reach anybody. */
        const val HOST = "demo.invalid"
        /** The invented games start here; real Steam AppIDs end far below. Steam is never asked for their pictures. */
        private const val FIRST = 900_000_001
        fun isDemo(appid: Int) = appid >= FIRST
        val one by lazy { Demo() }

        fun pc() = Pc(
            ID, HOST, 1, "DEMO", t("ios_demo_pc"), app = "python", os = "Windows 11", version = BuildConfig.VERSION_NAME, notify = false, offlineAlarm = false,
            phone = "me", // the messenger only talks to phones the PC knows by name
        )

        /** Invented addresses: 203.0.113.x belongs to nobody (RFC 5737). */
        val addresses = listOf(Address("192.168.178.31", "wifi", "wlan0"))
        val public = PublicAddress("203.0.113.20", "DE")

        private const val BLOCK = 45 // MB for each started game
        private const val SALE = 340 // pieces of the invented sale
        private const val GOAL = 26.0
        private const val COMING = 3        // free packages that are still to come
        private const val SPEED = 88_000_000L
    }

    private class Row(val appid: Int, val name: String, var hours: Double, val ach: Int, val total: Int, var picked: Boolean = true, var hidden: Boolean = false) { val done get() = hours >= GOAL }

    /** Name, hours, unlocked achievements and all achievements (-1 = the game has none). */
    private val rows = listOf(
        Row(FIRST, "Potato Farmer 2077", 11.2, 12, 40), Row(FIRST + 1, "Dungeons & Deadlines", 24.6, 31, 50), Row(FIRST + 2, "Goat Accountant", 3.4, 4, 25),
        Row(FIRST + 3, "Submarine Barista", 17.9, 9, 30), Row(FIRST + 4, "Lost in Laundry", 8.0, 0, 12), Row(FIRST + 5, "Space Snail Racing", 1.5, 2, 60),
        Row(FIRST + 6, "Medieval Tax Office", GOAL, 45, 45), Row(FIRST + 7, "Zen Traffic Jam", GOAL, 18, 20), Row(FIRST + 8, "Ghosts Need Naps", 0.0, 0, -1),
        Row(FIRST + 9, "Castle of Cables", 5.7, 7, 35), Row(FIRST + 10, "The Last Spreadsheet", 13.1, 20, 100), Row(FIRST + 11, "Penguin Parking", 0.4, 1, 15),
    )
    private var playtimeOn = true
    private var achievementsOn = false
    private var freeOn = false
    private var slots = 4
    private var last = clock()
    private val began = clock() / 1000
    private var boomKey: Pair<String, Long>? = null
    private var boomSince = 0L
    private var saleDone = 41
    private var saleHeld = false
    private var salePause = 10.0
    private var saleAt = clock()
    private val now get() = clock() / 1000

    /** Answers like the PC, which may take up to [wait] seconds until there is something new. An unknown address gets the same "not found" an older PC would send. */
    suspend fun answer(method: String, path: String, query: Map<String, String> = emptyMap(), body: JSONObject? = null, wait: Int = 0): JSONObject {
        var got = once(method, path, query, body)
        repeat(wait * 4) {
            if (got.optJSONArray(if (path == "log") "lines" else "events")?.length() != 0) return got
            delay(250)
            got = once(method, path, query, body)
        }
        return got.also { if (wait > 0) it.put("wait", wait) }
    }

    /** As text and back, like over a real line: nobody outside holds a piece of the demo. */
    @Synchronized private fun once(method: String, path: String, query: Map<String, String>, body: JSONObject?) = JSONObject(reply(method, path, query, body).toString())

    private fun reply(method: String, path: String, query: Map<String, String>, body: JSONObject?): JSONObject {
        advance()
        val post = method == "POST"; val b = body ?: JSONObject()
        fun q(name: String) = query[name].orEmpty()
        fun n(name: String, other: Int = 0) = q(name).toIntOrNull() ?: other
        return when (path) {
            "ping" -> j("ok" to true, "app" to "python", "version" to BuildConfig.VERSION_NAME, "api" to 1, "name" to t("ios_demo_pc"), "tls" to true, "capabilities" to can)
            "status" -> status()
            "phones" -> if (post) managed(b) else j("ok" to true, "phones" to phones, "invite" to invitation)
            "games" -> games(q("list"), q("filter"), q("q"), n("offset"), n("limit", 50))
            "log" -> log(n("n", 150), q("after").toIntOrNull())
            "details" -> details()
            "game" -> game(n("appid"))
            "review" -> review(n("year"))
            "news" -> if (post) marked(b) else if (q("id").isNotEmpty()) wholePost(q("id")) else posts(n("appid"), q("view"), q("q"), q("unread") == "1", q("stars") == "1", n("offset"), n("limit", 40))
            "achievements" -> achievements(n("appid"))
            "friends" -> friends(query)
            "friend_ach" -> friendAch(query)
            "night" -> night(query)
            "paid" -> paid(query)
            "wishes" -> wishes(query)
            "saves" -> saves(query)
            "shots" -> shots(query)
            "room" -> room(query)
            "diary" -> diary(query)
            "trophies" -> trophies(query)
            "pile" -> pile(query)
            "downloads" -> downloads(query)
            "gone" -> gone(query)
            "addons" -> addons(query)
            "launch" -> launch(query)
            "players" -> players(query)
            "ladder" -> j("ok" to true, "at" to 0, "area" to "", "areas" to emptyList<String>(), "names" to 0, "missing" to 0, "total" to 0, "offset" to 0, "items" to emptyList<JSONObject>())      // no ladder in the demo
            "cloud" -> cloud(query)
            "jotter" -> jotter(query)
            "shops" -> otherShops(query)
            "companions" -> companions()
            "mods" -> mods(query)
            "steamcheck" -> steamCheck()
            "level" -> level(n("goal"), n("offset"), n("limit", 50))
            "buy" -> if (post) order(b) else shop(q("key"), q("q"), n("offset"), n("limit", 50), q("goal"), q("order"))
            "voice" -> voice(q("q"))
            "events" -> j("ok" to true, "seq" to news.size, "events" to news.drop(n("since").coerceIn(0, news.size)))
            "pings" -> if (post) timed(b) else history(q("since").toLongOrNull() ?: 0)
            "net" -> if (post) j("ok" to true) else net(n("limit", 100))
            "chat/people", "chat/hello", "chat/box", "chat/send", "chat/got" -> office.answer(path.removePrefix("chat/"), b, phones)
            "action" -> if (post) act(b.text("action"), b) else missing()
            else -> missing()
        }
    }

    private val reachedAt = clock() / 1000 - 7200 // the same all the time, else the party would never be over
    private fun missing(): Nothing = throw Refused(404, "not found")
    private val can = listOf("details", "review", "news", "pings", "net", "phones", "chat", "events_wait", "boom", "cards", "voice", "friends", "friend_ach", "night", "paid", "wishes", "saves", "shots", "room", "diary", "trophies", "pile", "downloads", "gone", "addons", "launch", "players", "cloud", "jotter", "shops", "companions", "mods", "level", "steamcheck", "buy", "sale") + listOf(
        "playtime_start", "playtime_stop", "achievements_start", "achievements_stop", "free_start", "free_stop", "set_playtime_slots", "library_reload", "game_toggle", "game_hide", "game_unhide", "stop_all",
        "notify_test", "boom_arm", "boom_start", "boom_cancel", "boom_stop", "boom_seen", "cards_start", "cards_stop", "cards_load", "inv_show", "inv_hide", "perfect_look", "perfect_again", "perfect_mute", "friends_load", "friends_stop", "friend_ach_load", "friend_ach_stop", "night_load", "night_stop", "night_save", "night_forget", "paid_look", "wish_look", "wish_set", "saves_look", "saves_all", "saves_one", "shots_look", "shots_save", "room_look", "room_keep", "diary_look", "trophy_look", "trophy_stop", "pile_look", "pile_mark", "down_look", "down_way", "gone_look", "gone_stop", "addon_look", "addon_stop", "launch_look", "players_look", "players_stop", "cloud_look", "cloud_save", "cloud_stop", "jot_set", "shops_look", "shops_stop", "comp_set", "mods_look", "mods_save", "mods_stop", "level_look", "level_prices", "level_stop", "check_look", "check_stop",
        "sale_hold", "sale_go_on", "sale_stop", "sale_pace",
    ).map { "action:$it" }

    // ---- the games ----
    /** The demo clock: one real second counts as one minute, so that something moves on the screen. */
    private fun advance() {
        val t = clock(); val hours = ((t - last) / 60_000.0).coerceIn(0.0, 1.0)
        load(t - last)
        last = t
        running().forEach { it.hours = minOf(GOAL, it.hours + hours) }
    }

    private fun running() = if (playtimeOn && cardsAt == 0L && wayAt == 0L) rows.filter { it.picked && !it.done }.take(slots) else emptyList()

    private fun json(r: Row, on: List<Row>) = j(
        "appid" to r.appid, "name" to r.name, "mode" to "playtime", "state" to if (r.done) "done" else if (r in on) "running" else "queued", "hours" to round(r.hours * 10) / 10,
        "target_hours" to GOAL, "progress" to r.hours / GOAL, "ach_unlocked" to r.ach, "ach_total" to r.total,
    )

    private fun status(): JSONObject {
        val on = running(); val done = rows.count { it.done }; val ach = rows.filter { it.total > 0 }
        return j(
            "ok" to true, "api" to 1, "app" to "Desktop app (Windows 11)", "os" to "Windows 11", "version" to BuildConfig.VERSION_NAME, "host" to t("ios_demo_pc"), "time" to now,
            "library" to j("total" to rows.size, "loading" to false, "source" to "Demo"),
            "playtime" to j(
                "running" to playtimeOn, "standby" to false, "paused" to if (cardsAt > 0) "cards" else if (wayAt > 0) "downloads" else "", "slots" to slots, "active" to on.size, "open" to rows.size - done, "done" to done, "total" to rows.size,
                "progress" to done.toDouble() / rows.size, "eta" to "${ceil(rows.sumOf { GOAL - it.hours } / slots).toInt()} h", "eta_sub" to "",
                "eta_all" to if (freeOn) "~${ceil((rows.sumOf { GOAL - it.hours } + COMING * GOAL) / slots).toInt()} h" else "", "eta_all_sub" to "", "coming" to if (freeOn) COMING else 0, "progress_all" to if (freeOn) done.toDouble() / (rows.size + COMING) else 0.0,
            ),
            "achievements" to j(
                "running" to achievementsOn, "standby" to false, "paused" to if (cardsAt > 0) "cards" else if (wayAt > 0) "downloads" else "", "slots" to 4, "active" to achievementsOn.n(2), "open_games" to ach.count { it.ach < it.total },
                "unlocked" to ach.sumOf { it.ach }, "total" to ach.sumOf { it.total }, "eta" to "–", "eta_sub" to "",
            ),
            "free" to j("running" to freeOn, "available" to true, "waiting" to COMING, "claimed" to 5, "skipped" to 1, "total" to 9, "claimed_session" to 0, "pause_reason" to ""),
            "active" to on.filter { !it.hidden }.map { json(it, on) }, "hidden" to rows.count { it.hidden }, "me" to j("id" to "me", "role" to phones[0].text("role"), "friends" to true, "friend_ach" to true, "night" to true, "paid" to true, "wishes" to true, "saves" to true, "shots" to true, "shot_pics" to true, "room" to true, "diary" to true, "trophies" to true, "pile" to true, "downloads" to true, "gone" to true, "addons" to true, "launch" to true, "players" to true, "cloud" to true, "jotter" to true, "shops" to true, "companions" to true, "mods" to true, "level" to true, "steam_check" to true), "boom" to boom(), "sale" to sale(),
        )
    }

    private fun games(list: String, filter: String, query: String, offset: Int, limit: Int): JSONObject {
        val on = running()
        val items = rows.withIndex().filter { it.value.hidden == (list == "hidden") }.map { (i, r) ->
            when (list) {
                "hidden" -> j("appid" to r.appid, "name" to r.name, "hours" to round(r.hours * 10) / 10)
                "achievements" -> json(r, on).put("mode", list).put("state", if (r.total < 0) "skipped" else if (r.ach >= r.total) "done" else "open")
                "free" -> j("appid" to r.appid, "subid" to r.appid + 1000, "name" to r.name, "mode" to "free", "state" to listOf("waiting", "claimed", "claimed", "skipped")[i % 4], "detail" to "")
                else -> json(r, on)
            }
        }.filter {
            val state = it.text("state")
            (filter.isEmpty() || filter == "all" || state == filter || filter == "open" && state in setOf("running", "queued")) && it.text("name").contains(query, true)
        }
        return j("ok" to true, "total" to items.size, "offset" to offset, "items" to items.drop(maxOf(0, offset)).take(maxOf(0, limit)))
    }

    private fun row(appid: Int) = rows.firstOrNull { it.appid == appid } ?: missing()

    private fun game(appid: Int): JSONObject {
        val r = row(appid); val on = running()
        val play = json(r, on)
        if (r in on) play.put("run", j("elapsed" to 5400, "remaining" to ((GOAL - r.hours) * 3600).toInt(), "unlocked_now" to 0))
        return j(
            "ok" to true, "appid" to appid, "name" to r.name, "kind" to "game", "hours" to r.hours, "recent_hours" to r.hours / 2, "playtime" to play,
            "price" to j("currency" to "EUR", "free" to false, "regular" to 19.99, "current" to 9.99, "lowest" to 4.99, "chosen" to 9.99, "per_hour" to 9.99 / maxOf(1.0, r.hours), "target_hours" to GOAL),
            "beat" to j("main" to 12.0, "extra" to 20.0, "full" to 35.0), "proton" to j("tier" to "gold", "reports" to 42), "chase" to chase(r.hours), "hidden" to r.hidden,
        ).apply { if (r.total > 0) put("achievements", json(r, on).put("mode", "achievements").put("state", if (r.ach >= r.total) "done" else "open").put("protected", 0)) }
    }

    /** Two players to catch up with: the first one stopped, the second one goes on with six hours a day. */
    private fun chase(mine: Double) = j(
        "pace" to 24.0,
        "players" to listOf(Triple("1", mine + 2400, null), Triple("2", mine + 720, 6.0)).map { (name, hours, pace) ->
            fun case(id: String, kind: String, days: Double?) = j("case" to id, "kind" to kind, "days" to days)
            val gap = hours - mine
            j(
                "name" to "Player $name", "hours" to hours, "gap" to gap, "pace" to pace,
                "cases" to listOf(
                    case("still", "reached", gap / 24), if (pace == null) case("same", "unknown", null) else case("same", "reached", gap / (24 - pace)),
                    case("nonstop", "keeps", null),
                ),
            )
        },
    )

    private fun achievements(appid: Int): JSONObject {
        val r = row(appid)
        return j("ok" to true, "error" to "", "items" to (0 until maxOf(0, r.total)).map { i ->
            val open = i >= r.ach
            j(
                "name" to "DEMO_$i", "display" to "${r.name} #${i + 1}", "desc" to "Demo", "hidden" to false, "icon" to "", "icon_locked" to "", "unlocked" to !open,
                "time" to if (open) 0 else now - (i + 1) * 86_400L, "percent" to rarity(i, r.total),
            )
        })
    }

    // ---- the friends: invented people, and so are their hours ----
    /** [minutes]: one number for each game of the demo, -1 = this friend does not own it. */
    private class Pal(val id: String, val name: String, val state: String, vararg val minutes: Int)
    private val pals = listOf(
        Pal("toast", "Captain Toast", "ok", 5400, 300, 0, 4100, -1, 2600, 90, 1200, -1, 700, 60, 45), Pal("gertrude", "Aunt Gertrude", "ok", 30, 2900, 1500, -1, 3300, -1, 45, 0, 20, -1, 880, 610),
        Pal("owl", "Night Owl", "ok", -1, 120, 75, 900, 40, 15, -1, 310, 0, 55, -1, 5), Pal("bob", "Bob from Accounting", "no_hours"), Pal("ghost", "Sir Hides-a-Lot", "private"),
    )
    private var friendsAt = 0L // "Read again" was tapped; the invented reading takes four seconds

    // their achievements (v3.2.6), made up from the same hours: who played longer has more
    private var friendAchAt = 0L
    private val own = Pal("me", "", "ok")
    private fun Pal.has(i: Int, a: Int): Boolean = if (this === own) a < rows[i].ach else minutes[i] > 0 && rows[i].total > 0 && (a * 37 + i * 11 + id.length * 29) % 100 < minOf(100, 8 + minutes[i] / 40)
    private fun Pal.count(i: Int) = (0 until maxOf(0, rows[i].total)).count { has(i, it) }

    // what the games have cost (v3.3.0): invented prices, and nobody has bought anything
    private var paidAt = 0L // "Read" was tapped; the invented reading takes three seconds
    private fun paid(ask: Map<String, String>): JSONObject {
        val today = now / 86_400 * 86_400
        fun line(name: String, appid: Int, days: Int, cents: Int, kind: String = "buy", of: String = "", guess: Boolean = false, back: Boolean = false, known: Boolean = true): JSONObject {
            val r = rows.firstOrNull { it.appid == appid && kind == "buy" }; val counts = r != null && of.isEmpty() && !back
            return j(
                "appid" to (r?.appid ?: 0), "name" to name, "of" to of, "at" to today - days * 86_400L, "kind" to kind, "cents" to cents, "currency" to "EUR", "guess" to guess, "back" to back,
                "extra" to of.isNotEmpty(), "known" to known, "hours" to (r?.hours ?: 0.0), "per_hour" to if (counts) cents / 100.0 / maxOf(1.0, r!!.hours) else -1.0,
                "until" to if (days < 14 && counts && r!!.hours < 2) today + (14 - days) * 86_400L else 0,
            )
        }
        val all = rows.sortedBy { it.hours }.mapIndexed { i, r -> line( // the newest is the least played
            r.name, r.appid, 5 + i * 97, listOf(1999, 499, 1249, 749)[i % 4], guess = i % 4 == 2) } + listOf(
            line("${rows[1].name} - Soundtrack", rows[1].appid, 60, 399, of = rows[1].name), line("Goat Bundle", 0, 210, 899, known = false),
            line(rows[2].name, 0, 340, 999, "gift"), line("Rubber Duck DLC", 0, 420, 299, back = true),
        )
        val sorted = all.sortedByDescending { it.optLong("at") }; val counted = all.filter { !it.optBoolean("back") }
        val years = counted.groupBy { GregorianCalendar().run { timeInMillis = it.optLong("at") * 1000; get(GregorianCalendar.YEAR) } }.toSortedMap(reverseOrder())
        val priced = all.filter { it.optDouble("per_hour") >= 0 }
        val shown = sorted.filter {
            when (ask["show"]) { PaidAsk.REFUND -> it.optLong("until") > 0; PaidAsk.UNKNOWN -> !it.optBoolean("known"); else -> true } && it.text("name").contains(ask["q"].orEmpty(), true)
        }
        val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0)
        return j(
            "ok" to true, "at" to maxOf(began - 3600, paidAt / 1000), "running" to (clock() - paidAt < 3000), "error" to "", "now" to now, "currency" to "EUR", "spent" to counted.sumOf { it.optInt("cents") }, "refunded" to 299,
            "games" to priced.size, "unknown" to 1, "refundable" to all.count { it.optLong("until") > 0 }, "per_hour" to priced.sumOf { it.optInt("cents") } / 100.0 / maxOf(1.0, priced.sumOf { it.optDouble("hours") }),
            "years" to years.map { (year, of) -> j("year" to year, "cents" to of.sumOf { it.optInt("cents") }) },
            "total" to shown.size, "offset" to offset, "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)),
        )
    }

    // the wishlist (v3.3.3): invented games at invented prices
    private var wishAt = 0L // "Check now" was tapped; the invented look takes three seconds
    private val wishes = mutableMapOf(900000102 to Wish(1500, "EUR"), 900000103 to Wish(cut = 50), 900000105 to Wish(mute = true))
    private val wished: List<JSONObject> by lazy {
        listOf( // price, normal price, lowest ever, days until the sale ends
            "Moonlit Harbor" to listOf(499, 1999, 499, 3), "Copper Skies" to listOf(1499, 2999, 1199, 6), "Rook & Raven" to listOf(2499, 2499, 1249, 0), "Tiny Volcano" to listOf(899, 999, 599, 1),
            "Paper Lanterns" to listOf(1299, 1299, 649, 0), "Orbit Bakery" to listOf(3999, 3999, 0, 0),
        ).mapIndexed { i, (name, v) ->
            j("appid" to 900000101 + i, "name" to name, "price" to v[0], "text" to euro(v[0]), "was" to if (v[0] < v[1]) euro(v[1]) else "", "cut" to 100 - v[0] * 100 / v[1], "free" to false,
                "until" to if (v[3] > 0) began + v[3] * 86_400L else 0, "currency" to "EUR", "lowest" to v[2], "low_kind" to if (v[2] > 0) "ever" else "", "low_at" to if (v[2] > 0) began - (40 + i * 60) * 86_400L else 0, "low_since" to 0)
        }
    }
    private fun euro(cents: Int) = "%d,%02d€".format(cents / 100, cents % 100)
    private fun wishes(ask: Map<String, String>): JSONObject {
        val all = wished.map { row ->
            val w = wishes[row.optInt("appid")] ?: Wish(); val price = row.optLong("price"); val cut = row.optInt("cut"); val lowest = cut > 0 && price <= row.optLong("lowest")
            val why = when {
                w.mute -> ""
                w.empty -> if (cut >= 50) "rule" else ""
                w.most > 0 && price <= w.most -> "wish"
                w.cut in 1..cut -> "cut"
                w.low && lowest -> "low"
                else -> ""
            }
            JSONObject(row.toString()).put("why", why).put("most", w.most).put("most_in", w.currency).put("wish_cut", w.cut).put("wish_low", w.low).put("mute", w.mute)
        }
        fun own(r: JSONObject) = wishes[r.optInt("appid")]?.empty == false
        val shown = all.filter {
            when (ask["show"]) { WishAsk.SALE -> it.optInt("cut") > 0; WishAsk.FITS -> it.text("why").isNotEmpty(); WishAsk.OWN -> own(it); else -> true } && it.text("name").contains(ask["q"].orEmpty(), true)
        }
        val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0)
        return j(
            "ok" to true, "at" to maxOf(began - 1800, wishAt / 1000), "running" to (clock() - wishAt < 3000), "error" to "", "now" to now, "currency" to "EUR",
            "games" to all.size, "sale" to all.count { it.optInt("cut") > 0 }, "fits" to all.count { it.text("why").isNotEmpty() }, "own" to all.count(::own),
            "total" to shown.size, "offset" to offset, "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)),
        )
    }

    // the savegame backups (v3.3.4): invented games, and nothing is ever written
    private var saveAt = 0L // a backup was asked for; the invented one takes three seconds
    private var saveLast = j("at" to began - 5400, "done" to 1, "same" to 0, "none" to 0, "size" to 1_840_000L, "bad" to 0)
    private val copies: MutableMap<Int, List<JSONObject>> by lazy {
        listOf(listOf("auto" to 1, "auto" to 26, "manual" to 90, "auto" to 170), listOf("auto" to 50, "before-restore" to 52), listOf("manual" to 400), listOf("auto" to 700, "auto" to 720)).withIndex().associateTo(linkedMapOf()) { (i, all) ->
            900000101 + i to all.mapIndexed { n, (tag, hours) -> j("at" to began - hours * 3600L - 1800, "tag" to tag, "files" to 3 + i * 4, "size" to 1_840_000L * (i + 1) - n * 21_000L) }
        }
    }
    private fun backUp(appid: Int) {
        val old = copies[appid] ?: throw Refused(400, "unknown game")
        if (clock() - saveAt < 3000) throw Refused(409, "busy")
        saveAt = clock(); copies[appid] = listOf(JSONObject(old[0].toString()).put("at", now).put("tag", "manual")) + old
        saveLast = j("at" to now, "done" to 1, "same" to copies.size - 1, "none" to 0, "size" to old[0].optLong("size"), "bad" to 0)
    }
    private fun saves(ask: Map<String, String>): JSONObject {
        val all = copies.map { (appid, own) ->
            j("appid" to appid, "name" to wished[appid - 900000101].text("name"), "last" to own[0].optLong("at"), "n" to own.size, "auto" to own.count { it.text("tag") == "auto" }, "size" to own.sumOf { it.optLong("size") }, "copies" to own)
        }.sortedByDescending { it.optLong("last") }
        fun auto(r: JSONObject) = r.optInt("auto") > 0
        fun hand(r: JSONObject) = r.optInt("auto") < r.optInt("n")
        val shown = all.filter { when (ask["show"]) { SaveAsk.AUTO -> auto(it); SaveAsk.HAND -> hand(it); else -> true } && it.text("name").contains(ask["q"].orEmpty(), true) }
        val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0)
        return j(
            "ok" to true, "on" to true, "watch" to true, "loaded" to true, "running" to (clock() - saveAt < 3000), "error" to "", "now" to now, "playing" to 0, "last" to saveLast,
            "games" to all.size, "auto" to all.count(::auto), "hand" to all.count(::hand), "size" to all.sumOf { it.optLong("size") },
            "total" to shown.size, "offset" to offset, "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)),
        )
    }

    // the screenshots (v3.3.8): invented games with three drawn pictures, and nothing is ever copied
    private var shotAt = 0L
    private var shotLast = j("at" to began - 5400, "done" to 2, "size" to 4_100_000L, "bad" to 0)
    private class Album(val game: String, val name: String, val hours: List<Int>, var saved: Int, val kept: Int)
    private val albums: List<Album> by lazy {
        fun name(i: Int) = wished[i].text("name")
        listOf(
            Album("900000102", name(1), List(17) { 2 + it * 7 + it % 3 }, 15, 0), Album("900000104", name(3), listOf(30, 31, 120, 121, 700), 5, 2),
            Album("13900000000000000001", "Pixel Attic", listOf(400, 2200, 2210), 3, 0), Album("900000101", name(0), listOf(5000, 5010), 0, 0), // a game that is not from Steam has such a long number
        )
    }
    private fun copyShots() {
        if (clock() - shotAt < 3000) throw Refused(409, "busy")
        val open = albums.sumOf { it.hours.size - it.saved }
        shotAt = clock(); shotLast = j("at" to now, "done" to open, "size" to open * SHOT, "bad" to 0); albums.forEach { it.saved = it.hours.size }
    }
    private fun shots(ask: Map<String, String>): JSONObject {
        val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0)
        fun at(hours: Int) = began - hours * 3600L - 600
        ask["game"]?.let { game ->
            val a = albums.firstOrNull { it.game == game }; val all = a?.hours.orEmpty()
            return j(
                "ok" to true, "game" to game, "name" to a?.name.orEmpty(), "pics" to true, "total" to all.size, "offset" to offset,
                "items" to all.withIndex().drop(offset).take(12).map { (i, h) -> j("at" to at(h), "size" to SHOT, "w" to 1920, "h" to 1080, "saved" to (i >= all.size - a!!.saved), "up" to (i == 1), "pic" to SHOT_PICS[(i + albums.indexOf(a)) % SHOT_PICS.size]) },
            )
        }
        val shown = albums.filter { (when (ask["show"]) { ShotAsk.OPEN -> it.saved < it.hours.size; ShotAsk.SAVED -> it.saved + it.kept > 0; else -> true }) && it.name.contains(ask["q"].orEmpty(), true) }
        val count = albums.sumOf { it.hours.size }
        return j(
            "ok" to true, "on" to true, "loaded" to true, "running" to (clock() - shotAt < 3000), "error" to "", "now" to now, "pics" to true, "last" to shotLast,
            "games" to albums.size, "open" to albums.count { it.saved < it.hours.size }, "copied" to albums.count { it.saved + it.kept > 0 }, "shots" to count, "saved" to albums.sumOf { it.saved }, "size" to count * SHOT,
            "total" to shown.size, "offset" to offset, "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)).map {
                j("game" to it.game, "name" to it.name, "last" to at(it.hours[0]), "n" to it.hours.size, "saved" to it.saved, "kept" to it.kept, "size" to it.hours.size * SHOT)
            },
        )
    }

    // room on full drives (v3.4.0): two invented drives, and nothing is ever uninstalled
    private var roomAt = 0L
    private val never = mutableSetOf(13)
    private fun room(ask: Map<String, String>): JSONObject {
        fun gb(n: Double) = (n * (1L shl 30)).toLong()
        class Drive(val name: String, val total: Double, val free: Double)
        class Own(val id: Int, val name: String, val gb: Double, val drive: Int, val days: Int, val hours: Double, val keep: String = "", val saved: Int = 0) // days since the last play, 0 = lately, -1 = never, -2 = idled since
        val drives = listOf(Drive("C:", 953.0, 212.4), Drive("D:", 1863.0, 31.7)); val goal = 150.0; val left = 4.6
        val games = listOf(
            Own(1, wished[0].text("name"), 86.3, 1, 1480, 3.2, saved = 1475), Own(2, wished[4].text("name"), 41.9, 1, -1, 0.0), Own(3, wished[2].text("name"), 63.5, 1, 820, 11.4),
            Own(4, "Pixel Attic", 28.7, 1, -2, 6.1), Own(5, wished[1].text("name"), 112.8, 1, 0, 64.2, "recent", 1), Own(6, wished[3].text("name"), 54.0, 1, 610, 148.0, "hours", 600),
            Own(7, "Lantern Keep", 19.2, 1, -1, 0.0, "fresh"), Own(8, wished[5].text("name"), 0.4, 1, 2100, 1.5, "small"), Own(9, "Steam Linux Runtime", 0.7, 1, -1, 0.0, "tool"),
            Own(12, "Glacier Post", 38.6, 0, 930, 2.4), Own(13, "Velvet Circuit", 72.1, 0, 1210, 9.8), Own(14, "Harbor Radio", 24.5, 0, 9, 33.0, "recent", 9),
        )
        val missing = goal - drives[1].free; var room = left
        val picked = games.filter { it.drive == 1 && it.keep.isEmpty() && it.id !in never }.takeWhile { g -> (room < missing).also { room += g.gb } }.map { it.id }.toSet() // as many as it takes
        fun why(g: Own) = if (g.id in never) "never" else g.keep
        val rows = games.filter { ask["drive"].isNullOrEmpty() || drives[it.drive].name == ask["drive"] }.sortedWith(compareByDescending<Own> { it.id in picked }.thenBy { why(it).isNotEmpty() }.thenByDescending { it.gb }).map { g ->
            j(
                "appid" to 900000200 + g.id, "name" to g.name, "size" to gb(g.gb), "drive" to drives[g.drive].name, "played" to (if (g.days > 0) began - g.days * 86_400L else 0), "minutes" to (g.hours * 60).toInt(),
                "lately" to (g.days == 0), "idled" to (g.days == -2), "pick" to (g.id in picked), "keep" to why(g), "backup" to (if (g.saved > 0) began - g.saved * 86_400L else 0),
            )
        }
        fun of(show: String) = rows.filter { when (show) { RoomAsk.PICKS -> it.optBoolean("pick"); RoomAsk.COULD -> it.text("keep").isEmpty(); else -> true } }
        val show = ask["show"]?.takeIf { it in RoomAsk.SHOWS } ?: RoomAsk.PICKS
        val shown = of(show).filter { it.text("name").contains(ask["q"].orEmpty(), true) }; val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0)
        return j(
            "ok" to true, "on" to true, "loaded" to true, "running" to (clock() - roomAt < 3000), "error" to "", "now" to now, "at" to began, "show" to show, "drive" to ask["drive"].orEmpty(),
            "counts" to JSONObject().apply { RoomAsk.SHOWS.forEach { put(it, of(it).size) } },
            "drives" to drives.mapIndexed { i, d ->
                val own = games.filter { it.drive == i }; val gone = own.filter { it.id in picked }
                j("name" to d.name, "total" to gb(d.total), "free" to gb(d.free), "low" to (i == 1), "goal" to gb(goal), "need" to (if (i == 1) gb(missing) else 0L), "left" to (if (i == 1) gb(left) else 0L), "picks" to gone.size, "gain" to gone.sumOf { gb(it.gb) }, "games" to own.size, "size" to own.sumOf { gb(it.gb) })
            },
            "total" to shown.size, "offset" to offset, "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)),
        )
    }
    private fun keepRoom(body: JSONObject) {
        val id = body.optInt("appid") - 900000200
        if (id !in 1..9 && id !in 12..14 || body.opt("on") !is Boolean) throw Refused(400, "unknown game")
        if (body.optBoolean("on")) never += id else never -= id
    }

    // the pile of shame (v3.4.4): the invented games with invented playthrough times; the idling of the demo does not count here either
    private var pileAt = 0L
    private val pileMarks = mutableMapOf<Int, String>()
    private val pileOwn = rows.mapIndexed { i, r -> (r.hours * 60).toInt().let { if (i % 3 == 0) it else it * (45 - i % 10 * 3) / 100 } }
    private fun pile(ask: Map<String, String>): JSONObject {
        class Waits(val row: Row, val i: Int) {
            val own = pileOwn[i]; val need = listOf(14, 22, 1, 30, 12, 0, 25, 9, 8, 5, 40, 18)[i % 12] * 60; val hand = pileMarks[row.appid]
            val last = if (own < 15) 0L else if (i % 2 == 0) began - 86_400L * (1 + i) else began - 86_400L * (90 + 31 * i)
            val state = hand ?: if (own < 15) "new" else if (need in 1..own) PileAsk.DONE else if (i % 2 == 0) "going" else PileAsk.STALLED
            val left = if (state !in PileAsk.OPEN) 0 else if (need == 0) -1 else maxOf(0, need - own)
            val share = if (left > 0) own * 100 / (own + left) else if (left == 0) 100 else -1
            val json get() = j("appid" to row.appid, "name" to row.name, "state" to state, "hand" to (hand != null), "own" to own, "need" to need, "guess" to false, "left" to left, "share" to share, "last" to last, "lately" to (last > began - 14 * 86_400L), "hidden" to false, "have" to row.ach, "ach" to maxOf(0, row.total))
        }
        val all = rows.mapIndexed { i, r -> Waits(r, i) }.filter { !it.row.hidden }.sortedBy { it.row.name.lowercase() }
        val next = all.filter { it.state in PileAsk.OPEN }.sortedWith(compareBy<Waits> { it.left < 0 }.thenByDescending { it.share }.thenBy { it.left })
        val lists = mapOf(PileAsk.NEXT to next, PileAsk.ALL to all) + PileAsk.STATES.associateWith { state -> all.filter { it.state == state } }
        val left = next.sumOf { maxOf(0, it.left) }; val done = all.count { it.state == PileAsk.DONE || it.state == "full" }
        val show = ask["show"]?.takeIf { it in lists } ?: PileAsk.NEXT; val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0)
        val shown = lists.getValue(show).filter { it.row.name.contains(ask["q"].orEmpty(), true) }
        return j(
            "ok" to true, "loaded" to true, "running" to (clock() - pileAt < 3000), "failed" to false, "now" to now, "looked" to began, "beat" to "", "show" to show, "order" to "near",
            "counts" to JSONObject().apply { lists.forEach { (key, games) -> put(key, games.size) } }, "share" to (if (next.size + done == 0) 0 else done * 100 / (next.size + done)),
            "pile" to j("games" to next.size, "left" to left, "unknown" to next.count { it.left < 0 }, "pace" to 390, "source" to "diary", "until" to left * 604_800L / 390),
            "trend" to j("since" to SimpleDateFormat("yyyy-MM-dd", Locale.ROOT).format(Date((began - 30 * 86_400L) * 1000)), "games" to next.size - 15),
            "total" to shown.size, "offset" to offset, "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)).map { it.json },
        )
    }
    private fun markPile(body: JSONObject) {
        val appid = body.optInt("appid"); val state = body.opt("state")
        if (rows.none { it.appid == appid && !it.hidden } || state !is String || state.isNotEmpty() && state !in PileAsk.MARKS) throw Refused(400, "unknown game")
        if (state.isEmpty()) pileMarks -= appid else pileMarks[appid] = state
    }

    // Steam's downloads (v3.4.6): they wait as long as something is idled here; "make way" lets them come, and then the idling goes on
    private class Load(val row: Row, val need: Long, var have: Long, val install: Boolean = false, val paused: Boolean = false)
    private val loads = mutableListOf(Load(rows[3], 6_200_000_000, 2_700_000_000), Load(rows[8], 2_900_000_000, 0, install = true), Load(rows[5], 1_300_000_000, 400_000_000, paused = true))
    private val loaded = listOf(0 to 14_800, 7 to 900, 2 to 5_300, 10 to 38_000, 4 to 120, 9 to 7_700, 1 to 21_500, 11 to 60).mapIndexed { i, (n, mb) ->
        j("appid" to rows[n].appid, "name" to rows[n].name, "at" to began - 7200 - i * 200_000L, "size" to mb * 1_000_000L, "install" to (i % 3 == 0), "secs" to (if (i == 5) 0 else 9 + mb / 88), "speed" to (if (i == 5) 0 else 88_000_000L))
    }.toMutableList()
    private var wayAt = 0L
    private val free get() = wayAt > 0 || !playtimeOn && !achievementsOn && cardsAt == 0L
    private val coming get() = loads.firstOrNull { !it.paused }
    private fun load(ms: Long) {
        var more = if (free) ms.coerceIn(0, 60_000) * SPEED / 1000 else 0
        while (more > 0) {
            val x = coming ?: break; val part = minOf(more, x.need - x.have); x.have += part; more -= part
            if (x.have >= x.need) {
                loads -= x
                loaded.add(0, j("appid" to x.row.appid, "name" to x.row.name, "at" to now, "size" to x.need, "install" to x.install, "secs" to x.need / SPEED, "speed" to SPEED))
            }
        }
        if (coming == null) wayAt = 0
    }
    private fun downloads(ask: Map<String, String>): JSONObject {
        val open = loads.filter { !it.row.hidden }; val busy = free; val first = coming; val left = open.filter { !it.paused }.sumOf { it.need - it.have }; val speed = if (busy && first != null) SPEED else 0
        val done = loaded.filter { d -> rows.none { it.hidden && it.appid == d.optInt("appid") } }; val big = done.maxByOrNull { it.optLong("size") }
        val shown = done.filter { it.text("name").contains(ask["q"].orEmpty(), true) }; val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0)
        return j(
            "ok" to true, "on" to true, "loaded" to true, "error" to "", "now" to now, "looked" to now, "unit" to "bytes", "way" to (wayAt > 0), "until" to (if (wayAt > 0) wayAt / 1000 + 7200 else 0), "allow" to null, "hours" to null, "limit" to 0,
            "open" to open.map { j("appid" to it.row.appid, "name" to it.row.name, "state" to (if (it.paused) LoadItem.PAUSED else if (!busy) LoadItem.HELD else if (it === first) LoadItem.RUNNING else LoadItem.WAITING), "need" to it.need, "have" to it.have, "share" to it.have * 100 / it.need, "install" to it.install, "planned" to 0) },
            "sums" to j("games" to open.size, "need" to open.sumOf { it.need }, "have" to open.sumOf { it.have }, "speed" to speed, "seconds" to if (speed > 0) left / speed else -1),
            "all" to j("games" to done.size, "size" to done.sumOf { it.optLong("size") }, "name" to big?.text("name").orEmpty(), "big" to (big?.optLong("size") ?: 0L)),
            "total" to shown.size, "offset" to offset, "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)),
        )
    }

    // the play diary (v3.4.1): five invented games, one of them runs right now
    private var diaryAt = 0L
    private fun diary(ask: Map<String, String>): JSONObject {
        class Session(val game: Int, val start: Long, val end: Long) { val seconds get() = end - start }
        val iso = SimpleDateFormat("yyyy-MM-dd", Locale.ROOT); val since = began - 96 * 86_400L
        val played = List(139) { n -> (began - 1500 - n * 59_400L).let { Session((n * 7 + 3) % 5, it, if (n == 0) now else it + 1200 + n * n * 137 % 97 * 90L) } }
        fun midnight(back: Int) = GregorianCalendar().run { timeInMillis = clock(); set(GregorianCalendar.HOUR_OF_DAY, 0); set(GregorianCalendar.MINUTE, 0); set(GregorianCalendar.SECOND, 0); add(GregorianCalendar.DAY_OF_MONTH, -back); timeInMillis / 1000 }
        val show = ask["show"]?.takeIf { it in DiaryAsk.SHOWS } ?: DiaryAsk.GAMES; val period = ask["period"]?.takeIf { it in DiaryAsk.PERIODS } ?: DiaryAsk.WEEK
        val days = mapOf(DiaryAsk.TODAY to 1, DiaryAsk.WEEK to 7, DiaryAsk.MONTH to 30, DiaryAsk.YEAR to 365)[period]
        val begin = days?.let { midnight(it - 1) } ?: 0; val earlier = days?.let { midnight(it * 2 - 1) } ?: 0
        val found = played.filter { it.start >= begin }; val byDay = found.groupBy { iso.format(Date(it.start * 1000)) }
        fun total(i: Int) = (rows[i].hours * 60).toInt()
        fun idled(i: Int) = if (i % 3 == 0) 0 else total(i) * (55 + i * 3) / 100
        val owned = rows.indices.filter { rows[it].hours > 0 }.sortedByDescending { total(it) - idled(it) }
        val lists = mapOf(
            DiaryAsk.GAMES to found.groupBy { it.game }.toList().sortedByDescending { (_, own) -> own.sumOf { it.seconds } }.map { (i, own) ->
                j("appid" to rows[i].appid, "name" to rows[i].name, "seconds" to own.sumOf { it.seconds }, "sessions" to own.size, "longest" to own.maxOf { it.seconds }, "end" to own.maxOf { it.end }, "own" to total(i) - idled(i))
            },
            DiaryAsk.DAYS to byDay.map { (day, own) -> j("day" to day, "name" to own.map { rows[it.game].name }.distinct().joinToString(), "seconds" to own.sumOf { it.seconds }) },
            DiaryAsk.SESSIONS to found.map { j("appid" to rows[it.game].appid, "name" to rows[it.game].name, "start" to it.start, "end" to it.end, "seconds" to it.seconds) },
            DiaryAsk.LIBRARY to owned.map { j("appid" to rows[it].appid, "name" to rows[it].name, "total_min" to total(it), "idled" to idled(it), "own" to total(it) - idled(it)) },
        )
        val shown = lists.getValue(show).filter { it.text("name").contains(ask["q"].orEmpty(), true) }; val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0)
        return j(
            "ok" to true, "on" to true, "watch" to true, "loaded" to true, "running" to (clock() - diaryAt < 3000), "failed" to false, "now" to now, "since" to since, "idle_since" to since, "show" to show, "period" to period,
            "playing" to listOf(j("appid" to rows[played[0].game].appid, "name" to rows[played[0].game].name, "start" to played[0].start)),
            "sum" to j("seconds" to found.sumOf { it.seconds }, "sessions" to found.size, "days" to byDay.size, "longest" to (found.maxOfOrNull { it.seconds } ?: 0L), "before" to (if (days == null || earlier < since) -1L else played.filter { it.start in earlier until begin }.sumOf { it.seconds })),
            "counts" to JSONObject().apply { lists.forEach { (key, all) -> put(key, all.size) } }, "library" to j("total" to owned.sumOf(::total), "idled" to owned.sumOf(::idled)),
            "total" to shown.size, "offset" to offset, "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)),
        )
    }

    /** How many players have the achievement number [n] of [of]: the last ones of a game are the rare ones. */
    private fun rarity(n: Int, of: Int): Double = maxOf(0.3, 90 * (1 - n.toDouble() / of) * (1 - n.toDouble() / of))

    // games that can no longer be bought (v3.4.7), all of them invented; days 0 = nobody knows since when
    private class Vanished(val i: Int, val name: String, val state: String, val days: Int, val minutes: Int, val wish: Boolean = false)
    private val vanished = listOf(
        Vanished(6, "Wishful Thinking Deluxe", "unsold", 2, 0, true), Vanished(0, "Racing Licence Expired", "unsold", 5, 2400), Vanished(1, "Server Shutdown Simulator", "page", 12, 780), Vanished(7, "Lawyers Made Peace", GoneAsk.BACK, 20, 0),
        Vanished(2, "Forbidden Garden Gnomes", "region", 40, 95), Vanished(4, "Cancelled Pinball", "page", 0, 0), Vanished(3, "Movie Tie-In: The Game", "unsold", 0, 310), Vanished(5, "Somebody Else's Music", "unsold", 0, 1530),
    )
    private var goneAt = 0L

    private fun gone(ask: Map<String, String>): JSONObject {
        val all = vanished.filter { it.state != GoneAsk.BACK }
        val lists = mapOf(GoneAsk.ALL to all, GoneAsk.NEWS to vanished.filter { it.days > 0 }) + GoneAsk.STATES.associateWith { state -> all.filter { it.state == state } }
        val show = ask["show"]?.takeIf { it in lists } ?: GoneAsk.ALL; val shown = lists.getValue(show).filter { it.name.contains(ask["q"].orEmpty(), true) }
        val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0); val since = clock() - goneAt; val asked = 214
        return j(
            "ok" to true, "at" to maxOf(began - 3600, goneAt / 1000), "now" to now, "running" to (since < 3000), "done" to if (since < 3000) asked * since / 3000 else 0, "todo" to if (since < 3000) asked else 0, "error" to "",
            "show" to show, "asked" to asked, "waiting" to 1, "counts" to JSONObject().apply { lists.forEach { (key, games) -> put(key, games.size) } }, "total" to shown.size, "offset" to offset,
            "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)).map { g ->
                j("appid" to 900000300 + g.i, "name" to g.name, "state" to g.state, "since" to if (g.days > 0) began - g.days * 86_400L else 0L, "seen" to began - 60 * 86_400L, "minutes" to g.minutes, "wish" to g.wish)
            },
        )
    }

    // the DLCs of invented games (v3.4.9); price and full in cents, days until the sale ends, news = noticed so many days ago
    private class Extra(val i: Int, val game: Int, val name: String, val state: String, val price: Int = 0, val full: Int = price, val ends: Int = 0, val news: Int = 0)
    private val extraGames = listOf(Triple("Horse Armour Tycoon", 1, 5), Triple("Train Simulator 1887", 2, 6), Triple("Day One Patch: The Game", 0, 1), Triple("Complete Edition (Really)", 4, 4)) // name, owned, all that count
    private val extras = listOf(
        Extra(1, 0, "Slightly Shinier Horse Armour", "paid", 49, 249, 6), Extra(2, 1, "The Ticket Inspector", "paid", 499, 1999, 6), Extra(3, 1, "Leaves on the Line", "paid", 749, 1499, 3, 4), Extra(4, 0, "A Saddle for the Saddle", "paid", 199),
        Extra(5, 1, "Announcements Nobody Understands", "free", news = 9), Extra(6, 0, "Horse Not Included", "paid", 999), Extra(7, 0, "Hay (Seasonal)", "paid", 299), Extra(8, 1, "Replacement Bus Service", "paid", 1299), Extra(9, 2, "The Ending", "paid", 1499, news = 1),
        Extra(10, 1, "Delayed Until Further Notice", "soon"),
    )
    private var addonsAt = 0L

    private fun addons(ask: Map<String, String>): JSONObject {
        fun cents(v: Int) = if (v > 0) String.format(Texts.locale, "%.2f €", v / 100.0) else ""
        val only = ask["game"]?.toIntOrNull()?.minus(900000400) ?: -1
        val lists = mapOf(AddonAsk.ALL to extras, AddonAsk.SALE to extras.filter { it.full > it.price }, AddonAsk.FREE to extras.filter { it.state == "free" }, AddonAsk.NEWS to extras.filter { it.news > 0 }.sortedBy { it.news })
        val show = ask["show"]?.takeIf { it in AddonAsk.SHOWS } ?: AddonAsk.ALL; val words = ask["q"].orEmpty()
        val shown = if (show == AddonAsk.GAMES) extraGames.withIndex().filter { it.value.first.contains(words, true) }.map { (i, g) ->
            val mine = extras.filter { it.game == i && it.state != "soon" }; val now = mine.sumOf { it.price }; val full = mine.sumOf { it.full }
            j("appid" to 900000400 + i, "name" to g.first, "have" to g.second, "all" to g.third, "left" to mine.size, "percent" to 100 * g.second / g.third, "price" to cents(now), "full" to if (full > now) cents(full) else "")
        } else lists.getValue(show).filter { (only !in extraGames.indices || it.game == only) && "${extraGames[it.game].first}: ${it.name}".contains(words, true) }.map {
            val game = extraGames[it.game].first; val off = it.full > it.price
            j("appid" to 900000500 + it.i, "name" to "$game: ${it.name}", "title" to it.name, "game" to game, "state" to it.state, "price" to cents(it.price), "full" to if (off) cents(it.full) else "",
                "cut" to if (off) 100 * (it.full - it.price) / it.full else 0, "ends" to if (off) began + it.ends * 86_400L else 0L, "released" to 0, "at" to if (show == AddonAsk.NEWS) began - it.news * 86_400L else 0L)
        }
        val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0); val since = clock() - addonsAt; val todo = 214
        return j(
            "ok" to true, "at" to maxOf(began - 3600, addonsAt / 1000), "now" to now, "running" to (since < 3000), "done" to if (since < 3000) todo * since / 3000 else 0, "todo" to if (since < 3000) todo else 0, "error" to "",
            "show" to show, "asked" to 48, "known" to true, "left" to extras.filter { it.state != "soon" }.distinctBy { it.game }.size, "cost" to cents(extras.sumOf { it.price }), "full" to cents(extras.sumOf { it.full }),
            "counts" to JSONObject().apply { lists.forEach { (key, dlcs) -> put(key, dlcs.size) }; put(AddonAsk.GAMES, extraGames.size) }, "total" to shown.size, "offset" to offset,
            "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)),
        )
    }

    // the own notes about the invented games (v3.5.5); the state is the one of the pile of shame
    private val notes = mutableMapOf(
        rows[1].appid to JotterRow(rows[1].appid, "", t("jo_demo_1"), 80, true, began - 86_400, 0, true, "", false),
        rows[9].appid to JotterRow(rows[9].appid, "", t("jo_demo_2"), 0, false, began - 3 * 86_400, 0, true, "", false),
        rows[2].appid to JotterRow(rows[2].appid, "", t("jo_demo_3"), 95, false, began - 9 * 86_400, 0, true, "", false),
        rows[4].appid to JotterRow(rows[4].appid, "", "", 30, false, began - 20 * 86_400, 0, true, "", false),
    )

    private fun jotted(): List<JotterRow> {
        val states = pile(mapOf("show" to PileAsk.ALL)).list("items").associateBy { it.optInt("appid") }
        return rows.filter { !it.hidden }.map { r ->
            val note = notes[r.appid] ?: JotterRow(r.appid, "", "", 0, false, 0, 0, true, "", false)
            note.copy(name = r.name, minutes = (r.hours * 60).toInt(), state = states[r.appid]?.text("state").orEmpty(), hand = states[r.appid]?.optBoolean("hand") == true)
        }.sortedWith(compareBy<JotterRow> { !it.pin }.thenByDescending { if (it.empty) 0L else it.at }.thenBy { it.name.lowercase() })
    }

    private fun jotter(ask: Map<String, String>): JSONObject {
        val all = jotted(); val rated = all.filter { it.rating > 0 }
        val lists = mapOf(JotterAsk.NOTED to all.filter { it.text.isNotEmpty() }, JotterAsk.PINNED to all.filter { it.pin }, JotterAsk.RATED to rated, JotterAsk.OPEN to all.filter { it.rating == 0 && it.state in listOf(PileAsk.DONE, "full") }, JotterAsk.ALL to all)
        val show = ask["show"]?.takeIf { it in lists } ?: JotterAsk.NOTED; val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0); val word = ask["q"].orEmpty()
        val shown = lists.getValue(show).filter { it.name.contains(word, true) || it.text.contains(word, true) }
        return j(
            "ok" to true, "loaded" to true, "show" to show, "scale" to "stars", "average" to (if (rated.isEmpty()) 0 else rated.sumOf { it.rating } / rated.size), "max" to 2000,
            "counts" to JSONObject().apply { lists.forEach { (key, games) -> put(key, games.size) } }, "total" to shown.size, "offset" to offset,
            "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)).map { it.json() },
        )
    }

    private fun jot(body: JSONObject) {
        val old = jotted().firstOrNull { it.appid == body.optInt("appid") } ?: throw Refused(400, "unknown game")
        if (body.has("state")) markPile(body)
        if (body.has("text") || body.has("rating") || body.has("pin")) notes[old.appid] = old.copy(
            text = if (body.has("text")) body.text("text") else old.text, rating = body.optInt("rating", old.rating), pin = body.optBoolean("pin", old.pin), at = maxOf(now, old.at + 1))
    }

    // how many people are playing the invented games (v3.5.2); n -1 = Steam does not count it
    private class Crowd(val i: Int, val n: Int, val usual: Int, val peak: Int, val mood: String = "") {
        val state get() = when { n < 0 -> PlayersAsk.UNKNOWN; n == 0 -> "empty"; n == 1 -> "alone"; n < 20 -> "tiny"; n < 10_000 -> "alive"; else -> "crowd" }
    }
    private val crowds = listOf(
        Crowd(0, 48211, 12900, 51870, "wake"), Crowd(1, 3412, 3520, 9120), Crowd(6, 2048, 1990, 4310), Crowd(7, 1306, 1240, 1822),
        Crowd(3, 212, 198, 3390), Crowd(2, 87, 640, 2105, "fall"), Crowd(9, 14, 11, 63), Crowd(5, 6, 7, 41),
        Crowd(4, 1, 1, 9), Crowd(8, 0, 0, 3), Crowd(11, 0, 2, 12), Crowd(10, -1, -1, 0),
    )
    private var playersAt = 0L

    private fun players(ask: Map<String, String>): JSONObject {
        val news = crowds.filter { it.mood.isNotEmpty() }
        val lists = mapOf(PlayersAsk.ALL to crowds, PlayersAsk.NEWS to news) + PlayersAsk.STATES.associateWith { state -> crowds.filter { it.state == state } } + PlayersAsk.MOODS.associateWith { mood -> crowds.filter { it.mood == mood } }
        val show = ask["show"]?.takeIf { it in lists } ?: PlayersAsk.ALL; val shown = lists.getValue(show).filter { rows[it.i].name.contains(ask["q"].orEmpty(), true) }
        val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0); val since = clock() - playersAt; val at = maxOf(began - 3600, playersAt / 1000)
        return j(
            "ok" to true, "at" to at, "now" to now, "running" to (since < 3000), "done" to if (since < 3000) crowds.size * since / 3000 else 0, "todo" to if (since < 3000) crowds.size else 0, "error" to "",
            "show" to show, "players" to crowds.sumOf { maxOf(0, it.n) }, "waiting" to 1, "counts" to JSONObject().apply { lists.forEach { (key, games) -> put(key, games.size) } }, "total" to shown.size, "offset" to offset,
            "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)).map { c ->
                val g = rows[c.i]
                if (show == PlayersAsk.NEWS) j("appid" to g.appid, "name" to g.name, "state" to c.mood, "n" to c.n, "usual" to c.usual, "at" to began - (c.i + 1) * 7200)
                else j("appid" to g.appid, "name" to g.name, "state" to c.state, "mood" to c.mood, "n" to c.n, "usual" to c.usual, "peak" to c.peak, "peak_at" to if (c.peak > 0) began - 20 * 86_400L else 0L, "at" to at, "minutes" to (g.hours * 60).toInt())
            },
        )
    }

    // Steam's launch options (v3.5.0), of invented games; planned null = nothing waits, "" = they will be removed
    private class Started(val i: Int, val name: String, val text: String, val minutes: Int, val planned: String? = null, val hints: List<String> = emptyList())
    private val started = listOf(
        Started(0, "Barely Legal Racing", "-novid -nojoy +fps_max 144", 4100), Started(1, "Dungeon Tax Office", "-windowed -noborder -windowed", 920, hints = listOf("twice")), Started(2, "Endless Loading Screen", "PROTON_LOG=1 %command% -skipintro", 61_000),
        Started(3, "Goat Accountant", "", 400, "-nosplash"), Started(4, "Intro Skipping Simulator", "-exec \"autoexec.cfg", 75, hints = listOf("quote")), Started(5, "Lag Compensation", "+connect 192.0.2.7 +password ••••", 2300),
        Started(6, "Penguin Overclocker", "gamemoderun mangohud", 310, hints = listOf("command")), Started(7, "Space Bureaucrat 2", "-dx11", 15_000, ""),
    )
    private var launchAt = 0L

    private fun launch(ask: Map<String, String>): JSONObject {
        val lists = mapOf(LaunchAsk.WITH to started, LaunchAsk.WAITING to started.filter { it.planned != null }, LaunchAsk.ODD to started.filter { it.hints.isNotEmpty() })
        val show = ask["show"]?.takeIf { it in lists } ?: LaunchAsk.WITH; val shown = lists.getValue(show).filter { it.name.contains(ask["q"].orEmpty(), true) }
        val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0)
        return j(
            "ok" to true, "at" to maxOf(began - 3600, launchAt / 1000), "now" to now, "running" to (clock() - launchAt < 1500), "error" to "", "show" to show, "auto" to true, "games" to 214, "using" to started.count { it.text.isNotEmpty() },
            "counts" to JSONObject().apply { lists.forEach { (key, games) -> put(key, games.size) } }, "total" to shown.size, "offset" to offset,
            "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)).map { g ->
                j("appid" to 900000600 + g.i, "name" to g.name, "text" to g.text, "planned" to (g.planned ?: JSONObject.NULL), "minutes" to g.minutes, "hints" to g.hints)
            },
        )
    }

    // the Steam Cloud (v3.5.3) of invented games; size in KB, copied = so many days ago, -1 = never, changed = something is new since then
    private class Stored(val i: Int, val name: String, val files: Int, val size: Int, val copied: Int = -1, val changed: Boolean = false, val here: Boolean = false, val gone: Boolean = false)
    private val stored = listOf(
        Stored(0, "Hoarder's Backpack", 412, 268_400), Stored(1, "Train Simulator 1887", 96, 41_800, 2, here = true), Stored(2, "Quick Save, Regret Later", 1200, 22_600, 5, changed = true, here = true), Stored(3, "Endless Loading Screen", 3, 5120, 2),
        Stored(4, "Goat Accountant", 18, 940), Stored(5, "Dungeon Tax Office", 7, 310, 2, here = true), Stored(6, "One Setting, Forty Megabytes", 1, 2), Stored(7, "Cancelled Before Launch", 24, 1800, 31, gone = true),
    )
    private var cloudAt = 0L; private var cloudCopy = 0L; private var cloudGames = emptyList<Int>(); private val cloudDone = mutableMapOf<Int, Long>()

    private fun cloud(ask: Map<String, String>): JSONObject {
        val since = clock() - cloudCopy; val copying = since < 700L * cloudGames.size
        if (!copying && cloudCopy > 0) { cloudGames.forEach { cloudDone[it] = cloudCopy / 1000 }; cloudCopy = 0 }
        fun fresh(g: Stored) = g.gone || g.i in cloudDone || g.copied >= 0 && !g.changed
        fun room(kb: Int) = if (kb >= 1024) String.format(Texts.locale, "%.1f MB", kb / 1024.0) else "$kb KB"
        val lists = mapOf(CloudAsk.ALL to stored.filter { !it.gone }, CloudAsk.OPEN to stored.filter { !it.gone && !fresh(it) }, CloudAsk.ABSENT to stored.filter { !it.gone && !it.here }, CloudAsk.GONE to stored.filter { it.gone })
        val show = ask["show"]?.takeIf { it in lists } ?: CloudAsk.ALL; val shown = lists.getValue(show).filter { it.name.contains(ask["q"].orEmpty(), true) }
        val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0); val here = lists.getValue(CloudAsk.ALL); val at = if (copying) (since / 700).toInt() else 0
        return j(
            "ok" to true, "at" to maxOf(began - 3600, cloudAt / 1000), "now" to now, "running" to (copying || clock() - cloudAt < 1500), "copying" to copying, "done" to at, "todo" to if (copying) cloudGames.size else 0,
            "game" to if (copying) stored[cloudGames[at]].name else "", "error" to "", "show" to show, "auto" to true, "games" to here.size, "files" to here.sumOf { it.files }, "size" to room(here.sumOf { it.size }), "copied" to here.count(::fresh),
            "counts" to JSONObject().apply { lists.forEach { (key, games) -> put(key, games.size) } }, "total" to shown.size, "offset" to offset,
            "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)).map { g ->
                j("appid" to 900000700 + g.i, "name" to g.name, "files" to g.files, "size" to room(g.size), "copied" to (cloudDone[g.i] ?: if (g.copied < 0) 0L else began - g.copied * 86_400L), "fresh" to fresh(g), "gone" to g.gone, "installed" to g.here)
            },
        )
    }

    /** Copies one game or everything that has no current copy; on paper only. */
    private fun cloudSave(appid: Int) {
        cloudGames = if (appid > 0) stored.filter { it.i == appid - 900000700 && !it.gone }.map { it.i } else stored.filter { !it.gone && it.i !in cloudDone && (it.copied < 0 || it.changed) }.map { it.i }
        cloudAt = clock() - 1500; cloudCopy = clock()
    }

    // the mods from the Workshop (v3.5.9), all invented; days = changed so long ago, size in KB, copied = so many days ago, -1 = never, old = a newer version is on the PC since
    private class Mod(val i: Int, val name: String, val game: String, val state: String, val days: Int, val size: Int, val copied: Int = -1, val old: Boolean = false, val since: Boolean = false, val here: Boolean = true)
    private val mods = listOf(
        Mod(0, "Realistic Paperwork", "Dungeon Tax Office", "gone", 2, 1800, 3), Mod(1, "Goats, but Louder", "Goat Accountant", "gone", 41, 7400, 60, here = false),
        Mod(2, "HD Loading Bar", "Endless Loading Screen", "waits", 1, 412_000, 40, old = true, since = true), Mod(3, "Even Slower Trains", "Train Simulator 1887", "fresh", 3, 22_600, since = true),
        Mod(4, "Dark Mode for Ledgers", "Goat Accountant", "ok", 90, 2, 60), Mod(5, "Coffee Machine Overhaul", "Dungeon Tax Office", "ok", 200, 96_400, 60),
        Mod(6, "Backpack for Your Backpack", "Hoarder's Backpack", "ok", 700, 5120), Mod(7, "Undo Button (Cursed)", "Quick Save, Regret Later", "left", 300, 640, 120, here = false),
    )
    private var modsAt = 0L; private var modsCopy = 0L; private var modsTodo = emptyList<Int>(); private val modsDone = mutableMapOf<Int, Long>()

    private fun mods(ask: Map<String, String>): JSONObject {
        val since = clock() - modsCopy; val copying = since < 700L * modsTodo.size
        if (!copying && modsCopy > 0) { modsTodo.forEach { modsDone[it] = modsCopy / 1000 }; modsCopy = 0 }
        fun copy(x: Mod) = when { x.i in modsDone -> "good"; x.copied < 0 -> "none"; x.old -> "old"; else -> "good" }
        fun room(kb: Int) = if (kb >= 1024) String.format(Texts.locale, "%.1f MB", kb / 1024.0) else "$kb KB"
        val all = mods.filter { it.state != ModAsk.LEFT }; val here = mods.filter { it.here }
        val lists = ModAsk.SHOWS.associateWith { key -> when (key) { ModAsk.ALL -> all; ModAsk.SINCE -> all.filter { it.since }; ModAsk.OPEN -> here.filter { copy(it) != "good" }; else -> mods.filter { it.state == key } } }
        val show = ask["show"]?.takeIf { it in lists } ?: ModAsk.ALL; val shown = lists.getValue(show).filter { "${it.name} ${it.game}".contains(ask["q"].orEmpty(), true) }
        val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0); val at = if (copying) (since / 700).toInt() else 0
        return j(
            "ok" to true, "at" to maxOf(began - 3600, modsAt / 1000), "now" to now, "running" to (copying || clock() - modsAt < 1500), "copying" to copying, "done" to at, "todo" to if (copying) modsTodo.size else 0,
            "mod" to if (copying) mods[modsTodo[at]].name else "", "error" to "", "show" to show, "auto" to false, "mods" to here.size, "games" to here.distinctBy { it.game }.size, "size" to room(here.sumOf { it.size }),
            "gone" to lists.getValue(ModAsk.GONE).size, "copied" to here.count { copy(it) == "good" }, "counts" to JSONObject().apply { lists.forEach { (key, rows) -> put(key, rows.size) } }, "total" to shown.size, "offset" to offset,
            "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)).map { x ->
                j("item" to "${900000800 + x.i}", "appid" to 0, "name" to x.name, "game" to x.game, "state" to x.state, "sure" to true, "changed" to began - x.days * 86_400L, "gone_at" to if (x.state == ModAsk.GONE) began - x.days * 86_400L else 0L,
                    "size" to room(x.size), "here" to x.here, "copy" to copy(x), "copied" to (modsDone[x.i] ?: if (x.copied < 0) 0L else began - x.copied * 86_400L), "since" to x.since)
            },
        )
    }

    /** Copies one mod or every one without a current copy; on paper only. */
    private fun modsSave(item: String) {
        modsTodo = mods.filter { it.here && if (item.isNotEmpty()) "${900000800 + it.i}" == item else it.i !in modsDone && (it.copied < 0 || it.old) }.map { it.i }
        modsAt = clock() - 1500; modsCopy = clock()
    }

    // games from other shops (v3.5.6): three of them are the games of this demo, the rest is invented
    private var shopsAt = 0L
    private val elsewhere by lazy {
        val steam = rows.filter { !it.hidden }
        listOf(
            OtherRow("Airship Tax Return", listOf("Epic Games"), false, 0, 0, 0, true), OtherRow("Free Every Thursday", listOf("Epic Games", "GOG"), false, 0, 0, 0, true), OtherRow("Good Old Goat", listOf("GOG"), true, 1260, 0, 0, true),
            OtherRow(steam[0].name, listOf("Epic Games"), true, 45, steam[0].appid, 0, true), OtherRow(steam[2].name + " Ultimate Edition", listOf("GOG"), false, 0, steam[2].appid, 0, false),
            OtherRow(steam[4].name, listOf("Epic Games", "Amazon Games"), false, 0, steam[4].appid, 0, true), OtherRow("Prime Example", listOf("Amazon Games"), false, 0, 0, 0, true), OtherRow("Wishful Thinking Deluxe", listOf("GOG"), false, 0, 0, 900000306, true),
        ).sortedBy { it.name.lowercase() }
    }

    private fun otherShops(ask: Map<String, String>): JSONObject {
        val all = elsewhere.filter { r -> rows.none { it.hidden && it.appid == r.appid } }
        val lists = mapOf(OtherAsk.ALL to all, OtherAsk.STEAM to all.filter { it.appid > 0 }, OtherAsk.WISH to all.filter { it.wish > 0 }, OtherAsk.ONLY to all.filter { it.appid == 0 }, OtherAsk.TWICE to all.filter { it.shops.size > 1 }, OtherAsk.HERE to all.filter { it.here })
        val show = ask["show"]?.takeIf { it in lists } ?: OtherAsk.ALL; val shown = lists.getValue(show).filter { it.name.contains(ask["q"].orEmpty(), true) }
        val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0)
        return j(
            "ok" to true, "at" to maxOf(began - 3600, shopsAt / 1000), "now" to now, "running" to (clock() - shopsAt < 1500), "error" to "", "show" to show,
            "launchers" to listOf("Epic Games Launcher" to "Epic Games", "GOG Galaxy" to "GOG", "Heroic Games Launcher" to "", "Amazon Games" to "Amazon Games").map { (name, shop) ->
                val n = all.count { shop in it.shops }; j("name" to name, "state" to if (n > 0) "ok" else "missing", "games" to n)
            },
            "counts" to JSONObject().apply { lists.forEach { (key, games) -> put(key, games.size) } }, "total" to shown.size, "offset" to offset,
            "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)).map { j("name" to it.name, "shops" to it.shops, "here" to it.here, "minutes" to it.minutes, "appid" to it.appid, "wish" to it.wish, "sure" to it.sure) },
        )
    }

    // programs that start with the games (v3.5.8), all invented; the numbers are games of this demo
    private val helperGames by lazy { rows.filter { !it.hidden } }
    private val helpers by lazy {
        fun one(id: String, name: String, state: String, scope: String, after: Boolean = false, wait: Int = 0, end: String = "close", trouble: String = "") = Companion(id, name, state != "off", state, trouble, scope, emptyList(), 0, after, wait, end)
        mutableListOf(
            one("a1a1a1", "Clip Hoarder", "running", "all"), one("b2b2b2", "Goat Voice Chat", "running", "but", end = "leave"), one("c3c3c3", "Mod Juggler", "failed", "only", trouble = "missing"),
            one("d4d4d4", "Pizza Timer", "off", "only", wait = 30, end = "force"), one("e5e5e5", "Save Game Backup", "ready", "all", after = true, wait = 10),
        )
    }

    private fun companions(): JSONObject {
        val mine = mapOf("b2b2b2" to listOf(1), "c3c3c3" to listOf(2, 3), "d4d4d4" to listOf(0)); val first = helperGames[0]
        fun seen(places: List<Int>?) = places.orEmpty().map { helperGames[it] }.filter { !it.hidden }.map { it.name }
        fun past(ago: Int, name: String, what: String, game: String = first.name) = j("at" to began - ago, "name" to name, "game" to game, "what" to what)
        return j(
            "ok" to true, "loaded" to true, "now" to now, "auto" to true, "watch" to true,
            "items" to helpers.map { j("id" to it.id, "name" to it.name, "on" to it.on, "state" to it.state, "trouble" to it.trouble, "scope" to it.scope, "games" to seen(mine[it.id]), "more" to 0, "when" to if (it.after) "stop" else "start", "wait" to it.wait, "end" to it.end) },
            "past" to if (first.hidden) emptyList() else listOf(past(600, "Mod Juggler", "missing"), past(601, "Goat Voice Chat", "started"), past(602, "Clip Hoarder", "started"), past(9000, "Save Game Backup", "started"), past(9010, "Clip Hoarder", "closed")),
        )
    }

    // the trophy cabinet (v3.4.3): the same invented achievements as on the pages of the games
    private var trophyAt = 0L
    private val feats = listOf("Nobody Asked for This", "Read the Manual", "Slept Through the Tutorial", "One More Turn, Honest", "Fell off the Map", "Paid the Bill", "Hugged the Final Boss", "Still Loading", "Beat It with a Banana", "Lost Every Sock", "Found the Exit", "Touched Grass", "Broke the Fourth Wall")
    private fun trophies(ask: Map<String, String>): JSONObject {
        class Won(val game: Int, val n: Int) { val percent = rarity(n, rows[game].total); val points get() = 100 / percent }
        val own = ask["own"] == "1"; val had = rows.indices.filter { rows[it].ach > 0 && !rows[it].hidden }
        val games = had.filter { !own || it % 3 != 1 }; val won = games.flatMap { i -> (0 until rows[i].ach).map { Won(i, it) } }.sortedBy { it.percent }
        fun json(x: Won) = feats[(x.game * 5 + x.n) % feats.size].let { j("id" to "${rows[x.game].appid}/0/${x.n}", "appid" to rows[x.game].appid, "name" to "$it · ${rows[x.game].name}", "title" to it, "game" to rows[x.game].name, "text" to "Demo", "percent" to x.percent) }
        val only = ask["game"]?.toIntOrNull() ?: 0; val asked = won.filter { only == 0 || rows[it.game].appid == only }
        val lists = mapOf(
            TrophyAsk.RAREST to asked.map(::json),
            TrophyAsk.GAMES to won.groupBy { it.game }.toList().sortedByDescending { (_, all) -> all.sumOf { it.points } }.map { (i, all) ->
                j("appid" to rows[i].appid, "name" to rows[i].name, "unlocked" to all.size, "of" to rows[i].total, "points" to Math.round(all.sumOf { it.points }), "rare" to all.count { it.percent <= 5 }, "rarest" to all.minOf { it.percent })
            },
            TrophyAsk.NEWS to asked.filter { it.n == rows[it.game].ach - 1 }.sortedBy { it.game }.map { json(it).put("at", began - 7200 - it.game * 90_000L) },
        )
        val show = ask["show"]?.takeIf { it in TrophyAsk.SHOWS } ?: TrophyAsk.RAREST; val shown = lists.getValue(show).filter { it.text("name").contains(ask["q"].orEmpty(), true) }
        val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0); val since = clock() - trophyAt; val limits = listOf(1, 5, 10, 25, 100)
        return j(
            "ok" to true, "at" to maxOf(began - 3600, trophyAt / 1000), "now" to now, "running" to (since < 3000), "done" to if (since < 3000) had.size * since / 3000 else 0, "todo" to if (since < 3000) had.size else 0, "error" to "",
            "show" to show, "own" to own, "game" to only, "unlocked" to won.size, "points" to Math.round(won.sumOf { it.points }), "perfect" to games.count { rows[it].ach == rows[it].total }, "left_out" to had.size - games.size,
            "steps" to limits.mapIndexed { i, to -> j("to" to to, "n" to won.count { it.percent <= to && (i == 0 || it.percent > limits[i - 1]) }) },
            "counts" to JSONObject().apply { lists.forEach { (key, all) -> put(key, all.size) } }, "total" to shown.size, "offset" to offset, "items" to shown.drop(offset).take(maxOf(0, ask["limit"]?.toIntOrNull() ?: 50)),
        )
    }

    private fun friendAch(ask: Map<String, String>): JSONObject {
        fun q(name: String) = ask[name].orEmpty()
        val by = q("by").takeIf { it == "perfect" || it == "average" } ?: "unlocked"; val both = q("played") == "1"; val at = now - 1500
        val view = q("view").takeIf { it in setOf(FriendAsk.GAMES, FriendAsk.TOGETHER, AchAsk.GAME) } ?: FriendAsk.FRIENDS
        val out = j("ok" to true, "view" to view, "by" to by, "played" to both, "now" to now)
        val good = pals.filter { it.state == "ok" }; val played = rows.indices.filter { rows[it].total > 0 }
        val items: List<JSONObject> = when (view) {
            FriendAsk.FRIENDS -> {
                fun person(p: Pal): JSONObject {
                    val begun = played.filter { p.count(it) > 0 }
                    return j(
                        "id" to p.id, "name" to p.name, "me" to (p === own), "state" to "ok", "unlocked" to begun.sumOf { p.count(it) }, "perfect" to begun.count { p.count(it) == rows[it].total },
                        "average" to if (begun.isEmpty()) 0.0 else begun.map { 100.0 * p.count(it) / rows[it].total }.average(), "started" to begun.size, "shared" to if (p === own) 0 else p.minutes.count { it >= 0 },
                    )
                }
                val me = person(own); val all = (good.map(::person) + me).sortedByDescending { it.optDouble(by) }
                all.forEachIndexed { i, p -> p.put("place", i + 1).put("ahead", p.optDouble(by) - me.optDouble(by)) }
                val i = all.indexOf(me)
                all.getOrNull(i - 1)?.let { out.put("above", it) }; all.getOrNull(i + 1)?.let { out.put("below", it) }
                out.put("me", me).put("counted", all.size)
                all + pals.filter { it.state != "ok" }.map { j("id" to it.id, "name" to it.name, "me" to false, "state" to "private", "place" to 0) }
            }
            FriendAsk.GAMES -> played.mapNotNull { i ->
                val who = good.filter { it.minutes[i] >= 0 }; val best = who.maxByOrNull { it.count(i) } ?: return@mapNotNull null
                val mine = own.count(i); val top = best.count(i)
                if (both && (mine == 0 || top == 0)) null else j(
                    "appid" to rows[i].appid, "name" to rows[i].name, "total_ach" to rows[i].total, "mine" to mine, "place" to if (mine > 0) 1 + who.count { it.count(i) > mine } else 0, "owners" to who.size + 1,
                    "best" to if (top > 0) best.name else "", "best_count" to top, "best_id" to if (top > 0) best.id else "",
                )
            }.sortedByDescending { maxOf(it.optInt("mine"), it.optInt("best_count")) }
            FriendAsk.TOGETHER -> {
                val pal = pals.firstOrNull { it.id == q("with") }
                pal?.let { out.put("friend", j("id" to it.id, "name" to it.name, "state" to if (it.state == "ok") "ok" else "private", "at" to at)) }
                val games = if (pal?.state != "ok") emptyList() else played.filter { pal.minutes[it] >= 0 && !(both && (own.count(it) == 0 || pal.count(it) == 0)) }
                    .map { j("appid" to rows[it].appid, "name" to rows[it].name, "total_ach" to rows[it].total, "mine" to own.count(it), "theirs" to pal.count(it)) }.sortedByDescending { maxOf(it.optInt("mine"), it.optInt("theirs")) }
                fun more(g: JSONObject) = g.optInt("mine") - g.optInt("theirs")
                out.put("common", games.size).put("more", games.count { more(it) > 0 }).put("less", games.count { more(it) < 0 })
                games.filter { when (q("show")) { "ahead" -> more(it) > 0; "behind" -> more(it) < 0; else -> true } }
            }
            else -> {
                val i = played.firstOrNull { "${rows[it].appid}" == q("appid") }; val owners = if (i == null) emptyList() else good.filter { it.minutes[i] >= 0 }.sortedByDescending { it.count(i) }
                val pal = owners.firstOrNull { it.id == q("with") } ?: owners.firstOrNull()
                val all = if (i == null || pal == null) emptyList() else (0 until rows[i].total).toList()
                fun group(a: Int) = if (own.has(i!!, a)) { if (pal!!.has(i, a)) "both" else "mine" } else if (pal!!.has(i!!, a)) "theirs" else "nobody"
                val groups = all.map(::group); fun n(vararg g: String) = groups.count { it in g }
                pal?.let { out.put("friend", j("id" to it.id, "name" to it.name, "state" to "ok", "at" to 0)) }
                out.put("appid", q("appid").toIntOrNull() ?: 0).put("name", i?.let { rows[it].name }.orEmpty()).put("loading", false).put("error", "")
                out.put("friends", JSONArray(owners.map { j("id" to it.id, "name" to it.name, "unlocked" to it.count(i!!)) }))
                out.put("all", all.size).put("mine", n("mine", "both")).put("theirs", n("theirs", "both")).put("both", n("both")).put("mine_closed", false).put("theirs_closed", false)
                all.filter { q("has").let { h -> h.isEmpty() || h == "all" || h == groups[it] } }.map { a ->
                    val secret = a % 9 == 8 && !own.has(i!!, a)
                    j(
                        "name" to "${rows[i!!].name} #${a + 1}", "text" to if (secret) "" else "Demo", "secret" to secret, "percent" to rarity(a, rows[i].total),
                        "mine" to if (own.has(i, a)) now - (a + 1) * 86_400L else -1, "theirs" to if (!pal!!.has(i, a)) -1 else if (a % 7 == 6) 0 else now - (a + 3) * 172_800L,
                    )
                }
            }
        }.filter { it.text("name").contains(q("q"), true) }
        val done = if (friendAchAt == 0L) pals.size else ((clock() - friendAchAt) / 800).toInt(); val running = done < pals.size
        out.put("reading", j("running" to running, "done" to minOf(done, pals.size), "total" to pals.size, "error" to "", "at" to at, "open" to good.size, "closed" to pals.size - good.size))
        val offset = maxOf(0, q("offset").toIntOrNull() ?: 0)
        return out.put("total", items.size).put("offset", offset).put("items", JSONArray(items.drop(offset).take(q("limit").toIntOrNull() ?: 50)))
    }

    // the game night (v3.6.7): the same invented friends, and what the shop would say about the games
    /** [i]: its place in [rows], -1 = only the friends in [owners] have it. [kinds] as on the PC, "share" = one copy is enough. */
    private class NightDemo(val i: Int, val kinds: String, val reviews: Int, val price: Int, val cut: Int = 0, val appid: Int = 0, val name: String = "", val owners: String = "")
    private val nightGames = listOf(
        NightDemo(0, "online coop", 94, 1499, 25), NightDemo(1, "online coop share", 88, 1999), NightDemo(3, "online coop couch share", 91, 1299), NightDemo(5, "online versus", 79, 0),
        NightDemo(7, "online versus lan", 72, 999, 50), NightDemo(9, "online coop", 85, 2499), NightDemo(11, "couch versus share", 97, 499), NightDemo(-1, "online coop versus", 93, 1950, 40, 900000301, "Moose on a Bus", "toast gertrude owl"),
        NightDemo(-1, "online versus", 81, 0, 0, 900000302, "Duck Diplomacy", "toast owl"),
    )
    private var nightWith = listOf("toast", "gertrude")
    private var nightAt = 0L // "Read again" was tapped; the invented reading takes four seconds
    private val nights = mutableListOf("Sofa" to listOf("toast", "gertrude", "owl"), "Lunch break" to listOf("gertrude", "bob"))

    private fun night(ask: Map<String, String>): JSONObject {
        fun q(name: String, all: List<String>) = ask[name]?.takeIf { it in all } ?: all[0]
        val kind = q("kind", NightAsk.KINDS); val show = q("show", NightAsk.SHOWS); val played = q("played", NightAsk.PLAYED); val sort = q("sort", NightAsk.SORTS)
        val with = ask["with"]?.split(",")?.filter { id -> pals.any { it.id == id } } ?: nightWith
        val group = pals.filter { it.id in with && it.state != "private" }
        class One(val g: NightDemo) {
            val appid = if (g.i < 0) g.appid else rows[g.i].appid; val name = if (g.i < 0) g.name else rows[g.i].name; val free = g.price == 0
            private fun time(p: Pal) = if (g.i < 0) (if (p.id in g.owners) 240 else -1) else p.minutes.getOrElse(g.i) { 0 }
            val missing = (if (g.i < 0) listOf("") else emptyList()) + group.filter { time(it) < 0 }.map { it.name }
            val state = when { missing.isEmpty() || free -> "all"; "share" in g.kinds -> "share"; missing.size == 1 -> "buy"; else -> "" }
            val times = group.map { maxOf(0, time(it)) } + if (g.i < 0) 0 else (rows[g.i].hours * 60).toInt()
            fun json() = j("appid" to appid, "name" to name, "state" to state, "missing" to JSONArray(missing), "free" to free, "minutes" to times.sum(), "reviews" to g.reviews, "price" to if (missing.isEmpty() || free) "" else euro(g.price), "cut" to if (missing.isEmpty()) 0 else g.cut)
        }
        val fit = if (group.isEmpty()) emptyList() else nightGames.map(::One).filter { it.state.isNotEmpty() && (kind == NightAsk.ANY || kind in it.g.kinds.split(" ")) && (played == NightAsk.ANY || it.times.all { m -> if (played == "new") m == 0 else m > 0 }) }
        val games = fit.filter { show == NightAsk.ANY || it.state == show }.filter { it.name.contains(ask["q"].orEmpty(), true) }.sortedWith(when (sort) {
            "fresh" -> compareBy { it.times.sum() }; "liked" -> compareByDescending { it.g.reviews }; "name" -> compareBy { it.name }; "price" -> compareBy { if (it.state == "buy") it.g.price else 0 }; else -> compareByDescending { it.times.sum() }
        })
        val all = pals.size + 1; val done = if (nightAt == 0L) all else ((clock() - nightAt) / 800).toInt(); val offset = maxOf(0, ask["offset"]?.toIntOrNull() ?: 0)
        val out = j(
            "ok" to true, "kind" to kind, "show" to show, "played" to played, "sort" to sort, "most" to 20, "left" to 0, "now" to now, "me" to "ok",
            "people" to pals.map { j("id" to it.id, "name" to it.name, "state" to it.state, "chosen" to (it.id in with)) }, "groups" to nights.map { (name, ids) -> j("name" to name, "ids" to JSONArray(ids)) },
            "counts" to JSONObject().apply { for (s in NightAsk.STATES) put(s, fit.count { it.state == s }) }, "reading" to j("running" to (done < all), "step" to if (done < pals.size) "people" else "store", "done" to minOf(done, all), "total" to all, "error" to ""),
            "total" to games.size, "offset" to offset, "items" to games.drop(offset).take(ask["limit"]?.toIntOrNull() ?: 50).map { it.json() },
        )
        if (ask["roll"] == "1" && games.isNotEmpty()) out.put("drawn", games.random().json())
        if (ask["text"] == "1") out.put("text", (listOf(t("ng_title") + ": " + group.joinToString { it.name }) + games.map { "• " + it.name }).joinToString("\n"))
        return out
    }

    private fun friends(ask: Map<String, String>): JSONObject {
        fun q(name: String) = ask[name].orEmpty()
        val recent = q("by") == "recent"; val both = q("played") == "1"; val at = now - 1800
        fun Pal.time(i: Int) = if (recent) minutes[i] / 3 else minutes[i]
        fun mine(i: Int) = (rows[i].hours * if (recent) 30 else 60).toInt()
        val view = q("view").takeIf { it in setOf(FriendAsk.GAMES, FriendAsk.TOGETHER) } ?: FriendAsk.FRIENDS
        val out = j("ok" to true, "view" to view, "by" to if (recent) "recent" else "total", "played" to both, "now" to now)
        val items: List<JSONObject> = when (view) {
            FriendAsk.FRIENDS -> {
                fun person(id: String, name: String, times: List<Int>, half: Int) = j(
                    "id" to id, "name" to name, "me" to name.isEmpty(), "state" to "ok", "at" to at, "minutes" to times.sum(), "recent" to times.sum() / half, "games" to times.size, "shared" to if (name.isEmpty()) 0 else times.size,
                )
                fun JSONObject.value() = optInt(if (recent) "recent" else "minutes")
                val me = person("me", "", rows.map { (it.hours * 60).toInt() }, 2)
                val all = (pals.filter { it.state == "ok" }.map { p -> person(p.id, p.name, p.minutes.filter { it >= 0 }, 3) } + me).sortedByDescending { it.value() }
                all.forEachIndexed { i, p -> p.put("place", i + 1).put("ahead", p.value() - me.value()) }
                val i = all.indexOf(me)
                all.getOrNull(i - 1)?.let { out.put("above", it) }; all.getOrNull(i + 1)?.let { out.put("below", it) }
                out.put("me", me).put("counted", all.size)
                all + pals.filter { it.state != "ok" }.map { j("id" to it.id, "name" to it.name, "me" to false, "state" to it.state, "at" to at, "place" to 0) }
            }
            FriendAsk.GAMES -> rows.indices.mapNotNull { i ->
                val who = pals.filter { it.state == "ok" && it.minutes[i] >= 0 }; val best = who.maxByOrNull { it.minutes[i] } ?: return@mapNotNull null
                val own = mine(i); val top = best.time(i)
                if (both && (own == 0 || top == 0)) null else j(
                    "appid" to rows[i].appid, "name" to rows[i].name, "mine" to own, "place" to if (own > 0) 1 + who.count { it.time(i) > own } else 0, "owners" to who.size + 1,
                    "best" to if (top > 0) best.name else "", "best_minutes" to top,
                )
            }.sortedByDescending { maxOf(it.optInt("mine"), it.optInt("best_minutes")) }
            else -> {
                val pal = pals.firstOrNull { it.id == q("with") }
                pal?.let { out.put("friend", j("id" to it.id, "name" to it.name, "state" to it.state, "at" to at)) }
                val games = if (pal?.state != "ok") emptyList() else rows.indices.filter { pal.minutes[it] >= 0 && !(both && (mine(it) == 0 || pal.time(it) == 0)) }
                    .map { j("appid" to rows[it].appid, "name" to rows[it].name, "mine" to mine(it), "theirs" to pal.time(it)) }.sortedByDescending { maxOf(it.optInt("mine"), it.optInt("theirs")) }
                fun more(g: JSONObject) = g.optInt("mine") - g.optInt("theirs")
                out.put("common", games.size).put("more", games.count { more(it) > 0 }).put("less", games.count { more(it) < 0 })
                games.filter { when (q("show")) { "ahead" -> more(it) > 0; "behind" -> more(it) < 0; else -> true } }
            }
        }.filter { it.text("name").contains(q("q"), true) }
        val done = if (friendsAt == 0L) pals.size else ((clock() - friendsAt) / 800).toInt(); val running = done < pals.size
        val good = pals.count { it.state == "ok" }; val offset = maxOf(0, q("offset").toIntOrNull() ?: 0)
        out.put("reading", j("running" to running, "done" to minOf(done, pals.size), "total" to pals.size, "error" to "", "at" to at, "open" to good, "closed" to pals.size - good))
        return out.put("total", items.size).put("offset", offset).put("items", JSONArray(items.drop(offset).take(q("limit").toIntOrNull() ?: 50)))
    }

    // ---- news of the games (invented as well; the same ones as on the iPhone) ----
    private class DemoPost(val row: Int, val days: Int, val kind: String, val title: String, vararg val blocks: Pair<String, String>) { var read = days > 7 }
    private val stories = listOf(
        DemoPost(0, 1, "patch", "Update 1.4: The potatoes strike back", "p" to "The harvest was too easy. We have talked to the potatoes.", "h" to "Changes", "li" to "Potatoes now need a day off after 14 hours of growing.", "li" to "The tractor no longer drives through the bank.", "li" to "The bank no longer drives through the tractor."),
        DemoPost(1, 2, "patch", "Hotfix 2.0.7", "li" to "Deadlines no longer move while you look at them.", "li" to "The dragon hands in its tax return on time."),
        DemoPost(4, 3, "news", "The missing sock has been found", "p" to "After 412 days of searching, a player found the second sock behind the dryer. It does not fit.", "q" to "I have no more goals in life. (The player)"),
        DemoPost(3, 5, "news", "Oat milk comes to the deep sea", "p" to "From next week on, all submarines serve oat milk. The sharks were asked and said nothing."),
        DemoPost(2, 8, "patch", "Version 0.9: Goats can now divide", "p" to "Until now the goats could only add and eat.", "li" to "New: long division, short temper.", "li" to "Fixed: receipts were eaten before they were booked."),
        DemoPost(5, 12, "news", "The big race takes place in 2031", "p" to "Our snails have started. We will keep you informed about every centimetre."),
        DemoPost(7, 20, "patch", "Patch 3.3.3", "li" to "The traffic light turns green now. Sometimes.", "li" to "Removed the horn. You know why."),
        DemoPost(6, 33, "news", "Office hours over the holidays", "p" to "The tax office stays closed. The interest does not."),
        DemoPost(10, 47, "patch", "Service Pack 1", "li" to "Row 1,048,577 is no longer a boss fight.", "li" to "The final boss accepts CSV files."),
    )
    private val stars = mutableSetOf(FIRST)

    private fun json(p: DemoPost) = j(
        "appid" to rows[p.row].appid, "game" to rows[p.row].name, "id" to "demo${stories.indexOf(p)}", "title" to p.title, "date" to began - p.days * 86_400L, "kind" to p.kind,
        "source" to "Demo", "text" to p.blocks[0].second, "url" to "", "read" to p.read, "star" to (rows[p.row].appid in stars),
    )

    private fun posts(appid: Int, view: String, words: String, unread: Boolean, starred: Boolean, offset: Int, limit: Int): JSONObject {
        val found = stories.filter {
            val r = rows[it.row]
            (appid == 0 || r.appid == appid) && (view.isEmpty() || view == "all" || it.kind == view) && (!unread || !it.read) && (!starred || r.appid in stars) &&
                (it.title.contains(words, true) || r.name.contains(words, true) || words == "${r.appid}")
        }
        return j(
            "ok" to true, "total" to found.size, "offset" to offset, "unread" to stories.count { !it.read }, "press" to false, "items" to found.drop(maxOf(0, offset)).take(maxOf(0, limit)).map(::json),
            "games" to rows.size, "read" to rows.size, "running" to false, "done" to 0, "all" to 0, "last" to now, "error" to "", "star" to (appid in stars), "on" to true, "open_reads" to true,
        )
    }

    private fun wholePost(id: String): JSONObject {
        val p = stories.getOrNull(id.removePrefix("demo").toIntOrNull() ?: -1) ?: missing()
        return json(p).put("ok", true).put("blocks", JSONArray(p.blocks.map { JSONArray(listOf(it.first, it.second)) })).put("cut", false).put("translated", false).put("open_reads", true)
    }

    private fun marked(b: JSONObject): JSONObject {
        val what = b.text("do")
        when {
            what == "read" && b.optBoolean("all") -> stories.forEach { it.read = true }
            what == "read" || what == "unread" -> (stories.getOrNull(b.text("id").removePrefix("demo").toIntOrNull() ?: -1) ?: missing()).read = what == "read"
            what == "star" -> if (b.optBoolean("on", true)) stars += b.optInt("appid") else stars -= b.optInt("appid")
        }
        return j("ok" to true)
    }

    // ---- voice commands ----
    /** The demo only knows the example sentences and the names of its games; the understanding itself is the work of a PC. */
    private fun voice(said: String): JSONObject {
        if (said.isBlank()) return j("ok" to true, "hints" to rows.map { it.name })
        fun plain(s: String) = s.lowercase(Locale.ROOT).map { if (it.isLetterOrDigit()) it else ' ' }.joinToString("").split(' ').filter { it.isNotEmpty() }
        fun rest(key: String) = plain(t(key).replace("%1\$s", " "))
        val words = plain(said); val all = words.joinToString(" "); val on = running()
        fun same(key: String) = all == rest(key).joinToString(" ")
        fun has(key: String) = rest(key).let { r -> r.isNotEmpty() && r.all { w -> w in words || (w.length > 3 || w.any { it.code > 0x2E80 }) && w in all } }
        fun answer(kind: String, sure: Boolean, vararg more: Pair<String, Any?>) = j("ok" to true, "heard" to said.trim(), "kind" to kind, "sure" to sure, "note" to "", "games" to emptyList<JSONObject>(), *more)
        when {
            same("vo_ex_all") -> return answer("stop_all", true)
            same("vo_ex_part") -> return answer("start", true, "part" to "playtime")
            same("vo_ex_status") -> return answer("status", true)
        }
        words.firstNotNullOfOrNull { w -> Regex("\\d+").find(w)?.value?.toIntOrNull()?.takeIf { it in 1..32 } }?.let { if (rows.none { r -> r.name.lowercase(Locale.ROOT) in said.lowercase(Locale.ROOT) }) return answer("slots", true, "value" to it) }
        val full = rows.filter { plain(it.name).joinToString(" ") in all }
        val hits = full.ifEmpty { rows.filter { r -> plain(r.name).any { it.length > 3 && it in all } } }
        if (hits.isEmpty()) return answer("unknown", false)
        val kind = if (has("vo_ex_stop")) "game_stop" else if (has("vo_ex_open")) "open" else "game_start"
        return answer(kind, full.size == 1, "games" to hits.take(5).map { j("appid" to it.appid, "name" to it.name, "state" to if (it in on) "running" else if (it.done) "done" else "") })
    }

    // ---- commands ----
    private val news = ArrayList<JSONObject>()

    private fun act(name: String, body: JSONObject): JSONObject {
        val start = name.endsWith("start")
        when (name) {
            "playtime_start", "playtime_stop" -> playtimeOn = start
            "achievements_start", "achievements_stop" -> {
                // the same rule as on a real PC: never without an explicit confirmation
                if (start && !body.optBoolean("confirm")) throw Refused(400, "confirm required")
                achievementsOn = start
            }
            "free_start", "free_stop" -> freeOn = start
            "set_playtime_slots" -> slots = body.optInt("value", slots).coerceIn(1, 32)
            "game_toggle" -> rows.filter { it.appid == body.optInt("appid") }.forEach {
                it.picked = when (body.text("want")) { "start" -> true; "stop" -> false; else -> !it.picked }
                if (body.text("want") == "start") playtimeOn = true
            }
            "game_hide", "game_unhide" -> rows.filter { it.appid == body.optInt("appid") || body.optBoolean("all") && name == "game_unhide" }.forEach { it.hidden = name == "game_hide" }
            "stop_all" -> { playtimeOn = false; achievementsOn = false; freeOn = false; boomSince = 0; cardsDone = cardsNow(); cardsAt = 0; wayAt = 0 }
            "notify_test" -> news += j("seq" to news.size + 1, "kind" to "notice", "text" to t("ios_demo_banner"))
            "library_reload", "boom_seen", "cards_load", "perfect_look" -> { }
            "perfect_again" -> {
                // the same rule as on a real PC: never without an explicit confirmation
                if (!body.optBoolean("confirm")) throw Refused(400, "confirm required")
                lost.filter { !body.has("appid") || it.row.appid == body.optInt("appid") }.forEach { lostFree += it.row.appid }
            }
            "perfect_mute" -> body.optInt("appid").let { if (body.optBoolean("value", true)) lostMuted += it else lostMuted -= it }
            "inv_show", "inv_hide" -> shown = name == "inv_show"
            "friends_load" -> friendsAt = clock()
            "friends_stop" -> friendsAt = 0
            "friend_ach_load" -> friendAchAt = clock()
            "friend_ach_stop" -> friendAchAt = 0
            "night_load" -> nightAt = clock()
            "night_stop" -> nightAt = 0
            "night_save" -> { val name = body.text("name").trim(); if (name.isEmpty() || body.text("with").isEmpty()) throw Refused(400, t("ng_pick_one")); nights.removeAll { it.first.equals(name, true) }; nights.add(0, name to body.text("with").split(",")) }
            "night_forget" -> nights.removeAll { it.first.equals(body.text("name"), true) }
            "paid_look" -> paidAt = clock()
            "wish_look" -> wishAt = clock()
            "saves_look", "shots_look" -> {}
            "shots_save" -> copyShots()
            "room_look" -> roomAt = clock()
            "room_keep" -> keepRoom(body)
            "diary_look" -> diaryAt = clock()
            "trophy_look" -> trophyAt = clock()
            "trophy_stop" -> trophyAt = 0
            "gone_look" -> goneAt = clock()
            "gone_stop" -> goneAt = 0
            "addon_look" -> addonsAt = clock()
            "addon_stop" -> addonsAt = 0
            "launch_look" -> launchAt = clock()
            "players_look" -> playersAt = clock()
            "jot_set" -> jot(body)
            "shops_look" -> shopsAt = clock()
            "shops_stop" -> shopsAt = 0
            "comp_set" -> helpers.replaceAll { if (it.id == body.text("id")) it.copy(on = body.optBoolean("on"), state = if (it.state == "running") it.state else if (body.optBoolean("on")) "ready" else "off", trouble = "") else it }
            "mods_look" -> modsAt = clock()
            "mods_save" -> modsSave(body.text("item"))
            "mods_stop" -> { modsAt = 0; modsCopy = 0 }
            "players_stop" -> playersAt = 0
            "cloud_look" -> cloudAt = clock()
            "cloud_save" -> cloudSave(body.optInt("appid"))
            "cloud_stop" -> { cloudAt = 0; cloudCopy = 0 }
            "pile_look" -> pileAt = clock()
            "pile_mark" -> markPile(body)
            "down_look" -> { }
            "down_way" -> wayAt = if (body.opt("on") as? Boolean ?: throw Refused(400, "on is missing")) clock() else 0
            "level_look" -> levelAt = clock()
            "check_look" -> { checkAt = clock(); checkOne = body.optString("probe") }
            "check_stop" -> checkAt = 0
            "level_prices" -> { shopJob = "prices"; shopAt = clock(); shopKeys = shelf.filter { !it.foil && (!it.priced || it.opened > 0) }.map(::key).toSet() }
            "level_stop" -> shopJob = ""
            "saves_all" -> backUp(900000101)
            "saves_one" -> backUp(body.optInt("appid"))
            "wish_set" -> {
                val appid = body.optInt("appid"); if (wished.none { it.optInt("appid") == appid }) throw Refused(400, "unknown game")
                wishes[appid] = Wish(body.optLong("most"), "EUR", body.optInt("cut"), body.optBoolean("low"), body.optBoolean("mute"))
            }
            "cards_start" -> if (cardsAt == 0L) cardsAt = clock()
            "cards_stop" -> { cardsDone = cardsNow(); cardsAt = 0 }
            "boom_arm" -> {
                val token = random(16).hex()
                boomKey = token to clock()
                return j("ok" to true, "token" to token, "seconds" to 120, "open" to 600, "count" to rows.size, "need_mb" to rows.size * BLOCK, "ram_free_mb" to 9_200, "ram_total_mb" to 16_384)
            }
            "boom_start" -> {
                // the same rule as on a real PC: only with the key, and only after the timer
                val key = boomKey
                if (key == null || key.first != body.text("token") || clock() - key.second < 120_000) throw Refused(409, t("boom_wait", "2:00"))
                boomKey = null; boomSince = clock()
            }
            "boom_cancel" -> boomKey = null
            "sale_hold", "sale_go_on", "sale_stop", "sale_pace" -> {
                if (sale() == null) throw Refused(400, t("sp_sale") + ": –")
                when (name) {
                    "sale_pace" -> salePause = body.optDouble("seconds").takeIf { it in 2.0..3600.0 } ?: throw Refused(400, "seconds: 2 to 3600")
                    "sale_stop" -> saleDone = SALE
                    else -> saleHeld = name == "sale_hold"
                }
            }
            "boom_stop" -> boomSince = 0
            else -> throw Refused(400, "unknown action")
        }
        write(clock(), "DEMO $name")
        return j("ok" to true, "message" to t("ios_demo_done"))
    }

    /** The demo blows nothing up: its library "starts" on paper only, but the timer is the real one. */
    private fun boom(): JSONObject {
        val on = if (boomSince == 0L) 0 else minOf(rows.size, ((clock() - boomSince) / 500).toInt())
        return j(
            "phase" to if (boomSince == 0L) "" else "running", "ready" to true, "count" to rows.size, "need_mb" to rows.size * BLOCK,
            "ram_free_mb" to 9_200 - on * BLOCK, "ram_total_mb" to 16_384, "running" to on, "failed" to 0,
        )
    }

    /** Nothing is sold here either: an invented sale that counts its pieces, and is over at some point. */
    private fun sale(): JSONObject? {
        val t = clock(); val each = (salePause * 1000).toLong()
        if (saleHeld) saleAt = t
        while (t - saleAt >= each && saleDone < SALE) { saleAt += each; saleDone++ }
        if (saleDone >= SALE) return null
        val next = if (saleHeld) 0 else (each - (t - saleAt) + 999) / 1000
        return j(
            "kind" to "sell", "done" to saleDone, "total" to SALE, "held" to saleHeld, "why" to if (saleHeld) "held" else "pause", "next" to next,
            "left" to ((SALE - saleDone - 1) * salePause).toLong() + next, "sent" to saleDone, "open" to null, "limit" to 0, "pause" to salePause,
        )
    }

    // ---- the log ----
    private val lines = ArrayDeque<String>()
    private var dropped = 0
    init { repeat(180) { n -> write(clock() - (180 - n) * 40_000L, "${rows[n % rows.size].name}: ${n / 60}:${"%02d".format(Locale.ROOT, n % 60)}:00") } }

    private fun write(at: Long, text: String) {
        lines += "${"%tT".format(Locale.ROOT, at)}  $text"
        if (lines.size > 300) { lines.removeFirst(); dropped++ }
    }

    private fun log(n: Int, after: Int?): JSONObject {
        val end = dropped + lines.size; val low = after?.coerceIn(dropped, end) ?: maxOf(dropped, end - n); val high = minOf(end, low + maxOf(0, n))
        return j(
            "ok" to true, "lines" to lines.subList(low - dropped, high - dropped).reversed(), "from" to low, "to" to high, "start" to dropped, "end" to end,
            "run" to "demo", "src" to "file", "size" to lines.sumOf { it.toByteArray().size + 1 }, "level" to "all",
        )
    }

    // ---- phones, internet and pings ----
    /** Invented phones, so that the page for managing them can be tried as well. The first one is this phone. */
    private val phones by lazy {
        fun one(id: String, name: String, os: String, role: String, ago: Int, way: String) =
            j("id" to id, "name" to name, "os" to os, "app" to BuildConfig.VERSION_NAME, "role" to role, "seen" to began - ago, "way" to way)
        mutableListOf(
            one("me", ThisPhone.name, "Android ${Build.VERSION.RELEASE}", "admin", 0, "home"),
            one("tablet", "Kitchen tablet", "Android 16", "read", 5400, "home"),
            one("old", "Phone in the sofa", "Android 13", "control", 900_000, "cloudflare"),
        )
    }

    /** It leads nowhere, so nobody comes in with it. */
    private val invitation = j("why" to "", "link" to "", "role" to "control", "minutes" to 10, "count" to 1)

    private fun managed(body: JSONObject): JSONObject {
        val what = body.text("do")
        if (what == "invite") return j("ok" to true, "invite" to invitation.apply {
            put("link", "https://demo.example/#a=${"A".repeat(43)}&i=${"E".repeat(43)}").put("role", body.text("role"))
            put("until", now + 60 * body.optInt("minutes")).put("left", body.optInt("count"))
        })
        if (what == "invite_end") { invitation.put("link", ""); return j("ok" to true) }
        val i = phones.indexOfFirst { it.text("id") == body.text("id") }
        if (i < 0) missing()
        when {
            what == "rename" -> phones[i].put("name", body.text("name"))
            what == "role" && i > 0 -> phones[i].put("role", body.text("role"))
            what == "remove" && i > 0 -> phones.removeAt(i)
            else -> throw Refused(400, t("ios_demo_banner")) // the demo keeps this phone
        }
        return j("ok" to true)
    }

    private fun net(limit: Int): JSONObject {
        val gone = listOf(Triple(2, 74, "unsure"), Triple(5, 2, ""), Triple(6, 17, "good"), Triple(11, 126, "partly"), Triple(15, 3, ""), Triple(23, 41, "good"))
        return j(
            "ok" to true,
            "pc" to j(
                "name" to t("ios_demo_pc"), "addresses" to listOf(j("ip" to "192.168.178.20", "kind" to "lan", "net" to "Ethernet")), "public_on" to true,
                "public" to j("ip" to public.ip, "country" to public.country),
            ),
            "history" to j(
                "keep" to true, "total" to gone.size, "seconds" to gone.sumOf { it.second } * 60, "longest" to gone.maxOf { it.second } * 60,
                "outages" to gone.take(maxOf(1, limit)).map { (days, minutes, verdict) ->
                    val start = began - days * 86_400 - minutes * 60
                    j("start" to start, "end" to start + minutes * 60, "seconds" to minutes * 60, "games" to 4, "verdict" to verdict, "missing" to 0)
                },
            ),
        )
    }

    /** Invented pings of the last days, and those of this visit. */
    private val pings by lazy {
        (0 until 24).flatMapTo(ArrayList()) { n ->
            val at = clock() - (24 - n) * 5 * 3_600_000L; val far = n % 5 == 3; val way = if (far) "cloudflare" else "home"
            val ms = if (far) 210.0 + n * 37 % 90 else 24.0 + n * 13 % 31
            listOf(
                j("t" to at, "dir" to "up", "ms" to ms, "way" to way, "name" to ThisPhone.name),
                j("t" to at + 400, "dir" to "down", "ms" to ms + n * 7 % 17 - 5, "way" to way, "name" to ThisPhone.name),
            )
        }
    }
    private var marked = 0L

    private fun timed(body: JSONObject): JSONObject {
        val name = body.text("name"); val out = j("ok" to true)
        fun note(at: Long, dir: String, ms: Double) { pings += j("t" to at, "dir" to dir, "ms" to ms, "way" to "", "name" to name) }
        for (shot in body.list("shots")) note(shot.optLong("t"), "up", shot.optDouble("ms", 0.0))
        if (body.text("mark") == ID && marked != 0L) maxOf(0.1, (System.nanoTime() - marked) / 1e6).let { note(clock(), "down", it); out.put("ms", it) }
        marked = if (body.optBoolean("next")) System.nanoTime() else 0
        if (marked != 0L) out.put("mark", ID)
        return out
    }

    private fun history(since: Long): JSONObject {
        val all = pings.filter { it.optLong("t") >= since }
        fun sum(dir: String): JSONObject {
            val ms = all.filter { it.text("dir") == dir }.map { it.optDouble("ms") }
            return if (ms.isEmpty()) j("count" to 0) else j("count" to ms.size, "best" to ms.min(), "mean" to ms.average(), "slowest" to ms.max())
        }
        return j("ok" to true, "keep" to true, "total" to all.size, "up" to sum("up"), "down" to sum("down"), "pings" to all)
    }

    // ---- the pages with details ----
    private fun details(): JSONObject {
        val hours = rows.sumOf { it.hours }; val sorted = rows.sortedByDescending { it.hours }; val ach = rows.filter { it.total > 0 }
        val limits = listOf(Triple("never", 0.0, 0.0), Triple("lt1", 0.0, 1.0), Triple("h1_5", 1.0, 5.0), Triple("h5_20", 5.0, 20.0), Triple("h20_100", 20.0, 100.0), Triple("h100", 100.0, null))
        val buckets = limits.map { (key, from, to) ->
            j("key" to key, "from" to from, "to" to to, "count" to rows.count { if (key == "never") it.hours == 0.0 else it.hours > 0 && it.hours >= from && it.hours < (to ?: 1e9) })
        }
        val ranked = sorted.filter { !it.hidden }.map { j("appid" to it.appid, "name" to it.name, "hours" to it.hours, "price" to 9.99, "per_hour" to 9.99 / maxOf(1.0, it.hours)) }
        val unlocked = ach.sumOf { it.ach }; val total = ach.sumOf { it.total }; val value = 9.99 * rows.size; val active = running().size
        fun above(h: Double) = floor(h / 100) * 100 + 100
        fun step(goal: Double, has: Double, perDay: Int) = j("hours" to goal, "name" to "", "place" to 0, "missing" to goal - has, "days" to (goal - has) / perDay, "beyond" to false)
        val next = above(hours); val part = hours * 0.6; val counted = hours * 0.8
        return j(
            "ok" to true,
            "stats" to j(
                "games" to rows.size, "played" to rows.count { it.hours > 0 }, "unplayed" to rows.count { it.hours == 0.0 }, "hours" to hours, "avg_hours" to hours / rows.size,
                "median_hours" to sorted[rows.size / 2].hours, "recent_hours" to hours / 2, "buckets" to buckets, "top" to ranked, "closest" to ranked.take(5), "worst" to ranked.takeLast(5),
                "achievements" to j(
                    "games" to ach.size, "unlocked" to unlocked, "total" to total, "perfect" to ach.count { it.ach == it.total }, "started" to ach.count { it.ach > 0 }, "percent" to 100.0 * unlocked / total,
                ),
                "value" to j(
                    "currency" to "EUR", "priced" to rows.size, "at_goal" to 2, "regular" to value * 2, "current" to value, "lowest" to value / 2, "chosen" to value,
                    "unplayed" to 9.99, "per_hour" to value / maxOf(1.0, hours),
                ),
            ),
            "rank" to j(
                "total_hours" to hours, "per_day" to 96, "reached" to next - 100, "games" to rows.size, "steps" to listOf(next, next + 100, next + 400).map { step(it, hours, 96) },
                "running" to active, "ladder" to null,
                "paid" to j("total_hours" to part, "running" to active / 2, "per_day" to 48, "reached" to above(part) - 100, "steps" to listOf(step(above(part), part, 48))),
                "known" to j("total_hours" to counted, "running" to active, "per_day" to 72, "reached" to above(counted) - 100, "steps" to listOf(step(above(counted), counted, 72)), "left_out" to 3),
            ),
            "party" to j(
                "reached" to listOf(j("hours" to next - 100, "name" to "", "at" to reachedAt, "total" to next - 99.8, "games" to rows.size, "view" to "all")),
                "animate" to true, "humor" to true, "picture" to j("form" to "square", "look" to "auto", "name" to "", "date" to true, "days" to true, "games" to true),
            ),
            "schedule" to j("enabled" to false, "rules" to 0, "modes" to JSONObject()),
            "review" to calendar().get(GregorianCalendar.YEAR), "cards" to cards(), "perfect" to perfect(), "invisible" to invisible(), "cost" to cost(),
        )
    }

    // ---- the trading cards: one every 30 seconds, which are minutes by the demo clock ----
    private var cardsAt = 0L; private var cardsDone = 0
    private val deal by lazy { listOf(2, 1, 3, 4).flatMapIndexed { i, n -> List(n) { rows[i] } } }
    private fun cardsNow() = if (cardsAt == 0L) cardsDone else minOf(deal.size, cardsDone + ((clock() - cardsAt) / 30_000).toInt())

    private fun cards(): JSONObject {
        val came = cardsNow()
        if (came == deal.size && cardsAt > 0) { cardsDone = came; cardsAt = 0 } // the last one is there
        val on = cardsAt > 0; val left = deal.drop(came); val next = 30 - ((clock() - cardsAt) / 1000 % 30).toInt()
        val open = left.distinct().mapIndexed { i, r ->
            j("appid" to r.appid, "name" to r.name, "drops" to left.count { it === r }, "hours" to round(r.hours * 10) / 10, "state" to if (on && i == 0) "running" else "waiting", "warm" to null, "next" to if (on && i == 0) next else null)
        }
        return j(
            "on" to on, "stopping" to false, "paused" to false, "loading" to false, "loaded" to true, "error" to "", "ready" to true, "mode" to "sweep", "hold" to true, "held" to on,
            "games" to open, "count" to open.size, "drops" to left.size, "minutes" to if (left.isEmpty()) null else left.size * 30 - if (on) 30 - next else 0, "pace" to 30, "arrived" to came, "today" to came,
            "came" to deal.take(came).mapIndexed { i, r -> j("at" to now - (came - 1 - i) * 30L, "appid" to r.appid, "name" to r.name, "card" to "${r.name} #${i + 1}", "left" to deal.drop(i + 1).count { it === r }) }.reversed(),
            "watch" to j("on" to true, "do" to "start", "at" to now - 3 * 3600, "next" to now + 9 * 3600, "games" to if (on) 0 else open.size, "drops" to if (on) 0 else left.size, "why" to if (on || left.isEmpty()) "" else "play", "min" to 1, "which" to "all"),
        )
    }

    // ---- missing trading cards: invented sets, and no page of Steam's opens ----
    private class DemoSet(val row: Int, val level: Int, val have: Int, val total: Int, val cents: Int, val foil: Boolean = false, val gone: Int = 0, var priced: Boolean = true) {
        var opened = 0L
        val top = if (foil) 1 else 5
        fun owned(card: Int) = if (card < have) 1 else 0
        fun sold(card: Int) = card >= gone
    }
    /** What a set lacks up to the next badge ("set", as a new PC wants it) or up to the last one ("level"). */
    private class DemoView(val set: DemoSet, goal: String) {
        val target = if (goal == "level") set.top else set.level + 1
        fun need(card: Int) = target - set.level - set.owned(card)
        fun cost(card: Int) = need(card) * (set.cents + card * 2)
        fun gone(card: Int) = !set.sold(card) && need(card) > 0
        val need = (0 until set.total).sumOf(::need)
        val nowhere = (0 until set.total).count(::gone)
        val onSale = (0 until set.total).filter(set::sold).sumOf(::need)
        val cost = (0 until set.total).filter(set::sold).sumOf(::cost)
        val xp = 100 * (target - set.level)
    }
    private val shelf = listOf(DemoSet(1, 2, 6, 8, 4), DemoSet(0, 0, 5, 10, 5), DemoSet(3, 1, 4, 6, 7, gone = 1), DemoSet(10, 0, 3, 9, 11), DemoSet(9, 0, 6, 7, 38, foil = true), DemoSet(5, 0, 1, 12, 6, priced = false))
    private var shopJob = ""; private var shopAt = 0L; private var shopKeys = emptySet<String>()
    private fun key(s: DemoSet) = "${rows[s.row].appid}" + if (s.foil) "f" else ""
    private fun offered() = shelf.filter { it.priced && it.opened == 0L && !it.foil }

    private fun views(goal: String, order: String) = shelf.map { DemoView(it, goal) }.sortedWith(when (order) {
        "cheap" -> compareBy { if (it.set.priced) it.cost else Int.MAX_VALUE }; "played" -> compareByDescending { rows[it.set.row].hours }; "name" -> compareBy { rows[it.set.row].name.lowercase() }; else -> compareBy { it.need }
    })

    private fun json(v: DemoView) = v.set.let { s -> val r = rows[s.row]
        j("key" to key(s), "appid" to r.appid, "name" to r.name, "foil" to s.foil, "level" to s.level, "target" to v.target, "have" to s.have, "total" to s.total, "drops" to 0, "hours" to round(r.hours * 10) / 10,
            "need" to v.need, "cost" to if (s.priced) v.cost else null, "nowhere" to v.nowhere, "xp" to v.xp, "current" to (s.priced && s.opened == 0L), "opened" to s.opened, "take" to (s in offered()),
            "at" to if (s.priced) now - 1800 else 0, "failed" to false)
    }

    private var shopRests = false
    /** A reading that is over ends. */
    private fun shopTick(): Pair<Int, Int> {
        val many = if (shopJob == "prices") shopKeys.size else shelf.size; val done = ((clock() - shopAt) / 700).toInt()
        if (shopJob.isNotEmpty() && done >= many) { if (shopJob == "prices") shelf.filter { key(it) in shopKeys }.forEach { it.priced = true; it.opened = 0 }; shopJob = "" }
        return done to many
    }

    private fun shop(one: String, words: String, offset: Int, limit: Int, goal: String, order: String): JSONObject {
        val (done, many) = shopTick()
        val list = views(goal, order); val take = list.filter { it.set in offered() }; val drops = deal.drop(cardsNow()); val xp = list.sumOf { it.xp }; val next = level(59, 0, 0)
        val all = j("ok" to true, "login" to true, "job" to shopJob, "done" to if (shopJob.isEmpty()) 0 else done, "total" to if (shopJob.isEmpty()) 0 else many, "wait" to 0, "error" to "", "at" to now - 1800, "now" to now,
            "currency" to "EUR", "level" to 5, "goal" to goal.ifEmpty { "set" }, "order" to order.ifEmpty { "fewest" }, "sets" to shelf.size, "library" to true, "suggest" to j("sets" to take.size, "pieces" to take.sumOf { it.onSale }, "cost" to take.sumOf { it.cost }),
            "round" to shelf.count { it.priced }.let { far -> j("state" to if (far == shelf.size) "done" else if (shopRests) "rest" else "run", "why" to "", "done" to far, "total" to shelf.size, "failed" to 0, "left" to 2 * (shelf.size - far), "until" to 0) })
        if (one.isNotEmpty()) {
            val s = list.firstOrNull { key(it.set) == one }
            return all.put("set", plain(s?.let(::json))).put("cards", plain(s?.let { v -> val x = v.set; List(x.total) { i ->
                j("name" to "${rows[x.row].name} #${i + 1}", "owned" to x.owned(i), "need" to v.need(i), "cost" to if (x.priced && x.sold(i)) v.cost(i) else null, "gone" to (x.priced && v.gone(i)))
            } }.orEmpty()))
        }
        all.put("gain", j(
            "sets" to list.size, "xp" to xp, "cost" to list.filter { it.set.priced }.sumOf { it.cost }, "open" to list.count { !it.set.priced }, "short" to list.count { it.nowhere > 0 }, "made" to 0, "made_xp" to 0,
            "cards" to drops.size, "games" to drops.distinct().size, "full" to shelf.count { s -> fills(s, drops) }, "full_xp" to 100 * shelf.count { s -> fills(s, drops) },
        )).put("steam", j("level" to next.getInt("level"), "xp" to next.getInt("xp"), "next" to 59, "left" to next.getInt("need_xp"), "badges" to next.getInt("need"), "cost" to if (next.getInt("short") > 0) null else next.getInt("cost"), "reaches" to reach(next.getInt("xp") + xp)))
        val found = list.filter { rows[it.set.row].name.contains(words.trim(), ignoreCase = true) }
        return all.put("rows", found.size).put("offset", offset).put("items", plain(found.drop(offset).take(limit).map(::json)))
    }

    /** The cards that still drop would complete this set. */
    private fun fills(s: DemoSet, drops: List<Row>) = !s.foil && s.total - s.have <= drops.count { it === rows[s.row] }
    private fun points(level: Int) = (level / 10).let { tens -> 100 * (10 * tens * (tens + 1) / 2 + level % 10 * (tens + 1)) }
    private fun reach(xp: Int) = (0..LevelPage.TOP).last { points(it) <= xp }

    // the Steam level (v3.3.5): an invented one, and the cheapest steps over the same shelf
    private var levelAt = 0L // Steam was asked; the invented answer takes three seconds
    private class DemoStep(val set: DemoSet, val number: Int, val cost: Int, val pieces: Int)
    private fun level(wanted: Int, offset: Int, limit: Int): JSONObject {
        shopTick() // a reading that is over ends here, too
        val level = 58; val have = 20_100; val goal = if (wanted > 0) minOf(wanted, LevelPage.TOP) else LevelPage.ten(level); val need = maxOf(0, points(goal) - have + 99) / 100
        val steps = offered().flatMap { s ->
            (1..s.top - s.level).takeWhile { n -> (0 until s.total).all { s.sold(it) || n <= s.owned(it) } }
                .map { n -> (0 until s.total).filter { n > s.owned(it) }.let { missing -> DemoStep(s, n, missing.sumOf { s.cents + it * 2 }, missing.size) } }
        }.sortedWith(compareBy({ it.cost }, { it.number })).take(need)
        val lines = steps.groupBy { it.set }.map { (s, own) ->
            j("key" to key(s), "appid" to rows[s.row].appid, "name" to rows[s.row].name, "foil" to false, "level" to s.level, "more" to own.size, "cost" to own.sumOf { it.cost }, "pieces" to own.sumOf { it.pieces }, "current" to true)
        }
        val after = have + 100 * steps.size; val job = shopJob
        return j(
            "ok" to true, "at" to maxOf(began - 2400, levelAt / 1000), "now" to now, "running" to (clock() - levelAt < 3000), "error" to "", "level" to level, "xp" to have, "into" to have - points(level), "span" to points(level + 1) - points(level),
            "gained" to 1500, "days" to 24, "on" to "", "goal" to goal, "need_xp" to maxOf(0, points(goal) - have), "need" to need, "steps" to steps.size, "free" to 0, "cost" to steps.sumOf { it.cost }, "pieces" to steps.sumOf { it.pieces },
            "short" to need - steps.size, "reaches" to maxOf(level, reach(after)), "held" to false, "unpriced" to shelf.count { !it.foil && (!it.priced || it.opened > 0) }, "opened" to shelf.count { it.opened > 0 },
            "out" to if (need > steps.size) j("foil" to shelf.count { it.foil }) else j(),
            "friends" to 5 * goal, "showcases" to goal / 10, "booster" to goal / 10 * 20, "badges" to 91, "cards_xp" to 9200, "foil_xp" to 700, "other_xp" to have - 9900, "rare" to rows[3].name, "rare_people" to 412,
            "login" to true, "job" to job, "done" to if (job.isEmpty()) 0 else ((clock() - shopAt) / 700).toInt(), "of" to if (job == "prices") shopKeys.size else 0, "wait" to 0, "trouble" to "", "cards_at" to now - 1800, "currency" to "EUR",
            "total" to lines.size, "offset" to offset, "items" to lines.drop(offset).take(limit),
        )
    }

    // the Steam check (v3.3.7): eight invented answers; a new look takes half a second for each
    private var checkAt = 0L
    private var checkOne = ""
    private fun steamCheck(): JSONObject {
        class Asked(val id: String, val group: String, val uses: String, val state: String, val ms: Int)
        val all = listOf(
            Asked("price", "public", "wp_title", "ok", 210), Asked("search", "public", "sec_free", "ok", 11_400), Asked("market", "public", "buy_title", "changed", 180), Asked("library", "key", "sec_library", "ok", 640),
            Asked("level", "key", "sl_title", "ok", 150), Asked("friends", "key", "fc_title", "ok", 170), Asked("history", "login", "pay_title", "down", 90), Asked("badges", "login", "cards_open", "ok", 480),
        )
        val todo = all.filter { checkOne.isEmpty() || it.id == checkOne }; val step = ((clock() - checkAt) / 500).toInt(); val running = checkAt > 0 && step in todo.indices
        val at = if (checkAt > 0 && !running) checkAt / 1000 else began - 3600
        fun tech(a: Asked) = if (a.state == "down") "HTTP 503 · ${a.ms} ms" else "HTTP 200 · ${if (a.group == "login" || a.id == "market") "page" else "json"} · 14 kB · ${a.ms} ms"
        fun words(a: Asked) = t("ck_s_${a.state}")
        val report = listOf(t("ck_title")) + listOf("public", "key", "login").flatMap { g ->
            listOf("", t("ck_g_$g")) + all.filter { it.group == g }.map { "  ${if (it.state == "ok") "✓" else if (it.state == "changed") "✗" else "!"} ${t("ck_p_${it.id}")} [${it.id}]: ${words(it)} (${tech(it)})" }
        }
        return j(
            "ok" to true, "at" to at, "now" to now, "running" to running, "asking" to if (running) t("ck_p_${todo[step].id}") else "", "n" to if (running) step + 1 else 0, "of" to if (running) todo.size else 0, "on" to true, "hours" to 24,
            "good" to all.count { it.state == "ok" }, "changed" to 1, "trouble" to 1, "skipped" to 0, "groups" to j("public" to t("ck_g_public"), "key" to t("ck_g_key"), "login" to t("ck_g_login")),
            "items" to all.map { j("id" to it.id, "group" to it.group, "name" to t("ck_p_${it.id}"), "uses" to t(it.uses), "state" to it.state, "text" to words(it), "why" to if (it.state == "ok") "" else t("ck_w_${it.state}"), "tech" to tech(it),
                "n" to 0, "slow" to (it.ms > 10_000), "at" to at, "since" to at, "good" to if (it.state == "ok") at else began - 90_000) },
            "report" to report.joinToString("\n"),
        )
    }

    private fun order(b: JSONObject): JSONObject {
        val keys = b.optJSONArray("keys")?.let { a -> List(a.length()) { a.optString(it) } }
        val views = views(b.text("goal"), b.text("order")).filter { if (keys == null) it.set in offered() else key(it.set) in keys }; val chosen = views.map { it.set }
        when (b.text("do")) {
            "round" -> shopRests = false
            "load", "prices" -> { shopRests = false; shopJob = b.text("do"); shopAt = clock(); shopKeys = chosen.map(::key).toSet() }
            "stop" -> { shopJob = ""; shopRests = true }
            "opened" -> chosen.forEach { it.opened = now }
            "cart" -> {
                val old = chosen.filter { !it.priced || it.opened > 0 }
                if (old.isNotEmpty()) return j("ok" to true, "ready" to false, "missing" to old.map(::key), "pages" to emptyList<Any>())
                return j("ok" to true, "ready" to true, "missing" to emptyList<Any>(), "currency" to "EUR", "pages" to views.chunked(2).map { part ->
                    j("url" to "${BuyBasket.STEAM}appid=753", "pieces" to part.sumOf { it.onSale }, "cards" to part.sumOf { it.set.total }, "cost" to part.sumOf { it.cost }, "keys" to part.map { key(it.set) })
                })
            }
            else -> missing()
        }
        return j("ok" to true)
    }

    // ---- games that lost their 100 %: row, kind, achievements back then, days ago ----
    private data class Lost(val row: Row, val kind: String, val before: Int, val days: Int)
    private val lost by lazy { listOf(Lost(rows[7], "new", 18, 1), Lost(rows[1], "new", 31, 4), Lost(rows[0], "gone", 40, 9), Lost(rows[6], "new", 40, 30)) }
    private val lostFree = mutableSetOf<Int>(); private val lostMuted = mutableSetOf<Int>()

    private fun perfect(): JSONObject {
        val today = clock() / 1000
        return j(
            "on" to true, "perfect" to rows.count { it.ach == it.total }, "open" to lost.count { it.row.ach < it.row.total }, "good" to today - 3600, "busy" to false, "error" to "", "again" to "wait", "wait_days" to 14,
            "games" to lost.map { (r, kind, before, days) ->
                j("appid" to r.appid, "name" to r.name, "kind" to kind, "before" to before, "total" to r.total, "unlocked" to r.ach, "at" to today - days * 86_400L,
                    "back" to if (r.ach == r.total) today - 20 * 86_400L else 0, "free" to if (r.appid in lostFree) today else 0, "muted" to (r.appid in lostMuted))
            },
        )
    }

    private var shown = false // on request, until the run is over

    /** Hidden from the friends as long as something idles. */
    private fun invisible(): JSONObject {
        val runs = playtimeOn || achievementsOn
        if (!runs) shown = false
        val hidden = runs && !shown
        return j("on" to true, "phase" to if (hidden) "hidden" else "idle", "status" to if (hidden) "invisible" else "", "before" to if (hidden) "online" else "",
            "sure" to hidden, "why" to "", "skip" to shown, "since" to if (hidden) clock() / 1000 - 5400 else 0, "left" to 0)
    }

    /** 60 W for 14 hours a day since 40 days. */
    private fun cost(): JSONObject {
        val days = linkedMapOf("today" to 0.5, "week" to 6.5, "month" to 20.0, "year" to 40.0, "all" to 40.0); val perDay = 0.06 * 14
        return j(
            "currency" to "EUR", "main" to "month", "typical" to true, "since" to clock() / 1000 - 40 * 86_400L, "watts" to 60, "price" to 0.373, "extra_watts" to null,
            "around" to 0.06 * 24 * 30 * 0.373, "per_thousand" to 1.6,
            "periods" to JSONObject(days.mapValues { (_, n) -> j("cost" to n * perDay * 0.373, "kwh" to n * perDay, "seconds" to (n * 14 * 3600).toInt(), "game_seconds" to (n * 14 * 3600 * 14).toInt()) }),
        )
    }

    private fun calendar() = GregorianCalendar().apply { timeInMillis = clock() }

    /** A made-up year that always looks the same: 200 nights with a break in spring. */
    private fun review(wanted: Int): JSONObject {
        val today = calendar(); val current = today.get(GregorianCalendar.YEAR); val year = if (wanted == current - 1) wanted else current
        fun iso(d: GregorianCalendar) = "%tF".format(Locale.ROOT, d)
        val first = GregorianCalendar(year, 0, 1, 12, 0); val end = if (year == current) today else GregorianCalendar(year, 11, 31, 12, 0)
        val days = LinkedHashMap<String, Int>(); val date = first.clone() as GregorianCalendar
        for (n in 0 until if (year == current) today.get(GregorianCalendar.DAY_OF_YEAR) else today.getActualMaximum(GregorianCalendar.DAY_OF_YEAR)) {
            if (n % 13 != 4 && n !in 80..100) days[iso(date)] = (20 + n * 7 % 61) * 3600
            date.add(GregorianCalendar.DAY_OF_YEAR, 1)
        }
        val total = days.values.sum(); val best = days.maxByOrNull { it.value }
        val months = (0 until 12).map { if (year < current || it <= today.get(GregorianCalendar.MONTH)) 9 + it * 17 % 31 else 0 }; val unlocked = months.sum()
        val weight = listOf(9, 9, 8, 8, 7, 6, 4, 2, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 5, 6, 7, 8, 9, 9)
        val top = rows.sortedByDescending { it.hours }.take(10).mapIndexed { i, r -> j("appid" to r.appid, "name" to r.name, "seconds" to total / (5 + 2 * i)) }
        return j(
            "ok" to true, "year" to year, "years" to listOf(current, current - 1),
            "options" to j("names" to true, "humor" to true, "animate" to true, "steam" to true, "compare" to true),
            "since" to iso(first), "until" to iso(end), "from_log" to false, "seconds" to total, "clock" to total / 4, "factor" to 4, "runs" to 412, "games" to rows.size, "most" to 4,
            "longest" to 61_200, "days" to JSONObject(days as Map<*, *>), "best_day" to best?.let { j("day" to it.key, "seconds" to it.value) }, "hours" to weight.map { total.toLong() * it / 119 }, "top" to top,
            "unlocked" to unlocked, "unlocked_games" to 11, "unlock_months" to months, "unlock_day" to j("day" to iso(first), "count" to 6), "unlock_read" to 12, "unlock_total" to 12, "free" to 31,
            "replay" to j(
                "state" to "ready", "page" to "https://store.steampowered.com/replay/$year", "seconds" to total + 1_260_000, "sessions" to 1204, "games" to rows.size + 21, "new_games" to 7,
                "achievements" to unlocked + 40, "streak" to 96, "months" to months.map { it * 36_000 }, "top" to top.take(5),
            ),
        )
    }

    private val office = DemoOffice { now }
}

/** The messenger of the demo: the invented devices seal and open real letters, they only have little to say. */
private class DemoOffice(private val now: () -> Long) {
    private class Device(val since: Long, val lines: List<String>) { val sign = ChatLetters.newSeed(); val letter = ChatLetters.newSeed(); var said = 0 }
    private val devices by lazy {
        mapOf(
            "pc" to listOf("32 games are running. The electricity meter says hello.", "I am a computer. I have time.", "Beep."),
            "tablet" to listOf("There is flour on me again.", "Nobody calls. Good.", "Is the potato farmer finished yet?"),
            "old" to listOf("I am still between the cushions. Send snacks.", "It is dark in here.", "Battery at 1 %. Tell my story."),
        ).mapValues { Device(now(), it.value) }
    }
    private var mine: Card? = null
    private val box = ArrayList<JSONObject>()
    private var count = 0L

    fun answer(what: String, body: JSONObject, phones: List<JSONObject>): JSONObject {
        when (what) {
            "hello" -> mine = try { ChatLetters.readCard(body.optJSONObject("card")) } catch (_: LetterError) { null }
            "people" -> { }
            "box" -> return j("ok" to true, "letters" to box)
            "got" -> {
                val done = body.optJSONArray("q")?.let { a -> (0 until a.length()).mapTo(HashSet()) { a.optLong(it) } }.orEmpty()
                box.removeAll { it.optLong("q") in done }
                return j("ok" to true)
            }
            else -> return j("ok" to true, "refused" to take(body.text("to"), body.text("l")))
        }
        val rows = listOf(Triple("pc", t("ios_demo_pc"), "pc")) + phones.drop(1).map { Triple(it.text("id"), it.text("name"), "phone") }
        return j("ok" to true, "me" to "me", "days" to 14, "write" to true, "card" to mine?.json(), "people" to rows.map { (id, name, kind) ->
            val d = devices.getValue(id)
            j("id" to id, "name" to name, "kind" to kind, "card" to ChatLetters.makeCard(d.sign, d.letter, d.since).json())
        })
    }

    /** Takes a letter, says that it was read and answers. Returns why it was not taken, "" = it was. */
    private fun take(who: String, letter: String): String {
        val from = mine; val d = devices[who]
        if (from == null || d == null) return "unknown"
        val c = try { ChatLetters.unseal(d.sign, listOf(d.letter), from.s, letter) } catch (_: LetterError) { return "letter" }
        if (c.text("k") == "sync" && c.optBoolean("on")) put(who, d, from, c.put("m", JSONObject().put(who, ChatLetters.signPublic(d.sign))).put("to", JSONArray())) // they all agree at once
        if (c.text("k") != "text") return ""
        put(who, d, from, j("k" to "read", "c" to c.text("c"), "ids" to listOf(c.text("i"))))
        put(who, d, from, j(
            "k" to "text", "i" to ChatClient.newId(), "c" to c.text("c"), "x" to d.lines[d.said++ % d.lines.size], "sec" to c.optBoolean("sec"), "burn" to c.optInt("burn"), "t" to now(),
        ))
        return ""
    }

    private fun put(who: String, d: Device, to: Card, content: JSONObject) { box += j("q" to ++count, "from" to who, "l" to ChatLetters.seal(d.sign, to, content)) }
}

private const val SHOT = 2_050_000L // bytes of an invented screenshot

/** Three small landscapes of a few hundred bytes, drawn for the demo. */
private val SHOT_PICS = listOf(
    "iVBORw0KGgoAAAANSUhEUgAAAMgAAABwAgMAAAAmr9cVAAAADFBMVEX/7Kr6xHh4SGBKLE7TmhcGAAACMklEQVR42u2XQW7cMAxFPwlprwL2fXgEFXBOmS56hLlPN7NOA7iLsTUS9e2xgQbIwgbiQcZ6FPk/TSXyhrOX4kIu5EL+KzK//z6L/MLf2zlkBnA/h3wuPyeQ+7LTCeRWbkeRuWx1GPms7t/K/XtV0fW+fBGSAADypbvYaUQSAgAs9yNIiEsV6TCSYI/c7CgihoTUCPYKCUBAaEppkEA9EZOmlAb5wSVOmBCNRhb7c/OlPJbI24YvAQMpBRDbtDLVsjyu7CzxiHXdIVSWJxL7eKGYw5HUx0vu0yPWelw3SeCIVPW2pfhIBRn6eINTziPWxzPeSur2NpKXi6QuicS7tMosqosee4kdntTvbHRQSNW86qMkrqw9ZVSfa+glrn8TWxAmjrEORVgVI+IIH4F5RXIvjh8EQxFUu4jCurfuQe0jGp/FpdO1j5icpVVmw4q4ty6wvABZF2pfqRg9I2CLBEoipl7idaKviLFB3F8xluaPJOvEZnouSP/YxPbPSutMGcL+8drkFYflgNxF6seSJfNjuEGsdTi+PvdrB6IBmF4ig1dxVy0A0GrB2Hwc+YOkhM+HkakpiR7o5Eiiw2VN4qf5wyLX9hBkWotUGpmYM5YileffmROtLFKukjcn5mcquuFF+8VanJShxBzPNM8y+lhfRaNbTgtCu3eg9DL5qQ3Pb9vHI3TL7OfeLuusmy21rvViRt1pXDEAo/WdvPN6jDyF93nn+mBPZb7+sbqQCzl6/QOAiWgUxBijywAAAABJRU5ErkJggg==",
    "iVBORw0KGgoAAAANSUhEUgAAAMgAAABwAgMAAAAmr9cVAAAADFBMVEX///B+vutcllg0YkYzmOpCAAACLklEQVR42u1YQW7jMAwkCemuBeT/8AlaIPvK7iPyn7303BZID2vLEjlW5EOLHhwgDhJpqOEMJarlP3T2JXRBLsj3Qf69nIW83+nvScgr0eMk5L6+5yGPdaUTkI/6mIa81qWmIffm+ZPcfzQZXfvliyD8/yP9vFy0eU5CUpPRJCTUxzSEsWA6Sl/RBE4jSEKphDiCRKWbG09+4daXxd8BWH16T6wMQETpxz0vYh1AfhGUOB1DWL3EaHFpeWWQimfW+eJsKWgP9e4r4OWY7ZDo44VqznHxBycxYNZvMcZVHEbHRQGp2EgVkn28bJSzEPXxFJeSmLUV8DKRxJBIuEobZlFM9OglNvAkdmWFBwU3xSs2SsLK6i6jWK7BS9x+Y10hSBxFFUphUwyIw/gILBukeHHsXsxVUHERD3rTXoPiIx50jVrp4iMmY2nDLG8Qs+sCbgG8TRSfKSvuZrpKICBiwt1sO9EFRAy4m8VYiz8C1rD9lwoBzY513CvVmZLDuL12vGI+aJAdpB3mwuXphUG64Yxsd5DWgahEoMVaSLYq8rNrjDQTlu5j5nJVw5dpyK1LCTZ00JLg4bKR+K22WZTWHgC5bUkKjAzMWWqSgvk7c6LWSYJVsubEslORAy/6H7bkuB5KyPECedajD9VVVLjkbYXA6s0QvZ780Ib91354ITkye1/bsC5yWFLbXCtmlEHhshLRAm6wg+2xYAovj8HrDY3y1H8Frr8rL8gFISL6BGEBZfd0w01ZAAAAAElFTkSuQmCC",
    "iVBORw0KGgoAAAANSUhEUgAAAMgAAABwAgMAAAAmr9cVAAAADFBMVEXs7NI6Pm4mKE4YGjQmT3oWAAACSUlEQVR42u2XPW7kMAyFX4gtAp9iysAH2my5R/FRjK0GqXwEHmUOYCBqdhHAwmiLjGWKpPxTBEhhA+P5kT7q8ZGyPU9vOHoQTuRENo77z99HkV/41x1D7gBux5CPx+sAcnusdADp8mkvcs9L7UY+xPlbVf8mMjr3yxchl2LqNxL2LM47ERIZfd0Ww0XO3Ic8i1S2EZ5nXfYiKQAArmjype/HBhKnz8hv++sSPpUdKGVihINIBOIaEj1dSLyCvPsWhzqS2GSavMVJ6hqdVKwykrqTRoY5oQrC0DVIri0LMtl4MRfHR4KNF9S7RnhRUnSxiUSl7sFJRUfKyGjjjco5jbCNx34rkVqbHV0qEikRwe9SoWwiFX2yFis8kF6ZnU9yPDHpKMF3lhcbSWuN1mL5LfED8cxhr0MRZ8cccxLc5hlmZLDm6L04ZkPJRExe98oeJBuRnVRkp5ONGFRJhbJxRtSui54uIM0TyWaa2NMF8MMCciIGa7G8opMTMbrXWkxTbv7JUR28a/qQETvMiddv6Wxu12NcfwoodDUv4gZZReQw9dTDt1gicvgFaLYfT2QFmg7AdRORm68HAOq2EKGrLd72PI/l8P1u5FqkVHuQk0hTGOcE/9MphHpZHge5zkmSG9kpTpuTJF+/KU7T5Unku6SL0/SLFKrUovxhTo76jDgV712dTUacvpLJtQVMFYOkhZKmDlQrw/JrOdyCasVe1laqe6q21DxXm9nQSuNSB6DtbCevbI/Wl/CaVo6/3uhTOv+KnsiJ7D3+A3tP+dgQcmEzAAAAAElFTkSuQmCC",
)
