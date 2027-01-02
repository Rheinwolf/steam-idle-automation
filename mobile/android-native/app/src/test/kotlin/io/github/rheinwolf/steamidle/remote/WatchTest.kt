package io.github.rheinwolf.steamidle.remote

import android.app.Application
import android.app.NotificationManager
import android.content.Intent
import io.github.rheinwolf.steamidle.remote.core.Demo
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Status
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.Watch
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.watch.Command
import io.github.rheinwolf.steamidle.remote.watch.Desk
import io.github.rheinwolf.steamidle.remote.watch.Line
import io.github.rheinwolf.steamidle.remote.watch.LineService
import io.github.rheinwolf.steamidle.remote.watch.News
import io.github.rheinwolf.steamidle.remote.watch.Notes
import io.github.rheinwolf.steamidle.remote.watch.Shortcuts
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
import org.robolectric.Robolectric
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.Shadows.shadowOf
import org.robolectric.annotation.Config
import org.robolectric.shadows.ShadowLooper
import org.json.JSONObject
import androidx.core.content.pm.ShortcutManagerCompat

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
    /** All tests share one demo: another class may have stopped everything there, and what is stopped here must run for the next one. */
    @Before fun running() { kotlinx.coroutines.runBlocking { Demo.one.answer("POST", "action", body = JSONObject().put("action", "playtime_start")) } }
    @After fun end() { scope.cancel(); Store.pretend(null); running() }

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

    /** Stopped between its start and its note, the line would take the whole app down with it (v3.9.9). */
    @Test fun aLineThatIsStillStartingIsNotStopped() {
        val s = store(temp.root); Store.pretend(s); val phone = shadowOf(app)
        if (!androidx.work.WorkManager.isInitialized()) androidx.work.WorkManager.initialize(app, androidx.work.Configuration.Builder().setExecutor { }.build())
        s.change { listOf(real.copy(notify = true)) }
        Watching.sync(app); val start = phone.nextStartedService
        assertEquals(LineService::class.java.name, start.component?.className)
        s.change { emptyList() }; Watching.sync(app) // its note is not up yet
        assertNull(phone.nextStoppedService)
        val early = Robolectric.buildService(LineService::class.java, start).create().startCommand(0, 1)
        wait { shadowOf(early.get()).isStoppedBySelf } // it finds out by itself
        early.destroy(); assertFalse(LineService.running)

        s.change { listOf(real.copy(notify = true)) }
        val line = Robolectric.buildService(LineService::class.java, start).create()
        assertTrue(LineService.running); assertFalse(shadowOf(line.get()).isStoppedBySelf)
        s.change { emptyList() }; Watching.sync(app) // the note is up: now it may go at once
        assertTrue(shadowOf(line.get()).isStoppedBySelf)
        line.destroy(); assertFalse(LineService.running)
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
        fun title(progress: Boolean = s.prefs().liveUpdate) = Notes.line(app, lines, s.prefs().copy(liveUpdate = progress)).extras.getCharSequence("android.title").toString()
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

    private fun status(play: Boolean, ach: Boolean, free: Boolean, paused: String = "") = Status(JSONObject("""{"playtime":{"running":$play,"paused":"$paused","active":2,"done":3,"total":9,"progress":0.5,"eta":"12 h"},
        "achievements":{"running":$ach,"unlocked":4,"total":8},"free":{"running":$free,"claimed":1,"waiting":3},
        "active":[{"appid":10,"name":"Late","mode":"playtime","state":"running","hours":1,"target_hours":5},{"appid":20,"name":"Soon","mode":"playtime","state":"running","hours":4.5,"target_hours":5},
        {"appid":30,"name":"Done","mode":"playtime","state":"running","hours":6,"target_hours":5}]}"""))

    /** The same choices as on the lock screen of the iPhone (v3.1.4). */
    @Test fun whatTheLiveProgressIsAbout() {
        val p = Prefs()
        assertEquals("playtime", Notes.part(status(true, true, true), p))
        assertEquals("achievements", Notes.part(status(true, true, true), p.copy(livePlaytime = false)))
        assertNull(Notes.part(status(false, false, true), p)) // free packages only when wished
        assertEquals("free", Notes.part(status(false, false, true), p.copy(liveFree = true)))
        assertNull(Notes.part(status(true, true, true), p.copy(liveUpdate = false))); assertNull(Notes.part(null, p))
        assertEquals("Soon" to 1_000L + 1_800_000, Notes.next(status(true, false, false), 1_000)?.let { it.first.name to it.second })
        assertNull(Notes.next(status(true, false, false, paused = "own_play"), 1_000)) // waiting: the clock would lie
    }

    @Test fun commandsWithoutOpeningTheApp() {
        assertEquals(listOf("playtime_stop", "free_stop"), Command.actions(Command.STOP, status(true, false, true)))
        assertEquals(listOf("playtime_start"), Command.actions(Command.PLAYTIME, status(false, true, false)))
        assertEquals(listOf("free_stop"), Command.actions(Command.FREE, status(false, false, true)))
        assertTrue(Command.actions(Command.STATUS, status(true, true, true)).isEmpty())
        assertEquals(t("lv_nothing"), Command.sentence("PC", status(false, false, false)))
        assertTrue("50" in Command.sentence("PC", status(true, false, false)))
        Shortcuts.offer(app)
        assertTrue(t("in_stop_all") in ShortcutManagerCompat.getDynamicShortcuts(app).map { it.shortLabel.toString() })
    }

    @Test fun aCommandReachesThePc() {
        val s = store(temp.root); Store.pretend(s); s.change { listOf(demo) }; s.demo(true)
        fun say(name: String) = kotlinx.coroutines.runBlocking { Command.run(app, name) }
        try {
            assertTrue(say(Command.STATUS).startsWith(t("ios_demo_pc")))
            assertTrue(say(Command.STOP).startsWith(t("ios_demo_pc")))
            assertEquals(t("lv_nothing"), say(Command.STOP)) // there is nothing left to stop
            s.demo(false); s.change { emptyList() }
            assertEquals(t("in_no_pc"), say(Command.STATUS))
        } finally { Store.pretend(null) }
    }
}
