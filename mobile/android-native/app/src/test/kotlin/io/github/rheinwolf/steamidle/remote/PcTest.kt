package io.github.rheinwolf.steamidle.remote

import android.os.Build
import io.github.rheinwolf.steamidle.remote.core.Address
import io.github.rheinwolf.steamidle.remote.core.Addresses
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
import io.github.rheinwolf.steamidle.remote.core.JotterAsk
import io.github.rheinwolf.steamidle.remote.core.JotterPage
import io.github.rheinwolf.steamidle.remote.core.ModAsk
import io.github.rheinwolf.steamidle.remote.core.ModPage
import io.github.rheinwolf.steamidle.remote.core.OtherAsk
import io.github.rheinwolf.steamidle.remote.core.OtherPage
import io.github.rheinwolf.steamidle.remote.core.GoneAsk
import io.github.rheinwolf.steamidle.remote.core.AddonAsk
import io.github.rheinwolf.steamidle.remote.core.GonePage
import io.github.rheinwolf.steamidle.remote.core.AddonPage
import io.github.rheinwolf.steamidle.remote.core.LaunchAsk
import io.github.rheinwolf.steamidle.remote.core.LaunchPage
import io.github.rheinwolf.steamidle.remote.core.CloudAsk
import io.github.rheinwolf.steamidle.remote.core.CloudPage
import io.github.rheinwolf.steamidle.remote.core.LevelPage
import io.github.rheinwolf.steamidle.remote.core.PaidAsk
import io.github.rheinwolf.steamidle.remote.core.RoomAsk
import io.github.rheinwolf.steamidle.remote.core.RoomPage
import io.github.rheinwolf.steamidle.remote.core.SaveAsk
import io.github.rheinwolf.steamidle.remote.core.SavePage
import io.github.rheinwolf.steamidle.remote.core.ShotAsk
import io.github.rheinwolf.steamidle.remote.core.ShotPage
import io.github.rheinwolf.steamidle.remote.core.Wish
import io.github.rheinwolf.steamidle.remote.core.WishAsk
import io.github.rheinwolf.steamidle.remote.core.PublicAddress
import io.github.rheinwolf.steamidle.remote.core.BuyBasket
import io.github.rheinwolf.steamidle.remote.core.BuyList
import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.ApiError
import io.github.rheinwolf.steamidle.remote.core.ChatClient
import io.github.rheinwolf.steamidle.remote.core.ChatPost
import io.github.rheinwolf.steamidle.remote.core.ChatState
import io.github.rheinwolf.steamidle.remote.core.AchAsk
import io.github.rheinwolf.steamidle.remote.core.FriendAsk
import io.github.rheinwolf.steamidle.remote.core.GameList
import io.github.rheinwolf.steamidle.remote.core.NewsAsk
import io.github.rheinwolf.steamidle.remote.core.Offline
import io.github.rheinwolf.steamidle.remote.core.PairTarget
import io.github.rheinwolf.steamidle.remote.core.Option
import io.github.rheinwolf.steamidle.remote.core.OptionAnswer
import io.github.rheinwolf.steamidle.remote.core.Pairing
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Refused
import io.github.rheinwolf.steamidle.remote.core.RelayError
import io.github.rheinwolf.steamidle.remote.core.RelayWay
import io.github.rheinwolf.steamidle.remote.core.RoadError
import io.github.rheinwolf.steamidle.remote.core.RoadLine
import io.github.rheinwolf.steamidle.remote.core.Sheet
import io.github.rheinwolf.steamidle.remote.core.SignedOut
import io.github.rheinwolf.steamidle.remote.core.Term
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.ThisPhone
import io.github.rheinwolf.steamidle.remote.core.WrongCert
import io.github.rheinwolf.steamidle.remote.core.WrongCode
import io.github.rheinwolf.steamidle.remote.core.LogTerminal
import io.github.rheinwolf.steamidle.remote.core.b64
import io.github.rheinwolf.steamidle.remote.core.random
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.watch.Letter
import io.github.rheinwolf.steamidle.remote.watch.Line
import io.github.rheinwolf.steamidle.remote.watch.News
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Assert.fail
import org.junit.Assume.assumeNotNull
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.annotation.Config
import org.json.JSONObject
import java.io.File
import java.util.Collections
import java.util.Locale

/**
 * Against the REAL server of the PC program, in three versions:
 *   python mobile/tool/fake_pc.py --port 18765 --signed-in &                 SIA_FAKE_PC=127.0.0.1:18765
 *   python mobile/tool/fake_pc.py --port 18766 --tls &                       SIA_FAKE_PC_TLS=127.0.0.1:18766
 *   python mobile/tool/fake_pc.py --port 18769 --tls --admin &               SIA_FAKE_PC_ADMIN=127.0.0.1:18769
 *   python tests/fake_relay.py --port 18767 --access AAA… (43 × A) &
 *   python mobile/tool/fake_pc.py --port 18768 --tls --relay http://127.0.0.1:18767 --relay-access AAA… &   SIA_FAKE_PC_ROAD=127.0.0.1:18768
 */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35])
class PcTest {
    @get:Rule val folder = TemporaryFolder()
    private val secret = "test-pair-secret"

    @Before fun fresh() {
        Texts.load(RuntimeEnvironment.getApplication(), Locale.ENGLISH)
        Api.forgetWays()
        Api.forgetAnswers()
        Api.roadMode = "auto"
    }

    private fun pc(env: String, fp: String = "", secret: String = ""): Pc {
        val at = System.getenv(env)
        assumeNotNull(at)
        return Pc("p", at.substringBefore(':'), at.substringAfter(':').toInt(), "TESTTEST", "PC", fp = fp, secret = secret)
    }
    private suspend fun sealed(env: String) = pc(env).let { it.copy(fp = Api.probe(it.host, it.port), secret = secret) }
    private suspend inline fun <reified E : ApiError> refuses(work: () -> Unit): E {
        try { work() } catch (e: ApiError) { return e as? E ?: throw AssertionError("wrong error", e) }
        throw AssertionError("no error")
    }

    @Test fun questionsAndCommands() = runBlocking {
        val a = Api(pc("SIA_FAKE_PC"))
        assertTrue(a.ping().can("playtime_start"))
        val s = a.status()
        assertTrue(s.host.isNotEmpty() && s.playtime.total > 0)
        assertEquals("Portal 2", a.games(GameList.Playtime, "all", "portal").second.single().name)
        assertTrue(a.games(GameList.Free, "waiting", "").second.isNotEmpty())
        assertTrue(a.details().has("stats") && a.events(0).seq >= 0)
        assertTrue(a.ping().can("playtime_stop") && "review" in a.ping().capabilities)
        var r = a.review(0)
        repeat(20) { if (r.asking) { delay(200); r = a.review(r.year) } }
        assertEquals("ready", r.replay?.state)
        assertTrue(r.days.isNotEmpty() && r.top.isNotEmpty() && r.year in r.years.take(2) && r.sheets.last() == Sheet.Replay) // until 15 January the PC shows the year before
        assertEquals(r.year - 1, a.review(r.year - 1).year)
        refuses<Refused> { a.friendAch(AchAsk()) }; assertFalse(a.status().me?.friendAch == true)
        refuses<Refused> { a.night(NightAsk()) }; assertFalse(a.status().me?.night == true)
        refuses<Refused> { a.paid(PaidAsk()) }; assertFalse(a.status().me?.paid == true)
        refuses<Refused> { a.wishes(WishAsk()) }; assertFalse(a.status().me?.wishes == true)
        refuses<Refused> { a.shots(ShotAsk()) }; assertFalse(a.status().me?.shots == true)
        refuses<Refused> { a.room(RoomAsk()) }; assertFalse(a.status().me?.room == true)
        refuses<Refused> { a.diary(DiaryAsk()) }; assertFalse(a.status().me?.diary == true)
        refuses<Refused> { a.trophies(TrophyAsk()) }; assertFalse(a.status().me?.trophies == true)
        refuses<Refused> { a.pile(PileAsk()) }; assertFalse(a.status().me?.pile == true)
        refuses<Refused> { a.downloads() }; assertFalse(a.status().me?.downloads == true)
        refuses<Refused> { a.gone(GoneAsk()) }; assertFalse(a.status().me?.gone == true)
        refuses<Refused> { a.players(PlayersAsk()) }; assertFalse(a.status().me?.players == true)
        refuses<Refused> { a.shops(OtherAsk()) }; refuses<Refused> { a.action("shops_look") }; assertFalse(a.status().me?.shops == true)
        refuses<Refused> { a.companions() }; refuses<Refused> { a.action("comp_set", mapOf("id" to "x", "on" to true)) }; assertFalse(a.status().me?.companions == true)
        refuses<Refused> { a.mods(ModAsk()) }; refuses<Refused> { a.action("mods_save") }; assertFalse(a.status().me?.mods == true)
        refuses<Refused> { a.jotter(JotterAsk()) }; refuses<Refused> { a.action("jot_set", mapOf("appid" to 730, "text" to "x")) }; assertFalse(a.status().me?.jotter == true)
        refuses<Refused> { a.addons(AddonAsk()) }; assertFalse(a.status().me?.addons == true)
        refuses<Refused> { a.launch(LaunchAsk()) }; assertFalse(a.status().me?.launch == true)
        refuses<Refused> { a.cloud(CloudAsk()) }; assertFalse(a.status().me?.cloud == true)
        refuses<Refused> { a.saves(SaveAsk()) }; assertFalse(a.status().me?.saves == true)
        refuses<Refused> { a.level() }; assertFalse(a.status().me?.level == true)
        refuses<Refused> { a.steamCheck() }; assertFalse(a.status().me?.check == true)
        refuses<Refused> { a.friends(FriendAsk()) } // names of other people never travel over a line that is not encrypted
        assertFalse(a.status().me?.friends == true)
        a.action("set_playtime_slots", mapOf("value" to 6))
        assertEquals(6, a.status().playtime.slots)
        refuses<Refused> { a.action("achievements_start") }
        refuses<WrongCode> { Api(pc("SIA_FAKE_PC").copy(token = "WRONGCOD")).status() }
        refuses<Offline> { Api(Pc("x", "127.0.0.1", 1)).status() }
        Unit
    }

    /** v3.2.1: the invented friends of the pretend PC, over the encrypted line. */
    @Test fun friendsAndTheirHours() = runBlocking {
        val a = joined("SIA_FAKE_PC_TLS").api
        assertTrue(a.ping().has("friends") && a.status().me?.friends == true)
        var p = a.friends(FriendAsk(), opened = true)
        repeat(30) { if (p.reading.running || p.reading.at == 0L) { delay(200); p = a.friends(FriendAsk()) } }
        assertEquals(6, p.people.size); assertEquals("Captain Toast", p.people[0].name)
        assertEquals(listOf("no_hours", "private"), p.people.takeLast(2).map { it.state })
        val both = a.friends(FriendAsk(view = FriendAsk.TOGETHER, with = p.people[0].id))
        assertEquals("ok", both.friend?.first); assertTrue(both.games.isNotEmpty() && both.common == both.games.size)
        a.manage("leave")
    }

    /** v3.3.0: made-up purchases, read by the program of the PC. */
    @Test fun whatWasPaid() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("paid") && a.status().me?.paid == true); a.action("paid_look")
        var p = a.paid(PaidAsk()); repeat(50) { if (p.running || p.at == 0L) { delay(200); p = a.paid(PaidAsk()) } }
        assertEquals(5, p.total); assertEquals(4947L, p.spent); assertEquals(4, p.games); assertEquals("Hades", p.items[0].name)
        assertEquals(listOf("Goat Bundle"), a.paid(PaidAsk(PaidAsk.UNKNOWN)).items.map { it.name }); assertEquals(1800L, p.items.filter { it.guess }.sumOf { it.cents })
        a.manage("leave")
    }

    /** v3.3.3: a made-up wishlist, watched by the program of the PC. */
    @Test fun theWishlist() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("wishes") && a.status().me?.wishes == true); a.action("wish_look")
        var p = a.wishes(WishAsk()); repeat(50) { if (p.running || p.at == 0L) { delay(200); p = a.wishes(WishAsk()) } }
        assertEquals(4, p.games); assertEquals(2, p.sale); assertEquals(1, p.fits); val r = p.items.first { it.name == "Celeste" }; assertEquals("", r.why)
        a.action("wish_set", Wish(2000, "EUR", 0, true).body(r.appid)); p = a.wishes(WishAsk(WishAsk.OWN))
        assertEquals(listOf(Wish(2000, "EUR", 0, true)), p.items.map { it.wish }); assertEquals("wish", p.items[0].why); assertEquals(2, p.fits)
        refuses<Refused> { a.action("wish_set", Wish(1).body(1)) }
        a.action("wish_set", Wish().body(r.appid)); assertEquals(0, a.wishes(WishAsk()).own)
        a.manage("leave")
    }

    /** v3.3.7: the Steam check, run by the program of the PC against an invented Steam. */
    @Test fun theSteamCheck() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("steamcheck") && a.status().me?.check == true)
        a.action("check_look"); var p = a.steamCheck("de"); repeat(50) { if (p.running || p.at == 0L) { delay(200); p = a.steamCheck("de") } }
        assertEquals(31, p.items.size); assertEquals(1, p.changed); assertEquals(3, p.groups.size); assertEquals("Preise auf dem Markt", p.items.first { it.changed }.name)
        assertTrue(p.items.first { it.changed }.why.isNotEmpty() && "[market]" in p.report)
        a.manage("leave")
    }

    /** v3.3.5: the level, worked out by the program of the PC from an invented account. */
    @Test fun theLevel() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("level") && a.status().me?.level == true)
        suspend fun rest(goal: Int = 0): LevelPage { var p = a.level(goal, opened = true); repeat(50) { if (p.busy || p.at == 0L) { delay(200); p = a.level(goal) } }; return p }
        val p = rest(); assertEquals(58, p.level); assertEquals(59, p.goal); assertEquals(3, p.need); assertEquals(300, p.into); assertEquals(600, p.span); assertEquals("Portal 2", p.rare); assertTrue(p.login)
        a.action("level_prices", mapOf("goal" to 60)); delay(200); if (rest(60).unpriced > 0) a.action("level_prices", mapOf("goal" to 60))
        val far = rest(60); assertEquals(9, far.need); assertTrue(far.steps > 0 && far.items.isNotEmpty()); assertEquals(far.cents, far.items.sumOf { it.cents })
        a.manage("leave")
    }

    /** v3.4.0: a full drive, read by the program of the PC in a made-up Steam folder. */
    @Test fun roomOnTheDrives() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("room") && a.status().me?.room == true)
        suspend fun rest(ask: RoomAsk = RoomAsk()): RoomPage { var p = a.room(ask); repeat(50) { if (p.busy) { delay(200); p = a.room(ask) } }; return p }
        val all = rest(RoomAsk(RoomAsk.ALL)); assertEquals("", all.error); assertEquals(1, all.drives.size); assertTrue(all.drives[0].low && all.drives[0].need > 0)
        val p = rest(); assertEquals(p.count(RoomAsk.PICKS), p.total); val first = p.items[0]; assertTrue(first.pick)
        a.action("room_keep", mapOf("appid" to first.appid, "on" to true)); assertTrue(rest(RoomAsk(RoomAsk.ALL)).items.single { it.appid == first.appid }.never)
        a.action("room_keep", mapOf("appid" to first.appid, "on" to false)); assertEquals(p.items, rest().items)
        a.action("room_look"); assertEquals(all.total, rest(RoomAsk(RoomAsk.ALL)).total); refuses<Refused> { a.action("room_keep", mapOf("appid" to 5, "on" to true)) }
        a.manage("leave")
    }

    /** v3.4.3: the trophy cabinet, filled by the program of the PC from an invented Steam. */
    @Test fun theTrophyCabinet() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("trophies") && a.status().me?.trophies == true)
        suspend fun rest(ask: TrophyAsk, opened: Boolean = false): TrophyPage { var p = a.trophies(ask, opened = opened); repeat(50) { if (p.running) { delay(200); p = a.trophies(ask) } }; return p }
        val all = rest(TrophyAsk(), true); assertTrue(all.at > 0 && all.unlocked > 0 && all.points > 0 && all.error.isEmpty()); assertEquals(all.unlocked, all.steps.sumOf { it.second })
        for (show in TrophyAsk.SHOWS) { val p = rest(TrophyAsk(show)); assertEquals(p.count(show), p.total) }
        val game = rest(TrophyAsk(TrophyAsk.GAMES)).items[0]; assertTrue(rest(TrophyAsk(game = game.appid)).items.all { it.appid == game.appid })
        assertTrue(rest(TrophyAsk(own = true)).leftOut > 0); assertFalse(rest(TrophyAsk()).own)
        a.action("trophy_look"); a.action("trophy_stop"); assertEquals(all.unlocked, rest(TrophyAsk()).unlocked)
        a.manage("leave")
    }

    /** v3.4.6: Steam's downloads, read by the program of the PC from made-up files of Steam. */
    @Test fun theDownloads() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("downloads") && a.status().me?.downloads == true)
        suspend fun until(ok: (LoadPage) -> Boolean): LoadPage { var p = a.downloads(); repeat(50) { if (!ok(p)) { delay(200); p = a.downloads() } }; assertTrue(ok(p)); return p }
        val p = until { it.loaded && it.open.isNotEmpty() }; assertEquals(LoadItem.HELD, p.open[0].state); assertTrue(p.open.any { it.state == LoadItem.PAUSED }); assertEquals(p.open.size, p.games); assertTrue(p.waits && !p.way && p.allGames > 3 && p.bigSize > 0 && p.limit > 0)
        a.action("down_way", mapOf("on" to true)); assertTrue(until { it.way }.until > 0); a.action("down_way", mapOf("on" to false)); assertFalse(until { !it.way }.way); a.action("down_look")
        refuses<Refused> { a.action("down_way", mapOf("on" to "yes")) }; refuses<Refused> { a.action("down_burn") }; assertEquals(1, a.downloads(p.items[0].name).total); assertEquals(p.items[1], a.downloads("", 1, 1).items.single())
        a.manage("leave")
    }

    /** v3.4.9: the DLCs of the own games, from a made-up shop. */
    @Test fun whichDlcsAreMissing() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("addons") && a.status().me?.addons == true)
        suspend fun rest(ask: AddonAsk = AddonAsk(), opened: Boolean = false): AddonPage { var p = a.addons(ask, opened = opened); repeat(50) { if (p.running) { delay(200); p = a.addons(ask) } }; return p }
        val all = rest(opened = true); assertTrue(all.at > 0 && all.asked > 0 && all.known && all.error.isEmpty() && all.cost.isNotEmpty() && all.full.isNotEmpty())
        for (show in AddonAsk.SHOWS) { val p = rest(AddonAsk(show)); assertEquals(p.count(show), p.total); assertTrue(show, p.total > 0) }
        val games = rest(AddonAsk(AddonAsk.GAMES)).items; assertEquals(all.left, games.count { it.left > 0 }); val one = games.first { it.left > 0 }; assertTrue(rest(AddonAsk(game = one.appid)).items.let { dlcs -> dlcs.isNotEmpty() && dlcs.all { it.game == one.name } })
        a.action("addon_look"); a.action("addon_stop"); assertEquals(all.total, rest().total); refuses<Refused> { a.action("addon_buy") }
        a.manage("leave")
    }

    /** v3.5.3: the Steam Cloud, from two made-up pages of Steam; the copies land in a folder of the PC, and no file has a name here. */
    @Test fun theSteamCloud() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("cloud") && a.status().me?.cloud == true)
        suspend fun rest(ask: CloudAsk = CloudAsk(), opened: Boolean = false): CloudPage { var p = a.cloud(ask, opened = opened); repeat(100) { if (p.running) { delay(200); p = a.cloud(ask) } }; return p }
        val all = rest(opened = true); assertTrue(all.at > 0 && all.error.isEmpty() && all.games == all.total && all.files > 0 && all.size.isNotEmpty())
        for (show in CloudAsk.SHOWS.dropLast(1)) { val p = rest(CloudAsk(show)); assertEquals(p.count(show), p.total) }
        a.action("cloud_save", mapOf("appid" to all.items.first().appid)); assertTrue(rest().items.first().fresh)
        a.action("cloud_save"); val done = rest(); assertEquals(done.games, done.copied); assertEquals(0, done.count(CloudAsk.OPEN)); assertTrue(done.items.all { it.copied > 0 }); refuses<Refused> { a.action("cloud_delete") }
        a.manage("leave")
    }

    /** v3.5.0: Steam's launch options, read from a made-up file of Steam; passwords stay on the PC. */
    @Test fun theLaunchOptions() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("launch") && a.status().me?.launch == true)
        suspend fun rest(ask: LaunchAsk = LaunchAsk(), opened: Boolean = false): LaunchPage { var p = a.launch(ask, opened = opened); repeat(50) { if (p.running) { delay(200); p = a.launch(ask) } }; return p }
        val all = rest(opened = true); assertTrue(all.at > 0 && all.games > all.total && all.error.isEmpty() && all.auto); assertEquals(all.using, all.items.count { it.text.isNotEmpty() })
        for (show in LaunchAsk.SHOWS) { val p = rest(LaunchAsk(show)); assertEquals(p.count(show), p.total); assertTrue(p.total > 0) }
        assertTrue(all.items.any { "••••" in it.text } && all.items.none { "hunter2" in it.text }); assertTrue(all.items.any { it.planned != null })
        a.action("launch_look"); assertEquals(all.total, rest().total); refuses<Refused> { a.action("launch_write") }
        a.manage("leave")
    }

    /** v3.5.8: the programs of the PC; a phone switches them, but starts none, and never sees a file. */
    @Test fun programsForTheGames() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("companions") && a.ping().can("comp_set") && a.status().me?.companions == true)
        val p = a.companions(); assertTrue(p.loaded && p.auto && p.watch); assertEquals(listOf("Chat", "OBS", "Saves"), p.items.map { it.name }); assertEquals(listOf("but", "all", "only"), p.items.map { it.scope })
        val obs = p.items[1]; assertEquals("running", obs.state); assertEquals("missing", p.items[0].trouble); assertTrue(p.items[2].after); assertEquals(listOf("started"), p.past.filter { it.name == "OBS" }.map { it.what })
        a.action("comp_set", mapOf("id" to obs.id, "on" to false)); assertFalse(a.companions().items[1].on); a.action("comp_set", mapOf("id" to obs.id, "on" to true)); assertTrue(a.companions().items[1].on)
        refuses<Refused> { a.action("comp_set", mapOf("id" to "nobody", "on" to true)) }; refuses<Refused> { a.action("comp_start", mapOf("id" to obs.id)) }
        a.manage("leave")
    }

    /** v3.5.9: mods in a made-up Steam folder; the copies land on the PC, and no folder is named here. */
    @Test fun theWorkshopMods() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("mods") && a.ping().can("mods_save") && a.status().me?.mods == true)
        suspend fun rest(ask: ModAsk = ModAsk(), opened: Boolean = false): ModPage { var p = a.mods(ask, opened = opened); repeat(100) { if (p.running) { delay(100); p = a.mods(ask) } }; return p }
        val all = rest(opened = true); assertTrue(all.at > 0 && all.error.isEmpty() && all.mods > 3 && all.size.isNotEmpty()); assertEquals(1, all.gone); assertEquals(1, all.count(ModAsk.WAITS))
        for (show in ModAsk.SHOWS) assertEquals(all.count(show), rest(ModAsk(show)).total)
        val first = all.items.first(); assertEquals("gone", first.state); a.action("mods_save", mapOf("item" to first.item)); assertTrue(rest().items.first().copy == "good")
        refuses<Refused> { a.action("mods_save", mapOf("item" to "../..")) }; refuses<Refused> { a.action("mods_delete") }
        a.action("mods_save"); val done = rest(); assertEquals(done.mods, done.copied); assertEquals(0, done.count(ModAsk.OPEN)); assertTrue(done.items.all { it.copied > 0 })
        a.manage("leave")
    }

    /** v3.5.6: games from other shops, compared by the program of the PC. */
    @Test fun gamesFromOtherShops() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("shops") && a.ping().can("shops_look") && a.status().me?.shops == true)
        suspend fun rest(ask: OtherAsk = OtherAsk(), opened: Boolean = false): OtherPage { var p = a.shops(ask, opened = opened); repeat(50) { if (p.running) { delay(100); p = a.shops(ask) } }; return p }
        val all = rest(opened = true); assertTrue(all.at > 0 && !all.failed); assertEquals(listOf(6, 3, 1, 3, 1, 2), OtherAsk.SHOWS.map(all::count)); assertEquals(setOf("ok", "missing", "broken"), all.launchers.map { it.state }.toSet())
        for (show in OtherAsk.SHOWS) assertEquals(all.count(show), rest(OtherAsk(show)).total)
        assertEquals(listOf(false), rest(OtherAsk(words = "ultimate")).items.map { it.sure })
        a.action("shops_look"); a.action("shops_stop"); assertEquals(all.total, rest().total); refuses<Refused> { a.action("shops_buy") }
        a.manage("leave")
    }

    /** v3.5.5: a note that a phone writes, the longest there is, and nobody's words are overwritten unseen. */
    @Test fun theOwnNotes() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("jotter") && a.ping().can("jot_set") && a.status().me?.jotter == true)
        suspend fun all(): JotterPage { var p = a.jotter(JotterAsk(JotterAsk.ALL), limit = 200); repeat(100) { if (!p.loaded) { delay(100); p = a.jotter(JotterAsk(JotterAsk.ALL), limit = 200) } }; return p }
        val first = all(); assertTrue(first.count(JotterAsk.NOTED) > 0 && first.average > 0)
        val r = first.items.first { it.text.isEmpty() && it.state.isNotEmpty() }; val long = "\uD83C\uDFAE\u00E4\n".repeat(400).trim()
        a.action("jot_set", r.changes(long, 60, true, "endless"))
        val now = all().items.first { it.appid == r.appid }; assertEquals(listOf(long, 60, true, "endless", true), listOf(now.text, now.rating, now.pin, now.state, now.hand))
        refuses<Refused> { a.action("jot_set", r.changes("older", 0, false, null)) }; refuses<Refused> { a.action("jot_burn") }
        a.action("jot_set", now.changes("", 0, false, "")); assertTrue(all().items.first { it.appid == r.appid }.empty)
        a.manage("leave")
    }

    /** v3.6.7: the game night with made-up friends: another group, a draw, the text and a saved group. */
    @Test fun theGameNight() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("night") && a.status().me?.night == true)
        suspend fun rest(ask: NightAsk = NightAsk()): NightPage { var p = a.night(ask, opened = true); repeat(100) { if (p.running) { delay(200); p = a.night(ask) } }; return p }
        val all = rest(); assertEquals(2, all.chosen.size); assertTrue(all.error, all.error.isEmpty() && all.total > 0); assertEquals(all.total, NightAsk.STATES.sumOf(all::count))
        for (show in NightAsk.STATES) assertEquals(all.count(show), rest(NightAsk(show = show)).total)
        assertTrue(all.items.filter { it.state == "buy" }.all { it.missing.isNotEmpty() && it.price.isNotEmpty() })
        val drawn = a.night(NightAsk(), roll = true, text = true); assertTrue(all.items.any { it.appid == drawn.drawn?.appid } && all.items[0].name in drawn.text)
        val more = NightAsk(all.chosen.map { it.id } + all.people.first { it.name == "Sir Hides-a-Lot" }.id); rest(more)
        val hidden = rest(more); assertEquals(1, hidden.chosen.count { it.unknown }); assertEquals(all.total, hidden.total); assertEquals(0, rest(NightAsk(emptyList())).total)
        a.action("night_save", mapOf("name" to "Friday", "with" to more.with!!.joinToString(","))); assertEquals("Friday", rest(more).group)
        a.action("night_forget", mapOf("name" to "friday")); assertEquals("", rest(more).group)
        a.action("night_load"); a.action("night_stop"); refuses<Refused> { a.action("night_out") }
        a.manage("leave")
    }

    /** v3.5.2: how many people are playing, from made-up numbers. */
    @Test fun howManyArePlaying() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("players") && a.status().me?.players == true)
        suspend fun rest(ask: PlayersAsk = PlayersAsk(), opened: Boolean = false): PlayersPage { var p = a.players(ask, opened = opened); repeat(100) { if (p.running) { delay(200); p = a.players(ask) } }; return p }
        val all = rest(opened = true); assertTrue(all.at > 0 && all.players > 48_211 && all.error.isEmpty()); assertEquals(all.total, PlayersAsk.STATES.sumOf(all::count))
        for (show in PlayersAsk.SHOWS) { val p = rest(PlayersAsk(show)); assertEquals(p.count(show), p.total); assertTrue(show, p.total > 0) }
        a.action("players_look"); a.action("players_stop"); assertEquals(all.total, rest().total); refuses<Refused> { a.action("players_ban") }
        a.manage("leave")
    }

    /** v3.4.7: what can no longer be bought, from a made-up shop. */
    @Test fun whatIsNoLongerForSale() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("gone") && a.status().me?.gone == true)
        suspend fun rest(ask: GoneAsk = GoneAsk(), opened: Boolean = false): GonePage { var p = a.gone(ask, opened = opened); repeat(50) { if (p.running) { delay(200); p = a.gone(ask) } }; return p }
        val all = rest(opened = true); assertTrue(all.at > 0 && all.asked > all.total && all.error.isEmpty()); assertEquals(all.total, GoneAsk.STATES.sumOf(all::count))
        for (show in GoneAsk.SHOWS) { val p = rest(GoneAsk(show)); assertEquals(p.count(show), p.total); assertTrue(p.total > 0) }
        a.action("gone_look"); a.action("gone_stop"); assertEquals(all.total, rest().total); refuses<Refused> { a.action("gone_buy") }
        a.manage("leave")
    }

    /** v3.4.4: the pile of shame, worked out by the program of the PC from made-up games. */
    @Test fun thePileOfShame() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("pile") && a.status().me?.pile == true)
        suspend fun rest(ask: PileAsk = PileAsk()): PilePage { var p = a.pile(ask); repeat(50) { if (p.busy) { delay(200); p = a.pile(ask) } }; return p }
        for (show in PileAsk.SHOWS) { val p = rest(PileAsk(show)); assertEquals(p.count(show), p.total); assertTrue(p.loaded) }
        val p = rest(); assertTrue(p.games > 3 && p.left > 0 && p.until > 0 && p.since.isNotEmpty()); val first = p.items[0]
        a.action("pile_mark", mapOf("appid" to first.appid, "state" to "endless")); assertTrue(rest(PileAsk("endless")).items.single { it.appid == first.appid }.hand); assertEquals(p.games - 1, rest().games)
        a.action("pile_mark", mapOf("appid" to first.appid, "state" to "")); assertEquals(p.items, rest().items)
        a.action("pile_look"); assertEquals(p.total, rest().total); refuses<Refused> { a.action("pile_mark", mapOf("appid" to 5, "state" to "done")) }; refuses<Refused> { a.action("pile_burn") }
        a.manage("leave")
    }

    /** v3.4.1: the play diary, kept by the program of the PC in a made-up file. */
    @Test fun thePlayDiary() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("diary") && a.status().me?.diary == true)
        suspend fun rest(ask: DiaryAsk): DiaryPage { var p = a.diary(ask); repeat(50) { if (p.busy) { delay(200); p = a.diary(ask) } }; return p }
        for (show in DiaryAsk.SHOWS) { val p = rest(DiaryAsk(show, DiaryAsk.ALL)); assertEquals(p.count(show), p.total); assertTrue(p.items.isNotEmpty() && p.since > 0 && p.seconds > 0) }
        val library = rest(DiaryAsk(DiaryAsk.LIBRARY)); assertTrue(library.items.all { it.total == it.idled + it.own }); assertEquals(library.libraryTotal, library.items.sumOf { it.total })
        a.action("diary_look"); assertEquals(library.total, rest(DiaryAsk(DiaryAsk.LIBRARY)).total); refuses<Refused> { a.action("diary_delete") }
        a.manage("leave")
    }

    /** v3.3.8: the screenshots, copied by the program of the PC in a folder of its own. */
    @Test fun theScreenshots() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("shots") && a.status().me?.shots == true)
        suspend fun rest(): ShotPage { var p = a.shots(ShotAsk()); repeat(50) { if (p.busy) { delay(200); p = a.shots(ShotAsk()) } }; return p }
        var p = rest(); assertEquals(listOf(14, 1), p.items.map { it.count }); assertEquals(2, p.open); assertEquals(0, p.saved); assertFalse(p.on)
        a.action("shots_save"); p = rest()
        assertEquals(15, p.saved); assertEquals(15, p.last.done); assertEquals(0, a.shots(ShotAsk(ShotAsk.OPEN)).total); assertEquals(2, a.shots(ShotAsk(ShotAsk.SAVED)).total)
        val one = a.shotsOf("1245620"); assertEquals(12, one.items.size); assertEquals(2, a.shotsOf("1245620", 12).items.size); assertTrue(one.items.all { it.saved && it.pic.isNotEmpty() == p.pics })
        assertEquals(0, a.shotsOf("5").total)
        a.manage("leave")
    }

    /** v3.3.4: the savegame backups, made by the program of the PC in a folder of its own. */
    @Test fun theSavegames() = runBlocking {
        val a = joined("SIA_FAKE_PC_ADMIN").api
        assertTrue(a.ping().has("saves") && a.status().me?.saves == true)
        suspend fun rest(): SavePage { var p = a.saves(SaveAsk()); repeat(50) { if (p.busy) { delay(200); p = a.saves(SaveAsk()) } }; return p }
        assertEquals(0, rest().games); refuses<Refused> { a.action("saves_one", mapOf("appid" to 0)) }
        a.action("saves_one", mapOf("appid" to 1245620)); var p = rest()
        assertEquals(listOf(1245620), p.items.map { it.appid }); assertEquals(1, p.items[0].copies.single().files); assertEquals("sv_tag_manual", p.items[0].copies[0].tag); assertTrue(p.on)
        a.action("saves_all"); p = rest()
        assertEquals(2, p.games); assertEquals(1, p.last.done); assertEquals(1, p.last.same); assertEquals(0, a.saves(SaveAsk(SaveAsk.AUTO)).total)
        a.manage("leave")
    }

    /** v3.2.6: the same people, down to the achievements of one game. */
    @Test fun friendsAndTheirAchievements() = runBlocking {
        val a = joined("SIA_FAKE_PC_TLS").api
        assertTrue(a.ping().has("friend_ach") && a.status().me?.friendAch == true)
        var p = a.friendAch(AchAsk(), opened = true)
        repeat(50) { if (p.reading.running || p.reading.at == 0L) { delay(200); p = a.friendAch(AchAsk()) } }
        assertEquals(6, p.people.size); assertEquals("Captain Toast", p.people[0].name); assertEquals("private", p.people.last().state)
        val both = a.friendAch(AchAsk(FriendAsk.TOGETHER, with = p.people[0].id))
        assertEquals("ok", both.friend?.first); assertTrue(both.games.isNotEmpty() && both.common == both.games.size)
        val ask = AchAsk(AchAsk.GAME, with = p.people[0].id, appid = both.games[0].appid); var g = a.friendAch(ask)
        repeat(30) { if (g.loading) { delay(200); g = a.friendAch(ask) } }
        assertEquals(p.people[0].id, g.friendId); assertEquals(both.games[0].theirs, g.theirs); assertEquals(both.games[0].mine, g.mine); assertEquals(g.all, g.lines.size)
        a.manage("leave")
    }

    /** v3.2.7: missing cards, from the real desk of the PC program with made-up offers. Nothing can be bought there. */
    @Test fun missingCards() = runBlocking {
        val a = Api(pc("SIA_FAKE_PC"))
        assertTrue(a.ping().has("buy"))
        suspend fun ready(): BuyList { var p = a.buy(); repeat(50) { if (p.busy) { delay(100); p = a.buy() } }; return p }
        a.buyDo("load"); val p = ready(); assertTrue(p.sets > 0 && p.items.size == p.sets && p.at > 0)
        val key = p.items[0].key; var b = BuyBasket(a.buyDo("cart", listOf(key)))
        if (!b.ready) { assertEquals(listOf(key), b.missing); a.buyDo("prices", b.missing); ready(); b = BuyBasket(a.buyDo("cart", listOf(key))) }
        assertTrue(b.ready && b.pages.isNotEmpty() && b.pieces > 0 && b.cents > 0); assertEquals(1, b.sets)
        val one = a.buy(key = key); assertEquals(b.pieces, one.cards.filter { !it.gone }.sumOf { it.need })
        a.buyDo("opened", listOf(key)); assertTrue(a.buy(key = key).set!!.opened > 0)
        assertEquals(400, refuses<Refused> { a.buyDo("buy") }.code)
    }

    /** v3.2.4: the news of the games, read by the real desk of the PC program. */
    @Test fun newsOfTheGames() = runBlocking {
        val a = Api(pc("SIA_FAKE_PC"))
        assertTrue(a.ping().has("news"))
        var all = a.news(NewsAsk(), 0, 5)
        repeat(30) { if (all.running || all.total == 0) { delay(200); all = a.news(NewsAsk(), 0, 5) } }
        assertEquals(5, all.items.size); assertTrue(all.total > 5)
        val patches = a.news(NewsAsk(view = "patch"), 0, 5).items; assertTrue(patches.isNotEmpty() && patches.all { it.kind == "patch" })
        val one = a.news(NewsAsk(620, words = "Portal"), 0, 40)
        assertEquals(setOf(620), one.items.map { it.appid }.toSet())
        val text = a.newsPost(620, one.items.last().id)
        assertEquals(listOf("h", "p", "li", "li"), text.blocks.map { it.kind }); assertEquals("Doors open now", text.blocks[2].text)
        a.markNews("read", "appid" to 620, "id" to one.items.last().id)
        assertTrue(a.news(NewsAsk(620), 0, 40).items.last().read)
        refuses<Refused> { a.markNews("nonsense") }
        Unit
    }

    /** v2.8.5: the outages and addresses, and a report marked as read. */
    @Test fun internetAndAddresses() = runBlocking {
        val phone = joined("SIA_FAKE_PC_TLS"); val a = phone.api
        assertTrue(a.ping().has("net"))
        val b = a.net(2)
        assertTrue(b.total > 2 && b.outages.size == 2 && b.addresses.isNotEmpty() && b.public!!.country.length == 2)
        assertTrue(b.outages[0].start > b.outages[1].start)
        a.sendAddresses(Addresses.letter(listOf(Address("10.2.0.2", "vpn")), PublicAddress("185.1.2.3", "CH")))
        val r = a.status().net!!.report ?: return@runBlocking // only with --outage good
        a.readNet(r.id)
        assertNull(a.status().net!!.report)
    }

    @Test fun saleOfTheInventory() = runBlocking {
        val a = Api(pc("SIA_FAKE_PC"))
        assertTrue(a.ping().can("sale_hold"))
        a.action("sale_hold"); assertTrue(a.status().sale!!.held)
        a.action("sale_go_on"); assertFalse(a.status().sale!!.held)
        a.action("sale_pace", mapOf("seconds" to 15)); assertEquals(15.0, a.status().sale!!.pause, 0.0)
        refuses<Refused> { a.action("sale_pace", mapOf("seconds" to 1)) }
        refuses<Refused> { a.action("sale_start") }
        a.action("sale_pace", mapOf("seconds" to 10)); assertEquals(10.0, a.status().sale!!.pause, 0.0)
    }

    @Test fun nobodySkipsTheTimer() = runBlocking {
        val a = Api(pc("SIA_FAKE_PC"))
        assertTrue(a.ping().can("boom_start"))
        val boom = a.status().boom!!
        assertTrue(boom.ready && !boom.on && boom.count > 32 && boom.before!!.crashed)
        val key = a.arm { 5_000 }
        assertEquals(listOf(120L, 600L, 5_000L, boom.count.toLong()), listOf(key.seconds, key.open, key.at, key.count.toLong()))
        refuses<Refused> { a.action("boom_start", mapOf("token" to key.token)) } // the PC measures the 120 seconds itself
        refuses<Refused> { a.action("boom_start") }
        a.action("boom_cancel", mapOf("token" to key.token))
        assertFalse(a.status().boom!!.on)
    }

    @Test fun oneTimeCodes() = runBlocking {
        val pc = pc("SIA_FAKE_PC").copy(token = "WRONGCOD")
        assertTrue(Api(pc.copy(secret = secret)).status().host.isNotEmpty())
        refuses<WrongCode> { Api(pc.copy(secret = "wrong-secret")).status() }
        assertTrue(Regex("^SIA-OTP \\d{8}$").matches(Api(pc.copy(secret = secret)).ticket()))
    }

    @Test fun findsAPcAtHome() = runBlocking {
        val pc = pc("SIA_FAKE_PC")
        assertEquals("127.0.0.1", Api.discover(secret, pc.port, "127.0.0.1"))
        assertNull(Api.discover("wrong-secret", pc.port, "127.0.0.1", 500))
    }

    @Test fun logArrivesInPieces() = runBlocking {
        val a = Api(pc("SIA_FAKE_PC")); val term = LogTerminal()
        term.load(40, 0, { emptyList() }, { "$it" }) { n, after, wait -> a.log(n, after, wait, "file") }
        assertEquals(Term.Live, term.phase)
        assertTrue(term.printed > 0)
        assertEquals("app", a.log(1, src = "file").src) // the pretend PC writes no file
        // live: the question waits at the PC, the answer comes with the next line
        val before = term.printed
        val job = launch { term.live(0, { 50 }, true) { n, after, wait -> a.log(n, after, wait, "file") } }
        delay(700); assertEquals(before, term.printed)
        a.action("set_playtime_slots", mapOf("value" to 9))
        withTimeout(2000) { while (term.printed == before) delay(10) }
        assertTrue("set_playtime_slots" in term.known().last())
        job.cancel()
    }

    @Test fun encryptedLine() = runBlocking {
        val pc = sealed("SIA_FAKE_PC_TLS")
        assertEquals(64, pc.fp.length)
        val a = Api(pc)
        assertTrue(a.status().host.isNotEmpty())
        assertEquals(secret, a.pairingSecret())
        a.action("push_on")
        assertEquals("sia-fake-pc", a.push().topic)
        a.action("steam_login_start")
        assertEquals("https://s.team/q/1/1234567890", a.steamLogin().url)
        a.action("steam_login_cancel")
        assertEquals("", a.steamLogin().url)
    }

    @Test fun renewedCertificateNeedsAProof() = runBlocking {
        val real = sealed("SIA_FAKE_PC_TLS"); val old = real.copy(fp = "ab".repeat(32))
        var stored = ""
        assertTrue(Api(old) { stored = it(old).fp }.status().host.isNotEmpty())
        assertEquals(real.fp, stored)
        refuses<WrongCert> { Api(old.copy(secret = "wrong-secret")).status() }
        refuses<WrongCert> { Api(old.copy(secret = "")).status() }
        Unit
    }

    @Test fun learnedAtHomeUsedOnTheRoad() = runBlocking {
        val home = sealed("SIA_FAKE_PC_ROAD"); val way = Api(home).road()!!
        assertTrue(Api(home.copy(relay = way)).status().host.isNotEmpty())
        assertEquals(false, Api.wayOf(home.copy(relay = way)))
        assertEquals(false, Api.wayOf(home))
        // it answered at home a moment ago and not any more: the answer comes through the mailbox, and so says the app
        val left = home.copy(port = 1, relay = way)
        assertTrue(Api(left).status().playtime.total > 0)
        assertEquals(true, Api.wayOf(left)); assertTrue(Api(left).far)
        Api.forgetWays()
        val gone = home.copy(port = 1, relay = way); val far = Api(gone) // nobody answers at the home address
        assertTrue(far.status().playtime.total > 0)
        assertEquals(true, Api.wayOf(gone))
        assertEquals("Portal 2", far.games(GameList.Playtime, "all", "portal").second.single().name)
        far.action("set_playtime_slots", mapOf("value" to 7))
        assertEquals(7, far.status().playtime.slots)
        assertEquals(403, refuses<Refused> { far.log(5) }.code) // held back on the PC
        assertTrue(far.timedPing().second)
        // v2.8.5: not sure about the next call, but the last answer still came through the mailbox and not from "home"
        Api.forgetWays()
        assertEquals(true, Api.wayOf(gone))
        refuses<RoadError> { Api(gone.copy(relay = way.copy(access = "I".repeat(43)))).status() }
        assertEquals(true, Api.wayOf(gone))
        Api.forgetWays()
        assertFalse(Api(home.copy(relay = way)).timedPing().second)
    }

    @Test fun onlyDirectlyOnlyThroughTheBox() = runBlocking {
        val home = sealed("SIA_FAKE_PC_ROAD"); val way = Api(home).road()!!; val gone = home.copy(port = 1)
        Api.roadMode = "home"
        assertFalse(refuses<Offline> { Api(gone.copy(relay = way)).status() } is RoadError)
        Api.roadMode = "only"
        assertTrue(Api(home.copy(relay = way)).timedPing().second)
        Api.roadMode = "auto"
        for ((bad, code) in listOf(way.copy(access = "I".repeat(43)) to "gone", way.copy(key = "I".repeat(43)) to "key", way.copy(url = "http://127.0.0.1:1") to "net")) {
            Api.forgetWays()
            assertEquals(code, refuses<RoadError> { Api(gone.copy(relay = bad)).status() }.code)
            Api.forgetWays()
            assertTrue(Api(home.copy(relay = bad)).status().host.isNotEmpty()) // at home it does not matter
        }
    }

    /** Everything the PC teaches stays with this one, as in the app. */
    private class Kept(var pc: Pc) { val api get() = Api(pc) { work -> pc = work(pc) } }
    private suspend fun joined(env: String) = Kept(sealed(env).copy(key = random(32).b64())).apply { api.run { settle(ping(), status()) } }

    @Test fun everyPhoneHasItsOwnKeyAndRights() = runBlocking {
        val boss = joined("SIA_FAKE_PC_TLS"); val kid = joined("SIA_FAKE_PC_TLS")
        assertTrue(boss.pc.own && kid.pc.own && boss.pc.phone != kid.pc.phone)
        assertTrue(Regex("^SIA-PHONE [a-z0-9]{12} \\d{8}$").matches(kid.api.ticket()))
        assertEquals("control", kid.api.status().me!!.role)
        kid.api.run { settle(ping(), status()) } // again changes nothing
        assertEquals(403, refuses<Refused> { kid.api.phones() }.code)
        val again = Kept(kid.pc.copy(phone = "")).apply { api.run { settle(ping(), status()) } }
        assertEquals(kid.pc.phone, again.pc.phone) // the same key is the same phone
        assertEquals("127.0.0.1", Api.discover(kid.pc.key, kid.pc.port, "127.0.0.1"))
        val moved = Kept(kid.pc.copy(fp = "ab".repeat(32)))
        assertTrue(moved.api.status().host.isNotEmpty()) // a renewed certificate, proven with the phone's own key
        assertEquals(kid.pc.fp, moved.pc.fp)
        val strange = Kept(kid.pc.copy(phone = "nobody123456"))
        assertEquals("", strange.api.status().me!!.id) // a PC that forgot it: the shared code still opens
        assertFalse(strange.pc.own)
        kid.api.manage("leave")
        refuses<SignedOut> { kid.api.status() }
        assertTrue(kid.pc.gone)
        assertTrue(boss.api.status().me!!.id == boss.pc.phone)
        boss.api.manage("leave")
    }

    @Test fun aNewNameReachesThePc() = runBlocking {
        val boss = joined("SIA_FAKE_PC_ADMIN"); val other = joined("SIA_FAKE_PC_ADMIN")
        suspend fun row() = boss.api.phones().phones.single { it.id == other.pc.phone }
        try {
            assertEquals(ThisPhone.model, row().name)
            assertEquals(Api.line(), other.pc.told)
            assertTrue(Build.VERSION.SECURITY_PATCH.orEmpty() in Api.line().lines()) // a new security update is news for the PC too
            Api.use(Prefs(nameMaker = true))
            other.api.run { settle(ping(), status()) }
            assertEquals(ThisPhone.full, row().name)
            Api.use(Prefs(nameFrom = "own", nameOwn = "Pocket"))
            assertTrue(other.pc.told != Api.line())
            val id = other.pc.phone
            other.api.run { settle(ping(), status()) }
            assertEquals("Pocket", row().name); assertTrue(ThisPhone.model in row().facts); assertEquals(id, other.pc.phone)
        } finally {
            Api.use(Prefs()); other.api.manage("leave"); boss.api.manage("leave")
        }
    }

    @Test fun anAdminPhoneManagesTheOthers() = runBlocking {
        val boss = joined("SIA_FAKE_PC_ADMIN"); val other = joined("SIA_FAKE_PC_ADMIN")
        assertTrue(boss.api.status().me!!.admin)
        suspend fun row() = boss.api.phones().phones.single { it.id == other.pc.phone }
        boss.api.manage("rename", other.pc.phone, "name" to "Fridge")
        assertEquals("Fridge", row().name)
        boss.api.manage("role", other.pc.phone, "role" to "read")
        val me = other.api.status().me!!
        assertFalse(me.may("playtime_start"))
        assertEquals(403, refuses<Refused> { other.api.action("set_playtime_slots", mapOf("value" to 3)) }.code) // not only hidden: the PC says no
        boss.api.manage("role", other.pc.phone, "role" to "control")
        other.api.action("set_playtime_slots", mapOf("value" to 3))
        assertEquals(403, refuses<Refused> { other.api.manage("remove", boss.pc.phone) }.code)
        boss.api.manage("remove", other.pc.phone)
        refuses<SignedOut> { other.api.status() }
        assertTrue(boss.api.phones().phones.none { it.id == other.pc.phone })
        boss.api.manage("leave")
    }

    /** v2.9.8: the PC describes its settings, the phone changes them, and the PC checks every change once more. */
    @Test fun settingsOfTheProgram() = runBlocking {
        val boss = joined("SIA_FAKE_PC_ADMIN"); val kid = joined("SIA_FAKE_PC_ADMIN")
        boss.api.manage("role", kid.pc.phone, "role" to "control")
        assertTrue(boss.api.ping().has("settings"))
        val all = boss.api.optionMenu(); val some = kid.api.optionMenu()
        assertTrue(all.change && some.change)
        assertEquals(0, all.hidden); assertTrue(some.hidden > 0)
        assertEquals(all.areas.sumOf { it.second.size }, some.areas.sumOf { it.second.size } + some.hidden)
        suspend fun option(key: String, from: Kept = boss) = from.api.findOptions(key.replace('_', ' ')).pages.flatMap { it.third }.singleOrNull { it.key == key }
            ?: from.api.optionPage("run").sections.flatMap { it.options }.single { it.key == key }
        val slots = option("max_parallel")
        assertTrue(slots.open && slots.low == 1.0)
        val seven = kid.api.setOption("max_parallel", 7L, false)
        assertEquals("", seven.ask)
        assertTrue(Option.same(7, seven.page!!.sections.flatMap { it.options }.single { it.key == "max_parallel" }.value))
        assertEquals(400, refuses<Refused> { kid.api.setOption("max_parallel", 100_000L, false) }.code)
        // before some changes the PC asks, and nothing changes without a yes
        suspend fun reading() = all.areas.flatMap { it.second }.flatMap { boss.api.optionPage(it.first).sections }.flatMap { it.options }.first { it.key == "mkt_days" }
        val before = reading()
        val ask = boss.api.setOption("mkt_days", 1L, false)
        assertTrue(ask.ask.isNotEmpty() && ask.page == null)
        assertTrue(!Option.same(1, before.value) && Option.same(before.value, reading().value))
        assertEquals("", boss.api.setOption("mkt_days", 1L, true).ask)
        assertTrue(Option.same(1, reading().value))
        boss.api.setOption("mkt_days", before.value!!, true)
        // v3.1.7: what is played stands on the Playtime page, not in the menu; its blocks move with buttons that carry a value
        assertTrue(all.areas.flatMap { it.second }.none { it.first == "run" || it.first == "boom" })
        val mix = boss.api.sendOptions(mapOf("plan_active" to "new:mix"), "run", false)
        val steps = mix.page!!.sections.flatMap { it.options }.filter { it.step.isNotEmpty() }
        assertTrue(steps.all { it.save && it.button && it.value != null } && steps.map { it.step }.containsAll(listOf("up", "down", "drop", "add", "gone")))
        val down = steps.first { it.step == "down" }
        val turned = boss.api.sendOptions(mapOf("plan_active" to "new:mix", down.key to down.value!!), "run", false)
        assertEquals(setOf("plan_active", down.key), turned.open)
        fun games(a: OptionAnswer) = a.page!!.sections.flatMap { it.options }.filter { it.key.endsWith(".games") }.map { it.value }
        assertEquals(games(mix).reversed(), games(turned))
        assertTrue(boss.api.optionPage("run").sections.flatMap { it.options }.none { it.step == "down" }) // nothing is saved yet
        // rights: the page about the phones is for admins, and a phone that may only read changes nothing
        assertEquals(403, refuses<Refused> { kid.api.optionPage("remote") }.code)
        assertTrue(boss.api.optionPage("remote").sections.flatMap { it.options }.single { it.key == "remote_port" }.lock == "pc")
        assertEquals(409, refuses<Refused> { boss.api.setOption("remote_port", 8080L, false) }.code)
        boss.api.manage("role", kid.pc.phone, "role" to "read")
        assertFalse(kid.api.optionMenu().change)
        assertEquals("look", option("max_parallel", kid).lock)
        assertEquals(403, refuses<Refused> { kid.api.setOption("max_parallel", 3L, false) }.code)
        // v3.1.5: buttons, and what stays on the PC
        val net = all.areas.flatMap { it.second }.map { it.first }.first { g -> boss.api.optionPage(g).sections.flatMap { it.options }.any { it.key == "net:net_check" } }
        val there = boss.api.optionPage(net).sections.flatMap { it.options }
        assertTrue(there.single { it.key == "net:net_check" }.button)
        assertTrue(there.filter { it.kind == "pc" }.all { it.name.isNotEmpty() && it.hint.isNotEmpty() })
        val pressed = boss.api.pressOption("net:net_check")
        assertTrue(pressed.message.isNotEmpty() && pressed.page!!.key == net)
        assertEquals(403, refuses<Refused> { kid.api.pressOption("net:net_check") }.code)
        assertEquals(404, refuses<Refused> { boss.api.pressOption("net:net_hist_clear") }.code)
        listOf(kid, boss).forEach { it.api.manage("leave") }
    }

    /** The same from anywhere: the answers are the longest that go through the mailbox, so every page is read once. */
    @Test fun settingsOnTheRoad() = runBlocking {
        val home = sealed("SIA_FAKE_PC_ROAD"); val far = Api(home.copy(port = 1, relay = Api(home).road()!!))
        far.optionMenu().areas.flatMap { it.second }.forEach { (key, title) -> assertEquals(title, far.optionPage(key).title) }
        assertTrue(far.findOptions("e").more)
        assertEquals("", far.setOption("max_parallel", 6L, false).ask)
        assertTrue(far.far)
    }

    private suspend fun ChatClient.until(post: ChatPost, done: (ChatState) -> Boolean) = withTimeout(15_000) { while (!done(now)) { delay(100); sync(post) } }

    /** The pretend PC repeats everything, with the same seal and the same fuse. */
    private suspend fun talks(phone: Kept) {
        val chat = ChatClient(JSONObject())
        val post = phone.api.post
        chat.sync(post)
        assertEquals(phone.pc.phone, chat.now.me)
        assertEquals("GAMING-PC", chat.now.title("pc"))
        assertEquals(60, chat.number("pc").count { it.isDigit() })
        assertTrue(chat.write("pc", "00000000", secret = true, burn = 3600))
        chat.until(post) { s -> s.chats["pc"]!!.msgs.let { it.size == 2 && it[0].read == listOf("pc") } }
        val answer = chat.now.chats["pc"]!!.msgs[1]
        assertTrue(answer.text == "00000000" && answer.secret && answer.burn == 3600 && answer.from == "pc" && !answer.open)
    }

    @Test fun messengerAtHome() = runBlocking {
        val phone = joined("SIA_FAKE_PC_TLS")
        assertTrue(phone.api.ping().has("chat"))
        talks(phone)
        phone.api.manage("leave")
        refuses<SignedOut> { phone.api.post.box() } // signed off: not one letter more
        Unit
    }

    @Test fun messengerOnTheRoad() = runBlocking {
        val phone = joined("SIA_FAKE_PC_ROAD")
        phone.pc = phone.pc.copy(port = 1)
        withTimeout(10_000) { while (try { phone.api.status(); false } catch (_: RoadError) { true }) delay(200) }
        assertTrue(phone.api.far)
        talks(phone)
        phone.api.manage("leave")
    }

    @Test fun messageRingsWhileTheAppIsClosed() = runBlocking {
        val phone = joined("SIA_FAKE_PC_TLS")
        val store = store(folder.newFolder()).apply { change { listOf(phone.pc) }; save(Prefs(chatNote = "full", chatSyncWhat = Prefs.chatShared - "note")) } // the PC shares its own from the start (v3.1.5)
        val got = Collections.synchronizedList(ArrayList<Letter>())
        val line = Line(store, News(store, ring = { _, letter -> got += letter }) { _, _, _, _ -> }, phone.pc.id)
        val job = launch(Dispatchers.IO) { line.run() }
        try {
            val chat = store.chat(phone.pc.id)
            withTimeout(15_000) { while (!chat.now.canWrite("pc")) delay(50) } // the service opens the messenger by itself
            withTimeout(15_000) { while (line.ok != true || chat.now.out.isNotEmpty()) delay(50) }
            delay(1000) // the settings have gone back and forth: otherwise the answer comes to the sync below, which does not ring
            assertTrue(chat.write("pc", "moo"))
            chat.sync(phone.api.post)
            withTimeout(15_000) { while (got.isEmpty()) delay(20) }
            assertEquals(listOf(Letter("pc", "GAMING-PC", "moo")), got.toList())
            assertEquals(2, store(store.let { folder.root.listFiles()!!.single { f -> f.isDirectory && File(f, "chat-p").exists() } }).chat("p").now.chats["pc"]!!.msgs.size) // it is on the disk
        } finally {
            job.cancel()
            phone.api.manage("leave")
        }
    }

    @Test fun signedOffOnTheRoad() = runBlocking {
        val one = joined("SIA_FAKE_PC_ROAD"); val two = joined("SIA_FAKE_PC_ROAD")
        assertTrue(one.pc.relay != null && one.pc.relay != two.pc.relay && one.pc.road.length > 5)
        for (p in listOf(one, two)) p.pc = p.pc.copy(port = 1)
        withTimeout(10_000) { while (try { two.api.status(); false } catch (_: RoadError) { true }) delay(200) } // the box hears of it a second later
        assertEquals(one.pc.phone, one.api.status().me!!.id)
        val line = RoadLine.open(one.pc.relay!!)!!
        one.api.manage("leave")
        withTimeout(10_000) { while (!line.closed) line.next(200) }
        refuses<SignedOut> { one.api.status() }
        assertTrue(one.pc.gone && one.pc.relay == null)
        assertEquals(two.pc.phone, two.api.status().me!!.id)
    }

    @Test fun pairedFromAnywhere() = runBlocking {
        val home = sealed("SIA_FAKE_PC_ROAD"); val link = Api(home).action("test_invite"); val invite = Pairing.parse(link)!!.invite!!
        val safe = store(folder.newFolder()); val m = AppModel(safe, disk = Dispatchers.Unconfined)
        assertTrue(m.pairError, m.pair(Pairing.parse(link)))
        val pc = m.pcs.single()
        assertEquals(listOf("GAMING-PC", home.fp, "", ""), listOf(pc.name, pc.fp, pc.token, pc.secret))
        assertTrue(pc.own && pc.relay != null && pc.relay!!.access != invite.access && pc.road.length > 5)
        val phone = Kept(pc.copy(host = "127.0.0.1", port = 1))
        Api.forgetWays()
        assertEquals(pc.phone, phone.api.status().me!!.id)
        assertEquals(true, Api.wayOf(phone.pc))
        Api.forgetWays()
        assertEquals(pc.phone, Api(pc.copy(host = home.host, port = home.port)).status().me!!.id) // and at home without the mailbox

        assertTrue(m.pair(Pairing.parse(link))) // the same phone once more: no second one
        assertEquals(pc.phone, m.pcs.single().phone)
        val other = AppModel(store(folder.newFolder()), disk = Dispatchers.Unconfined)
        assertFalse(other.pair(Pairing.parse(link))) // it was for one phone
        assertEquals(t("err_invite"), other.pairError)
        assertEquals(403, refuses<Refused> { Api(home.copy(port = 1, relay = invite, secret = invite.access)).status() }.code) // good for pairing only
        Api(home).action("test_invite") // a new one: the one before is void
        withTimeout(10_000) { while (other.pair(Pairing.parse(link)) || other.pairError != t("err_invite")) delay(200) }
        assertTrue(other.pcs.isEmpty())
        Api.forgetWays() // it was at home a moment ago, and a command is never sent twice
        phone.api.manage("leave")
    }

    /** v2.8.8: this phone lets another one in, and nobody sits at the PC. */
    @Test fun aPhoneBringsInAnotherOne() = runBlocking {
        val boss = joined("SIA_FAKE_PC_ROAD")
        assertEquals(403, refuses<Refused> { boss.api.invite("control", 10, 1) }.code) // only an admin may
        boss.api.action("test_admin", mapOf("value" to boss.pc.phone))
        boss.api.manage("invite_end") // whatever another test left behind
        val none = boss.api.phones().invite!!
        assertEquals(listOf("", "", 10, 1), listOf(none.why, none.link, none.minutes, none.count))
        val made = boss.api.invite("read", 5, 1)
        assertEquals(listOf("read", 1), listOf(made.role, made.left))
        assertEquals(made, boss.api.phones().invite)
        val m = AppModel(store(folder.newFolder()), disk = Dispatchers.Unconfined)
        withTimeout(10_000) { while (!m.pair(Pairing.parse(made.link))) delay(200) }
        val new = boss.api.phones()
        assertEquals("read", new.phones.single { it.id == m.pcs.single().phone }.role)
        assertEquals(0, new.invite!!.left)
        boss.api.manage("invite_end")
        assertEquals("", boss.api.phones().invite!!.link)
        assertEquals(400, refuses<Refused> { boss.api.invite("admin", 5, 1) }.code) // a photo of the code must not make an admin
        boss.api.manage("remove", m.pcs.single().phone)
        boss.api.manage("leave")
    }

    /** Without a shared secret nobody may talk this phone into another certificate. */
    @Test fun noProofOutOfNothing() = runBlocking {
        val pc = sealed("SIA_FAKE_PC_TLS").copy(fp = "ab".repeat(32), secret = "", token = "", key = random(32).b64(), phone = "abcdefghijkm")
        refuses<WrongCert> { Api(pc).status() }
        Unit
    }

    @Test fun vpnIsNamed() = runBlocking {
        fun model(on: Boolean) = AppModel(store(folder.newFolder()), object : Phone { override val vpn get() = on }, Dispatchers.Unconfined)
        for ((on, host, text) in listOf(Triple(true, "nobody.lan", "err_vpn"), Triple(false, "nobody.lan", "err_offline"), Triple(true, "nobody.ts.net", "err_offline"))) {
            val m = model(on)
            assertFalse(m.pair(PairTarget(host, 1, "ABCDEFGH", https = true, fp = "ab".repeat(32))))
            assertEquals(t(text), m.pairError)
        }
    }

    @Test fun theServiceSaysItOnce() = runBlocking {
        val phone = joined("SIA_FAKE_PC_TLS")
        val store = store(folder.newFolder()).apply { change { listOf(phone.pc) } }
        val said = ArrayList<String>()
        val news = News(store) { _, id, body, _ -> if (id == News.OUT) said += body }
        phone.api.manage("leave")
        news.checkAll(); news.checkAll()
        assertEquals(1, said.size)
        assertTrue(store.pcs().single().gone)
    }

    /** Opens the line, asks for a test message and waits for it. */
    private fun rings(pc: Pc, asker: Pc) = runBlocking {
        val store = store(folder.newFolder()).apply { change { listOf(pc) } }
        val got = Collections.synchronizedList(ArrayList<String>())
        val line = Line(store, News(store) { _, _, body, _ -> got += body }, pc.id)
        val job = launch(Dispatchers.IO) { line.run() }
        try {
            withTimeout(15_000) { while (store.watch(pc.id).lastSeq < 0 || line.ok == null) delay(20) } // the line says so a moment after it has saved the news
            assertTrue(got.isEmpty()) // old news stay old
            assertEquals(true, line.ok)
            delay(1000)
            Api(asker).action("notify_test")
            withTimeout(15_000) { while (got.isEmpty()) delay(20) }
            assertEquals(listOf("Test"), got.toList())
        } finally {
            job.cancel()
        }
    }

    @Test fun newsAtHome() = pc("SIA_FAKE_PC").let { rings(it, it) }

    @Test fun newsOnTheRoad() = runBlocking { sealed("SIA_FAKE_PC_ROAD").let { it to it.copy(port = 1, relay = Api(it).road()) } }.let { (home, gone) -> rings(gone, home) }

    @Test fun deadPcIsTriedAgain() = runBlocking {
        val store = store(folder.newFolder()).apply { change { listOf(Pc("x", "127.0.0.1", 1)) } }
        val line = Line(store, News(store) { _, _, _, _ -> fail() }, "x", second = 1)
        val job = launch(Dispatchers.IO) { line.run() }
        withTimeout(10_000) { while (line.ok != false) delay(10) }
        job.cancel()
    }

    @Test fun missingMailbox() = runBlocking {
        try {
            RoadLine.open(RelayWay("http://127.0.0.1:1", "A".repeat(43), "E".repeat(43)))
            fail()
        } catch (e: RelayError) {
            assertEquals("net", e.code)
        }
    }
}
