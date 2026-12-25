package io.github.rheinwolf.steamidle.remote

import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.ApiError
import io.github.rheinwolf.steamidle.remote.core.GameList
import io.github.rheinwolf.steamidle.remote.core.Offline
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Refused
import io.github.rheinwolf.steamidle.remote.core.RelayError
import io.github.rheinwolf.steamidle.remote.core.RelayWay
import io.github.rheinwolf.steamidle.remote.core.RoadError
import io.github.rheinwolf.steamidle.remote.core.RoadLine
import io.github.rheinwolf.steamidle.remote.core.Term
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.WrongCert
import io.github.rheinwolf.steamidle.remote.core.WrongCode
import io.github.rheinwolf.steamidle.remote.core.LogTerminal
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
import java.util.Collections
import java.util.Locale

/**
 * Against the REAL server of the PC program, in three versions:
 *   python mobile/tool/fake_pc.py --port 18765 --signed-in &                 SIA_FAKE_PC=127.0.0.1:18765
 *   python mobile/tool/fake_pc.py --port 18766 --tls &                       SIA_FAKE_PC_TLS=127.0.0.1:18766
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
        a.action("set_playtime_slots", mapOf("value" to 6))
        assertEquals(6, a.status().playtime.slots)
        refuses<Refused> { a.action("achievements_start") }
        refuses<WrongCode> { Api(pc("SIA_FAKE_PC").copy(token = "WRONGCOD")).status() }
        refuses<Offline> { Api(Pc("x", "127.0.0.1", 1)).status() }
        Unit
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
        term.load(40, 0, { emptyList() }, { "$it" }) { n, after -> a.log(n, after) }
        assertEquals(Term.Live, term.phase)
        assertTrue(term.printed > 0)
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
        assertTrue(Api(old, onPin = { stored = it }).status().host.isNotEmpty())
        assertEquals(real.fp, stored)
        refuses<WrongCert> { Api(old.copy(secret = "wrong-secret")).status() }
        refuses<WrongCert> { Api(old.copy(secret = "")).status() }
        Unit
    }

    @Test fun learnedAtHomeUsedOnTheRoad() = runBlocking {
        val home = sealed("SIA_FAKE_PC_ROAD"); val way = Api(home).road()!!
        assertTrue(Api(home.copy(relay = way)).status().host.isNotEmpty())
        assertEquals(false, Api.wayOf(home.copy(relay = way)))
        Api.forgetWays()
        val gone = home.copy(port = 1, relay = way); val far = Api(gone) // nobody answers at the home address
        assertTrue(far.status().playtime.total > 0)
        assertEquals(true, Api.wayOf(gone))
        assertEquals("Portal 2", far.games(GameList.Playtime, "all", "portal").second.single().name)
        far.action("set_playtime_slots", mapOf("value" to 7))
        assertEquals(7, far.status().playtime.slots)
        assertEquals(403, refuses<Refused> { far.log(5) }.code) // held back on the PC
        assertTrue(far.timedPing().second)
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

    /** Opens the line, asks for a test message and waits for it. */
    private fun rings(pc: Pc, asker: Pc) = runBlocking {
        val store = store(folder.newFolder()).apply { change { listOf(pc) } }
        val got = Collections.synchronizedList(ArrayList<String>())
        val line = Line(store, News(store) { _, _, body, _ -> got += body }, pc.id)
        val job = launch(Dispatchers.IO) { line.run() }
        try {
            withTimeout(15_000) { while (store.watch(pc.id).lastSeq < 0) delay(20) }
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
