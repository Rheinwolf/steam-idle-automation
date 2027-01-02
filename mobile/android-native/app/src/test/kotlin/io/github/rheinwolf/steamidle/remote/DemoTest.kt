package io.github.rheinwolf.steamidle.remote

import io.github.rheinwolf.steamidle.remote.core.BuyBasket
import io.github.rheinwolf.steamidle.remote.core.BuyList
import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.CardWatch
import io.github.rheinwolf.steamidle.remote.core.Cards
import io.github.rheinwolf.steamidle.remote.core.ChatClient
import io.github.rheinwolf.steamidle.remote.core.Demo
import io.github.rheinwolf.steamidle.remote.core.AchAsk
import io.github.rheinwolf.steamidle.remote.core.FriendAsk
import io.github.rheinwolf.steamidle.remote.core.GameList
import io.github.rheinwolf.steamidle.remote.core.NewsAsk
import io.github.rheinwolf.steamidle.remote.core.PaidAsk
import io.github.rheinwolf.steamidle.remote.core.Party
import io.github.rheinwolf.steamidle.remote.core.Invisible
import io.github.rheinwolf.steamidle.remote.core.CheckPage
import io.github.rheinwolf.steamidle.remote.core.DiaryAsk
import io.github.rheinwolf.steamidle.remote.core.DiaryPage
import io.github.rheinwolf.steamidle.remote.core.TrophyAsk
import io.github.rheinwolf.steamidle.remote.core.TrophyPage
import io.github.rheinwolf.steamidle.remote.core.LoadItem
import io.github.rheinwolf.steamidle.remote.core.LoadPage
import io.github.rheinwolf.steamidle.remote.core.PileAsk
import io.github.rheinwolf.steamidle.remote.core.PilePage
import io.github.rheinwolf.steamidle.remote.core.NightAsk
import io.github.rheinwolf.steamidle.remote.core.NightPage
import io.github.rheinwolf.steamidle.remote.core.PlayersAsk
import io.github.rheinwolf.steamidle.remote.core.PlayersPage
import io.github.rheinwolf.steamidle.remote.core.Playtime
import io.github.rheinwolf.steamidle.remote.core.JotterAsk
import io.github.rheinwolf.steamidle.remote.core.JotterPage
import io.github.rheinwolf.steamidle.remote.core.ModAsk
import io.github.rheinwolf.steamidle.remote.core.ModPage
import io.github.rheinwolf.steamidle.remote.core.OtherAsk
import io.github.rheinwolf.steamidle.remote.core.OtherPage
import io.github.rheinwolf.steamidle.remote.core.CompanionPage
import io.github.rheinwolf.steamidle.remote.core.GoneAsk
import io.github.rheinwolf.steamidle.remote.core.AddonAsk
import io.github.rheinwolf.steamidle.remote.core.GonePage
import io.github.rheinwolf.steamidle.remote.core.AddonPage
import io.github.rheinwolf.steamidle.remote.core.LaunchAsk
import io.github.rheinwolf.steamidle.remote.core.LaunchPage
import io.github.rheinwolf.steamidle.remote.core.CloudAsk
import io.github.rheinwolf.steamidle.remote.core.CloudPage
import io.github.rheinwolf.steamidle.remote.core.LevelPage
import io.github.rheinwolf.steamidle.remote.core.Perfect
import io.github.rheinwolf.steamidle.remote.core.RoomAsk
import io.github.rheinwolf.steamidle.remote.core.RoomPage
import io.github.rheinwolf.steamidle.remote.core.SaveAsk
import io.github.rheinwolf.steamidle.remote.core.ShotAsk
import io.github.rheinwolf.steamidle.remote.core.ShotPage
import io.github.rheinwolf.steamidle.remote.core.Wish
import io.github.rheinwolf.steamidle.remote.core.WishAsk
import io.github.rheinwolf.steamidle.remote.core.Rank
import io.github.rheinwolf.steamidle.remote.core.Refused
import io.github.rheinwolf.steamidle.remote.core.Status
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.list
import io.github.rheinwolf.steamidle.remote.core.num
import io.github.rheinwolf.steamidle.remote.core.obj
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.core.text
import io.github.rheinwolf.steamidle.remote.ui.cardLine
import io.github.rheinwolf.steamidle.remote.ui.cardState
import io.github.rheinwolf.steamidle.remote.ui.hoursMinutes
import io.github.rheinwolf.steamidle.remote.ui.portrait
import io.github.rheinwolf.steamidle.remote.ui.small
import io.github.rheinwolf.steamidle.remote.ui.smallPicture
import io.github.rheinwolf.steamidle.remote.ui.timer
import io.github.rheinwolf.steamidle.remote.ui.watchLines
import io.github.rheinwolf.steamidle.remote.ui.wide
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.runBlocking
import org.json.JSONArray
import org.json.JSONObject
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertThrows
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.annotation.Config
import org.robolectric.shadows.ShadowLooper
import java.util.GregorianCalendar
import java.util.Locale

/** The demo answers everything the app asks, and asks nobody. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35])
class DemoTest {
    @get:Rule val temp = TemporaryFolder()
    private var time = GregorianCalendar(2026, 11, 20, 12, 0).timeInMillis
    private val demo = Demo { time }
    private fun ask(path: String, vararg query: Pair<String, String>) = runBlocking { demo.answer("GET", path, mapOf(*query)) }
    private fun tell(path: String, vararg body: Pair<String, Any>) = runBlocking { demo.answer("POST", path, body = JSONObject(mapOf(*body))) }
    private fun refused(work: () -> Unit) = try { work(); 0 } catch (e: Refused) { e.code }

    @Before fun texts() = Texts.load(RuntimeEnvironment.getApplication(), Locale.GERMAN)

    /** Every question of [Api], read by the app's own classes. */
    @Test fun everyQuestionHasAnAnswer() = runBlocking {
        val api = Api(Demo.pc())
        val ping = api.ping(); assertEquals("Demo-PC", ping.name)
        val s = api.status()
        assertEquals(4, s.active.size); assertTrue(s.me!!.admin); assertEquals(12, s.libraryTotal); assertFalse(s.boom!!.on)
        for (list in GameList.entries) for (f in list.filters) {
            val (n, page) = api.games(list, f, "")
            assertEquals("${list.api} $f", n, page.size)
            if (f == "all") assertEquals(12, n) else assertTrue(page.all { it.state == f || f == "open" && it.state in setOf("running", "queued") })
        }
        assertEquals(listOf("Goat Accountant"), api.games(GameList.Playtime, "all", "goat").second.map { it.name })
        assertEquals(2, api.games(GameList.Playtime, "all", "", 10, 50).second.size)
        val d = api.details()
        Party(d.obj("party")).let { p -> assertEquals(1, p.reached.size); assertEquals(p.newest, p.fresh(0, time / 1000)); assertNull(p.fresh(p.newest!!.at, time / 1000)) }
        assertTrue(Rank(d.obj("rank")).toString().isNotEmpty()); assertEquals(12, d.obj("stats").optInt("games")); assertEquals(6, d.obj("stats").list("buckets").size)
        assertFalse(api.review(0).empty); assertEquals("ready", api.review(0).replay!!.state)
        assertEquals("Potato Farmer 2077", api.game(900_000_001).text("name")); assertEquals(40, api.achievements(900_000_001).size)
        assertEquals(3, api.net(3).outages.size); assertEquals(6, api.net(100).total)
        assertEquals(48, api.pings(0).total)
        val (ms, far) = api.timedPing(); assertTrue(ms >= 0); assertFalse(far)
        assertEquals(3, api.phones().phones.size); assertNotNull(api.phones().invite)
        assertEquals(0, refused { runBlocking { api.settle(ping, s) } })
        assertEquals(12, api.voiceHints().size); assertEquals("stop_all", api.voice(t("vo_ex_all"), "de").kind)
        for (action in listOf("steam_login", "push", "relay")) assertFalse(ping.has(action))
        assertFalse(ping.can("steam_login")); assertFalse(ping.can("push_on"))
    }

    /** v3.2.6: the achievements of the same friends, down to a single game. */
    @Test fun achievementsToCompareWith() = runBlocking {
        val api = Api(Demo.pc())
        assertTrue(api.status().me!!.friendAch); assertTrue(api.ping().has("friend_ach") && api.ping().can("friend_ach_load"))
        for (by in listOf("unlocked", "perfect", "average")) {
            val p = api.friendAch(AchAsk(by = by)); val counted = p.people.filter { it.place > 0 }
            assertEquals(by, p.by); assertEquals(p.counted, counted.size); assertEquals(counted.map { it.value(by) }.sortedDescending(), counted.map { it.value(by) }); assertTrue(p.me!!.me)
        }
        val games = api.friendAch(AchAsk(FriendAsk.GAMES, played = true))
        assertTrue(games.games.isNotEmpty() && games.games.all { it.mine in 1..it.all && it.bestCount in 1..it.all && it.bestId.isNotEmpty() })
        val one = AchAsk(FriendAsk.TOGETHER, with = "toast"); val all = api.friendAch(one)
        assertEquals("ok", all.friend!!.first); assertEquals(all.common, all.games.size)
        assertEquals(all.more, api.friendAch(one.copy(show = "ahead")).total); assertEquals(all.less, api.friendAch(one.copy(show = "behind")).total)
        assertEquals("private", api.friendAch(one.copy(with = "ghost")).friend!!.first)
        val game = AchAsk(AchAsk.GAME, appid = all.games[0].appid); val g = api.friendAch(game)
        assertEquals(g.owners.maxOf { it.unlocked }, g.theirs); assertEquals(g.all, g.lines.size)
        assertEquals(g.all, listOf("theirs", "mine", "both", "nobody").sumOf { api.friendAch(game.copy(has = it)).total })
        assertEquals(g.both, g.lines.count { it.mine != null && it.theirs != null }); assertTrue(g.lines.filter { it.secret }.all { it.text.isEmpty() && it.mine == null })
        api.action("friend_ach_load"); assertTrue(api.friendAch(AchAsk()).reading.running)
        api.action("friend_ach_stop"); assertFalse(api.friendAch(AchAsk()).reading.running)
    }

    /** v3.3.0: invented purchases, in the same words as a PC. */
    @Test fun whatWasPaidInTheDemo() = runBlocking {
        val api = Api(Demo.pc())
        assertTrue(api.status().me!!.paid); assertTrue(api.ping().has("paid") && api.ping().can("paid_look"))
        val p = api.paid(PaidAsk()); assertEquals(p.total, p.items.size); assertEquals(p.items.map { it.at }.sortedDescending(), p.items.map { it.at }); assertFalse(p.running)
        assertEquals(p.spent, p.items.filter { !it.back }.sumOf { it.cents }); assertEquals(p.spent, p.years.sumOf { it.second })
        val back = api.paid(PaidAsk(PaidAsk.REFUND)); assertEquals(p.refundable, back.total); assertTrue(back.total > 0 && back.items.all { it.until > 0 })
        assertEquals(p.unknown, api.paid(PaidAsk(PaidAsk.UNKNOWN)).total); assertEquals(listOf(p.items[2].name), api.paid(PaidAsk(), 2, 1).items.map { it.name })
        assertEquals(listOf(true), api.paid(PaidAsk(words = "rubber")).items.map { it.back })
        api.action("paid_look"); assertTrue(api.paid(PaidAsk()).running)
    }

    /** v3.3.7: eight invented answers; a new look goes through them, and it can be stopped. */
    @Test fun theSteamCheckOfTheDemo() = runBlocking {
        val api = Api(Demo.pc())
        assertTrue(api.status().me!!.check); assertTrue(api.ping().has("steamcheck") && listOf("look", "stop").all { api.ping().can("check_$it") })
        var time = 1_000_000_000L; val own = Demo { time }
        suspend fun page() = CheckPage(own.answer("GET", "steamcheck", emptyMap()))
        val p = page(); assertEquals(listOf(6, 1, 1, 0), listOf(p.good, p.changed, p.trouble, p.skipped)); assertEquals(8, p.items.size); assertFalse(p.running); assertTrue(p.items.all { it.name.isNotEmpty() && it.uses.isNotEmpty() })
        assertEquals(3, p.groups.size); assertTrue(p.items.filter { !it.fine }.all { it.why.isNotEmpty() }); assertTrue("[market]" in p.report)
        api.action("check_look"); assertTrue(api.steamCheck().running); api.action("check_stop"); assertFalse(api.steamCheck().running)
    }

    /** v3.3.5: an invented level; a dearer goal takes more steps, and no step costs less than the one before. */
    @Test fun theLevelOfTheDemo() = runBlocking {
        val api = Api(Demo.pc())
        assertTrue(api.status().me!!.level); assertTrue(api.ping().has("level") && listOf("look", "prices", "stop").all { api.ping().can("level_$it") })
        val own = Demo() // the shared one may have an opened set from another test
        suspend fun page(goal: Int, limit: Int = 50) = LevelPage(own.answer("GET", "level", mapOf("goal" to "$goal", "limit" to "$limit")))
        val near = page(59); val far = page(60)
        assertEquals(3, near.need); assertEquals(3, near.steps); assertEquals(59, near.reaches); assertEquals(9, far.need); assertEquals(9, far.steps); assertTrue(far.cents > near.cents * 3)
        for (p in listOf(near, far)) { assertEquals(p.steps, p.items.sumOf { it.more }); assertEquals(p.cents, p.items.sumOf { it.cents }) }
        assertEquals(0, page(5).need); assertEquals(1, far.unpriced); assertEquals(far.total, page(60, 1).total)
        api.action("level_look"); assertTrue(api.level().running); api.action("level_prices"); assertTrue(api.level().reading); api.action("level_stop"); assertFalse(api.level().reading)
    }

    /** v3.4.0: invented drives; a protected game makes the next one go instead. */
    @Test fun theDrivesOfTheDemo() = runBlocking {
        val own = Demo(); val api = Api(Demo.pc())
        assertTrue(api.status().me!!.room); assertTrue(api.ping().has("room") && api.ping().can("room_look") && api.ping().can("room_keep")); assertEquals(2, api.room(RoomAsk()).drives.size)
        suspend fun page(ask: RoomAsk = RoomAsk()) = RoomPage(own.answer("GET", "room", ask.query(0, 50)))
        fun keep(appid: Int, on: Boolean) = JSONObject(mapOf("action" to "room_keep", "appid" to appid, "on" to on))
        val p = page(); val full = p.drives.single { it.low }
        assertFalse(p.busy); assertEquals(full.picks, p.items.size); assertEquals(full.gain, p.items.sumOf { it.size }); assertEquals(0L, full.short); assertTrue(full.left + full.gain >= full.need)
        for (show in RoomAsk.SHOWS) assertEquals(p.count(show), page(RoomAsk(show)).total)
        val all = page(RoomAsk(RoomAsk.ALL)).items; assertEquals(all.size, all.map { it.appid }.distinct().size); assertEquals(all.size, p.drives.sumOf { page(RoomAsk(RoomAsk.ALL, it.name)).total })
        assertEquals(listOf("Pixel Attic"), page(RoomAsk(RoomAsk.ALL, words = "PIXEL")).items.map { it.name })
        val first = p.items[0].appid; own.answer("POST", "action", body = keep(first, true)); val less = page()
        assertFalse(less.items.any { it.appid == first }); assertTrue(less.items.size > 1); assertTrue(page(RoomAsk(RoomAsk.ALL)).items.single { it.appid == first }.never)
        own.answer("POST", "action", body = keep(first, false)); assertEquals(p.items, page().items)
        assertThrows(Refused::class.java) { runBlocking { own.answer("POST", "action", body = keep(5, true)) } }
        own.answer("POST", "action", body = JSONObject("""{"action":"room_look"}""")); assertTrue(page().busy)
    }

    /** v3.4.3: invented achievements; every list and the sums say the same. */
    @Test fun theTrophiesOfTheDemo() = runBlocking {
        val own = Demo(); val api = Api(Demo.pc())
        assertTrue(api.status().me!!.trophies); assertTrue(api.ping().has("trophies") && api.ping().can("trophy_look") && api.ping().can("trophy_stop")); assertTrue(api.trophies(TrophyAsk(), opened = true).items.isNotEmpty())
        suspend fun page(ask: TrophyAsk = TrophyAsk()) = TrophyPage(own.answer("GET", "trophies", ask.query(0, 200)))
        for (show in TrophyAsk.SHOWS) { val p = page(TrophyAsk(show)); assertEquals(p.count(show), p.total); assertEquals(p.total, p.items.map { it.id }.distinct().size) }
        val all = page(); assertEquals(all.items.map { it.percent }.sorted(), all.items.map { it.percent }); assertEquals(all.unlocked, all.steps.sumOf { it.second }); assertTrue(all.steps[0].second > 0); assertEquals(1, all.perfect)
        val games = page(TrophyAsk(TrophyAsk.GAMES)).items; assertEquals(all.unlocked, games.sumOf { it.unlocked }); assertEquals(games[0].unlocked, page(TrophyAsk(game = games[0].appid)).total); assertEquals(all.items[0].percent, games.minOf { it.rarest }, 0.0)
        val alone = page(TrophyAsk(own = true)); assertTrue(alone.own && alone.leftOut > 0 && alone.unlocked < all.unlocked)
        assertTrue(page(TrophyAsk(words = "GOAT")).items.all { it.game == "Goat Accountant" })
        assertFalse(page().running); own.answer("POST", "action", body = JSONObject("""{"action":"trophy_look"}""")); assertTrue(page().running); own.answer("POST", "action", body = JSONObject("""{"action":"trophy_stop"}""")); assertFalse(page().running)
    }

    /** v3.4.6: the downloads of the demo wait for the idling, come when it makes way, and then the idling goes on by itself. */
    @Test fun theDownloadsOfTheDemo() = runBlocking {
        var at = 1_800_000_000_000L; val own = Demo { at }; val api = Api(Demo.pc())
        assertTrue(api.status().me!!.downloads); assertTrue(api.ping().has("downloads") && api.ping().can("down_look") && api.ping().can("down_way")); assertTrue(api.downloads().open.isNotEmpty())
        suspend fun page(words: String = "") = LoadPage(own.answer("GET", "downloads", mapOf("q" to words, "limit" to "200")))
        suspend fun way(on: Any?) = own.answer("POST", "action", body = JSONObject(mapOf("action" to "down_way", "on" to on)))
        suspend fun paused() = own.answer("GET", "status").getJSONObject("playtime").getString("paused")
        val p = page(); assertEquals(listOf(LoadItem.HELD, LoadItem.HELD, LoadItem.PAUSED), p.open.map { it.state }); assertEquals(p.open.sumOf { it.need }, p.need); assertEquals(p.allGames, p.total); assertTrue(p.waits && p.speed == 0L && p.seconds == -1L)
        at += 50_000; assertEquals(p.have, page().have); assertTrue(runCatching { way("yes") }.isFailure); assertEquals("", paused())
        way(true); at += 10_000; val q = page(); assertTrue(q.way && q.speed > 0 && q.seconds > 0 && q.have > p.have); assertEquals(LoadItem.RUNNING, q.open[0].state); assertEquals("downloads", paused())
        way(false); val r = page(); at += 9_000; assertEquals(r.have, page().have); way(true)
        repeat(3) { at += 60_000; page() }
        val end = page(); assertFalse(end.way); assertEquals(listOf(LoadItem.PAUSED), end.open.map { it.state }); assertEquals(p.total + 2, end.total); assertEquals("", paused()); assertEquals(listOf("Goat Accountant"), page("GOAT").items.map { it.name })
    }

    /** v3.4.9: invented DLCs; the lists, the games and the sums agree. */
    @Test fun whichDlcsAreMissingInTheDemo() = runBlocking {
        val own = Demo(); val api = Api(Demo.pc())
        assertTrue(api.status().me!!.addons); assertTrue(api.ping().has("addons") && api.ping().can("addon_look") && api.ping().can("addon_stop")); assertTrue(api.addons(AddonAsk()).items.isNotEmpty())
        suspend fun page(ask: AddonAsk = AddonAsk()) = AddonPage(own.answer("GET", "addons", ask.query(0, 200)))
        for (show in AddonAsk.SHOWS) { val p = page(AddonAsk(show)); assertEquals(p.count(show), p.total); assertTrue(p.total > 0 && p.items.size == p.total && p.items.all { it.isGame == (show == AddonAsk.GAMES) }) }
        val all = page(); assertTrue(page(AddonAsk(AddonAsk.SALE)).items.all { it.cut in 1..99 && it.full.isNotEmpty() && it.ends > 0 } && page(AddonAsk(AddonAsk.FREE)).items.all { it.price.isEmpty() } && all.items.any { it.state == "soon" })
        val games = page(AddonAsk(AddonAsk.GAMES)).items; assertEquals(all.left, games.count { it.left > 0 }); assertEquals(all.items.count { it.state != "soon" }, games.sumOf { it.left }); assertTrue(games.all { it.have + it.left == it.all && it.percent == 100 * it.have / it.all })
        for (g in games) assertTrue(page(AddonAsk(game = g.appid)).items.all { it.game == g.name }); assertEquals(listOf("Leaves on the Line"), page(AddonAsk(words = "LEAVES")).items.map { it.name })
        assertFalse(page().running); own.answer("POST", "action", body = JSONObject("""{"action":"addon_look"}""")); assertTrue(page().running); own.answer("POST", "action", body = JSONObject("""{"action":"addon_stop"}""")); assertFalse(page().running)
    }

    /** v3.5.3: an invented Steam Cloud; copying one game, then all of them, on paper only. */
    @Test fun theSteamCloudInTheDemo() = runBlocking {
        var time = System.currentTimeMillis(); val own = Demo { time }; val api = Api(Demo.pc())
        assertTrue(api.status().me!!.cloud); assertTrue(api.ping().has("cloud") && listOf("cloud_look", "cloud_save", "cloud_stop").all { api.ping().can(it) }); assertTrue(api.cloud(CloudAsk()).items.isNotEmpty())
        suspend fun page(ask: CloudAsk = CloudAsk()) = CloudPage(own.answer("GET", "cloud", ask.query(0, 200)))
        suspend fun act(name: String, appid: Int = 0) = own.answer("POST", "action", body = JSONObject().put("action", name).apply { if (appid > 0) put("appid", appid) })
        for (show in CloudAsk.SHOWS) { val p = page(CloudAsk(show)); assertEquals(p.count(show), p.total); assertEquals(p.total, p.items.size); assertTrue(p.total > 0 && p.items.all { it.gone == (show == CloudAsk.GONE) }) }
        val all = page(); assertEquals(all.games, all.total); assertEquals(all.files, all.items.sumOf { it.files }); assertEquals(all.copied, all.items.count { it.fresh }); assertEquals(all.games - all.copied, all.count(CloudAsk.OPEN)); assertTrue(all.items.any { it.copied > 0 && !it.fresh })
        assertEquals(listOf("Goat Accountant"), page(CloudAsk(words = "GOAT")).items.map { it.name }); assertFalse(all.running)
        act("cloud_save", all.items.first { it.copied == 0L }.appid); assertTrue(page().copying && page().todo == 1 && page().game.isNotEmpty()); time += 5000; assertFalse(page().running); assertEquals(all.copied + 1, page().copied)
        act("cloud_save"); assertTrue(page().copying); act("cloud_stop"); assertFalse(page().running); assertEquals(all.copied + 1, page().copied); act("cloud_save"); time += 60_000; assertEquals(0, page().count(CloudAsk.OPEN)); act("cloud_look"); assertTrue(page().running && !page().copying)
    }

    /** v3.5.0: invented launch options; no password in them, and no way to change one. */
    @Test fun theLaunchOptionsInTheDemo() = runBlocking {
        val own = Demo(); val api = Api(Demo.pc())
        assertTrue(api.status().me!!.launch); assertTrue(api.ping().has("launch") && api.ping().can("launch_look") && !api.ping().can("launch_write")); assertTrue(api.launch(LaunchAsk()).items.isNotEmpty())
        suspend fun page(ask: LaunchAsk = LaunchAsk()) = LaunchPage(own.answer("GET", "launch", ask.query(0, 200)))
        for (show in LaunchAsk.SHOWS) { val p = page(LaunchAsk(show)); assertEquals(p.count(show), p.total); assertEquals(p.total, p.items.size); assertTrue(p.items.all { if (show == LaunchAsk.WAITING) it.planned != null else if (show == LaunchAsk.ODD) it.hints.isNotEmpty() else it.text.isNotEmpty() || it.planned != null }) }
        val all = page(); assertEquals(all.using, all.items.count { it.text.isNotEmpty() }); assertTrue(all.games > all.total && all.items.any { it.planned == "" } && all.items.any { it.text.isEmpty() }); assertEquals(all.items.map { it.name }.sorted(), all.items.map { it.name })
        assertEquals(listOf("Goat Accountant"), page(LaunchAsk(words = "GOAT")).items.map { it.name }); assertFalse(page().running); own.answer("POST", "action", body = JSONObject("""{"action":"launch_look"}""")); assertTrue(page().running)
    }

    /** v3.5.8: programs that start with the games; a switch stays as it was set, and a hidden game is not named here either. */
    @Test fun programsForTheGamesInTheDemo() = runBlocking {
        val own = Demo(); val api = Api(Demo.pc())
        assertTrue(api.status().me!!.companions); assertTrue(api.ping().has("companions") && api.ping().can("comp_set")); assertTrue(api.companions().items.isNotEmpty())
        suspend fun page() = CompanionPage(own.answer("GET", "companions"))
        suspend fun set(id: String, on: Boolean) { own.answer("POST", "action", body = JSONObject().put("action", "comp_set").put("id", id).put("on", on)) }
        val all = page(); assertEquals(5, all.items.size); assertTrue(all.loaded && all.auto && all.watch && all.past.isNotEmpty()); assertEquals(setOf("running", "failed", "off", "ready"), all.items.map { it.state }.toSet())
        assertEquals(all.items.map { it.name }.sorted(), all.items.map { it.name }); assertTrue(all.items.all { it.scope == "all" == it.games.isEmpty() })
        set("d4d4d4", true); assertEquals("ready", page().items.first { it.id == "d4d4d4" }.state); set("a1a1a1", false); page().items.first { it.id == "a1a1a1" }.let { assertTrue(!it.on && it.state == "running") }
        val name = page().items.first { it.scope == "but" }.games.first(); val games = own.answer("GET", "games", mapOf("list" to "playtime", "limit" to "200")).getJSONArray("items"); val appid = (0 until games.length()).map(games::getJSONObject).first { it.getString("name") == name }.getInt("appid")
        own.answer("POST", "action", body = JSONObject().put("action", "game_hide").put("appid", appid)); assertTrue(page().items.none { name in it.games })
    }

    /** v3.5.9: invented mods; copying one, then all of them, on paper only. */
    @Test fun theWorkshopModsInTheDemo() = runBlocking {
        var time = System.currentTimeMillis(); val own = Demo { time }; val api = Api(Demo.pc())
        assertTrue(api.status().me!!.mods); assertTrue(api.ping().has("mods") && listOf("mods_look", "mods_save", "mods_stop").all { api.ping().can(it) }); assertTrue(api.mods(ModAsk()).items.isNotEmpty())
        suspend fun page(ask: ModAsk = ModAsk()) = ModPage(own.answer("GET", "mods", ask.query(0, 200)))
        suspend fun act(name: String, item: String = "") = own.answer("POST", "action", body = JSONObject().put("action", name).apply { if (item.isNotEmpty()) put("item", item) })
        for (show in ModAsk.SHOWS) { val p = page(ModAsk(show)); assertEquals(show, p.count(show), p.total); assertEquals(p.total, p.items.size); assertTrue(show, p.total > 0) }
        val all = page(); assertEquals(all.mods, all.items.count { it.here }); assertEquals(all.gone, all.count(ModAsk.GONE)); assertEquals(all.mods - all.copied, all.count(ModAsk.OPEN)); assertEquals(setOf("none", "old", "good"), all.items.map { it.copy }.toSet()); assertEquals(all.items.size, all.items.map { it.item }.toSet().size)
        assertEquals(listOf("Goats, but Louder", "Dark Mode for Ledgers"), page(ModAsk(words = "GOAT acc")).items.map { it.name }); assertFalse(all.running)
        act("mods_save", all.items.first { it.copy == "none" }.item); assertTrue(page().copying && page().todo == 1 && page().mod.isNotEmpty()); time += 5000; assertFalse(page().running); assertEquals(all.copied + 1, page().copied)
        act("mods_save"); assertTrue(page().copying); act("mods_stop"); assertFalse(page().running); assertEquals(all.copied + 1, page().copied); act("mods_save"); time += 60_000; assertEquals(0, page().count(ModAsk.OPEN)); act("mods_look"); assertTrue(page().running && !page().copying)
    }

    /** v3.5.6: games from other shops; every list says the same, and a hidden game is not named here either. */
    @Test fun gamesFromOtherShopsInTheDemo() = runBlocking {
        val own = Demo(); val api = Api(Demo.pc())
        assertTrue(api.status().me!!.shops); assertTrue(api.ping().has("shops") && api.ping().can("shops_look") && api.ping().can("shops_stop")); assertTrue(api.shops(OtherAsk()).items.isNotEmpty())
        suspend fun page(ask: OtherAsk = OtherAsk()) = OtherPage(own.answer("GET", "shops", ask.query(0, 200)))
        suspend fun tell(action: String, appid: Int = 0) = own.answer("POST", "action", body = JSONObject().put("action", action).put("appid", appid))
        for (show in OtherAsk.SHOWS) { val p = page(OtherAsk(show)); assertEquals(show, p.count(show), p.total); assertTrue(show, p.total > 0) }
        val all = page(); assertEquals(all.total, all.count(OtherAsk.STEAM) + all.count(OtherAsk.ONLY)); assertTrue(all.items.any { !it.sure } && all.items.all { it.shops.isNotEmpty() }); assertEquals(all.items.map { it.name.lowercase() }.sorted(), all.items.map { it.name.lowercase() })
        assertEquals(listOf("Good Old Goat"), page(OtherAsk(words = "OLD GOAT")).items.map { it.name }); assertEquals(setOf("ok", "missing"), all.launchers.map { it.state }.toSet())
        val twice = page(OtherAsk(OtherAsk.STEAM)).items.first(); tell("game_hide", twice.appid); assertTrue(page().items.none { it.appid == twice.appid })
        assertFalse(page().running); tell("shops_look"); assertTrue(page().running); tell("shops_stop"); assertFalse(page().running)
    }

    /** v3.5.5: invented notes; what is written stays as long as the demo runs. */
    @Test fun theNotesInTheDemo() = runBlocking {
        val own = Demo(); val api = Api(Demo.pc())
        assertTrue(api.status().me!!.jotter); assertTrue(api.ping().has("jotter") && api.ping().can("jot_set")); assertTrue(api.jotter(JotterAsk()).items.isNotEmpty())
        suspend fun page(ask: JotterAsk = JotterAsk()) = JotterPage(own.answer("GET", "jotter", ask.query(0, 200)))
        suspend fun set(changes: Map<String, Any>) = own.answer("POST", "action", body = JSONObject(changes).put("action", "jot_set"))
        for (show in JotterAsk.SHOWS) { val p = page(JotterAsk(show)); assertEquals(show, p.count(show), p.total) }
        val all = page(JotterAsk(JotterAsk.ALL)); assertTrue(all.items.first().pin && all.average in 1..100 && all.items.all { it.state.isNotEmpty() })
        val r = all.items.first { it.empty }; set(r.changes("Hello", 70, false, "dropped"))
        val now = page(JotterAsk(JotterAsk.ALL, "hello")).items.single(); assertEquals(listOf(r.appid, "Hello", 70, "dropped", true), listOf(now.appid, now.text, now.rating, now.state, now.hand)); assertTrue(now.at > 0)
        set(now.changes("", 0, false, "")); val back = page(JotterAsk(JotterAsk.ALL)).items.first { it.appid == r.appid }; assertTrue(back.empty && !back.hand); assertEquals(r.state, back.state)
        assertTrue(runCatching { set(mapOf("appid" to 1, "text" to "x")) }.isFailure)
    }

    /** v3.6.7: the invented friends and what they can play together; every list says the same. */
    @Test fun theGameNightInTheDemo() = runBlocking {
        val own = Demo(); val api = Api(Demo.pc())
        assertTrue(api.status().me!!.night); assertTrue(api.ping().has("night") && listOf("load", "stop", "save", "forget").all { api.ping().can("night_$it") }); assertTrue(api.night(NightAsk()).items.isNotEmpty())
        suspend fun page(ask: NightAsk = NightAsk(), roll: Boolean = false, text: Boolean = false) = NightPage(own.answer("GET", "night", ask.query(0, 200, roll = roll, text = text)))
        suspend fun tell(action: String, vararg more: Pair<String, String>) = own.answer("POST", "action", body = JSONObject(mapOf("action" to action) + more))
        for (show in NightAsk.STATES) { val p = page(NightAsk(show = show)); assertEquals(p.count(show), p.total); assertTrue(p.total > 0 && p.items.all { it.state == show }) }
        val all = page(); assertEquals(listOf("toast", "gertrude"), all.chosen.map { it.id }); assertEquals(all.total, all.items.size); assertEquals(all.items.map { it.minutes }.sortedDescending(), all.items.map { it.minutes })
        assertTrue(all.items.filter { it.state == "buy" }.all { it.missing.size == 1 && it.price.isNotEmpty() } && all.items.any { "" in it.missing })
        assertEquals(0, page(NightAsk(emptyList())).total); assertTrue(page(NightAsk(listOf("ghost"))).items.isEmpty()); assertEquals(1, page(NightAsk(listOf("toast", "ghost"))).chosen.count { it.unknown })
        val drawn = page(roll = true).drawn; assertTrue(all.items.any { it.appid == drawn?.appid }); assertTrue("Captain Toast" in page(text = true).text)
        assertTrue(runCatching { tell("night_save", "name" to "", "with" to "toast") }.isFailure)
        val both = NightAsk(listOf("owl", "toast")); tell("night_save", "name" to "Friday", "with" to "toast,owl"); assertEquals("Friday", page(both).group); tell("night_forget", "name" to "Friday"); assertEquals("", page(both).group)
        assertFalse(page().running); tell("night_load"); assertTrue(page().running); tell("night_stop"); assertFalse(page().running)
    }

    /** v3.5.2: invented player numbers; every list says the same. */
    @Test fun howManyArePlayingInTheDemo() = runBlocking {
        val own = Demo(); val api = Api(Demo.pc())
        assertTrue(api.status().me!!.players); assertTrue(api.ping().has("players") && api.ping().can("players_look") && api.ping().can("players_stop")); assertTrue(api.players(PlayersAsk()).items.isNotEmpty())
        suspend fun page(ask: PlayersAsk = PlayersAsk()) = PlayersPage(own.answer("GET", "players", ask.query(0, 200)))
        for (show in PlayersAsk.SHOWS) { val p = page(PlayersAsk(show)); assertEquals(p.count(show), p.total); assertTrue(p.total > 0 && p.items.all { it.state == show || it.mood == show || show == PlayersAsk.ALL || show == PlayersAsk.NEWS }) }
        val all = page(); assertEquals(all.total, PlayersAsk.STATES.sumOf(all::count)); assertEquals(all.players, all.items.sumOf { maxOf(0, it.n).toLong() }); assertEquals(all.items.map { it.n }.sortedDescending(), all.items.map { it.n })
        assertTrue(all.items.all { it.peak >= it.n } && all.items.any { it.minutes > 0 }); assertTrue(page(PlayersAsk(PlayersAsk.NEWS)).items.all { it.state in PlayersAsk.MOODS && it.at > 0 }); assertEquals(listOf("Goat Accountant"), page(PlayersAsk(words = "GOAT")).items.map { it.name })
        assertFalse(page().running); own.answer("POST", "action", body = JSONObject("""{"action":"players_look"}""")); assertTrue(page().running); own.answer("POST", "action", body = JSONObject("""{"action":"players_stop"}""")); assertFalse(page().running)
    }

    /** v3.4.7: invented games that can no longer be bought; every list says the same. */
    @Test fun whatIsNoLongerForSaleInTheDemo() = runBlocking {
        val own = Demo(); val api = Api(Demo.pc())
        assertTrue(api.status().me!!.gone); assertTrue(api.ping().has("gone") && api.ping().can("gone_look") && api.ping().can("gone_stop")); assertTrue(api.gone(GoneAsk()).items.isNotEmpty())
        suspend fun page(ask: GoneAsk = GoneAsk()) = GonePage(own.answer("GET", "gone", ask.query(0, 200)))
        for (show in GoneAsk.SHOWS) { val p = page(GoneAsk(show)); assertEquals(p.count(show), p.total); assertTrue(p.items.all { if (show in GoneAsk.STATES) it.state == show else show == GoneAsk.NEWS || it.state != GoneAsk.BACK }) }
        val all = page(); assertEquals(all.total, GoneAsk.STATES.sumOf(all::count)); assertTrue(all.asked > all.total && all.items.any { it.since == 0L && it.seen > 0 } && all.items.any { it.wish }); assertEquals(all.items.map { it.since }.sortedDescending(), all.items.map { it.since })
        assertTrue(page(GoneAsk(GoneAsk.NEWS)).items.let { news -> news.any { it.state == GoneAsk.BACK } && news.all { it.since > 0 } }); assertEquals(listOf("Cancelled Pinball"), page(GoneAsk(words = "PINBALL")).items.map { it.name })
        assertFalse(page().running); own.answer("POST", "action", body = JSONObject("""{"action":"gone_look"}""")); assertTrue(page().running); own.answer("POST", "action", body = JSONObject("""{"action":"gone_stop"}""")); assertFalse(page().running)
    }

    /** v3.4.4: the demo says the same in every list, and a mark can be taken back. */
    @Test fun thePileOfTheDemo() = runBlocking {
        val own = Demo(); val api = Api(Demo.pc())
        assertTrue(api.status().me!!.pile); assertTrue(api.ping().has("pile") && api.ping().can("pile_look") && api.ping().can("pile_mark")); assertTrue(api.pile(PileAsk()).items.isNotEmpty())
        suspend fun page(ask: PileAsk = PileAsk()) = PilePage(own.answer("GET", "pile", ask.query(0, 200)))
        fun mark(appid: Int, state: Any) = JSONObject(mapOf("action" to "pile_mark", "appid" to appid, "state" to state))
        for (show in PileAsk.SHOWS) { val p = page(PileAsk(show)); assertEquals(p.count(show), p.total); assertTrue(p.items.all { show == PileAsk.ALL || (if (show == PileAsk.NEXT) it.open else it.state == show) }) }
        val p = page(); assertEquals(p.games, p.total); assertEquals(p.left, p.items.sumOf { maxOf(0, it.left) }); assertEquals(p.unknown, p.items.count { it.left < 0 }); assertTrue(p.unknown > 0 && p.until > 0 && p.since.isNotEmpty())
        assertEquals(p.items.map { it.share }.sortedDescending(), p.items.map { it.share })
        val first = p.items[0]; own.answer("POST", "action", body = mark(first.appid, "dropped"))
        assertEquals("dropped" to true, page(PileAsk("dropped")).items.single().let { it.state to it.hand }); assertEquals(p.games - 1, page().games)
        own.answer("POST", "action", body = mark(first.appid, "")); assertEquals(p.items, page().items)
        for (bad in listOf(mark(5, "done"), mark(first.appid, "going"), mark(first.appid, 3))) assertTrue(runCatching { own.answer("POST", "action", body = bad) }.isFailure)
        assertEquals(listOf("Goat Accountant" to PileAsk.DONE), page(PileAsk(PileAsk.ALL, "GOAT")).items.map { it.name to it.state }) // its note says that it is finished
        assertFalse(page().busy); own.answer("POST", "action", body = JSONObject("""{"action":"pile_look"}""")); assertTrue(page().busy)
    }

    /** v3.4.1: invented sessions; every list adds up to the same. */
    @Test fun theDiaryOfTheDemo() = runBlocking {
        val own = Demo(); val api = Api(Demo.pc())
        assertTrue(api.status().me!!.diary); assertTrue(api.ping().has("diary") && api.ping().can("diary_look")); assertEquals(1, api.diary(DiaryAsk()).playing.size)
        suspend fun page(ask: DiaryAsk = DiaryAsk()) = DiaryPage(own.answer("GET", "diary", ask.query(0, 200)))
        for (period in DiaryAsk.PERIODS) for (show in DiaryAsk.SHOWS) {
            val p = page(DiaryAsk(show, period)); assertEquals(p.count(show), p.total); assertEquals(p.total, p.items.map { it.id }.distinct().size)
            if (show != DiaryAsk.LIBRARY) assertTrue(p.items.sumOf { it.seconds } - p.seconds in 0..2) // one game still runs
        }
        assertTrue(page().before > 0); assertEquals(-1L, page(DiaryAsk(period = DiaryAsk.YEAR)).before); assertTrue(page(DiaryAsk(period = DiaryAsk.MONTH)).seconds > page().seconds)
        val library = page(DiaryAsk(DiaryAsk.LIBRARY)); assertEquals(library.libraryTotal - library.libraryIdled, library.items.sumOf { it.own }); assertTrue(library.items.all { it.own in 0..it.total })
        assertEquals(listOf("Goat Accountant"), page(DiaryAsk(DiaryAsk.LIBRARY, words = "GOAT")).items.map { it.name })
        assertFalse(page().busy); own.answer("POST", "action", body = JSONObject("""{"action":"diary_look"}""")); assertTrue(page().busy)
    }

    /** v3.3.8: invented screenshots with drawn pictures; copying them leaves none open. */
    @Test fun theScreenshotsOfTheDemo() = runBlocking {
        val own = Demo(); val api = Api(Demo.pc())
        assertTrue(api.status().me!!.shots); assertTrue(api.ping().has("shots") && api.ping().can("shots_save"))
        suspend fun page(ask: ShotAsk = ShotAsk()) = ShotPage(own.answer("GET", "shots", ask.query(0, 50)))
        val p = page(); assertEquals(p.games, p.items.size); assertTrue(p.pics && !p.busy); assertEquals(p.items.map { it.last }.sortedDescending(), p.items.map { it.last })
        assertEquals(p.shots, p.items.sumOf { it.count }); assertEquals(p.saved, p.items.sumOf { it.saved })
        for ((show, n) in listOf(ShotAsk.OPEN to p.open, ShotAsk.SAVED to p.copied)) assertEquals(n, page(ShotAsk(show)).also { assertTrue(it.total in 1 until p.games) }.total)
        assertEquals(listOf("Pixel Attic"), page(ShotAsk(words = "PIXEL")).items.map { it.name })
        val big = p.items[0]; val first = api.shotsOf(big.game); val rest = api.shotsOf(big.game, first.items.size)
        assertEquals(12, first.items.size); assertEquals(big.count, first.total); assertEquals(big.count, (first.items + rest.items).map { it.at }.distinct().size)
        for (s in p.items.flatMap { api.shotsOf(it.game).items }) assertEquals(200, smallPicture(s.pic)!!.width)
        assertNull(smallPicture("")); assertNull(smallPicture("bm8gcGljdHVyZQ=="))
        own.answer("POST", "action", body = JSONObject("""{"action":"shots_save"}""")); val more = page(); assertTrue(more.running); assertEquals(0, more.open); assertEquals(more.shots, more.saved); assertEquals(p.shots - p.saved, more.last.done)
    }

    /** v3.3.4: invented backups; one more can be made, and only one at a time. */
    @Test fun theSavegamesOfTheDemo() = runBlocking {
        val api = Api(Demo.pc())
        assertTrue(api.status().me!!.saves); assertTrue(api.ping().has("saves") && api.ping().can("saves_all") && api.ping().can("saves_one"))
        val p = api.saves(SaveAsk()); assertEquals(p.games, p.items.size); assertFalse(p.busy); assertEquals(p.items.map { it.last }.sortedDescending(), p.items.map { it.last })
        for ((show, n) in listOf(SaveAsk.AUTO to p.auto, SaveAsk.HAND to p.hand)) assertEquals(n, api.saves(SaveAsk(show)).also { assertTrue(it.total in 1 until p.games) }.total)
        val old = p.items.last(); api.action("saves_one", mapOf("appid" to old.appid))
        val more = api.saves(SaveAsk()); assertTrue(more.running); assertEquals(old.appid, more.items[0].appid); assertEquals(old.count + 1, more.items[0].count)
        assertThrows(Refused::class.java) { runBlocking { api.action("saves_all") } }
        assertEquals(listOf(old.appid), api.saves(SaveAsk(words = old.name.uppercase())).items.map { it.appid })
    }

    /** v3.3.3: an invented wishlist; a wish changes what fits. */
    @Test fun theWishlistOfTheDemo() = runBlocking {
        val api = Api(Demo.pc())
        assertTrue(api.status().me!!.wishes); assertTrue(api.ping().has("wishes") && api.ping().can("wish_look") && api.ping().can("wish_set"))
        val p = api.wishes(WishAsk()); assertEquals(p.total, p.items.size); assertEquals(p.games, p.total); assertFalse(p.running)
        for ((show, n) in listOf(WishAsk.SALE to p.sale, WishAsk.FITS to p.fits, WishAsk.OWN to p.own)) assertEquals(n, api.wishes(WishAsk(show)).also { assertTrue(it.total > 0) }.total)
        assertTrue(api.wishes(WishAsk(WishAsk.FITS)).items.all { it.why.isNotEmpty() })
        val dear = p.items.first { it.why.isEmpty() && it.wish.empty && it.cut == 0 }
        api.action("wish_set", Wish(dear.price, "EUR").body(dear.appid)); assertEquals(p.fits + 1, api.wishes(WishAsk()).fits)
        assertEquals(listOf("wish"), api.wishes(WishAsk(words = dear.name.uppercase())).items.map { it.why })
        api.action("wish_set", Wish().body(dear.appid)); assertEquals(p.own, api.wishes(WishAsk()).own)
        api.action("wish_look"); assertTrue(api.wishes(WishAsk()).running)
    }

    /** v3.2.7: sets with missing cards, their prices and the basket, in the same words as a PC. */
    @Test fun missingCardsOfTheDemo() = runBlocking {
        var time = System.currentTimeMillis(); val demo = Demo { time }
        suspend fun list(vararg q: Pair<String, String>) = BuyList(demo.answer("GET", "buy", mapOf(*q)))
        suspend fun tell(what: String, vararg keys: String) = demo.answer("POST", "buy", body = JSONObject().put("do", what).apply { if (keys.isNotEmpty()) put("keys", JSONArray(keys.toList())) })
        assertTrue(Api(Demo.pc()).ping().has("buy"))
        val p = list(); assertEquals(p.sets, p.items.size); assertEquals(p.suggest.sets, p.items.count { it.take })
        val row = p.items.first { it.level == 0 && it.have == 5 && it.total == 10 }; assertEquals(5, row.need) // v4.0.1: only what the next badge lacks
        val whole = list("goal" to "level").items.first { it.key == row.key }; assertEquals(5 * 5 + 5 * 4, whole.need); assertEquals(listOf(100, 500), listOf(row.xp, whole.xp)) // five of the missing ones, four of the others
        val one = list("key" to row.key); assertEquals(row, one.set); assertEquals(row.need, one.cards.sumOf { it.need }); assertEquals(row.cents, one.cards.sumOf { it.cents ?: 0 })
        assertEquals(listOf(row.key), list("q" to row.name.lowercase()).items.map { it.key })
        val b = BuyBasket(tell("cart")); assertTrue(b.ready && b.pages.size > 1); assertEquals(listOf(p.suggest.sets, p.suggest.pieces, p.suggest.cents), listOf(b.sets, b.pieces, b.cents))
        val open = p.items.first { it.cents == null }.key; assertEquals(listOf(open), BuyBasket(tell("cart", open)).missing)
        tell("prices", open); assertEquals("prices", list().job); time += 5_000; assertFalse(list().busy); assertTrue(BuyBasket(tell("cart", open)).ready)
        tell("opened", row.key); assertFalse(list("key" to row.key).set!!.take)
        assertEquals("run", p.round.state); assertEquals(listOf(p.sets - 1, p.sets), listOf(p.round.done, p.round.total)); assertEquals("done", list().round.state) // v3.9.8
        val other = Demo { time }; suspend fun state() = BuyList(other.answer("GET", "buy", emptyMap())).round.state
        for ((what, then) in listOf("stop" to "rest", "round" to "run")) { other.answer("POST", "buy", body = JSONObject().put("do", what)); assertEquals(then, state()) }
    }

    /** v4.0.1: the goal, the order, the XP of all sets and the way to the next Steam level. */
    @Test fun setsToFinishInTheDemo() = runBlocking {
        val demo = Demo { System.currentTimeMillis() }
        suspend fun list(vararg q: Pair<String, String>) = BuyList(demo.answer("GET", "buy", mapOf(*q)))
        val p = list(); assertEquals(listOf("set", "fewest"), listOf(p.goal, p.order)); assertEquals(p.items.map { it.need }, p.items.map { it.need }.sortedBy { it })
        val cheap = list("order" to "cheap").items; assertEquals(cheap.map { it.cents }, cheap.map { it.cents }.sortedBy { it ?: Int.MAX_VALUE }); assertEquals(p.items.toSet(), cheap.toSet())
        assertEquals(list("order" to "name").items.map { it.name }, p.items.map { it.name }.sortedBy { it.lowercase() })
        val g = p.gain!!; assertEquals(listOf(p.items.size, p.items.sumOf { it.xp }, p.items.sumOf { it.cents ?: 0 }, 1), listOf(g.sets, g.xp, g.cents, g.open)); assertTrue(g.cards >= g.games && g.games > 0 && g.full == 1)
        val s = p.steam!!; val plan = LevelPage(demo.answer("GET", "level", mapOf("goal" to "59")))
        assertEquals(listOf(58, 59, 300, 3, plan.cents), listOf(s.level, s.next, s.left, s.badges, s.cents)); assertEquals(59, s.reaches)
        assertTrue(list("goal" to "level").let { it.gain!!.xp > g.xp && it.steam!!.reaches > s.reaches })
        val b = BuyBasket(demo.answer("POST", "buy", body = JSONObject().put("do", "cart").put("goal", "level"))); assertEquals(list("goal" to "level").suggest.pieces, b.pieces)
    }

    /** v3.2.1: the ranking, the games and one friend, in the same words as a PC. */
    @Test fun friendsToCompareWith() = runBlocking {
        val api = Api(Demo.pc())
        assertTrue(api.status().me!!.friends); assertTrue(api.ping().has("friends") && api.ping().can("friends_load"))
        val p = api.friends(FriendAsk())
        assertEquals(listOf(6, 6, 4), listOf(p.total, p.people.size, p.counted)); assertEquals(listOf(1, 2, 3, 4, 0, 0), p.people.map { it.place })
        assertTrue(p.above!!.ahead > 0 && p.below!!.ahead < 0); assertEquals(p.me, p.people.single { it.me }); assertNull(p.people.first().profile)
        val games = api.friends(FriendAsk(FriendAsk.GAMES, "recent", true))
        assertTrue(games.games.isNotEmpty() && games.games.all { it.mine > 0 && it.bestMinutes > 0 && it.place in 1..it.owners }); assertEquals("recent", games.by)
        val one = FriendAsk(FriendAsk.TOGETHER, with = "toast"); val all = api.friends(one)
        assertEquals("ok", all.friend!!.first); assertEquals(all.common, all.games.size)
        assertEquals(all.more, api.friends(one.copy(show = "ahead")).total); assertEquals(all.less, api.friends(one.copy(show = "behind")).total)
        assertEquals("private", api.friends(one.copy(with = "ghost")).friend!!.first); assertNull(api.friends(one.copy(with = "nobody")).friend)
        assertEquals(listOf("Goat Accountant"), api.friends(one.copy(words = " goat ")).games.map { it.name })
        api.action("friends_load"); assertTrue(api.friends(FriendAsk()).reading.running)
        api.action("friends_stop"); assertFalse(api.friends(FriendAsk()).reading.running)
    }

    /** The news of the own games (v3.2.4): filters, a whole post, marks and stars. */
    @Test fun newsOfTheInventedGames() = runBlocking {
        val api = Api(Demo.pc())
        assertTrue(api.ping().has("news"))
        api.news(NewsAsk(), 0, 1).items[0].let { api.markNews("unread", "appid" to it.appid, "id" to it.id) } // the demo is the same one for every test
        val all = api.news(NewsAsk(), 0, 40)
        assertEquals(all.total, all.items.size); assertEquals("", all.line); assertTrue(all.items.zipWithNext().all { (a, b) -> a.date >= b.date })
        assertTrue(api.news(NewsAsk(view = "patch"), 0, 40).items.all { it.kind == "patch" })
        val two = api.news(NewsAsk(), 0, 2)
        assertEquals(all.items, api.news(NewsAsk(), 1, 40).after(two).items) // the pieces overlap, nothing comes twice
        // v3.2.8: while the PC reads, the first piece comes again; what was loaded behind it stays, also when a new post moved everything
        assertEquals(all.items, two.again(all, NewsAsk()).items); assertEquals(all.items, two.copy(items = all.items.take(3)).again(all.copy(items = all.items.drop(1)), NewsAsk()).items)
        assertEquals(two.items, two.again(all.copy(items = all.items.map { it.copy(read = true) }), NewsAsk(unread = true)).items)
        assertEquals(all.items.take(3), two.copy(total = 3).again(all, NewsAsk()).items); assertEquals(two.items, two.again(null, NewsAsk()).items)
        assertEquals(listOf("0:09", "2:00", "59:59", "2:00:05"), listOf(9L, 120, 3599, 7205).map(::timer))
        val first = all.items.first(); val text = api.newsPost(first.appid, first.id)
        assertEquals(first.title, text.post.title); assertTrue(text.blocks.any { it.kind == "li" }); assertTrue(text.opens)
        api.markNews("read", "appid" to first.appid, "id" to first.id)
        val left = api.news(NewsAsk(unread = true), 0, 40)
        assertEquals(all.unread - 1, left.unread); assertEquals(left.unread, left.total); assertEquals(left.unread, all.marked(first.id, true).unread)
        val other = all.items.first { !it.star }
        api.markNews("star", "appid" to other.appid, "on" to true)
        assertTrue(api.news(NewsAsk(stars = true), 0, 40).items.any { it.appid == other.appid })
        assertTrue(api.news(NewsAsk(other.appid), 0, 40).let { p -> p.star && p.items.all { it.appid == other.appid } })
        api.markNews("read", "all" to true)
        assertEquals(0, api.news(NewsAsk(), 0, 40).unread)
        assertEquals(404, refused { runBlocking { api.newsPost(1, "demo99") } })
    }

    /** The invented sale counts, waits, changes its speed and ends; nobody can start one. */
    @Test fun saleOfTheInventory() = runBlocking {
        val api = Api(Demo.pc())
        assertEquals(10.0, api.status().sale!!.pause, 0.0)
        fun sale() = Status(ask("status")).sale
        val first = sale()!!; assertEquals("pause", first.why)
        time += 25_000; assertEquals(first.done + 2, sale()!!.done); assertEquals(5L, sale()!!.next)
        tell("action", "action" to "sale_hold"); time += 60_000; assertEquals(first.done + 2, sale()!!.done); assertTrue(sale()!!.held)
        tell("action", "action" to "sale_go_on"); tell("action", "action" to "sale_pace", "seconds" to 30)
        time += 30_000; assertEquals(first.done + 3, sale()!!.done); assertEquals(30.0, sale()!!.pause, 0.0)
        assertEquals(400, refused { tell("action", "action" to "sale_pace", "seconds" to 1) })
        tell("action", "action" to "sale_stop"); assertNull(sale())
        assertEquals(400, refused { tell("action", "action" to "sale_go_on") })
        assertEquals(400, refused { tell("action", "action" to "sale_start") })
    }

    /** The catch-up calculator (v3.0.8): the page of a game leaves out what it does not know, so the demo must send known words. */
    @Test fun playersToCatchUpWith() {
        val players = ask("game", "appid" to "900000001").obj("chase").list("players")
        assertEquals(2, players.size)
        for (p in players) {
            assertEquals(listOf("still", "same", "nonstop"), p.list("cases").map { it.text("case") })
            for (case in p.list("cases")) assertEquals(case.text("kind") == "reached", case.num("days") != null)
        }
        assertEquals(40.0, players[1].list("cases")[1].num("days")!!, 1e-6) // 720 hours at 24 against 6 a day
    }

    /** Hidden games (v3.2.2) leave the lists, but they go on running and there is a way back. */
    @Test fun hideAndShowAgain() = runBlocking {
        val api = Api(Demo.pc()); assertTrue(api.ping().has("action:game_hide"))
        fun hidden() = ask("games", "list" to "hidden").list("items").map { it.text("name") }
        val first = "900000001"
        assertEquals(emptyList<String>(), hidden()); assertFalse(ask("game", "appid" to first).getBoolean("hidden"))
        tell("action", "action" to "game_hide", "appid" to 900_000_001)
        assertEquals(listOf("Potato Farmer 2077"), hidden()); assertTrue(ask("game", "appid" to first).getBoolean("hidden"))
        assertEquals(1, Status(ask("status")).hidden)
        for (list in GameList.entries) assertEquals(11, ask("games", "list" to list.api).optInt("total"))
        ask("status").let { s -> assertEquals(4, s.obj("playtime").optInt("active")); assertTrue(s.list("active").none { it.text("name") == "Potato Farmer 2077" }) }
        assertTrue(ask("details").obj("stats").let { it.optInt("games") == 12 && it.list("top").size == 11 })
        tell("action", "action" to "game_hide", "appid" to 900_000_002); tell("action", "action" to "game_unhide", "appid" to 900_000_001)
        assertEquals(listOf("Dungeons & Deadlines"), hidden())
        tell("action", "action" to "game_unhide", "all" to true); assertEquals(0, Status(ask("status")).hidden)
        assertEquals(emptyList<Any>(), api.hidden())
    }

    @Test fun nothingAsksSteamForInventedGames() {
        for (pictures in listOf(portrait(900_000_001), wide(900_000_005), small(900_000_012))) assertTrue(pictures.isEmpty())
        assertEquals(2, portrait(440).size)
        assertTrue(Demo.HOST.endsWith(".invalid")); assertNull(Demo.pc().relay)
        assertFalse(Demo.pc().watched) // no service and no question about notifications just for looking around
        assertFalse(Demo.pc().address.contains("invalid"))
    }

    @Test fun oneSecondIsAMinute() {
        fun hours() = ask("game", "appid" to "900000001").num("hours")!!
        val before = hours()
        time += 30_000
        assertEquals(before + 0.5, hours(), 1e-9)
        tell("action", "action" to "playtime_stop"); time += 30_000
        assertEquals(before + 0.5, hours(), 1e-9)
        assertEquals(0, ask("status").obj("playtime").optInt("active"))
        tell("action", "action" to "playtime_start"); tell("action", "action" to "set_playtime_slots", "value" to 99)
        assertEquals(10, ask("status").obj("playtime").optInt("active")) // two have reached their goal
    }

    /** v3.7.2: the time for the games of now, and the one with everything Free Packages still brings. */
    @Test fun bothTimesOfTheLibrary() {
        fun now() = Playtime(ask("status").obj("playtime"))
        assertEquals("", now().etaAll) // Free Packages is off: nothing is to come
        tell("action", "action" to "free_start")
        val p = now()
        assertTrue(p.eta.isNotEmpty() && p.etaAll.startsWith("~") && p.etaAll != "~${p.eta}")
        assertTrue(p.coming > 0 && p.progressAll > 0f && p.progressAll < p.progress)
        val old = Playtime(JSONObject("""{"eta":"12 h","progress":0.5}""")) // a PC before v3.7.2
        assertEquals(listOf<Any>("12 h", "", "", 0, 0f), listOf(old.eta, old.etaAll, old.etaAllSub, old.coming, old.progressAll))
    }

    @Test fun gamesThatLostTheir100Percent() {
        fun perfect() = Perfect(ask("details").obj("perfect"))
        assertEquals(1, perfect().count); assertEquals(3, perfect().open); assertEquals(3, perfect().games.count { it.waits })
        val first = perfect().games.first()
        assertEquals(400, refused { tell("action", "action" to "perfect_again", "appid" to first.appid) })
        tell("action", "action" to "perfect_again", "appid" to first.appid, "confirm" to true); assertEquals(2, perfect().games.count { it.waits })
        tell("action", "action" to "perfect_again", "confirm" to true); assertEquals(0, perfect().games.count { it.waits })
        tell("action", "action" to "perfect_mute", "appid" to first.appid, "value" to true); assertTrue(perfect().games.first().muted)
        tell("action", "action" to "perfect_mute", "appid" to first.appid, "value" to false); assertFalse(perfect().games.first().muted)
    }

    @Test fun hiddenFromFriendsWhileSomethingRuns() { // v3.2.9
        fun now() = Invisible(ask("details").obj("invisible"))
        assertTrue(now().hidden)
        tell("action", "action" to "inv_show"); assertTrue(now().skip); assertFalse(now().hidden)
        tell("action", "action" to "inv_hide"); assertTrue(now().hidden)
        tell("action", "action" to "inv_show"); tell("action", "action" to "stop_all")
        assertEquals(listOf(false, false), listOf(now().skip, now().hidden))
    }

    /** Every open trading card in one sweep: a card every 30 minutes of the demo clock, the rest waits for it. */
    @Test fun cardsInOneSweep() {
        fun cards() = Cards(ask("details").obj("cards"))
        val before = cards(); assertFalse(before.on); assertEquals(10, before.drops); assertEquals(4, before.count); assertEquals(300, before.minutes); assertTrue(before.came.isEmpty())
        assertEquals(listOf(t("cards_sum", "4", "10"), t("cw_why_play", "1")), watchLines(before.watch!!).drop(1)) // v3.3.1: the card watch waits for the play time
        assertEquals(listOf(t("cw_off")), watchLines(CardWatch(JSONObject()))); assertEquals(listOf(t("cw_soon")), watchLines(CardWatch(JSONObject("""{"on":true}"""))))
        assertEquals(t("cw_none_new"), watchLines(CardWatch(JSONObject("""{"on":true,"at":100,"which":"new"}"""))).last()); assertNull(Cards(JSONObject()).watch)
        tell("action", "action" to "cards_start"); time += 20_000
        assertEquals("running" to 10, cards().now!!.let { it.state to it.next }); assertEquals(3, cards().games.count { it.state == "waiting" })
        assertEquals("cards" to 0, ask("status").obj("playtime").let { it.text("paused") to it.optInt("active") })
        time += 45_000
        val two = cards(); assertEquals(2, two.arrived); assertEquals(0, two.came.first().left); assertEquals(3, two.count); assertTrue(two.games.none { it.name == two.came.first().name })
        assertEquals(t("cards_state_next", hoursMinutes(two.now!!.next!!)), cardState(two.now!!)); assertTrue(cardLine(two).startsWith(two.now!!.name))
        tell("action", "action" to "cards_stop"); time += 60_000; assertEquals(2, cards().arrived)
        tell("action", "action" to "cards_start"); time += 600_000
        val end = cards(); assertFalse(end.on); assertEquals(0, end.drops); assertEquals(10, end.came.size); assertNull(end.minutes)
        assertEquals("", ask("status").obj("playtime").text("paused"))
    }

    /** What a real PC refuses, the demo refuses too. */
    @Test fun sameRulesAsAPc() {
        assertEquals(400, refused { tell("action", "action" to "achievements_start") })
        tell("action", "action" to "achievements_start", "confirm" to true)
        assertTrue(ask("status").obj("achievements").optBoolean("running"))
        val key = tell("action", "action" to "boom_arm").text("token")
        assertEquals(409, refused { tell("action", "action" to "boom_start", "token" to key) })
        time += 120_000
        assertEquals(409, refused { tell("action", "action" to "boom_start", "token" to "x") })
        tell("action", "action" to "boom_start", "token" to key); time += 10_000
        assertEquals("running" to 12, ask("status").obj("boom").let { it.text("phase") to it.optInt("running") })
        assertEquals(409, refused { tell("action", "action" to "boom_start", "token" to key) })
        tell("action", "action" to "boom_stop"); assertEquals("", ask("status").obj("boom").text("phase"))
        assertEquals(404, refused { ask("something") }); assertEquals(404, refused { ask("game", "appid" to "440") }); assertEquals(400, refused { tell("action", "action" to "format_c") })
    }

    @Test fun logAndMessages() {
        val head = ask("log", "n" to "1"); val end = head.optInt("end")
        assertEquals(180, end); assertEquals(1, head.getJSONArray("lines").length())
        assertEquals(0, ask("log", "after" to "$end").getJSONArray("lines").length())
        tell("action", "action" to "notify_test")
        assertTrue(ask("log", "after" to "$end").getJSONArray("lines").getString(0).endsWith("DEMO notify_test"))
        assertEquals("notice", ask("events", "since" to "0").list("events").single().text("kind"))
        assertEquals(1, ask("events", "since" to "1").optInt("seq")); assertEquals(0, ask("events", "since" to "1").list("events").size)
        repeat(200) { tell("action", "action" to "library_reload") }
        val all = ask("log", "n" to "1000"); assertEquals(300, all.getJSONArray("lines").length()); assertEquals(381, all.optInt("end")); assertEquals(81, all.optInt("start"))
        val t = System.nanoTime(); runBlocking { demo.answer("GET", "events", mapOf("since" to "1"), wait = 1) }
        assertTrue(System.nanoTime() - t > 900_000_000) // waits like the PC, so the service does not run in circles
    }

    @Test fun phonesCanBeManaged() {
        tell("phones", "do" to "rename", "id" to "old", "name" to "Found it"); tell("phones", "do" to "remove", "id" to "tablet")
        assertEquals(listOf("me", "old"), ask("phones").list("phones").map { it.text("id") }); assertEquals("Found it", ask("phones").list("phones")[1].text("name"))
        assertEquals(400, refused { tell("phones", "do" to "remove", "id" to "me") }); assertEquals(404, refused { tell("phones", "do" to "leave") })
        assertTrue(tell("phones", "do" to "invite", "role" to "read", "minutes" to 5, "count" to 2).obj("invite").text("link").isNotEmpty())
        tell("phones", "do" to "invite_end"); assertEquals("", ask("phones").obj("invite").text("link"))
    }

    /** Real letters, really sealed, only that nobody carries them away. */
    @Test fun theInventedDevicesWriteBack() = runBlocking {
        val chat = ChatClient(JSONObject()); val post = Api(Demo.pc()).post
        chat.sync(post)
        assertEquals(setOf("pc", "tablet", "old"), chat.now.people.keys)
        assertTrue(chat.write("tablet", "Hallo")); chat.sync(post)
        val news = chat.sync(post) + chat.now.chats.getValue("tablet").msgs.filter { it.from == "tablet" }
        assertTrue(news.isNotEmpty())
        assertEquals(listOf("tablet"), chat.now.chats.getValue("tablet").msgs.first().read)
        assertTrue(chat.now.chats.getValue("tablet").msgs.last().text.contains("flour"))
    }

    @Test fun opensAndGoesAgain() {
        val safe = store(temp.root); val m = AppModel(safe, disk = Dispatchers.Unconfined)
        fun wait(until: () -> Boolean) { for (i in 0 until 200) { ShadowLooper.idleMainLooper(); if (until()) return; Thread.sleep(20) }; assertTrue(until()) }
        wait { m.loaded }
        m.openDemo(); m.openDemo()
        wait { m.status != null && m.ping != null && m.details != null }
        assertEquals(1, m.pcs.size); assertTrue(m.demo); assertEquals(Conn.Online, m.conn); assertNull(m.reach)
        runBlocking { m.lookAtAddresses() }
        assertEquals("203.0.113.20", m.publicAddress!!.ip)
        m.forget(Demo.ID)
        wait { m.pcs.isEmpty() && m.openId == null }
        assertTrue(safe.pcs().isEmpty())
    }
}
