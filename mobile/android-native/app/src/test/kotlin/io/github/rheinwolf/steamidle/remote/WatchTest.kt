package io.github.rheinwolf.steamidle.remote

import android.app.Application
import android.app.NotificationManager
import android.content.Intent
import io.github.rheinwolf.steamidle.remote.core.Demo
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.Watch
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.watch.Desk
import io.github.rheinwolf.steamidle.remote.watch.Line
import io.github.rheinwolf.steamidle.remote.watch.News
import io.github.rheinwolf.steamidle.remote.watch.Notes
import io.github.rheinwolf.steamidle.remote.watch.Watching
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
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

/** What goes on outside the app: the line, its note, and whom they are about (v2.9.9). */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35], application = Application::class)
class WatchTest {
    @get:Rule val temp = TemporaryFolder()
    private val app get() = RuntimeEnvironment.getApplication()
    private val scope = CoroutineScope(SupervisorJob() + Dispatchers.IO)
    private val real = Pc("real", "127.0.0.1", 1, name = "REAL-PC")
    private val demo get() = Demo.pc().copy(notify = true)

    @Before fun texts() = Texts.load(app)
    @After fun end() = scope.cancel()

    private fun wait(until: () -> Boolean) { for (i in 0 until 300) { ShadowLooper.idleMainLooper(); if (until()) return; Thread.sleep(20) }; assertTrue(until()) }
    private fun Store.ids() = inView().filter { it.watched }.map { it.id }

    @Test fun theDemoAndTheRealPcsStayApart() {
        val s = store(temp.root); s.change { listOf(real, demo) }
        assertEquals(listOf("real"), s.ids()) // a demo left behind says nothing any more
        assertTrue(s.demo(true)); assertFalse(s.demo(true))
        assertEquals(listOf(Demo.ID), s.ids())
        s.update(Demo.ID) { it.copy(notify = false) }
        assertTrue(s.ids().isEmpty()); assertFalse(Watching.lineWanted(s))
        assertTrue(s.demo(false))
        assertEquals(listOf("real"), s.ids()); assertTrue(Watching.lineWanted(s))
        s.save(s.prefs().copy(live = false)); assertFalse(Watching.lineWanted(s))
        s.change { listOf(demo) }
        assertEquals(listOf(Demo.ID), s.ids()) // nothing else is there
    }

    /** Hours in the demo are no outage of the real PC. */
    @Test fun theAlarmStartsAfreshAfterTheDemo() {
        val s = store(temp.root); s.change { listOf(real, demo) }
        s.save("real", Watch(3, 1000)); s.demo(true, now = 2000)
        assertFalse(s.demoForgotten(now = 3_600_000)); assertTrue(s.demoForgotten(now = 3_700_000))
        s.demo(false, now = 9_000_000)
        assertEquals(Watch(3, 9_000_000), s.watch("real")); assertFalse(s.demoForgotten(now = 99_000_000))
        s.save("real", Watch(3, 1000, alerted = true)); s.demo(true); s.demo(false)
        assertEquals(1000L, s.watch("real").lastOkMs)
    }

    @Test fun openingAndLeavingTheDemoSwitchesWhatIsWatched() {
        val s = store(temp.root); s.change { listOf(real) }
        val seen = ArrayList<List<String>>()
        val m = AppModel(s, object : Phone { override fun sync() { seen += s.ids() } }, Dispatchers.Unconfined)
        wait { m.openId == "real" && seen.isNotEmpty() }
        assertEquals(listOf("real"), seen.last())
        m.openDemo(); wait { m.demo && seen.last().isEmpty() }
        m.edit { it.copy(notify = true) }; wait { seen.last() == listOf(Demo.ID) }
        m.open("real"); wait { seen.last() == listOf("real") }
        m.openDemo(); wait { seen.last() == listOf(Demo.ID) }
        m.close(); wait { seen.last() == listOf("real") }
        m.openDemo(); wait { seen.last() == listOf(Demo.ID) }
        m.forget(Demo.ID); wait { seen.last() == listOf("real") }
        assertTrue(seen.none { it.size > 1 })
    }

    @Test fun theLiveProgressGoesAtOnceAndStaysAway() {
        val s = store(temp.root); s.change { listOf(demo) }; s.demo(true)
        var lines = emptyList<Line>()
        fun desk() = Desk(s, News(s) { _, _, _, _ -> }, scope) { lines = it }.apply { sync() }
        fun title(progress: Boolean = s.prefs().liveUpdate) = Notes.line(app, lines, progress).extras.getCharSequence("android.title").toString()
        val desk = desk()
        wait { lines.singleOrNull()?.status?.playtime?.running == true }
        assertTrue(title().startsWith(t("ios_demo_pc")))
        assertEquals(t("push_line"), title(progress = false)) // even before the line has heard of it
        Thread.sleep(500) // now the PC holds the question for minutes
        s.save(s.prefs().copy(liveUpdate = false)); desk.sync()
        wait { lines.single().status == null }
        // notifications off and on again
        s.update(Demo.ID) { it.copy(notify = false) }; desk.sync(); assertTrue(lines.isEmpty())
        s.update(Demo.ID) { it.copy(notify = true) }; desk.sync()
        wait { lines.singleOrNull()?.ok == true }; Thread.sleep(500)
        assertNull(lines.single().status); assertEquals(t("push_line"), title())
        // and back
        s.save(s.prefs().copy(liveUpdate = true)); desk.sync()
        wait { lines.single().status != null }
    }
}
