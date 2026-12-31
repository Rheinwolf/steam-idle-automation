package io.github.rheinwolf.steamidle.remote

import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.Live
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.RelayWay
import io.github.rheinwolf.steamidle.remote.core.Tunnel
import kotlinx.coroutines.async
import kotlinx.coroutines.currentCoroutineContext
import kotlinx.coroutines.delay
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import org.json.JSONArray
import org.json.JSONObject
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Assume.assumeNotNull
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import java.io.File

/** Live pages (v3.7.1). The pretend PCs are the ones of [PcTest]. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35])
class LiveTest {
    @Before fun fresh() = Api.use(Prefs()).also { Api.forgetWays(); Api.forgetAnswers() }
    @After fun back() = fresh()

    @Test fun changesComeTogether() {
        val all = JSONArray(File("../../../tests/fixtures/shared/live_vectors.json").readText())
        for (i in 0 until all.length()) {
            val v = all.getJSONObject(i)
            val got = Live.put(v.getJSONObject("have"), v.getJSONObject("answer")); val want = v.getJSONObject("want")
            assertEquals(v.getString("name"), want.keys().asSequence().toSet(), got.keys().asSequence().toSet())
            want.keys().forEach { assertEquals(v.getString("name"), want.get(it).toString(), got.get(it).toString()) }
        }
    }

    @Test fun choice() {
        assertEquals("on", Prefs().realtime); assertEquals("home", Prefs.of(Prefs(realtime = "home").json()).realtime); assertEquals("on", Prefs.of(JSONObject().put("realtime", "x")).realtime)
        assertEquals("off", Prefs().with("app_live", "off")?.realtime)
    }

    @Test fun withoutAPcThatWaits() = runBlocking {
        val pulse = Pulse()
        val from = System.nanoTime()
        assertEquals(1, pulse.next { 1 })
        pulse.rest(50)
        assertFalse(pulse.follows)
        assertTrue(System.nanoTime() - from < 800_000_000) // the old rhythm, not the one of a live page
    }

    private suspend fun home(env: String): Pc {
        val at = System.getenv(env)
        assumeNotNull(at)
        val pc = Pc("p", at.substringBefore(':'), at.substringAfter(':').toInt(), "TESTTEST", "PC", secret = "test-pair-secret")
        return if (env == "SIA_FAKE_PC") pc.copy(secret = "") else pc.copy(fp = Api.probe(pc.host, pc.port))
    }

    /** A change on the PC is on the page long before the PC would have ended the question. */
    private suspend fun follows(a: Api, change: Api) = withTimeout(40_000) {
        val pulse = Pulse()
        val was = pulse.next { a.status() }
        assertTrue(pulse.follows)
        val slots = if (was.playtime.slots == 7) 5 else 7
        kotlinx.coroutines.coroutineScope {
            val seen = async {
                var s = was; var asked = 0
                while (s.playtime.slots != slots) { pulse.rest(60_000); s = pulse.next { a.status() }; asked++ }
                s to asked
            }
            delay(1500)
            change.action("set_playtime_slots", mapOf("value" to slots))
            val from = System.nanoTime()
            val (s, asked) = seen.await()
            assertTrue(System.nanoTime() - from < 6_000_000_000)
            assertTrue("$asked questions", asked <= 8)
            assertEquals(was.host, s.host); assertEquals(was.playtime.total, s.playtime.total) // what did not change is still there
        }
    }

    @Test fun atHome() = runBlocking { Api(home("SIA_FAKE_PC")).let { follows(it, it) } }

    @Test fun onTheRoad() = runBlocking {
        val home = home("SIA_FAKE_PC_ROAD"); val way = Api(home).road()!!
        val gone = home.copy(port = 1, relay = way); val far = Api(gone)
        assertNull(Tunnel.ready(way))
        follows(far, Api(home))
        val line = Tunnel.ready(way)
        assertNotNull(line)
        far.action("set_playtime_slots", mapOf("value" to 6)) // goes over the open line too
        assertEquals(line, Tunnel.ready(way))
        // the line breaks: nobody notices
        line!!.close()
        val pulse = Pulse()
        assertEquals(6, pulse.next { far.status() }.playtime.slots)
        assertTrue(pulse.follows)
        // not through the mailbox: as before v3.7.1
        Api.forgetWays()
        Live.mode = "home"
        val old = Pulse()
        assertEquals(6, old.next { far.status() }.playtime.slots)
        assertFalse(old.follows); assertNull(Tunnel.ready(way))
    }

    /** A mailbox from before v3.7.1 does not know the open line: the letters go to `/call` as ever, and it is not asked again every time. */
    @Test fun anOlderMailbox() = runBlocking {
        java.net.ServerSocket(0, 5, java.net.InetAddress.getByName("127.0.0.1")).use { box ->
            val knocks = java.util.concurrent.atomic.AtomicInteger()
            kotlin.concurrent.thread(isDaemon = true) {
                runCatching {
                    while (true) box.accept().use { s ->
                        val lines = s.getInputStream().bufferedReader()
                        while (!lines.readLine().isNullOrEmpty()) Unit
                        knocks.incrementAndGet()
                        s.getOutputStream().write("HTTP/1.1 404 Not Found\r\nContent-Length: 0\r\nConnection: close\r\n\r\n".toByteArray())
                    }
                }
            }
            val way = RelayWay("http://127.0.0.1:${box.localPort}", "A".repeat(43), "B".repeat(43))
            repeat(3) { assertNull(Tunnel.of(way)) }
            assertEquals(1, knocks.get())
            // without the line the PC answers at once, so the page keeps its own rhythm
            val pulse = Pulse()
            repeat(2) { pulse.next { currentCoroutineContext()[Live]!!.through("old box", 0) { assertEquals("0", it["wait"]); JSONObject("""{"rev": "a~1", "part": {"a": 1}, "all": true}""") } } }
            assertFalse(pulse.follows)
        }
    }
}
