package io.github.rheinwolf.steamidle.remote

import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.PairTarget
import io.github.rheinwolf.steamidle.remote.core.Texts
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.async
import kotlinx.coroutines.runBlocking
import io.github.rheinwolf.steamidle.remote.ui.lasted
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Assume.assumeNotNull
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.annotation.Config
import java.net.InetAddress
import java.net.ServerSocket
import java.util.Locale
import kotlin.concurrent.thread

/** What people do to an app: tap twice, and lose the network halfway. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35], application = android.app.Application::class)
class BreakTest {
    @get:Rule val temp = TemporaryFolder()
    @Before fun words() = Texts.load(RuntimeEnvironment.getApplication(), Locale.GERMAN)

    /** Two taps on "Connect" before the button has turned grey: one PC, one phone, no message about an error. */
    @Test fun twoTapsPairOnce() = runBlocking {
        val at = System.getenv("SIA_FAKE_PC_TLS"); assumeNotNull(at)
        val host = at.substringBefore(':'); val port = at.substringAfter(':').toInt()
        val target = PairTarget(host, port, "TESTTEST", https = true, fp = Api.probe(host, port), secret = "test-pair-secret")
        val m = AppModel(store(temp.root), disk = Dispatchers.Unconfined)
        val both = listOf(async { m.pair(target) }, async { m.pair(target) }).map { it.await() }
        assertEquals(listOf(true, false), both)
        assertEquals(1, m.pcs.size)
        assertEquals("", m.pairError)
        assertFalse(m.pairing)
    }

    /** A PC that takes the call and then says nothing: the wait ends, and the app says so. */
    @Test fun aSilentPcDoesNotHoldTheAppForever() = runBlocking {
        ServerSocket(0, 5, InetAddress.getByName("127.0.0.1")).use { mute ->
            thread(isDaemon = true) { runCatching { while (true) mute.accept() } }
            val m = AppModel(store(temp.root), disk = Dispatchers.Unconfined); val from = System.nanoTime()
            assertFalse(m.pair(PairTarget("127.0.0.1", mute.localPort, "ABCDEFGH", https = true, fp = "ab".repeat(32))))
            val seconds = (System.nanoTime() - from) / 1_000_000_000
            println("silent PC: $seconds s, \"${m.pairError}\"")
            assertTrue("$seconds s", seconds < 30)
            assertTrue(m.pairError.isNotEmpty())
            assertFalse(m.pairing)
        }
    }

    @Test fun aTimeKeepsItsOrderInArabic() {
        assertEquals("2 h 5 min", lasted(7500))
        Texts.load(RuntimeEnvironment.getApplication(), Locale.forLanguageTag("ar"))
        assertEquals("\u2066" + "2 h 5 min" + "\u2069", lasted(7500))
    }
}
