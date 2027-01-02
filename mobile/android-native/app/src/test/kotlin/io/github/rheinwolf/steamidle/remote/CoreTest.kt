package io.github.rheinwolf.steamidle.remote

import io.github.rheinwolf.steamidle.remote.ui.countryName
import io.github.rheinwolf.steamidle.remote.ui.outageLine
import io.github.rheinwolf.steamidle.remote.core.BuyBasket
import io.github.rheinwolf.steamidle.remote.core.BuyGain
import io.github.rheinwolf.steamidle.remote.core.BuyList
import io.github.rheinwolf.steamidle.remote.core.BuyRound
import io.github.rheinwolf.steamidle.remote.core.BuySteam
import io.github.rheinwolf.steamidle.remote.core.BuySum
import io.github.rheinwolf.steamidle.remote.core.Address
import io.github.rheinwolf.steamidle.remote.core.Addresses
import io.github.rheinwolf.steamidle.remote.core.Me
import io.github.rheinwolf.steamidle.remote.core.NetBook
import io.github.rheinwolf.steamidle.remote.core.CheckPage
import io.github.rheinwolf.steamidle.remote.core.DiaryAsk
import io.github.rheinwolf.steamidle.remote.core.DiaryPage
import io.github.rheinwolf.steamidle.remote.core.TrophyAsk
import io.github.rheinwolf.steamidle.remote.core.TrophyPage
import io.github.rheinwolf.steamidle.remote.core.LoadItem
import io.github.rheinwolf.steamidle.remote.core.LoadPage
import io.github.rheinwolf.steamidle.remote.core.PileAsk
import io.github.rheinwolf.steamidle.remote.core.speedText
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
import io.github.rheinwolf.steamidle.remote.core.Companion
import io.github.rheinwolf.steamidle.remote.core.CompanionPage
import io.github.rheinwolf.steamidle.remote.core.JotterRow
import io.github.rheinwolf.steamidle.remote.core.Rating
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
import io.github.rheinwolf.steamidle.remote.core.PaidPage
import io.github.rheinwolf.steamidle.remote.core.RoomAsk
import io.github.rheinwolf.steamidle.remote.core.RoomPage
import io.github.rheinwolf.steamidle.remote.core.SaveAsk
import io.github.rheinwolf.steamidle.remote.core.SavePage
import io.github.rheinwolf.steamidle.remote.core.ShotAlbum
import io.github.rheinwolf.steamidle.remote.core.ShotAsk
import io.github.rheinwolf.steamidle.remote.core.ShotPage
import io.github.rheinwolf.steamidle.remote.core.sizeText
import io.github.rheinwolf.steamidle.remote.core.Wish
import io.github.rheinwolf.steamidle.remote.core.WishAsk
import io.github.rheinwolf.steamidle.remote.core.WishPage
import io.github.rheinwolf.steamidle.remote.core.PublicAddress
import io.github.rheinwolf.steamidle.remote.core.Armed
import io.github.rheinwolf.steamidle.remote.core.B64
import io.github.rheinwolf.steamidle.remote.core.Boom
import io.github.rheinwolf.steamidle.remote.core.ChangeLogs
import io.github.rheinwolf.steamidle.remote.core.ColumnFilter
import io.github.rheinwolf.steamidle.remote.core.Day
import io.github.rheinwolf.steamidle.remote.core.EventPage
import io.github.rheinwolf.steamidle.remote.core.Fleet
import io.github.rheinwolf.steamidle.remote.core.GameList
import io.github.rheinwolf.steamidle.remote.core.Invitation
import io.github.rheinwolf.steamidle.remote.core.Letter
import io.github.rheinwolf.steamidle.remote.core.LogFetch
import io.github.rheinwolf.steamidle.remote.core.LogPage
import io.github.rheinwolf.steamidle.remote.core.LogTerminal
import io.github.rheinwolf.steamidle.remote.core.RoadError
import io.github.rheinwolf.steamidle.remote.core.Refused
import io.github.rheinwolf.steamidle.remote.core.WrongCode
import io.github.rheinwolf.steamidle.remote.core.Free
import io.github.rheinwolf.steamidle.remote.core.LoginInfo
import io.github.rheinwolf.steamidle.remote.core.Option
import io.github.rheinwolf.steamidle.remote.core.Pairing
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.PingLog
import io.github.rheinwolf.steamidle.remote.core.PingShot
import io.github.rheinwolf.steamidle.remote.core.Party
import io.github.rheinwolf.steamidle.remote.core.Perfect
import io.github.rheinwolf.steamidle.remote.core.Reached
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.PushInfo
import io.github.rheinwolf.steamidle.remote.core.NextPlace
import io.github.rheinwolf.steamidle.remote.core.OwnPlace
import io.github.rheinwolf.steamidle.remote.core.LadderAsk
import io.github.rheinwolf.steamidle.remote.core.LadderList
import io.github.rheinwolf.steamidle.remote.core.LadderPage
import io.github.rheinwolf.steamidle.remote.core.Places
import io.github.rheinwolf.steamidle.remote.core.Cost
import io.github.rheinwolf.steamidle.remote.core.Invisible
import io.github.rheinwolf.steamidle.remote.core.Rank
import io.github.rheinwolf.steamidle.remote.core.RankDigits
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.RelayError
import io.github.rheinwolf.steamidle.remote.core.RelayKeys
import io.github.rheinwolf.steamidle.remote.core.RelayWay
import io.github.rheinwolf.steamidle.remote.core.RemoteEvent
import io.github.rheinwolf.steamidle.remote.core.RowKind
import io.github.rheinwolf.steamidle.remote.core.Secret
import io.github.rheinwolf.steamidle.remote.core.Sheet
import io.github.rheinwolf.steamidle.remote.core.Status
import io.github.rheinwolf.steamidle.remote.core.Term
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.ThisPhone
import io.github.rheinwolf.steamidle.remote.core.Watch
import io.github.rheinwolf.steamidle.remote.core.AchAsk
import io.github.rheinwolf.steamidle.remote.core.AchPage
import io.github.rheinwolf.steamidle.remote.core.FriendAsk
import io.github.rheinwolf.steamidle.remote.core.FriendPage
import io.github.rheinwolf.steamidle.remote.core.YearReview
import io.github.rheinwolf.steamidle.remote.core.joined
import io.github.rheinwolf.steamidle.remote.core.hex
import io.github.rheinwolf.steamidle.remote.core.list
import io.github.rheinwolf.steamidle.remote.core.obj
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.core.text
import io.github.rheinwolf.steamidle.remote.ui.boomLine
import io.github.rheinwolf.steamidle.remote.ui.boomWarning
import io.github.rheinwolf.steamidle.remote.ui.crashFacts
import io.github.rheinwolf.steamidle.remote.ui.day
import io.github.rheinwolf.steamidle.remote.ui.lasted
import io.github.rheinwolf.steamidle.remote.ui.lostState
import io.github.rheinwolf.steamidle.remote.ui.lostWhat
import io.github.rheinwolf.steamidle.remote.ui.netCard
import io.github.rheinwolf.steamidle.remote.ui.perfectLine
import io.github.rheinwolf.steamidle.remote.ui.readQr
import io.github.rheinwolf.steamidle.remote.ui.saleLine
import io.github.rheinwolf.steamidle.remote.ui.timer
import io.github.rheinwolf.steamidle.remote.watch.News
import io.github.rheinwolf.steamidle.remote.watch.VersionNote
import com.google.zxing.BarcodeFormat
import com.google.zxing.qrcode.QRCodeWriter
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import kotlinx.coroutines.withTimeoutOrNull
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
import java.io.File
import java.util.Locale
import io.github.rheinwolf.steamidle.remote.ui.tripwire
import io.github.rheinwolf.steamidle.remote.ui.tripwireHelp
import io.github.rheinwolf.steamidle.remote.ui.tripwireWhy

/** The rules of the app without a PC. The fixtures are the ones the PC program is tested with too. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35])
class CoreTest {
    @get:Rule val folder = TemporaryFolder()
    private fun fixture(name: String) = JSONObject(File("../../../tests/fixtures/shared/$name.json").readText())
    private fun bytes(hex: String) = hex.chunked(2).map { it.toInt(16).toByte() }.toByteArray()

    @Before fun texts() = Texts.load(RuntimeEnvironment.getApplication(), Locale.GERMAN)

    @Test fun oneTimeCodes() {
        val v = fixture("otp_vectors"); val rfc = v.obj("rfc6238_sha256")
        for (c in v.list("codes")) assertEquals(c.text("code"), Secret.otp(v.text("secret"), c.getLong("time")))
        for (c in rfc.list("codes")) assertEquals(c.text("code"), Secret.otp(rfc.text("key"), c.getLong("time")))
        assertEquals(v.text("pc_id"), Secret.pcId(v.text("secret")))
    }

    @Test fun sealedLetters() {
        val v = fixture("relay_vectors")
        val keys = RelayKeys(v.text("key"), v.text("pair_secret"))
        assertEquals(v.text("up") to v.text("down"), keys.up.hex() to keys.down.hex())
        val ask = bytes(v.text("ask_letter")); val answer = bytes(v.text("answer_letter"))
        assertEquals(v.obj("ask").toString(), Letter.open(keys.up, ask, Letter.ask).toString())
        assertEquals("läuft", Letter.open(keys.down, answer, Letter.replyTo(ask)).obj("b").text("message"))
        val nonce = bytes(v.text("ask_nonce"))
        assertEquals("{}", Letter.open(keys.up, Letter.seal(keys.up, "{}", Letter.ask, nonce), Letter.ask).toString())
        for (bad in listOf(ask.copyOf().also { it[40] = (it[40] + 1).toByte() }, ask.copyOf(20)))
            assertEquals("key", assertThrows(RelayError::class.java) { Letter.open(keys.up, bad, Letter.ask) }.code)
        assertThrows(RelayError::class.java) { Letter.open(keys.down, answer, Letter.replyTo(answer)) } // belongs to another letter
    }

    /** v2.8.7: the PC lists the model as it is sold, not the number behind it. */
    @Test fun whatThisPhoneIsCalled() {
        val file = File("src/main/assets/phones.txt")
        fun find(number: String, device: String = "x") = file.useLines { ThisPhone.find(it, number, device) }
        for ((number, name) in listOf("SM-S928B" to "Galaxy S24 Ultra", "CPH2581" to "OnePlus 12", "2311DRK48G" to "POCO X6 Pro 5G", "XQ-DQ54" to "Xperia 1 V", "FP5" to "Fairphone 5 5G")) assertEquals(name, find(number))
        assertNull(find("Pixel 8")); assertEquals("Pixel 8", ThisPhone.model("Pixel 8", "shiba")) // Google's phones already say it themselves
        assertEquals("Galaxy S24 Ultra", ThisPhone.model("SM-S928B", "e3q")); assertEquals("XY-1", ThisPhone.model("XY-1", "x")); assertEquals("Android", ThisPhone.model("", ""))
        val shared = "One\tA1/left\tB\nTwo\tA1/right".split('\n').asSequence()
        assertEquals(listOf("One", "Two", null), listOf("left", "right", "up").map { ThisPhone.find(shared, "A1", it) })
        val seen = HashSet<String>() // no number twice, otherwise the first line would win by chance
        file.forEachLine { l -> val parts = l.split('\t'); assertTrue(l, parts.size > 1 && parts.none { it.isBlank() }); parts.drop(1).forEach { assertTrue(it, seen.add(it)) } }

        fun name(way: String, own: String = "", system: String = "Tobi's phone") = ThisPhone.of(way, own, system, "Pixel 8")
        assertEquals(listOf("Pixel 8", "Tobi's phone", "Pixel 8", "Pixel 8", "Mine"), listOf(name("model", "Mine"), name("system"), name("system", system = ""), name("own"), name("own", "Mine")))
        assertEquals("a b", ThisPhone.clean(" a\nb ")); assertEquals(ThisPhone.LIMIT, ThisPhone.clean("x".repeat(99)).length)
        for ((phone, name) in listOf(("Pixel 8" to "Google") to "Google Pixel 8", ("Galaxy S24 Ultra" to "samsung") to "Samsung Galaxy S24 Ultra", ("OnePlus 12" to "OnePlus") to "OnePlus 12", ("Redmi Note 13" to "Xiaomi") to "Xiaomi Redmi Note 13",
            ("P60 Pro" to "HUAWEI") to "Huawei P60 Pro", ("U23" to "HTC") to "HTC U23", ("LG Velvet" to "LGE") to "LG Velvet", ("Nokia G42" to "HMD Global") to "Nokia G42", ("SPARK 20" to "TECNO MOBILE LIMITED") to "Tecno SPARK 20", ("X" to "unknown") to "X"))
            assertEquals(name, ThisPhone.withMaker(phone.first, phone.second))
        val p = Prefs(nameFrom = "own", nameOwn = "Mine", nameMaker = true)
        assertEquals(p, Prefs.of(p.json())); assertEquals("model", Prefs.of(JSONObject().put("nameFrom", "x")).nameFrom)
        assertEquals("Pocket", Pc.of(Pc("a", "h", told = "Pocket").json()).told)
    }

    @Test fun mailboxAddress() {
        assertEquals("https://a.b.workers.dev", RelayWay.clean(" a.b.workers.dev/ "))
        for (bad in listOf("http://a.b.workers.dev", "https://a.b/path", "https://u@a.b", "")) assertEquals("", RelayWay.clean(bad))
        val way = RelayWay("https://a.b", "A".repeat(43), "E".repeat(43))
        assertEquals(way, RelayWay.of(way.json()))
        assertNull(RelayWay.of(way.json().put("enabled", false)))
        assertNull(RelayWay.of(way.copy(key = "short").json()))
    }

    @Test fun changeLog() {
        val v = fixture("changelog"); val files = v.obj("files")
        val texts = files.keys().asSequence().associateWith { files.text(it) }
        for (b in v.list("build")) {
            val got = ChangeLogs.build(texts, b.text("upto"), b.text("own"), b.getBoolean("others"), b.getBoolean("tests"))
            val now = JSONArray(got.map { e -> JSONObject().put("version", e.version).put("date", e.date).put("parts", JSONArray(e.parts.map { JSONArray(listOf(it.first, it.second)) })) })
            assertEquals(sorted(b.getJSONArray("entries")), sorted(now))
        }
    }
    private fun sorted(a: JSONArray) = a.let { (0 until it.length()).map { i -> it.getJSONObject(i).run { Triple(text("version"), text("date"), getJSONArray("parts").toString()) } } }

    @Test fun tableRules() {
        fun yes(q: String, v: String) = assertTrue("$q | $v", ColumnFilter.matches(q, v))
        fun no(q: String, v: String) = assertFalse("$q | $v", ColumnFilter.matches(q, v))
        yes("life half", "Half-Life 2"); no("portal 3", "Portal 2"); no("portal !demo", "Portal Demo"); yes("!demo", "Cool Game")
        yes(">20", "21.5h / 26h"); no(">20", "19.9h / 26h"); yes("<=45", "45 %"); yes("=1234", "1,234"); yes("5..10", "🏆 7/12"); yes("10..5", "7/12")
        no(">5", "—"); yes("!>5", "3 h"); yes("läuft | wartet", "⏳ Wartet"); no("läuft | fertig", "⏳ Wartet")
    }

    @Test fun pairingLinks() {
        val fp = ByteArray(32) { it.toByte() }
        val t = Pairing.parse("https://192.168.1.5:8765/?t=abcd-efgh&fp=${B64.encode(fp)}&s=geheim")!!
        assertEquals(listOf("192.168.1.5", 8765, "ABCDEFGH", true, fp.hex(), "geheim"), listOf(t.host, t.port, t.token, t.https, t.fp, t.secret))
        assertEquals("0001 0203", Pairing.pretty(t.fp, 2))
        val typed = Pairing.parse("pc.local", "k7qm-3xrp")!!
        assertEquals(listOf("pc.local", Pairing.PORT, "K7QM3XRP", null), listOf(typed.host, typed.port, typed.token, typed.https))
        for (bad in listOf("", "ftp://a/?t=X", "https://a:1/")) assertNull(Pairing.parse(bad))
        val a = "A".repeat(43); val i = "E".repeat(43)
        assertEquals(RelayWay("https://sia.example.workers.dev", a, i), Pairing.parse(" https://sia.example.workers.dev/#a=$a&i=$i ")!!.invite)
        assertNull(t.invite)
        for (bad in listOf("http://sia.example/#a=$a&i=$i", "https://me@sia.example/#a=$a&i=$i", "https://sia.example/#a=$a&i=short", "https://sia.example/#i=$i")) assertNull(Pairing.parse(bad))
    }

    @Test fun invitations() {
        val f = Fleet(JSONObject("""{"phones": [], "invite": {"why": "", "link": "https://b/#a=1", "role": "read", "until": 5, "left": 2, "minutes": 10, "count": 2}}"""))
        assertEquals(Invitation("", "https://b/#a=1", "read", 5, 2, 10, 2), f.invite)
        assertEquals(null, Fleet(JSONObject("{}")).invite) // a PC before v2.8.8
    }

    @Test fun numbersOfTheSettings() {
        fun option(json: String) = Option(JSONObject(json))
        val whole = option("""{"key": "a", "kind": "number", "value": 4, "default": 4.0, "default_text": "4", "low": 1, "high": 32, "digits": 0}""")
        assertTrue(whole.recommended && whole.open)
        assertEquals(listOf<Number?>(7L, null, null, null, null), listOf(" 7 ", "33", "1.000", "", "x").map(whole::read)) // 1.000 is a thousand for some and one for others
        val part = option("""{"key": "b", "kind": "number", "value": 0.5, "default": 1, "low": 0, "high": 10, "digits": 2}""")
        assertFalse(part.recommended)
        assertEquals(listOf<Number?>(0.25, 0.25, 3.5, null, null), listOf("0,25", "0.25", "٣٫٥", "-1", "NaN").map(part::read))
        val several = option("""{"key": "c", "kind": "multi", "value": [1, "x"], "default": [1.0, "x"], "choices": [{"v": 1, "text": "One"}, {"v": "x", "text": "X"}]}""")
        assertTrue(several.recommended); assertEquals(listOf<Any?>(1, "x"), several.several)
        assertFalse(option("""{"key": "d", "kind": "colour of a later PC", "value": "red"}""").open)
        assertFalse(Option.same(true, 1)); assertFalse(Option.same(null, false))
        assertEquals("Mind the gap", option("""{"kind": "note", "text": "Mind the gap", "warn": true}""").name)
    }

    @Test fun qrCodes() {
        val text = "https://192.168.1.5:8765/?t=ABCDEFGH&fp=${"A".repeat(43)}&s=${"x".repeat(40)}"
        val code = QRCodeWriter().encode(text, BarcodeFormat.QR_CODE, 400, 400)
        for (light in listOf(false, true)) { // a camera picture has more bytes in a row than pixels
            val grey = ByteArray(512 * 400) { i -> val x = i % 512; if (x < 400 && code[x, i / 512] != light) 0 else -1 }
            assertEquals(text, readQr(grey, 512, 400, 400))
        }
        assertNull(readQr(ByteArray(100 * 100), 100, 100, 100))
    }

    @Test fun offlineAlarm() {
        val min = 60_000L; val pc = Pc("a", "192.168.1.5"); val seen = Watch(lastOkMs = 1000 * min)
        assertEquals(Watch() to null, News.offlineStep(pc, Watch(), false, 100 * min)) // never seen online
        assertNull(News.offlineStep(pc, seen, false, 1029 * min).second)
        val (rung, note) = News.offlineStep(pc, seen, false, 1031 * min)
        assertEquals("Seit 31 Minuten nicht erreichbar – läuft der PC noch?", note)
        assertNull(News.offlineStep(pc, rung, false, 1100 * min).second)
        assertEquals(Watch(lastOkMs = 1110 * min) to "Wieder erreichbar", News.offlineStep(pc, rung, true, 1110 * min))
        assertNull(News.offlineStep(pc.copy(offlineAlarm = false), seen, false, 5000 * min).second)
        assertNull(News.offlineStep(pc.copy(offlineMinutes = 120), seen, false, 1100 * min).second)
    }

    @Test fun choiceOfNews() {
        val some = Prefs.of(Prefs().copy(live = false, roadMinutes = 60, notifyStopped = false, notifyStarted = true).json())
        assertEquals(listOf<Any>(false, true, 60, false), listOf(some.live, some.liveRoad, some.roadMinutes, some.liveAwake))
        fun say(kind: String, p: Prefs = Prefs()) = News.wording(RemoteEvent(1, kind), p)
        assertNotNull(say("playtime_stopped")); assertNull(say("playtime_stopped", some))
        assertNull(say("playtime_started")); assertNotNull(say("playtime_started", some))
        assertEquals("Hallo", News.wording(RemoteEvent(1, "notice", text = "Hallo")))
        assertNull(say("something_new"))
    }

    @Test fun oneMessageInsteadOfMany() {
        fun e(json: String) = RemoteEvent(JSONObject(json))
        val many = e("""{"seq": 1, "kind": "free_claimed", "count": 29, "names": ["A", "B"]}""")
        assertEquals("29 neue Gratis-Pakete sind da 💸\nA, B …", News.wording(many))
        assertEquals("1 neue Gratis-Pakete hinzugefügt", News.wording(e("""{"seq": 1, "kind": "free_claimed", "count": 1}"""))) // an older PC
        val games = e("""{"seq": 1, "kind": "game_finished", "appid": 5, "name": "A, B", "count": 2, "names": ["A", "B"]}""")
        assertEquals("2 Spiele haben ihr Ziel erreicht 🎮\nA, B", News.wording(games))
        val single = { seq: Int, name: String -> RemoteEvent(seq, "game_finished", seq, name) }
        val got = News.together(listOf(many, single(2, "C"), RemoteEvent(3, "notice", text = "x"), RemoteEvent(4, "free_claimed", count = 1), single(5, "D"), RemoteEvent(6, "notice", text = "y")))
        assertEquals(listOf(3, 4, 5, 6), got.map { it.seq })
        assertEquals(listOf(30, 2), listOf(got[1].count, got[2].count)); assertEquals(listOf("C", "D"), got[2].names)
        assertEquals("C hat sein Ziel erreicht", News.wording(News.together(listOf(single(2, "C"))).single()))
        assertTrue(Prefs().notifyNews); assertFalse(Prefs.of(Prefs(notifyNews = false).json()).notifyNews)
        val off = Prefs(notifyNews = false)
        assertNull(News.wording(e("""{"seq": 1, "kind": "notice", "text": "x"}"""), off))
        assertEquals("x", News.wording(e("""{"seq": 1, "kind": "notice", "text": "x", "test": true}"""), off)) // whoever asks for a test gets one
        assertTrue(EventPage(JSONObject("""{"seq": 1, "single": true}""")).single)
        val at = PushInfo(JSONObject("""{"when": {"way": "daily", "hour": 7}}""")).whenTo!!
        assertEquals("daily" to 7, at.way to at.hour); assertNull(PushInfo(JSONObject("{}")).whenTo)
    }

    /** v4.0.2: what a version brings in one line, the same on the iPhone. */
    @Test fun gistOfAVersion() {
        val cases = fixture("changelog").getJSONArray("gist")
        for (i in 0 until cases.length()) cases.getJSONArray(i).let { assertEquals(it.getString(1), ChangeLogs.gist(it.getString(0))) }
    }

    @Test fun newVersions() {
        val logs = mapOf("shared" to "# Log\n\n## [4.0.1] – 2027-01-02\n\n### Neu – Kartenmenü\n- a\n\n## [4.0.0] – 2027-01-02\n\n### Neu – Knoten\n- a\n", "mobile" to "## [3.9.4] – 2027-01-01\n\n### Behoben – Handy\n- a\n")
        assertEquals(VersionNote(listOf("4.0.1"), "Version 4.0.1 ist da", "Kartenmenü"), VersionNote.of(listOf("4.0.1"), logs))
        assertEquals(t("vn_tap"), VersionNote.of(listOf("4.0.9"), logs).text)
        assertEquals("Handy", VersionNote.of(listOf("3.9.4"), logs).text)
        val three = VersionNote.of(listOf("4.0.2", "4.0.1", "4.0.0"), logs)
        assertEquals(t("vn_many", 3, "4.0.2") to "v4.0.1: Kartenmenü\nv4.0.0: Knoten", three.title to three.text)
        assertEquals(t("vn_tap"), VersionNote.of(listOf("4.0.2", "4.0.1"), emptyMap()).text)
        val s = store(folder.newFolder())
        assertFalse(s.told("4.0.1"))
        assertEquals(listOf("4.0.10", "4.0.2"), s.untold(listOf("4.0.2", "4.0.10", "4.0.2", "x", "4.0")))
        assertEquals(emptyList<String>(), s.untold(listOf("4.0.10", "4.0.1")))
        assertTrue(s.told("4.0.10")); assertFalse(s.told("4.0.11"))
        assertTrue(Prefs().notifyVersion); assertFalse(Prefs.of(Prefs(notifyVersion = false).json()).notifyVersion)
        assertNull(News.wording(RemoteEvent(1, "version", names = listOf("4.0.1"))))
        val at = PushInfo(JSONObject("""{"when": {"way": "calm", "ver_way": "daily", "ver_hours": 3, "ver_hour": 7}}""")).whenTo!!
        assertEquals(listOf<Any>("daily", 3, 7), listOf(at.versions, at.versionHours, at.versionHour))
        assertEquals("", PushInfo(JSONObject("""{"when": {"way": "calm"}}""")).whenTo!!.versions) // an older PC
    }

    /** A PC that answers every question for news with the next of [lists]. */
    private fun newsOf(lists: List<String>, prefs: Prefs = Prefs(), last: Int = 3): Pair<List<VersionNote>, List<String>> = java.net.ServerSocket(0, 5, java.net.InetAddress.getByName("127.0.0.1")).use { door ->
        val asked = java.util.Collections.synchronizedList(ArrayList<String>())
        val left = java.util.ArrayDeque(lists)
        kotlin.concurrent.thread(isDaemon = true) {
            runCatching {
                while (true) door.accept().use { phone ->
                    val head = phone.getInputStream().bufferedReader().let { r -> generateSequence { r.readLine()?.ifEmpty { null } }.toList() }
                    asked += head.first().split(" ")[1].substringAfter("/api/v1/")
                    val body = (left.poll() ?: "{}").toByteArray()
                    phone.getOutputStream().run { write("HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nContent-Length: ${body.size}\r\nConnection: close\r\n\r\n".toByteArray()); write(body); flush() }
                }
            }
        }
        val pc = Pc("x", "127.0.0.1", door.localPort, "T")
        val s = store(folder.newFolder()).apply { change { listOf(pc) }; save(prefs); save("x", Watch(last, 1)) }
        val got = ArrayList<VersionNote>()
        kotlinx.coroutines.runBlocking { News(s, release = { got += it }) { _, _, _, _ -> }.check(s.pcs().single(), s.prefs()) }
        got to asked.filter { it.startsWith("events") }
    }

    @Test fun newVersionsFromThePc() {
        fun e(seq: Int, names: String, more: String = "") = """{"seq": $seq, "kind": "version", "count": 1, "names": [$names]$more}"""
        fun page(seq: Int, vararg e: String) = """{"seq": $seq, "events": [${e.joinToString()}]}"""
        fun told(lists: List<String>, prefs: Prefs = Prefs(), last: Int = 3) = newsOf(lists, prefs, last).first.map { it.versions }
        val two = listOf(page(5, e(4, "\"4.0.1\""), e(5, "\"4.0.3\", \"4.0.2\"")))
        assertEquals(listOf(listOf("4.0.3", "4.0.2", "4.0.1")), told(two)) // asleep for long: still one message
        assertEquals(emptyList<List<String>>(), told(two, Prefs(notifyVersion = false)))
        assertEquals(emptyList<List<String>>(), told(two, last = -1)) // just paired: old news stay old
        assertEquals(listOf(listOf("4.0.1"), listOf("4.0.2")), told(listOf(page(5, e(4, "\"4.0.1\"", ", \"single\": true"), e(5, "\"4.0.2\"", ", \"single\": true")))))
        // the PC was restarted for the new version: the phone asks once more from the beginning
        val (got, asked) = newsOf(listOf(page(1), page(1, e(1, "\"4.0.1\"", ", \"again\": true"))), last = 30)
        assertEquals(listOf(listOf("4.0.1")), got.map { it.versions })
        assertEquals(2, asked.size); assertTrue(asked[1], "since=0" in asked[1])
    }

    @Test fun safe() {
        val dir = folder.newFolder()
        val pc = Pc("a", "h", 1, "T", fp = "ff", secret = "s", offlineAlarm = false, offlineMinutes = 60, relay = RelayWay("https://a.b", "A".repeat(43), "E".repeat(43)))
        val s = store(dir)
        s.change { listOf(pc) }; s.save(Prefs(road = "only", hidden = setOf("a"))); s.save("a", Watch(5, 6, true))
        val again = store(dir)
        val kept = again.pcs().single()
        assertEquals(pc.copy(key = kept.key), kept); assertEquals(43, kept.key.length); assertEquals(kept, s.pcs().single()) // its own key is made exactly once
        assertEquals(true to "s", kept.watched to kept.sign); assertEquals(kept.key, kept.copy(phone = "x").sign); assertFalse(kept.copy(gone = true).watched)
        s.change { l -> l.map { it.copy(phone = "x", gone = true, road = "r") } }; assertEquals(kept.copy(phone = "x", gone = true, road = "r"), store(dir).pcs().single())
        assertEquals(Prefs(road = "only", hidden = setOf("a")), again.prefs()); assertEquals(Watch(5, 6, true), again.watch("a"))
        assertEquals(Prefs(), Prefs.of(JSONObject())); assertEquals(15, Prefs.of(JSONObject().put("roadMinutes", 1)).roadMinutes)
        val old = folder.newFile()
        assertTrue(io.github.rheinwolf.steamidle.remote.core.Store(folder.newFolder(), Plain, old).cameFromOldApp)
        assertFalse(io.github.rheinwolf.steamidle.remote.core.Store(dir, Plain, old).cameFromOldApp)
    }

    @Test fun startPage() {
        val ids = listOf("a", "b")
        assertNull(Prefs().startPc(ids)); assertEquals("a", Prefs().startPc(listOf("a"))); assertEquals("b", Prefs(hidden = setOf("a")).startPc(ids))
        assertEquals("b", Prefs(start = "last", lastOpen = "b").startPc(ids)); assertNull(Prefs(start = "overview").startPc(listOf("a")))
        assertEquals("b", Prefs().withOverview(false, ids, "b").startPc(ids))
    }

    @Test fun ways() {
        val all = mapOf("192.168.1.5" to Reach.Home, "100.64.1.1" to Reach.Tailscale, "8.8.8.8" to Reach.Direct, "pc" to Reach.Home, "pc.x.ts.net" to Reach.Tailscale, "[fd7a:115c:a1e0::1]" to Reach.Tailscale, "fd00::1" to Reach.Home, "a.example.org" to Reach.Direct)
        for ((host, way) in all) assertEquals(host, way, Reach.of(host, false))
        assertEquals(Reach.Cloudflare, Reach.of("192.168.1.5", true))
    }

    @Test fun pingNumbers() {
        val log = PingLog().begin().add(PingShot(10.0)).add(PingShot(30.0))
        assertEquals(20.0, log.result!!, 0.01)
        assertNull(log.add(PingShot(null)).result)
        assertEquals(listOf(1, 2, 3, 4, 5, 6), listOf(5.0, 30.0, 100.0, 250.0, 600.0, 1500.0).map(PingLog::grade))
    }

    /** v2.7.6: up to 20 decimals, split into units, the same as on the PC. */
    @Test fun digitsOfTheTotal() {
        val v = fixture("rank_digits"); val cases = v.getJSONArray("cases")
        for (i in 0 until cases.length()) {
            val c = cases.getJSONObject(i); val decimals = c.getInt("decimals")
            val ns = RankDigits.nanoseconds(c.getDouble("hours"), c.getInt("running"), c.getDouble("seconds"))
            assertEquals(c.getLong("ns"), ns)
            assertEquals(RankDigits.Split(c.getLong("whole"), c.getString("clock"), c.getString("small")), RankDigits.split(ns, decimals) { v.getInt("made_up") })
            assertEquals(c.getString("fraction"), RankDigits.fraction(ns, decimals))
        }
        fun r(more: String) = Rank(JSONObject("""{"total_hours":1234.5,"running":0,$more}"""))
        assertEquals("1.234 h · 30 min · 00 s" to "000 ms", io.github.rheinwolf.steamidle.remote.ui.exactTotal(r(""""decimals":5,"split":true"""), 0, 0))
        assertEquals("1.234,50000 h" to "", io.github.rheinwolf.steamidle.remote.ui.exactTotal(r(""""decimals":5"""), 0, 0))
        assertEquals("1.234,500 h" to "", io.github.rheinwolf.steamidle.remote.ui.exactTotal(r(""""decimals":3,"split":true"""), 0, 0))
        assertEquals(1000L, r(""""decimals":9,"split":true,"rate":10""").beat) // nothing runs, nothing to hurry for
    }

    @Test fun hoursCountLive() {
        val p = Places(JSONObject("""{"area":"country","measured":5,"ranks":[{"area":"country","place":8685,"gain":132,"since":9},{"area":"world","place":202410,"gain":null}],"next":[{"place":8650,"days":0.04},{"place":8600,"days":null}]}"""))
        assertEquals(listOf(OwnPlace("country", 8685, 132, 9), OwnPlace("world", 202410, null, 0)), p.own)
        assertEquals(listOf(NextPlace(8650, 0.04), NextPlace(8600, null)), p.next)
        assertTrue(Places(JSONObject("""{"at":1,"hours":12185.92}""")).own.isEmpty()) // a PC before v2.9.2
        val all = Places(JSONObject("""{"area":"country","measured":5,"next":[{"place":8650}],"areas":{"world":{"measured":7,"next":[{"place":199000,"days":0.5}]},"country":{"measured":5,"next":[{"place":8650}]}}}""")) // v3.0.0
        assertEquals(listOf("country", "world"), all.areas.keys.toList())
        assertEquals(Places("world", 7, emptyList(), listOf(NextPlace(199000, 0.5))), all.of("world"))
        assertEquals(listOf(8650L), all.of("").next.map { it.place })
        val ask = LadderAsk(JSONObject("""{"busy":false,"error":"network","wait":12,"fresh_at":1798000000,"requests":14,"most":1000}""")) // v3.0.0
        assertEquals(LadderAsk(false, "network", 12, 1798000000, 14, 1000, rereads = true), ask)
        assertFalse(LadderAsk(JSONObject("""{"rereads":false}""")).rereads) // v4.0.7: a patron
        assertEquals(listOf(12_000L, 2_000L, 0L), listOf(0L, 10_000L, 60_000L).map { ask.left(1_000_000, 1_000_000 + it) })
        // v4.0.7: the whole ranking
        assertEquals(mapOf("offset" to "0", "limit" to "50"), LadderList().query(0, 50))
        assertEquals(mapOf("area" to "world", "q" to "a b", "offset" to "50", "limit" to "9"), LadderList("world", " a b ").query(50, 9))
        val ladder = LadderPage(JSONObject("""{"at":5,"area":"world","areas":["world","moon","country"],"names":1000,"missing":49620,"total":2,"items":[{"place":1,"id":"76561190000000000","name":"A","hours":180000,"gap":170000,"speed":25.5},{"place":2,"id":"../x","name":"B","me":true,"speed":null}]}"""))
        assertEquals(listOf("country", "world"), ladder.areas); assertEquals(49620.0, ladder.missing, 0.0)
        assertEquals(listOf("https://steamcommunity.com/profiles/76561190000000000", ""), ladder.items.map { it.profile })
        assertEquals(listOf(25.5, null), ladder.items.map { it.speed }); assertTrue(ladder.items[1].me)
        val r = Rank(JSONObject("""{"total_hours":100.5,"running":30,"reached":100,"steps":[{"hours":105,"place":7},{"hours":200,"name":"x"}]}"""))
        assertEquals(100.75, r.live(0, 30_000), 1e-9)
        assertEquals(105.5, r.live(0, 3_600_000), 1e-9) // ten minutes without news: it stops
        assertEquals(0.5f, r.share(150.0), 1e-6f)
        assertEquals("1.234,50 h", io.github.rheinwolf.steamidle.remote.ui.exactHours(1234.5))
        assertEquals("1.234,50000 h", io.github.rheinwolf.steamidle.remote.ui.exactHours(1234.5, 5))
        assertEquals(listOf(2, 5, 0, 20), listOf("{}", """{"decimals":5}""", """{"decimals":0}""", """{"decimals":99}""").map { Rank(JSONObject(it)).decimals })
        assertEquals(listOf("all", "paid", "known", "all"), listOf("{}", """{"rankPaid":true}""", """{"rankView":"known","rankPaid":true}""", """{"rankView":"x"}""").map { Prefs.of(JSONObject(it)).rankView })
        assertEquals("1 h 30 min", io.github.rheinwolf.steamidle.remote.ui.span(0.0625))
    }

    /** v3.2.0: games that lost their 100 %. */
    @Test fun lostPerfectGames() {
        val at = 1_798_000_000L
        fun game(id: Int, kind: String, more: String = "") = """{"appid":$id,"name":"G$id","kind":"$kind","before":10,"total":14,"unlocked":10,"at":$at$more}"""
        val p = Perfect(JSONObject("""{"on":true,"perfect":146,"open":3,"good":$at,"again":"wait","wait_days":7,"games":[${game(1, "new")},${game(2, "gone", ""","muted":true""")},${game(3, "old")},${game(4, "new", ""","back":$at""")},${game(5, "new", ""","free":$at""")}]}"""))
        val say = p.games.map { lostState(p, it) }
        assertEquals(listOf("Wartet bis " + day(at + 7 * 86_400), "Wartet auf dich", "Wieder 100 % seit " + day(at), "Beim Erfolge-Modus"), listOf(say[0], say[2], say[3], say[4]))
        assertTrue(say[1].endsWith(" · stumm"))
        assertEquals(listOf("Neue Achievements (+4)", "Zurückgesetzt", "Schon vorher offen"), p.games.take(3).map(::lostWhat))
        assertEquals(listOf(1, 2, 3), p.games.filter { it.waits }.map { it.appid })
        assertEquals("Mit 100 %: 146, verloren: 3", perfectLine(p))
        assertTrue(Perfect(JSONObject("{}")).games.isEmpty())
    }

    /** v3.0.7: the party at a goal. */
    @Test fun partyAtAGoal() {
        val now = 1_798_000_000L
        val p = Party(JSONObject("""{"reached":[{"hours":20000,"name":"","at":${now - 60},"total":20000.4,"games":902,"view":"all"},{"hours":15000,"at":${now - 86_400 * 20}},{"hours":25000,"name":"Bob","at":0}],"animate":false,"picture":{"form":"story","name":"Me","games":false}}"""))
        assertEquals(20000.0, p.newest!!.hours, 0.0)
        assertEquals(p.newest, p.fresh(0, now)); assertNull(p.fresh(now - 60, now)); assertNull(p.fresh(0, now + 15 * 86_400))
        assertEquals(Party.Form.Story, p.form); assertFalse(p.animate); assertTrue(p.humor && p.date && p.days); assertFalse(p.games)
        val words = io.github.rheinwolf.steamidle.remote.ui.PartyWords(p, p.newest!!)
        assertEquals("20.000 h", words.number); assertEquals("833,3 Tage am Stück", words.days); assertEquals("Me", words.who); assertFalse("902" in words.facts)
        assertEquals("Bob · 25.000 h erreicht", io.github.rheinwolf.steamidle.remote.ui.reachedLine(p.reached[2]))
        assertEquals("1 Tag", io.github.rheinwolf.steamidle.remote.ui.daysText(Reached(24.0, "", 0, 24.0, 1, "all")))
        for (form in Party.Form.entries) for (dark in listOf(true, false)) io.github.rheinwolf.steamidle.remote.ui.partyPicture(words, form, dark).let { assertEquals(form.wide to form.high, it.width to it.height) }
        assertNull(Party(JSONObject("{}")).newest) // a PC that says nothing useful
        assertEquals(mapOf("a" to 7L), Prefs.of(Prefs(partySeen = mapOf("a" to 7L)).json()).partySeen)
    }

    @Test fun hiddenFromTheFriends() { // v3.2.9
        fun say(json: String) = io.github.rheinwolf.steamidle.remote.ui.invisibleText(Invisible(JSONObject(json)))
        fun word(key: String, vararg gaps: Any) = io.github.rheinwolf.steamidle.remote.core.t(key, *gaps)
        assertEquals(word("iv_st_idle"), say("""{"on":true,"phase":"idle"}"""))
        assertEquals(word("iv_st_skip"), say("""{"on":true,"phase":"idle","skip":true}"""))
        assertEquals(word("iv_st_busy"), say("""{"on":true,"phase":"hiding","status":"invisible"}"""))
        assertEquals(word("iv_st_hidden", word("iv_s_offline")), say("""{"on":true,"phase":"hidden","status":"offline","sure":true}"""))
        assertEquals(word("iv_st_hidden", word("iv_s_invisible")) + " " + word("iv_unsure"), say("""{"on":true,"phase":"hidden","status":"invisible"}"""))
        assertEquals(word("iv_st_hidden", word("iv_s_invisible")) + " " + word("iv_st_back", "42"), say("""{"on":true,"phase":"back","status":"invisible","left":42}"""))
        assertEquals(word("iv_why_refused"), say("""{"on":true,"phase":"failed","why":"refused"}"""))
        assertEquals(word("iv_why_open"), say("""{"on":true,"phase":"failed","why":"something new"}"""))
        assertEquals(word("iv_why_stuck", word("iv_s_online")), say("""{"on":true,"phase":"failed","why":"stuck","status":"trade"}"""))
    }

    @Test fun electricityCosts() { // v3.0.9
        val c = Cost(JSONObject("""{"currency":"CHF","main":"month","typical":false,"since":5,"watts":80.5,"price":0.31,"extra_watts":null,"around":17.86,"per_thousand":null,
            "periods":{"all":{"cost":9,"kwh":30},"month":{"cost":2.5,"kwh":8.1},"today":{"cost":0.1,"kwh":0.3}}}"""))
        assertEquals(listOf("today", "month", "all"), c.periods.map { it.key })
        assertEquals(2.5, c.first!!.cost, 1e-9)
        assertEquals(listOf(null, null), listOf(c.extraWatts, c.perThousand))
        assertEquals("today", c.copy(main = "week").first!!.key) // a period this app does not know, or the PC left out
        assertNull(Cost(JSONObject()).first)
        assertEquals(listOf("80,5", "0,31", "60"), listOf(io.github.rheinwolf.steamidle.remote.ui.upTo(c.watts, 1), io.github.rheinwolf.steamidle.remote.ui.upTo(c.price, 4), io.github.rheinwolf.steamidle.remote.ui.upTo(60.0, 1)))
    }

    @Test fun signInLinkOnlyFromSteam() {
        fun url(u: String) = LoginInfo(JSONObject().put("state", "code").put("url", u)).url
        assertEquals("https://s.team/q/1/1234567890", url("https://s.team/q/1/1234567890"))
        for (bad in listOf("https://s.team.evil/q/1/1", "http://s.team/q/1/1", "https://s.team/q/1/1?x")) assertEquals("", url(bad))
        assertEquals(listOf(true, false), listOf(LoginInfo(JSONObject().put("screen", true)).screen, LoginInfo(JSONObject()).screen))
    }

    @Test fun signInThatCannotRenewItselfSaysWhenItEnds() {
        fun hours(login: String, ends: Long) = Free(JSONObject().put("login", login).put("login_ends", ends)).endsIn(1_000_000_000L)
        assertEquals(listOf(3, 1, 0, 0, 0), listOf(hours("ok", 1_010_800), hours("ok", 1_000_060), hours("ok", 999_000), hours("ok", 0), hours("needed", 1_010_800)))
    }

    /** A PC with a log that grows; it waits like the real one when [patient]. */
    private class LogPc(var end: Int = 90, val patient: Boolean = true) : LogFetch {
        var run = "r1"; val asked = mutableListOf<Int>()
        fun line(i: Int) = "10:00:00  Zeile ${i + 1}"
        override suspend fun get(n: Int, after: Int?, wait: Int): LogPage {
            asked += wait
            if (patient) withTimeoutOrNull(wait * 100L) { while (after == end) delay(5) }
            val from = after ?: maxOf(0, end - n); val to = minOf(end, from + minOf(n, 700))
            return LogPage((from until to).map(::line), to, 0, end, run, "file", 1_500_000, "all")
        }
    }

    @Test fun terminal() = runBlocking {
        val pc = LogPc(); val term = LogTerminal()
        term.load(60, 0, { listOf("Weg ${it.src}") }, { "x" }, pc)
        assertEquals(Term.Live, term.phase); assertEquals(60, term.printed); assertEquals(100, term.percent)
        assertEquals((30 until 90).map(pc::line), term.known()); assertEquals("Weg file", term.rows[1].text)
        pc.end = 92
        assertEquals(2, term.follow(0, pc)); assertEquals(pc.line(91), term.known().last()); assertEquals(0, term.follow(0, pc)); assertEquals(62, term.printed)
        assertEquals(listOf(pc.line(90), pc.line(91)), term.copy(50).lines()) // only what fits, and it says so
        assertEquals(RowKind.Ok, term.rows.last().kind); assertTrue("2" in term.rows.last().text)
        pc.run = "r2"
        assertNull(term.follow(0, pc))
        val old = LogPc().apply { run = "" } // before v2.4.8: no numbers, always the newest lines
        term.load(60, 0, { emptyList() }, { "x" }, old); old.end += 2
        assertEquals(2, term.follow(0, old)); assertEquals(0, term.follow(0, old)); assertEquals(62, term.printed)
        val gone = LogTerminal(pauses = listOf(5L, 5L)).apply { load(60, 0, { emptyList() }, { "weg" }) { _, _, _ -> throw java.io.IOException() } }
        assertFalse(gone.broken); assertEquals(Term.Failed, gone.phase); assertEquals(RowKind.Failed, gone.rows.last().kind)
        term.load(60, 0, { emptyList() }, { "weg" }) { _, _, _ -> throw WrongCode(null, true) } // asking again would not help
        assertEquals(2, term.rows.size); assertEquals(Term.Failed, term.phase); assertEquals(RowKind.Failed, term.rows.last().kind)
        assertEquals(listOf("c", "d"), LogTerminal.news(listOf("a", "b"), listOf("b", "c", "d")))
    }

    @Test fun terminalLoadsEverything() = runBlocking {
        val pc = LogPc(30_000); val term = LogTerminal()
        term.load(0, 0, { emptyList() }, { "x" }, pc) // the PC gives 700 lines at most per answer
        assertEquals(30_000, term.printed); assertEquals((0 until 30_000).map(pc::line), term.known())
        pc.end = 300
        val began = System.currentTimeMillis()
        term.load(0, 400, { emptyList() }, { "x" }, pc)
        assertTrue(System.currentTimeMillis() - began in 500..3000); assertEquals(300, term.printed)
        term.load(100, 0, { emptyList() }, { "x" }, pc)
        repeat(9) { pc.end += 300; term.follow(0, pc) }
        assertTrue(term.rows.size in 2000..2200); assertEquals(pc.line(pc.end - 1), term.known().last()) // old lines go
    }

    // v2.8.3: a line over mobile data, a VPN and the mailbox breaks now and then
    @Test fun terminalGoesOnAfterABreak() = runBlocking {
        val pc = LogPc(30_000); val term = LogTerminal(pauses = listOf(1L, 1L, 1L)); val sizes = mutableListOf<Int>()
        var asked = 0; var dead = Int.MAX_VALUE
        val bad = LogFetch { n, after, wait ->
            sizes += n
            if (++asked % 3 == 0 || (after ?: 0) >= dead) throw if (asked % 2 == 0) RoadError("net") else Refused(502, "x")
            pc.get(n, after, wait)
        }
        term.load(0, 0, { emptyList() }, { "weg" }, bad) // every third answer is lost
        assertEquals(Term.Live, term.phase); assertEquals((0 until 30_000).map(pc::line), term.known())
        assertTrue(term.rows.count { it.kind == RowKind.Wait } > 3)
        assertTrue(sizes.max() <= 2000 && sizes.min() >= 1)
        var lost = 0
        term.load(0, 0, { emptyList() }, { "weg" }) { n, after, wait -> if (n > 700) { lost++; throw RoadError("silent") } else pc.get(n, after, wait) }
        assertEquals(30_000, term.printed); assertTrue("$lost", lost in 1..12) // big answers never arrive: hardly tried again
        dead = 9000; asked = 0; sizes.clear()
        term.load(0, 0, { emptyList() }, { "weg" }, bad) // away for long: it stops there …
        assertEquals(Term.Failed, term.phase); assertTrue(term.broken); assertTrue(term.printed in 9000 until 30_000)
        val had = term.printed
        term.resume({ "weg" }, bad); assertTrue(term.broken); assertEquals(had, term.printed)
        dead = Int.MAX_VALUE
        term.resume({ "weg" }, bad) // … and goes on at the same line
        assertEquals(Term.Live, term.phase); assertFalse(term.broken); assertEquals((0 until 30_000).map(pc::line), term.known())
        assertEquals(0, term.follow(0, pc))
        term.resume({ "weg" }) { _, _, _ -> error("nothing to do") }
    }

    @Test fun terminalIsLive() = runBlocking {
        val pc = LogPc(); val term = LogTerminal()
        term.load(20, 0, { emptyList() }, { "x" }, pc)
        val job = launch { term.live(0, { 10 }, false, pc) }
        delay(100); assertEquals(LogTerminal.WAIT, pc.asked.last()) // the question lies there and waits
        repeat(3) {
            pc.end++; delay(150)
            assertEquals(pc.line(pc.end - 1), term.known().last())
        }
        val questions = pc.asked.size
        assertTrue("$questions", questions < 12)
        pc.end += 10; delay(60); assertTrue(term.known().size in 23..32); delay(700); assertEquals(33, term.known().size) // they come one after the other
        pc.run = "r2"; pc.end++
        withTimeout(2000) { job.join() }
        val old = LogPc(patient = false) // a PC that does not know how to wait is not asked without a break
        term.load(20, 0, { emptyList() }, { "x" }, old)
        val before = old.asked.size
        val second = launch { term.live(0, { 10 }, false, old) }
        delay(500); assertEquals(before + 1, old.asked.size)
        second.cancel()
    }

    @Test fun logSettings() {
        fun of(j: String) = Prefs.of(JSONObject(j))
        assertEquals(listOf(100, 500, 500, 1000, 0), listOf(20, 340, 500, 1000, 0).map { of("""{"logLines": $it}""").logLines }) // it was a slider
        assertEquals(500, Prefs.of(JSONObject()).logLines)
        val p = Prefs(logLines = 0, logSource = "app", logEvery = -1)
        assertEquals(p, Prefs.of(p.json())); assertEquals(0, of("""{"logEvery": 7}""").logEvery)
    }

    private fun outage(id: Long, state: String = "done", board: Boolean = true) = JSONObject(
        """{"net": {"state": "online", "board": $board, "report": {"id": $id, "start": 1000, "end": 1821, "seconds": 821, "state": "$state",
            "verdict": "good", "title": "net_good", "sub": "net_good_sub", "lines": [["ok", "net_li_games", 32], ["ok", "net_li_time_ok", 0]]}}}""",
    )

    @Test fun saleOfTheInventory() {
        assertNull(Status(JSONObject()).sale) // an older PC, or no sale
        assertNull(Status(JSONObject("""{"sale": null}""")).sale)
        val s = Status(JSONObject("""{"sale": {"kind": "sell", "done": 3, "total": 340, "held": false, "why": "pause", "next": 7, "left": 3367, "sent": 3, "open": null, "limit": 0, "pause": 10.0}}""")).sale!!
        assertEquals("3 von 340 eingestellt · nächstes in 0:07 · noch etwa 56 min", saleLine(s))
        assertEquals("3 von 340 eingestellt · pausiert · noch etwa 56 min", saleLine(s.copy(held = true, why = "held")))
        assertTrue("20" in saleLine(s.copy(why = "full", open = 20, limit = 15)))
        assertEquals("340 von 340 eingestellt", saleLine(s.copy(done = 340, why = "", left = 0)))
        assertNull(s.open)
        assertEquals(listOf(5, 15), listOf(s.faster, s.slower))
        assertEquals(listOf(null, 5), s.copy(pause = 2.0).let { listOf(it.faster, it.slower) })
        assertEquals(listOf(600, null), s.copy(pause = 3600.0).let { listOf(it.faster, it.slower) })
        assertEquals(listOf(10, 15), s.copy(pause = 12.5).let { listOf(it.faster, it.slower) })
    }

    @Test fun selfDestruct() {
        assertNull(Status(JSONObject()).boom) // an older PC
        assertEquals("all", Status(JSONObject()).startFilter(GameList.Playtime))
        val s = Status(JSONObject("""{"lists":{"playtime":"open","free":"waiting","achievements":"unheard of"}}"""))
        assertEquals(listOf("open", "all", "waiting"), GameList.entries.map { s.startFilter(it) })
        val key = Armed(JSONObject("""{"token": "k", "seconds": 5, "open": 600, "count": 900, "need_mb": 40500}"""), 1_000)
        assertEquals(120L, key.seconds) // whatever the PC says, never shorter
        assertEquals(listOf(120L, 120L, 1L, 0L, 0L), listOf(1_000L, 1_001L, 120_999L, 121_000L, 500_000L).map(key::left))
        assertEquals(listOf(false, false, true), listOf(121_000L, 721_000L, 721_001L).map(key::over))
        val b = Boom(JSONObject("""{"phase": "running", "count": 900, "running": 417, "failed": 3, "ram_free_mb": 512,
            "before": {"crashed": true, "began": "25.12. 11:46", "seconds": 47, "peak": 417, "total": 900, "last": "Hades"}}"""))
        assertTrue(b.on)
        assertTrue(b.phone) // a PC before v3.0.2 lets every phone that may control it
        assertFalse(Boom(JSONObject("""{"phone": false}""")).phone)
        assertTrue("GESAMTE BIBLIOTHEK" in boomWarning(key))
        assertTrue(boomWarning(key.copy(what = "real")).let { "INSTALLIERTEN" in it && "900" in it })
        assertTrue(boomWarning(key.copy(what = "both", real = 41)).let { "900" in it && "41" in it })
        assertEquals("417 von 900 laufen, 3 gescheitert, 0,5 GB Arbeitsspeicher frei", boomLine(b))
        assertTrue(crashFacts(b.before!!).let { "47 s" in it && "Hades" in it && "–" in it })
        assertEquals(listOf("2:00", "0:09"), listOf(120L, 9L).map(::timer))
    }

    @Test fun reportAboutAnOutage() {
        assertNull(Status(JSONObject()).net) // an older PC
        val n = Status(outage(7)).net!!; val r = n.report!!
        assertTrue(r.done && n.board)
        assertEquals("13 min", lasted(r.seconds))
        assertEquals(listOf("Spiele liefen weiter: 32", "Spielzeit ist bei Steam angekommen"), r.lines.map { t(it.key, it.count) })
        assertEquals("Der PC war offline, aber alles gut", netCard(n, 1900))
        assertNull(netCard(n, 1821 + 86_400)) // after a day the first page is quiet again
        assertEquals("Seit 2 h 5 min kein Internet. Die Spiele laufen weiter.", netCard(n.copy(state = "offline", seconds = 7530)))
        assertEquals(mapOf("a" to 7L), Prefs.of(Prefs(netSeen = mapOf("a" to 7L)).json()).netSeen)
        // v2.8.5: marked as read, so it is gone; the next outage is not
        assertNull(netCard(n, 1900, read = true))
        assertEquals("Der PC war offline. Vergleich mit Steam läuft …", netCard(n.copy(state = "checking"), 1900, read = true))
        assertEquals(mapOf("a" to 7L), Prefs.of(Prefs(netRead = mapOf("a" to 7L), netIpAsk = false).json()).netRead)
        assertTrue(Prefs.of(JSONObject()).run { netIpAsk && netIpShare } && !Prefs.of(Prefs(netIpShare = false).json()).netIpShare)
    }

    /** v2.8.5: the same rules as `own_addresses.py`. */
    @Test fun addressesOfThisPhone() {
        val names = mapOf("wlan0" to "wifi", "rmnet_data1" to "mobile", "ccmni0" to "mobile", "tun0" to "vpn", "ap0" to "wifi", "eth0" to "lan", "rndis0" to "other")
        for ((name, kind) in names) assertEquals(name, kind, Addresses.kind(name, "10.2.0.2"))
        assertEquals("tailscale", Addresses.kind("tun1", "100.70.1.2")); assertEquals("mobile", Addresses.kind("rmnet_data0", "100.70.1.2"))
        val found = listOf(Address("10.2.0.2", "vpn", "tun0"), Address("2a01::1", "mobile", "rmnet1"), Address("2a01::2", "mobile", "rmnet1"), Address("192.0.0.4", "mobile", "rmnet1"),
            Address("2a01::9", "mobile", "rmnet0"), Address("2a01::8", "vpn", "ipsec1"), Address("192.168.1.7", "wifi", "wlan0"), Address("2a02::1", "wifi", "wlan0"), Address("192.0.0.2", "other", "x"))
        assertEquals(listOf("192.168.1.7", "2a01::1", "10.2.0.2", "192.0.0.2"), Addresses.tidy(found).map { it.ip })
        assertEquals(PublicAddress("185.1.2.3", "CH"), Addresses.trace("fl=1\nip=185.1.2.3\nts=1\nloc=CH\n"))
        assertEquals("", Addresses.trace("ip=2a01::5\nloc=XX")!!.country); assertNull(Addresses.trace("<html>ip=1")); assertNull(Addresses.trace("ip=<b>"))
        assertEquals("Schweiz", countryName("CH")); assertEquals("", countryName(""))
        val said = Addresses.letter(listOf(Address("10.2.0.2", "vpn", "tun0")), null)
        assertEquals("""{"do":"addresses","addresses":[{"ip":"10.2.0.2","kind":"vpn"}],"public":"","country":""}""", said.toString())
    }

    @Test fun whatThePcSaysAboutItsInternet() {
        val b = NetBook(JSONObject("""{"ok":true,"pc":{"name":"PC","addresses":[{"ip":"192.168.1.5","kind":"lan","net":"Ethernet"},{}],"public_on":true,"public":null},
            "history":{"keep":true,"total":2,"seconds":880,"longest":820,"outages":[{"start":2000,"end":2060,"seconds":60,"verdict":""},{"start":100,"end":920,"seconds":820,"verdict":"good"},{"start":1,"verdict":"new"}]}}"""))
        assertEquals(listOf(Address("192.168.1.5", "lan", "Ethernet")), b.addresses); assertNull(b.public); assertTrue(b.asks && b.keep)
        assertEquals(listOf("1 min", "13 min · alles angekommen", "0 s"), b.outages.map(::outageLine))
    }

    /** v3.2.6: the same for the achievements. */
    @Test fun friendsAndTheirAchievements() {
        assertEquals(mapOf("offset" to "0", "limit" to "50", "open" to "1"), AchAsk().query(0, 50, true))
        assertEquals(
            mapOf("view" to "together", "by" to "average", "played" to "1", "with" to "7", "show" to "behind", "q" to "a b", "offset" to "50", "limit" to "50"),
            AchAsk("together", "average", true, "7", "behind", " a b ").query(50, 50, false),
        )
        val one = AchAsk(AchAsk.GAME, appid = 620, has = "theirs").query(0, 50, false, again = true)
        assertEquals("620", one["appid"]); assertEquals("theirs", one["has"]); assertEquals("1", one["again"]); assertTrue("lang" in one && "with" !in one && "show" !in one)
        val p = AchPage(JSONObject("""{"view":"friends","by":"odd","reading":{"error":"boom"},"total":2,"me":null,
            "items":[{"id":"76561190000000001","name":"A","state":"ok","place":1,"unlocked":90,"perfect":2,"average":41.5,"ahead":-3.5},{"id":"x/../y","name":"B","state":"odd"}]}"""))
        assertEquals("unlocked", p.by); assertEquals("unknown", p.reading.error); assertNull(p.me); assertEquals("error", p.people[1].state)
        assertEquals(listOf("https://steamcommunity.com/profiles/76561190000000001", null), p.people.map { it.profile })
        assertEquals(listOf(90.0, 2.0, 41.5), listOf("unlocked", "perfect", "average").map(p.people[0]::value)); assertEquals(-3.5, p.people[0].ahead, 0.0)
        val g = AchPage(JSONObject("""{"view":"game","error":"odd","friends":[{"id":"1","name":"A","unlocked":3}],"items":[{"name":"X","percent":-1,"mine":-1,"theirs":0},{"name":"Y","percent":4.5,"mine":9}]}"""))
        assertEquals("unknown", g.error); assertEquals(3, g.owners.single().unlocked)
        assertEquals(listOf(null, 9L), g.lines.map { it.mine }); assertEquals(listOf(0L, null), g.lines.map { it.theirs }); assertEquals(listOf(null, 4.5), g.lines.map { it.percent })
        val none = AchPage(JSONObject("{}")); assertTrue(none.people.isEmpty() && none.games.isEmpty() && none.lines.isEmpty() && !none.loading && none.error.isEmpty())
    }

    /** v3.3.0: what the games have cost. */
    @Test fun whatWasPaid() {
        assertEquals(mapOf("show" to "refund", "q" to "a b", "offset" to "50", "limit" to "9"), PaidAsk(PaidAsk.REFUND, " a b ").query(50, 9))
        val p = PaidPage(JSONObject("""{"at":5,"error":"boom","spent":1234,"per_hour":-1,"years":[{"year":2026,"cents":1234}],"total":1,"items":[{"name":"X","per_hour":0.5,"guess":true}]}"""))
        assertEquals("net", p.error); assertEquals(-1.0, p.perHour, 0.0); assertEquals("EUR", p.currency); assertEquals(listOf(2026 to 1234L), p.years)
        assertEquals(0.5, p.items[0].perHour, 0.0); assertTrue(p.items[0].guess && p.items[0].known)
        assertTrue(PaidPage(JSONObject("{}")).items.isEmpty()); assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).paid)
    }

    /** v3.3.7: does Steam still answer as expected? A state this app has never heard of counts as trouble. */
    @Test fun theSteamCheck() {
        val p = CheckPage(JSONObject("""{"at":9,"good":1,"changed":1,"trouble":1,"skipped":1,"report":"x","groups":{"public":"Open"},"items":[{"id":"a","group":"public","name":"A","state":"ok","slow":true},{"id":"b","group":"new","state":"changed","why":"w"},{"id":"c","group":"public","state":"odd"},{"id":"d","group":"public","state":"nokey"}]}"""))
        assertEquals(listOf("Open" to listOf("a", "c", "d"), "new" to listOf("b")), p.groups.map { (g, rows) -> g to rows.map { it.id } })
        assertEquals(listOf("fine", "changed", "trouble", "skipped"), p.items.map { if (it.fine) "fine" else if (it.changed) "changed" else if (it.skipped) "skipped" else "trouble" })
        val none = CheckPage(JSONObject("{}")); assertTrue(none.at == 0L && !none.running && none.items.isEmpty()); assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).check)
    }

    /** v3.3.5: the Steam level and the way to the next one. */
    @Test fun theLevel() {
        val p = LevelPage(JSONObject("""{"at":9,"level":58,"xp":20100,"into":300,"span":600,"error":"boom","trouble":"odd","job":"prices","goal":60,"need":9,"steps":2,"cost":120,"total":1,"items":[{"key":"7","appid":7,"name":"X","level":2,"more":2,"cost":120,"pieces":9,"current":true}]}"""))
        assertEquals("net", p.error); assertEquals("unknown", p.trouble); assertEquals(300, p.left); assertTrue(p.busy && !p.login); assertEquals("EUR", p.currency)
        assertEquals(listOf("7", 2, 120), p.items[0].let { listOf(it.key, it.more, it.cents) })
        val none = LevelPage(JSONObject("{}")); assertTrue(none.at == 0L && !none.busy && none.items.isEmpty()); assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).level)
        assertEquals(listOf(60, 70), listOf(57, 60).map(LevelPage::ten)); assertEquals(LevelPage.GOALS, listOf(58, 60, 80).map { LevelPage.kind(it, 57) }); assertEquals("next", LevelPage.kind(60, 59))
        assertEquals(listOf(80, null, null, null), listOf(" 80 ", "0", "5001", "x").map(LevelPage::typed))
        // v3.7.5: why the list is short or empty. An older PC does not say
        val why = LevelPage(JSONObject("""{"trouble":"changed","out":{"sale":2,"drops":12,"foil":0,"news":4}}""")); assertEquals("changed", why.trouble)
        assertEquals(listOf("drops" to 12, "sale" to 2), why.out); assertEquals(null, p.out); assertEquals("changed", BuyList(JSONObject("""{"error":"changed"}""")).error)
    }

    /** v3.4.0: room on full drives. An unknown reason keeps a game, and what is unknown is not zero. */
    @Test fun roomOnTheDrives() {
        assertEquals(mapOf("show" to "could", "q" to "a b", "offset" to "50", "limit" to "9", "drive" to "D:"), RoomAsk(RoomAsk.COULD, "D:", " a b ").query(50, 9)); assertFalse("drive" in RoomAsk().query(0, 5))
        val p = RoomPage(JSONObject("""{"on":true,"loaded":true,"error":"boom","counts":{"picks":1,"could":2,"all":3},"drives":[{"name":"D:","total":900,"free":50,"low":true,"goal":200,"need":150,"left":10,"picks":1,"gain":100}],
            "total":2,"items":[{"appid":7,"name":"X","size":5000000000,"drive":"D:","played":9,"minutes":60,"pick":true,"keep":"","backup":0},{"appid":8,"keep":"something new"}]}"""))
        assertEquals("failed", p.error); assertTrue(p.on && !p.busy); assertEquals(listOf(1, 2, 3), RoomAsk.SHOWS.map(p::count)); assertEquals(40L, p.drives[0].short)
        assertEquals(5_000_000_000L, p.items[0].size); assertEquals(0L, p.items[0].backup); assertEquals(-1, p.items[1].minutes); assertEquals(-1L, p.items[1].backup); assertTrue(p.items[1].never && !p.items[0].never)
        val none = RoomPage(JSONObject("{}")); assertTrue(none.busy && none.items.isEmpty() && !none.on); assertEquals(0, none.count("all")); assertFalse(RoomPage(JSONObject("""{"error":"nosteam"}""")).busy)
        val stopped = RoomPage(JSONObject("""{"error":"stopped"}""")); assertEquals("stopped", stopped.error); assertFalse(stopped.busy) // v3.4.2: not "reading" for ever
        assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).room)
    }

    /** v3.4.3: the trophy cabinet. A game without numbers is not one with a rarest achievement of 0 %. */
    @Test fun theTrophyCabinet() {
        assertEquals(mapOf("show" to "news", "q" to "a b", "offset" to "50", "limit" to "9", "own" to "0", "game" to "7", "open" to "1"), TrophyAsk(TrophyAsk.NEWS, false, 7, " a b ").query(50, 9, true))
        assertEquals(setOf("show", "offset", "limit"), TrophyAsk().query(0, 50).keys)
        val p = TrophyPage(JSONObject("""{"at":5,"running":true,"done":3,"todo":9,"error":"limit","own":true,"unlocked":4,"points":1200,"perfect":1,"left_out":2,"steps":[{"to":1,"n":1},{"to":5,"n":3}],
            "counts":{"rarest":4,"games":2,"news":1},"total":3,"items":[{"id":"7/0/1","appid":7,"name":"A · X","title":"A","game":"X","text":"do","percent":0.4,"at":9},{"id":"7/0/2","appid":7,"title":"A","game":"X"},{"appid":7,"name":"X","unlocked":4,"of":9,"points":1200,"rare":2}]}"""))
        assertTrue(p.running && p.own); assertEquals("limit", p.error); assertEquals(3 to 9, p.done to p.todo); assertEquals(listOf(4, 2, 1), TrophyAsk.SHOWS.map(p::count)); assertEquals(listOf(1 to 1, 5 to 3), p.steps)
        assertEquals(0.4, p.items[0].percent, 0.0); assertEquals("X", p.items[2].game); assertEquals(-1.0, p.items[2].rarest, 0.0); assertEquals(3, p.items.map { it.id }.distinct().size)
        val none = TrophyPage(JSONObject("{}")); assertTrue(none.at == 0L && !none.running && none.items.isEmpty() && none.error.isEmpty()); assertEquals("net", TrophyPage(JSONObject("""{"error":"new one"}""")).error)
        assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).trophies)
    }

    /** v3.4.6: Steam's downloads. What Steam has not said is not zero, and a state from a newer PC only waits. */
    @Test fun theDownloads() {
        val p = LoadPage(JSONObject("""{"on":true,"loaded":true,"unit":"bits","way":true,"until":99,"allow":null,"hours":[2,6],"limit":1000000,"open":[{"appid":7,"name":"X","state":"held","need":10,"have":4,"share":40,"install":true},
            {"appid":8,"name":"Y","state":"dreaming","planned":5}],"sums":{"games":2,"need":10,"have":4,"speed":3,"seconds":2},"all":{"games":1,"size":9,"name":"Z","big":9},"total":1,"items":[{"appid":9,"name":"Z","at":5,"size":9,"secs":3,"speed":3}]}"""))
        assertEquals(listOf(LoadItem.HELD, LoadItem.WAITING), p.open.map { it.state }); assertEquals(listOf(40, -1), p.open.map { it.share }); assertTrue(p.open[0].install); assertEquals(5L, p.open[1].planned)
        assertEquals(2 to 6, p.hours); assertFalse(p.allow); assertTrue(p.bits && p.way && p.waits); assertEquals(listOf(10L, 4L, 3L, 2L, 9L, 9L), listOf(p.need, p.have, p.speed, p.seconds, p.allSize, p.bigSize)); assertEquals("Z" to 3L, p.items[0].name to p.items[0].secs)
        val none = LoadPage(JSONObject("""{"on":true,"hours":null}""")); assertEquals(-1L, none.seconds); assertEquals(null, none.hours); assertFalse(none.waits)
        assertEquals(listOf(5, 2, 30, 30, 30), listOf(p, none, LoadPage(JSONObject("{}")), LoadPage(JSONObject("""{"on":true,"error":"odd"}""")), LoadPage(JSONObject("""{"on":true,"loaded":true,"open":[{"state":"paused"}]}"""))).map { it.soon })
        assertEquals("failed", LoadPage(JSONObject("""{"error":"odd"}""")).error); assertEquals("nosteam", LoadPage(JSONObject("""{"error":"nosteam"}""")).error)
        assertTrue(speedText(12_500_000, true).endsWith("100 Mbit/s")); assertTrue(speedText(5 * 1024 * 1024, false).endsWith("MB/s")); assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).downloads)
    }

    /** v3.4.9: the DLCs of the own games; a line is a DLC or a game, and prices are finished texts. */
    @Test fun whichDlcsAreMissing() {
        assertEquals(mapOf("show" to "sale", "q" to "a b", "offset" to "50", "limit" to "9", "game" to "7", "open" to "1"), AddonAsk(AddonAsk.SALE, " a b ", 7).query(50, 9, true)); assertEquals(setOf("show", "offset", "limit"), AddonAsk(AddonAsk.GAMES, game = 7).query(0, 50).keys)
        val p = AddonPage(JSONObject("""{"at":5,"running":true,"done":3,"todo":9,"error":"changed","asked":80,"known":false,"left":2,"cost":"6.50 €","full":"9.00 €","counts":{"all":3,"sale":1,"free":1,"news":0,"games":2},"total":3,
            "items":[{"appid":7,"name":"G: X","title":"X","game":"G","state":"paid","price":"2.50 €","full":"5.00 €","cut":50,"ends":9},{"appid":7,"name":"H: X","title":"X","game":"H","state":"evaporated"},{"appid":1,"name":"G","have":1,"all":3,"left":2,"percent":33,"price":"6.50 €"}]}"""))
        assertTrue(p.running && !p.known); assertEquals("changed", p.error); assertEquals(listOf(3, 9, 80, 2), listOf(p.done, p.todo, p.asked, p.left)); assertEquals(listOf(3, 1, 1, 0, 2), AddonAsk.SHOWS.map(p::count)); assertEquals("6.50 €" to "9.00 €", p.cost to p.full)
        assertEquals(listOf("X", "X", "G"), p.items.map { it.name }); assertEquals(listOf("paid", "off", "off"), p.items.map { it.state }); assertEquals(listOf(false, false, true), p.items.map { it.isGame }); assertEquals(3, p.items.map { it.id }.distinct().size); assertEquals(33, p.items[2].percent)
        val none = AddonPage(JSONObject("{}")); assertTrue(none.at == 0L && !none.running && none.items.isEmpty() && none.error.isEmpty() && none.known); assertEquals("net", AddonPage(JSONObject("""{"error":"new one"}""")).error)
        assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).addons)
    }

    /** v3.5.3: the savegames in the Steam Cloud. No whole copy is not an old copy, and what a newer PC adds does no harm. */
    @Test fun theSteamCloud() {
        assertEquals(mapOf("show" to "open", "q" to "a b", "offset" to "50", "limit" to "9", "open" to "1"), CloudAsk(CloudAsk.OPEN, " a b ").query(50, 9, true)); assertEquals(setOf("show", "offset", "limit"), CloudAsk().query(0, 50).keys)
        val p = CloudPage(JSONObject("""{"at":5,"running":true,"copying":true,"done":3,"todo":9,"game":"X","error":"page","games":80,"files":2000,"size":"1 GB","copied":2,"counts":{"all":80,"open":78,"absent":60,"gone":1},"total":3,
            "items":[{"appid":7,"name":"X","files":4,"size":"5 MB","copied":90,"fresh":true,"installed":true},{"appid":8,"name":"Y","copied":90},{"appid":9,"name":"Z","gone":true}]}"""))
        assertTrue(p.running && p.copying); assertEquals(listOf(3, 9, 80, 2000, 2, 3), listOf(p.done, p.todo, p.games, p.files, p.copied, p.total)); assertEquals(listOf(80, 78, 60, 1), CloudAsk.SHOWS.map(p::count)); assertEquals("X" to "1 GB", p.game to p.size)
        assertEquals(listOf(true, false, false), p.items.map { it.fresh }); assertEquals(listOf(90L, 90L, 0L), p.items.map { it.copied }); assertEquals(listOf(false, false, true), p.items.map { it.gone })
        assertEquals(listOf("pay_err_login", "pay_err_other", "go_err_net", "go_err_limit", "cf_err_page", "cf_err_failed", "cf_err_failed", "cf_err_failed"), listOf("login", "other", "net", "limit", "page", "full", "inside", "failed").map(CloudPage::errorKey))
        val none = CloudPage(JSONObject("{}")); assertTrue(none.at == 0L && !none.running && none.items.isEmpty() && none.error.isEmpty()); assertEquals("failed", CloudPage(JSONObject("""{"error":"new one"}""")).error)
        assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).cloud)
    }

    /** v3.5.0: Steam's launch options. "Nothing waits" is not "will be removed", and what a newer PC adds does no harm. */
    @Test fun theLaunchOptions() {
        assertEquals(mapOf("show" to "odd", "q" to "a b", "offset" to "50", "limit" to "9", "open" to "1"), LaunchAsk(LaunchAsk.ODD, " a b ").query(50, 9, true)); assertEquals(setOf("show", "offset", "limit"), LaunchAsk().query(0, 50).keys)
        val p = LaunchPage(JSONObject("""{"at":5,"running":true,"auto":false,"error":"running","games":80,"using":2,"counts":{"set":3,"planned":2,"odd":1},"total":3,
            "items":[{"appid":7,"name":"X","text":"-novid","planned":null,"minutes":90,"hints":["glitter","twice"]},{"appid":8,"name":"Y","text":"-a","planned":""},{"appid":9,"name":"Z","planned":"-b"}]}"""))
        assertTrue(p.running && !p.auto); assertEquals("running", p.error); assertEquals(listOf(80, 2, 3), listOf(p.games, p.using, p.total)); assertEquals(listOf(3, 2, 1), LaunchAsk.SHOWS.map(p::count))
        assertEquals(listOf(null, "", "-b"), p.items.map { it.planned }); assertEquals(listOf("twice"), p.items[0].hints); assertEquals("", p.items[2].text); assertTrue(p.items[1].hints.isEmpty())
        val none = LaunchPage(JSONObject("{}")); assertTrue(none.at == 0L && !none.running && none.auto && none.items.isEmpty() && none.error.isEmpty()); assertEquals("nofile", LaunchPage(JSONObject("""{"error":"new one"}""")).error)
        assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).launch)
    }

    /** v3.5.8: programs that start with the games. What a newer PC calls differently does no harm. */
    @Test fun programsForTheGames() {
        val p = CompanionPage(JSONObject("""{"loaded":true,"auto":false,"watch":false,"items":[{"id":"a","name":"OBS","on":false,"state":"failed","trouble":"missing","scope":"only","games":["X",""],"more":4,"when":"stop","wait":30,"end":"force"},
            {"id":"b","name":"Y","state":"dancing","trouble":"moon","scope":"some","more":-2,"wait":-5,"end":"explode"},{"name":"nobody"}],"past":[{"at":5,"name":"OBS","game":"X","what":"started"},{"at":6,"name":"OBS","what":"sung"}]}"""))
        assertTrue(p.loaded && !p.auto && !p.watch); assertEquals(Companion("a", "OBS", false, "failed", "missing", "only", listOf("X"), 4, true, 30, "force"), p.items[0])
        assertEquals(Companion("b", "Y", true, "ready", "", "all", emptyList(), 0, false, 0, "close"), p.items[1]); assertEquals(2, p.items.size); assertEquals(listOf("started"), p.past.map { it.what })
        assertEquals(setOf("stays", "missing", "denied", "admin", "args", "broken"), Companion.BAD)
        val none = CompanionPage(JSONObject("{}")); assertTrue(!none.loaded && none.auto && none.watch && none.items.isEmpty() && none.past.isEmpty()); assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).companions)
    }

    /** v3.5.9: the mods from the Workshop. "Not to be found right now" is not "vanished", and what a newer PC adds does no harm. */
    @Test fun theWorkshopMods() {
        assertEquals(mapOf("show" to "waits", "q" to "a b", "offset" to "50", "limit" to "9", "open" to "1"), ModAsk(ModAsk.WAITS, " a b ").query(50, 9, true)); assertEquals(setOf("show", "offset", "limit"), ModAsk().query(0, 50).keys)
        val p = ModPage(JSONObject("""{"at":5,"running":true,"copying":true,"done":3,"todo":9,"mod":"X","error":"doubt","mods":80,"games":4,"size":"1 GB","gone":2,"copied":70,"counts":{"all":82,"gone":2,"waits":3,"fresh":4,"since":5,"open":10,"left":1},"total":4,
            "items":[{"item":"7","name":"X","game":"G","state":"gone","sure":true,"gone_at":90,"changed":10,"size":"5 MB","here":true,"copy":"good","copied":90},{"item":"8","state":"gone","copy":"odd"},{"item":"9","state":"gone","sure":true},{"item":"1x","state":"new one","since":true,"changed":11}]}"""))
        assertTrue(p.running && p.copying); assertEquals(listOf(3, 9, 80, 4, 2, 70, 4), listOf(p.done, p.todo, p.mods, p.games, p.gone, p.copied, p.total)); assertEquals(listOf(82, 2, 3, 4, 5, 10, 1), ModAsk.SHOWS.map(p::count)); assertEquals("X" to "1 GB", p.mod to p.size)
        assertEquals(listOf("mo_state_gone", "mo_state_unsure", "mo_state_lost", "mo_state_unknown"), p.items.map { it.stateKey }); assertEquals(listOf(90L, 0L, 0L, 11L), p.items.map { it.moved }); assertEquals(listOf("good", "none", "none", "none"), p.items.map { it.copy })
        assertEquals(listOf("https://steamcommunity.com/sharedfiles/filedetails/?id=7", ""), listOf(p.items[0].url, p.items[3].url))
        assertEquals(listOf("go_err_net", "go_err_limit", "mo_err_page", "mo_err_doubt", "mo_err_nosteam", "mo_err_failed", "mo_err_failed"), listOf("net", "limit", "page", "doubt", "nosteam", "inside", "full").map(ModPage::errorKey))
        val none = ModPage(JSONObject("{}")); assertTrue(none.at == 0L && !none.running && none.items.isEmpty() && none.error.isEmpty()); assertEquals("failed", ModPage(JSONObject("""{"error":"new one"}""")).error)
        assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).mods)
    }

    /** v3.5.6: games from other shops. A match without the edition stays a guess, and what a newer PC says does no harm. */
    @Test fun gamesFromOtherShops() {
        assertEquals(mapOf("show" to "twice", "q" to "a b", "offset" to "50", "limit" to "9", "open" to "1"), OtherAsk(OtherAsk.TWICE, " a b ").query(50, 9, true)); assertEquals(setOf("show", "offset", "limit"), OtherAsk().query(0, 50).keys)
        val p = OtherPage(JSONObject("""{"at":5,"running":true,"error":"failed","launchers":[{"name":"GOG Galaxy","state":"ok","games":3},{"name":"New","state":"haunted"}],"counts":{"all":3,"steam":1,"wish":1,"only":2,"twice":1,"here":1},"total":3,
            "items":[{"name":"X","shops":["GOG","Epic Games"],"here":true,"minutes":90,"appid":7,"sure":false},{"name":"Y","wish":9,"minutes":-4},{"name":"Z","shops":[]}]}"""))
        assertTrue(p.running && p.failed); assertEquals(listOf("ok", "broken"), p.launchers.map { it.state }); assertEquals(listOf(3, 1, 1, 2, 1, 1), OtherAsk.SHOWS.map(p::count))
        assertEquals(listOf("GOG", "Epic Games"), p.items[0].shops); assertTrue(p.items[0].here && !p.items[0].sure && p.items[1].sure); assertEquals(listOf(90, 0, 0), p.items.map { it.minutes }); assertEquals(listOf(0, 9, 0), p.items.map { it.wish })
        val none = OtherPage(JSONObject("{}")); assertTrue(none.at == 0L && !none.running && !none.failed && none.items.isEmpty() && none.launchers.isEmpty()); assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).shops)
    }

    /** v3.5.5: the own notes. Only what was changed travels, and a rating of 83 stays 83 although it is shown as four stars. */
    @Test fun theOwnNotes() {
        assertEquals(mapOf("show" to "all", "q" to "a b", "offset" to "50", "limit" to "9"), JotterAsk(JotterAsk.ALL, " a b ").query(50, 9))
        assertEquals(listOf("", "½", "½", "★★½", "★★★★", "★★★★★"), listOf(0, 1, 10, 50, 83, 100).map { Rating.text(it, "stars") }); assertEquals(listOf("1/10", "9/10", "83/100"), listOf(Rating.text(4, "ten"), Rating.text(85, "ten"), Rating.text(83, "hundred")))
        for (scale in Rating.SCALES) for (n in 0..Rating.most(scale)) assertEquals(n, Rating.step(Rating.points(n, scale), scale))
        val p = JotterPage(JSONObject("""{"loaded":true,"scale":"ten","average":70,"max":1500,"counts":{"noted":2,"all":9},"total":2,"items":[{"appid":7,"name":"X","text":" \n first \nsecond","rating":83,"pin":true,"at":5,"minutes":90,"here":true,"state":"done","hand":true},{"appid":8,"rating":900,"state":"odd","here":false}]}"""))
        assertTrue(p.loaded); assertEquals(listOf("ten", 70, 1500, 2, 0, 9), listOf(p.scale, p.average, p.max, p.count("noted"), p.count("rated"), p.count("all")))
        val r = p.items[0]; assertEquals("first", r.line); assertEquals(r, JotterRow(r.json())); assertEquals(listOf(100, "", false), p.items[1].run { listOf(rating, state, here) })
        assertEquals(emptyMap<String, Any>(), r.copy(text = "a").changes("a\n", 83, true, "done")); assertEquals(mapOf("pin" to false, "appid" to 7, "seen" to 5L), r.copy(text = "a").changes("a", 83, false, null)); assertEquals("", r.copy(text = "a").changes("a", 83, true, "")["state"])
        assertEquals("done", r.copy(text = "a", hand = false).changes("a", 83, true, "done")["state"]); assertTrue(r.copy(text = "a", hand = false).changes("a", 83, true, "").isEmpty())
        val none = JotterPage(JSONObject("{}")); assertTrue(!none.loaded && none.items.isEmpty() && none.scale == "stars" && none.max == 2000); assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).jotter)
    }

    /** v3.6.7: what several friends can play together; an empty group is not the same as the group of the PC. */
    @Test fun theGameNight() {
        assertEquals(setOf("offset", "limit"), NightAsk().query(0, 50).keys); assertEquals("none", NightAsk(emptyList()).query(0, 5)["with"])
        assertEquals(
            mapOf("with" to "1,2", "kind" to "coop", "show" to "buy", "played" to "new", "sort" to "price", "q" to "a b", "offset" to "50", "limit" to "9", "open" to "1", "roll" to "1", "text" to "1"),
            NightAsk(listOf("1", "2"), "coop", "buy", "new", "price", " a b ").query(50, 9, opened = true, roll = true, text = true),
        )
        val p = NightPage(JSONObject("""{"kind":"coop","show":"odd","people":[{"id":"1","name":"A","state":"ok","chosen":true},{"id":"2","name":"B","state":"private","chosen":true},{"id":"3","name":"C","state":"ok"}],
            "groups":[{"name":"Sofa","ids":["2","1"]}],"most":5,"left":3,"counts":{"all":1,"buy":2},"reading":{"running":true,"step":"store","done":2,"total":9,"error":"new one"},"drawn":{"appid":7,"state":"buy"},"text":"T","total":2,
            "items":[{"appid":7,"name":"X","state":"buy","missing":["","A"],"minutes":90,"reviews":88,"price":"9,99€","cut":20},{"appid":8,"state":"dancing"}]}"""))
        assertEquals(listOf("coop", "any", "any", "played"), listOf(p.kind, p.show, p.played, p.sort)); assertEquals(listOf(false, true), p.chosen.map { it.unknown }); assertEquals("Sofa", p.group); assertEquals(listOf(5, 3, 2, 9), listOf(p.most, p.left, p.done, p.todo))
        assertTrue(p.running); assertEquals("unknown", p.error); assertEquals(listOf(1, 0, 2), NightAsk.STATES.map(p::count)); assertEquals(listOf("buy", "all"), p.items.map { it.state }); assertEquals(listOf("", "A"), p.items[0].missing); assertEquals(-1, p.items[1].reviews)
        assertEquals(7, p.drawn?.appid); val none = NightPage(JSONObject("""{"drawn":null}""")); assertTrue(none.group.isEmpty() && none.drawn == null && none.error.isEmpty() && none.items.isEmpty() && none.most == 20)
        assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).night)
    }

    /** v3.5.2: how many people are playing. Nobody, not counted and not known yet are three different things. */
    @Test fun howManyArePlaying() {
        assertEquals(mapOf("show" to "news", "q" to "a b", "offset" to "50", "limit" to "9", "open" to "1"), PlayersAsk(PlayersAsk.NEWS, " a b ").query(50, 9, true)); assertEquals(setOf("show", "offset", "limit"), PlayersAsk().query(0, 50).keys)
        val p = PlayersPage(JSONObject("""{"at":5,"running":true,"done":3,"todo":9,"error":"changed","players":3000000000,"waiting":2,"counts":{"all":3,"crowd":1,"empty":1,"unknown":1,"wake":1,"news":4},"total":4,
            "items":[{"appid":7,"name":"X","state":"crowd","mood":"wake","n":300,"usual":100,"peak":900,"peak_at":4,"at":5,"minutes":90},{"appid":8,"state":"empty","n":0,"usual":0},{"appid":9,"state":"dancing","mood":"odd"},{"appid":7,"state":"wake","n":300,"usual":100,"at":3}]}"""))
        assertTrue(p.running); assertEquals("changed", p.error); assertEquals(3_000_000_000L, p.players); assertEquals(listOf(3, 9, 2), listOf(p.done, p.todo, p.waiting)); assertEquals(listOf(3, 1, 0, 0, 0, 1, 1, 1, 0, 4), PlayersAsk.SHOWS.map(p::count))
        assertEquals(listOf("crowd", "empty", "unknown", "wake"), p.items.map { it.state }); assertEquals(listOf(200, null, null, 200), p.items.map { it.change }); assertEquals(listOf(300, 0, -1, 300), p.items.map { it.n }); assertEquals("", p.items[2].mood); assertEquals(4, p.items.map { it.id }.distinct().size)
        assertEquals(-86, PlayersPage(JSONObject("""{"items":[{"n":87,"usual":640}]}""")).items[0].change)
        val none = PlayersPage(JSONObject("{}")); assertTrue(none.at == 0L && !none.running && none.items.isEmpty() && none.error.isEmpty()); assertEquals("net", PlayersPage(JSONObject("""{"error":"new one"}""")).error)
        assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).players)
    }

    /** v3.4.7: games that can no longer be bought. A day nobody knows stays unknown. */
    @Test fun whatIsNoLongerForSale() {
        assertEquals(mapOf("show" to "news", "q" to "a b", "offset" to "50", "limit" to "9", "open" to "1"), GoneAsk(GoneAsk.NEWS, " a b ").query(50, 9, true)); assertEquals(setOf("show", "offset", "limit"), GoneAsk().query(0, 50).keys)
        val p = GonePage(JSONObject("""{"at":5,"running":true,"done":3,"todo":9,"error":"changed","asked":80,"waiting":2,"counts":{"all":3,"unsold":1,"page":1,"region":1,"news":4},"total":3,
            "items":[{"appid":7,"name":"X","state":"page","since":0,"seen":5,"minutes":90,"wish":true},{"appid":7,"name":"X","state":"back","since":9},{"appid":8,"name":"Y","state":"evaporated"}]}"""))
        assertTrue(p.running); assertEquals("changed", p.error); assertEquals(listOf(3, 9, 80, 2), listOf(p.done, p.todo, p.asked, p.waiting)); assertEquals(listOf(3, 1, 1, 1, 4), GoneAsk.SHOWS.map(p::count))
        assertEquals(listOf("page", "back", "unsold"), p.items.map { it.state }); assertTrue(p.items[0].wish && p.items[0].since == 0L); assertEquals(3, p.items.map { it.id }.distinct().size)
        val none = GonePage(JSONObject("{}")); assertTrue(none.at == 0L && !none.running && none.items.isEmpty() && none.error.isEmpty()); assertEquals("net", GonePage(JSONObject("""{"error":"new one"}""")).error)
        assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).gone)
    }

    /** v3.4.4: the pile of shame. What the PC does not know is not zero, and a state from a newer PC still waits. */
    @Test fun thePileOfShame() {
        assertEquals(mapOf("show" to "stalled", "q" to "a b", "offset" to "50", "limit" to "9"), PileAsk(PileAsk.STALLED, " a b ").query(50, 9))
        val p = PilePage(JSONObject("""{"loaded":true,"counts":{"next":2,"new":1,"all":9},"share":25,"order":"old","pile":{"games":2,"left":600,"unknown":1,"pace":300,"until":1209600},"trend":{"since":"2026-12-01","games":-3},
            "total":2,"items":[{"appid":7,"name":"X","state":"going","own":60,"need":660,"left":600,"share":9,"last":5,"lately":true},{"appid":8,"name":"Y","state":"resting","hand":true},{"appid":9,"state":"done","left":0}]}"""))
        assertEquals(listOf(2, 1, 9, 0), listOf("next", "new", "all", "full").map(p::count)); assertEquals(listOf(2, 600, 1, 300), listOf(p.games, p.left, p.unknown, p.pace)); assertEquals(1_209_600L, p.until)
        assertEquals("2026-12-01" to -3, p.since to p.more); assertEquals("old", p.order); assertFalse(p.busy)
        assertEquals(listOf(true, true, false), p.items.map { it.open }); assertEquals(-1, p.items[1].left); assertTrue(p.items[1].hand)
        val none = PilePage(JSONObject("""{"trend":null}""")); assertTrue(none.busy && none.items.isEmpty()); assertEquals(-1L, none.until); assertEquals("" to "near", none.since to none.order); assertFalse(PilePage(JSONObject("""{"failed":true}""")).busy)
        assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).pile)
    }

    /** v3.4.1: the play diary. What the PC does not know is not zero. */
    @Test fun thePlayDiary() {
        assertEquals(mapOf("show" to "days", "q" to "a b", "offset" to "50", "limit" to "9", "period" to "year"), DiaryAsk(DiaryAsk.DAYS, DiaryAsk.YEAR, " a b ").query(50, 9))
        val p = DiaryPage(JSONObject("""{"on":true,"watch":false,"loaded":true,"since":5,"playing":[{"appid":7,"name":"X","start":9}],"sum":{"seconds":7200,"sessions":2,"days":1,"longest":3600,"before":0},
            "counts":{"games":1,"days":2,"sessions":3,"library":4},"library":{"total":600,"idled":90},"total":2,"items":[{"appid":7,"name":"X","seconds":7200,"own":0},{"day":"2026-12-29","name":"X, Y","seconds":60}]}"""))
        assertTrue(p.on && !p.watch && !p.busy); assertEquals(listOf(1, 2, 3, 4), DiaryAsk.SHOWS.map(p::count)); assertEquals(0L, p.before); assertEquals(9L, p.playing[0].start); assertEquals(600 to 90, p.libraryTotal to p.libraryIdled)
        assertEquals(0, p.items[0].own); assertEquals(-1, p.items[1].own); assertEquals(2, p.items.map { it.id }.distinct().size)
        val none = DiaryPage(JSONObject("{}")); assertTrue(none.busy && none.watch && !none.on && none.items.isEmpty()); assertEquals(-1L, none.before); assertFalse(DiaryPage(JSONObject("""{"failed":true}""")).busy)
        assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).diary)
    }

    /** v3.3.8: the screenshots of the PC. The number of a game that is not from Steam does not fit into a number of the phone. */
    @Test fun theScreenshots() {
        assertEquals(mapOf("show" to "open", "q" to "a b", "offset" to "50", "limit" to "9"), ShotAsk(ShotAsk.OPEN, " a b ").query(50, 9))
        val p = ShotPage(JSONObject("""{"on":true,"loaded":true,"pics":true,"error":"boom","games":2,"open":1,"copied":2,"shots":9,"saved":8,"size":70,"last":{"at":5,"done":1,"size":7,"bad":2},"total":1,"items":[{"game":"13900000000000000001","name":"X","last":9,"n":4,"saved":3,"kept":1,"size":2048}]}"""))
        assertEquals("failed", p.error); assertTrue(p.on && p.pics && !p.busy); assertEquals(2, p.last.bad); assertEquals("13900000000000000001", p.items[0].game); assertEquals(1, p.items[0].kept)
        val none = ShotPage(JSONObject("{}")); assertTrue(none.busy && none.items.isEmpty() && !none.on && !none.pics); assertFalse(ShotPage(JSONObject("""{"error":"nosteam"}""")).busy)
        val a = ShotAlbum(JSONObject("""{"pics":true,"total":3,"offset":1,"items":[{"at":9,"size":5,"w":1920,"h":1080,"saved":true,"pic":"AA"},{"at":8}]}"""))
        assertEquals(3, a.total); assertTrue(a.items[0].saved && !a.items[1].saved); assertEquals("", a.items[1].pic); assertTrue(ShotAlbum(JSONObject("{}")).items.isEmpty())
        assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).shots)
    }

    /** v3.3.4: the savegame backups of the PC. */
    @Test fun theSavegames() {
        assertEquals(mapOf("show" to "auto", "q" to "a b", "offset" to "50", "limit" to "9"), SaveAsk(SaveAsk.AUTO, " a b ").query(50, 9))
        val p = SavePage(JSONObject("""{"on":true,"loaded":true,"error":"boom","games":2,"auto":1,"hand":2,"last":{"at":5,"done":1,"same":3,"size":7,"bad":2},"total":1,"items":[{"appid":7,"name":"X","last":9,"n":60,"auto":1,"size":2048,"copies":[{"at":9,"tag":"auto","files":2,"size":2000},{"at":4,"tag":"before-restore"},{"at":3,"tag":"new kind"}]}]}"""))
        assertEquals("failed", p.error); assertTrue(p.on && p.watch && !p.busy); assertEquals(3, p.last.same); assertEquals(2, p.last.bad)
        assertEquals(listOf("sv_tag_auto", "sv_tag_before", "sv_tag_manual"), p.items[0].copies.map { it.tag }); assertEquals(60, p.items[0].count)
        val none = SavePage(JSONObject("{}")); assertTrue(none.busy && none.items.isEmpty() && !none.on); assertFalse(SavePage(JSONObject("""{"error":"nosteam"}""")).busy)
        assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).saves)
        assertEquals(listOf("0 B", "1023 B", "1 KB"), listOf(-5L, 1023L, 1024L).map(::sizeText)); assertTrue(Regex("1[.,]5 MB").matches(sizeText(1_572_864)))
    }

    /** v3.3.3: the wishlist and what a game may cost. */
    @Test fun theWishlist() {
        assertEquals(mapOf("show" to "fits", "q" to "a b", "offset" to "50", "limit" to "9"), WishAsk(WishAsk.FITS, " a b ").query(50, 9))
        val p = WishPage(JSONObject("""{"at":5,"error":"boom","games":3,"fits":1,"total":1,"items":[{"appid":7,"name":"X","price":499,"text":"4,99€","currency":"EUR","lowest":399,"low_kind":"ever","why":"wish","most":500,"most_in":"EUR","wish_low":true}]}"""))
        assertEquals("net", p.error); assertEquals("EUR", p.currency); assertEquals(3, p.games)
        val r = p.items[0]; assertEquals(Wish(500, "EUR", 0, true), r.wish); assertTrue(r.lowEver && !r.free && !r.wish.empty)
        assertEquals(mapOf("appid" to 7, "most" to 500L, "cut" to 0, "low" to true, "mute" to false), r.wish.body(7)); assertTrue(Wish().empty)
        assertEquals(listOf(999L, 999L, 1000L, 50L, 0L, 950L, 1_000_000L), listOf("9,99", " 9.99 ", "10", ",5", "", "9,5", "10000").map(Wish::cents))
        assertTrue(listOf("x", ".", "-1", "1,234", "1.2.3", "10000,01").all { Wish.cents(it) == null })
        assertEquals(listOf(0, 50, null, null, null), listOf("", "50", "101", "-1", "x").map(Wish::percent))
        assertTrue(WishPage(JSONObject("{}")).items.isEmpty()); assertFalse(Me(JSONObject("""{"id":"a","role":"admin"}""")).wishes)
    }

    /** v4.0.1: what the list is for, what it brings, and the way to the next Steam level. An older PC says nothing of it. */
    @Test fun whatMissingCardsBring() {
        val p = BuyList(JSONObject("""{"goal":"set","order":"cheap","items":[{"key":"10","xp":100}],"gain":{"sets":3,"xp":300,"cost":60,"open":1,"short":2,"made":1,"made_xp":100,"cards":4,"games":2,"full":1,"full_xp":100},
            "steam":{"level":57,"xp":17340,"next":58,"left":1460,"badges":15,"cost":null,"reaches":58}}"""))
        assertEquals(listOf("set", "cheap"), listOf(p.goal, p.order)); assertEquals(100, p.items[0].xp)
        assertEquals(BuyGain(3, 300, 60, 1, 2, 1, 100, 4, 2, 1, 100), p.gain); assertEquals(BuySteam(57, 17340, 58, 1460, 15, null, 58), p.steam)
        val old = BuyList(JSONObject("{}")); assertEquals("", old.goal); assertNull(old.gain); assertNull(old.steam)
    }

    /** v3.2.7: missing cards. Unknown is not zero, and only Steam's own page for several items is ever opened. */
    @Test fun missingCards() {
        val p = BuyList(JSONObject("""{"job":"","error":"boom","at":5,"sets":2,"suggest":{"sets":1,"pieces":null,"cost":null},"rows":2,
            "items":[{"key":"10","appid":10,"name":"A","level":0,"target":5,"have":5,"total":10,"hours":1.5,"need":45,"cost":230,"nowhere":0,"current":true,"opened":0,"take":true},{"key":"20f","need":null,"cost":null}]}"""))
        assertEquals("unknown", p.error); assertEquals("EUR", p.currency); assertFalse(p.busy); assertEquals(BuySum(1, null, null), p.suggest)
        assertEquals(listOf(45, null), p.items.map { it.need }); assertEquals(listOf(230, null), p.items.map { it.cents }); assertNull(p.items[1].hours); assertNull(p.set)
        val none = BuyList(JSONObject("{}")); assertTrue(none.items.isEmpty() && none.cards.isEmpty() && none.error.isEmpty() && none.library)
        val good = BuyBasket.STEAM + "appid=753&items%5B%5D=10-A&qty%5B%5D=5"
        val b = BuyBasket(JSONObject("""{"ready":true,"currency":"USD","pages":[{"url":"$good","pieces":5,"cost":50,"keys":["10","20"]},{"url":"https://evil.example/?x=https://steamcommunity.com/market/multibuy?","pieces":9,"cost":9,"keys":["30"]},
            {"url":"$good","pieces":2,"cost":7,"keys":["20"]}]}"""))
        assertEquals(listOf(good, good), b.pages.map { it.url }); assertEquals(listOf(7, 57, 2), listOf(b.pieces, b.cents, b.sets)); assertEquals("USD", b.currency)
        assertEquals(listOf(listOf("10"), listOf("20"), emptyList()), List(3) { b.through(it) }) // 20 goes on over the second page
        assertEquals(listOf("10", "20f"), BuyBasket(JSONObject("""{"ready":false,"missing":["10","20f"],"pages":[]}""")).missing)
    }

    /** v3.9.8: the PC reads the prices of every set by itself; an older one says nothing about it. */
    @Test fun roundOfAllPrices() {
        val p = BuyList(JSONObject("""{"round":{"state":"wait","why":"limit","done":120,"total":507,"failed":3,"left":300,"until":99},"items":[{"key":"10","cost":5,"at":7,"failed":true}]}"""))
        assertEquals(BuyRound("wait", "limit", 120, 507, 3, 300, 99), p.round); assertTrue(p.round.alive); assertEquals(384, p.round.open)
        assertEquals(7L, p.items[0].at); assertTrue(p.items[0].failed)
        val old = BuyList(JSONObject("""{"items":[{"key":"10"}]}""")); assertEquals("", old.round.state); assertFalse(old.round.alive); assertEquals(0, old.round.open); assertEquals(0L, old.items[0].at)
        for (s in listOf("off", "never", "held", "rest", "done")) assertFalse(s, BuyList(JSONObject("""{"round":{"state":"$s"}}""")).round.alive)
    }

    /** v3.3.2: a tick may only go when the whole list says that its set is gone. */
    @Test fun ticksOfCompleteSets() {
        fun list(more: String) = BuyList(JSONObject("""{"at":5,"rows":2,"items":[{"key":"10"},{"key":"20f"}]$more}"""))
        val p = list(""); assertEquals(listOf("10", "20f"), p.whole("", p.items)); assertEquals(listOf("10", "20f"), p.whole(" ", p.items))
        assertNull(p.whole("a", p.items)); assertNull(p.whole("", p.items.take(1)))
        for (more in listOf(""","job":"load"""", ""","error":"offline"""", ""","at":0""", ""","rows":3""")) assertNull(more, list(more).let { it.whole("", it.items) })
        assertEquals(emptyList<String>(), BuyList(JSONObject("""{"at":5}""")).whole("", emptyList()))
    }

    /** v3.2.1: what the page asks for, and what a PC may send. */
    @Test fun friendsAndTheirHours() {
        assertEquals(mapOf("offset" to "0", "limit" to "50", "open" to "1"), FriendAsk().query(0, 50, true))
        assertEquals(
            mapOf("view" to "together", "by" to "recent", "played" to "0", "with" to "7", "show" to "ahead", "q" to "a b", "offset" to "50", "limit" to "50"),
            FriendAsk("together", "recent", false, "7", "ahead", " a b ").query(50, 50, false),
        )
        val p = FriendPage(JSONObject("""{"view":"friends","by":"total","reading":{"running":false,"error":"boom","at":5,"open":1,"closed":1},"total":2,"me":null,
            "items":[{"id":"76561190000000001","name":"A","state":"ok","place":1,"minutes":90,"ahead":-30},{"id":"x/../y","name":"B","state":"odd"}]}"""))
        assertEquals("unknown", p.reading.error); assertNull(p.me); assertNull(p.friend); assertEquals("error", p.people[1].state)
        assertEquals(listOf("https://steamcommunity.com/profiles/76561190000000001", null), p.people.map { it.profile })
        val none = FriendPage(JSONObject("{}")); assertTrue(none.people.isEmpty() && none.games.isEmpty() && !none.reading.running)
        fun put(old: List<Int>, got: List<Int>, at: Int, total: Int = 99) = joined(old, got, at, total) { it }
        assertEquals(listOf(1, 2, 3, 4), put(listOf(1, 2), listOf(3, 4), 2)); assertEquals(listOf(2, 1, 3), put(listOf(1, 2, 3), listOf(2, 1), 0))
        assertEquals(listOf(1, 2, 3), put(listOf(1, 2), listOf(2, 3), 2)); assertEquals(listOf(5), put(listOf(1, 2, 3), listOf(5), 0, 1))
    }

    /** v2.7.7: the personnel file of the PC. */
    @Test fun yearInReview() {
        val r = YearReview(JSONObject("""{"year":2026,"years":[2026,2025],"options":{"steam":true,"animate":false,"compare":false},"since":"2026-12-14","until":"2026-12-20",
            "seconds":18000,"clock":14400,"factor":1.25,"games":2,"most":2,"longest":14400,"days":{"2026-12-14":10800,"2026-12-15":7200,"2026-02-30":5},
            "best_day":{"day":"2026-12-14","seconds":10800},"hours":[3600],"top":[{"appid":0,"name":"","seconds":5}],"unlocked":0,"free":3,"unlock_day":null,
            "replay":{"state":"loading","page":"https://evil.example/replay/2026"}}"""))
        assertEquals(Day(2026, 12, 14), r.since); assertEquals(2, r.days.size)
        assertEquals(listOf(1f, 0f, null, null), listOf(14, 20, 21, 13).map { r.share(Day(2026, 12, it)) })
        assertTrue(r.unknown(Day(2026, 12, 13)) && !r.unknown(Day(2026, 12, 21)))
        assertEquals(24, r.hours.size); assertEquals(List(12) { 0L }, r.unlockMonths); assertNull(r.unlockDay)
        assertTrue(r.asking && r.humor && !r.moves); assertNull(r.replay!!.page); assertEquals(Sheet.Replay, r.sheets.last())
        fun YearReview.said() = letter({ key, args -> "$key ${args.joinToString()}".trim() }, { "${it / 3600}" }, { "$it" }, { "${it.day}." })
        assertEquals(listOf("rv_l_start 14., 20.", "rv_l_hours 5, 4", "rv_l_most 2", "rv_l_long 4", "rv_l_free 3", "rv_l_end"), r.said())
        val none = YearReview(JSONObject("{}"))
        assertEquals(listOf("rv_note_none"), none.said()); assertTrue(none.empty && !none.asking && none.sheets.last() == Sheet.Letter)
        assertNull(YearReview(JSONObject("""{"since":null,"longest":null,"best_day":null,"replay":null}""")).since)
        for (bad in listOf("", "2026-1-1", "2026-13-01", "2025-02-29", "x")) assertNull(bad, Day.of(bad))
        assertEquals(29, Day.length(2028, 2)); assertEquals("Jan", Day.months(java.util.Locale.ENGLISH).first())
        // the phone's own time zone must not move a day
        val zone = java.util.TimeZone.getDefault()
        try { for (id in listOf("Pacific/Kiritimati", "Pacific/Pago_Pago")) { java.util.TimeZone.setDefault(java.util.TimeZone.getTimeZone(id)); assertEquals("12/14/26", Day(2026, 12, 14).text(java.util.Locale.US)) } }
        finally { java.util.TimeZone.setDefault(zone) }
    }

    // v2.8.6
    @Test fun `the tripwire says how much is missing and what helps`() {
        val w = JSONObject("""{"state":"bad","missing":211,"cases":[
            {"appid":1,"running":false,"can_fix":true,"next":"auto","tries":0,"why":"outage","outage":[1798273860,1798274000]},
            {"appid":2,"running":true,"can_fix":true,"next":"auto","tries":0,"why":"one","outage":null},
            {"appid":3,"running":true,"can_fix":true,"next":"you","tries":0},{"appid":4,"running":true,"can_fix":true,"next":"you","tries":1},
            {"appid":5,"running":true,"can_fix":true,"next":"gave_up","tries":2},{"appid":6,"can_fix":false,"why":"ahead"}]}""")
        val cases = w.list("cases")
        assertEquals("Bei Steam fehlen 3 h 31 min", tripwire(w))
        assertEquals(t("d_tw_bad"), tripwire(JSONObject("""{"state":"bad"}""")))   // a PC before v2.8.6
        assertEquals(listOf("tw_help_ended", "tw_help_auto", "tw_help_you", "tw_help_tried", "tw_help_gave_up", ""), cases.map(::tripwireHelp))
        assertTrue(tripwireWhy(cases[0]).startsWith("Das Internet war von"))
        assertEquals(t("tw_why_one"), tripwireWhy(cases[1]))
    }
}
