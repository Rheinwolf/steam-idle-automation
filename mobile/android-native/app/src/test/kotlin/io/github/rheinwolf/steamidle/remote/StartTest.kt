package io.github.rheinwolf.steamidle.remote

import io.github.rheinwolf.steamidle.remote.core.Pc
import kotlinx.coroutines.Dispatchers
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config

@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35])
class StartTest {
    @get:Rule val temp = TemporaryFolder()

    /** Found on the emulator: when the storage answered at once, the paired PC opened before the app was put together, and it crashed. */
    @Test fun pairedPcOpensEvenWhenTheStorageIsQuick() {
        val safe = store(temp.root).apply { change { listOf(Pc("a", "127.0.0.1", 1, "TESTTEST")) } }
        var arrived = false // the last step of the start
        val m = AppModel(safe, object : Phone { override fun sync() { arrived = true } }, Dispatchers.Unconfined)
        assertTrue(m.loaded)
        assertEquals("a", m.openId)
        assertTrue("the start broke off", arrived)
    }
}
