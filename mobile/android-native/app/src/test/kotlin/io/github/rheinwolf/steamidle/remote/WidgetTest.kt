package io.github.rheinwolf.steamidle.remote

import android.app.Application
import android.appwidget.AppWidgetManager
import android.content.ComponentName
import android.content.Context
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.os.Bundle
import android.view.View
import android.view.ViewGroup
import android.widget.FrameLayout
import android.widget.TextView
import androidx.work.Configuration
import androidx.work.WorkInfo
import androidx.work.WorkManager
import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.Demo
import io.github.rheinwolf.steamidle.remote.core.Glance
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Status
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.WidgetLook
import io.github.rheinwolf.steamidle.remote.core.WidgetPlan
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.ui.portrait
import io.github.rheinwolf.steamidle.remote.watch.Brush
import io.github.rheinwolf.steamidle.remote.watch.Widget
import io.github.rheinwolf.steamidle.remote.watch.Widgets
import kotlinx.coroutines.runBlocking
import org.json.JSONObject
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
import org.robolectric.Shadows.shadowOf
import org.robolectric.annotation.Config
import java.io.File
import java.util.Locale

/** The widget on the home screen (v3.1.0): what it shows, whom it is about, and when it asks. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35], application = Application::class, qualifiers = "w412dp-h915dp-420dpi")
class WidgetTest {
    @get:Rule val temp = TemporaryFolder()
    private val app: Context get() = RuntimeEnvironment.getApplication()
    private val real = Pc("real", "127.0.0.1", 1, name = "REAL-PC")
    private val manager get() = AppWidgetManager.getInstance(app)
    private lateinit var safe: Store

    @Before fun start() {
        Texts.load(app, Locale.GERMAN)
        safe = store(temp.root); Store.pretend(safe)
        if (!WorkManager.isInitialized()) WorkManager.initialize(app, Configuration.Builder().setExecutor { }.build()) // takes the work down, does none of it
    }
    @After fun end() = Store.pretend(null)

    private fun status(running: Boolean = true, progress: Double = 0.73, games: String = GAMES, role: String = "control") = Status(JSONObject("""{"host":"REAL-PC","me":{"role":"$role"},
        "playtime":{"running":$running,"active":3,"slots":32,"done":1100,"total":1510,"progress":$progress,"eta":"1 J 3 M"},
        "achievements":{"running":true,"unlocked":3400,"total":5100,"active":1},"free":{"running":false,"available":true,"claimed":120,"waiting":4},"active":$games}"""))

    private fun view(look: WidgetLook, w: Int, h: Int, g: Glance = Glance(status(), NOON), pc: Pc? = real, busy: String? = null, on: Context = app): View {
        val density = on.resources.displayMetrics.density
        val views = runBlocking { Brush(on, 7, look, pc, g, busy).apply { load() }.paint(w, h) }
        return views.apply(on, FrameLayout(on)).apply {
            measure(View.MeasureSpec.makeMeasureSpec((w * density).toInt(), View.MeasureSpec.EXACTLY), View.MeasureSpec.makeMeasureSpec((h * density).toInt(), View.MeasureSpec.EXACTLY))
            layout(0, 0, measuredWidth, measuredHeight)
        }
    }
    private fun all(v: View): List<View> = listOf(v) + if (v is ViewGroup) (0 until v.childCount).flatMap { all(v.getChildAt(it)) } else emptyList()
    private fun View.words() = all(this).filterIsInstance<TextView>().filter { it.isShownIn(this) }.map { it.text.toString() }
    private fun View.isShownIn(root: View): Boolean { var v: View = this; while (true) { if (v.visibility != View.VISIBLE) return false; if (v === root) return true; v = v.parent as? View ?: return true } }
    private fun View.shown(id: Int) = findViewById<View>(id)?.isShownIn(this) == true
    private val offline = Glance.without(Glance(status(), NOON), Glance.OFF, NOON + 9_000_000)
    private val looks = listOf(WidgetLook(), WidgetLook(covers = false), WidgetLook(part = "all"), WidgetLook(part = "achievements"), WidgetLook(part = "free"), WidgetLook(size = 140), WidgetLook(value = "hours", size = 120))

    /** Nothing sticks out at the bottom or lies on top of something else, whatever the size and the language. */
    @Test fun everythingFitsInEverySize() {
        val bad = ArrayList<String>()
        for (language in app.assets.list("strings").orEmpty().map { it.removeSuffix(".tsv") }) {
            Texts.load(app, Locale.forLanguageTag(language))
            for (look in looks) for (g in listOf(Glance(status(), NOON), offline)) for ((w, h) in listOf(110 to 50, 170 to 90, 250 to 60, 160 to 110, 170 to 200, 360 to 110, 360 to 200, 360 to 260, 360 to 420, 180 to 420, 600 to 300)) {
                val v = view(look, w, h, g)
                val box = all(v).first { it is ViewGroup && it !== v } as ViewGroup
                for (x in all(box)) {
                    if (x === box || !x.isShownIn(v) || x.height == 0) continue
                    var y = x.top; var p = x.parent as View; while (p !== v) { y += p.top; p = p.parent as View }
                    if (y < 0 || y + x.height > v.height + 1) bad += "$language ${look.part} ${w}x$h: ${x.resources.getResourceEntryName(x.id.takeIf { it > 0 } ?: R.id.wg_rows)} $y+${x.height}/${v.height}"
                }
                val big = v.findViewById<TextView>(R.id.wg_big)
                if (big.layout.getEllipsisCount(0) > 0) bad += "$language ${look.part} ${w}x$h: the number is cut"
                if (v.shown(R.id.wg_label) && v.findViewById<View>(R.id.wg_label).width < 40 * v.resources.displayMetrics.density) bad += "$language ${look.part} ${w}x$h: no room for the name"
            }
        }
        assertEquals(emptyList<String>(), bad.take(20))
    }

    @Test fun theNumbersAndTheGames() {
        val v = view(WidgetLook(), 360, 420)
        val words = v.words()
        assertTrue("$words", listOf("73 %", "1100 von 1510 fertig", "Portal 2", "80 %", "Hades").all { w -> words.any { it.contains(w) } })
        assertEquals(listOf("Portal 2", "Terraria", "Hades"), all(v).filter { it.id == R.id.wg_name }.map { (it as TextView).text.toString() })
        assertEquals("${t("sec_playtime")} · REAL-PC", v.findViewById<TextView>(R.id.wg_label).text)
        assertEquals(listOf("Hades", "Terraria", "Portal 2"), WidgetLook(order = "far").pick(Glance(status(), 1)).map { it.name })
        assertTrue(view(WidgetLook(value = "left"), 360, 420).words().contains("4,0 h"))
        assertTrue(view(WidgetLook(value = "hours"), 360, 420).words().contains("16,0 / 20,0 h"))
        assertFalse(view(WidgetLook(name = false), 360, 420).words().any { it.contains("REAL-PC") })
        assertTrue(view(WidgetLook(part = "achievements"), 360, 420).words().let { "Celeste" in it && "Portal 2" !in it })
    }

    @Test fun withoutThePcTheOldNumbersStayWithTheirTime() {
        val words = view(WidgetLook(), 360, 200, offline).words()
        assertTrue("$words", t("wg_off") in words && "73 %" in words && words.any { it.startsWith("Stand: ") })
        assertEquals(listOf(t("in_no_pc")), view(WidgetLook(), 360, 200, Glance.none, pc = null).words())
        assertEquals(listOf(t("wg_loading")), view(WidgetLook(), 360, 200, Glance.none).words())
        assertEquals(listOf(t("wg_off")), view(WidgetLook(), 360, 200, Glance.without(null, Glance.OFF, 5)).words())
    }

    @Test fun theButtonOnlyWhereItMayAct() {
        val g = Glance(status(), NOON)
        assertEquals("playtime_stop", Widgets.act("playtime", g)); assertEquals("playtime_start", Widgets.act("all", Glance(status(running = false), 1)))
        assertEquals("achievements_stop", Widgets.act("achievements", g)); assertEquals("free_start", Widgets.act("free", g))
        assertEquals("", Widgets.act("achievements", g.copy(achievements = g.achievements.copy(running = false)))) // the app asks first
        val guest = Glance(status(role = "read"), NOON)
        assertEquals("", Widgets.act("playtime", guest)); assertFalse(view(WidgetLook(), 360, 200, guest).shown(R.id.wg_play))
        assertTrue(view(WidgetLook(), 360, 200).shown(R.id.wg_play)); assertFalse(view(WidgetLook(button = false), 360, 200).shown(R.id.wg_play))
        val busy = view(WidgetLook(), 360, 200, busy = "playtime_stop")
        assertTrue(busy.shown(R.id.wg_wait)); assertFalse(busy.shown(R.id.wg_play)); assertFalse(busy.shown(R.id.wg_look))
    }

    @Test fun theNumbersSurviveOnThePhone() {
        val g = Glance(status(), NOON)
        assertEquals(g.face(), Glance(JSONObject(g.json().toString())).face()); assertEquals(g.games, Glance(JSONObject(g.json().toString())).games)
        val look = WidgetLook("x", "free", false, false, "dark", false, 40, 120, 3, "far", "left", false, false, false, false, false, 180, false, "home")
        assertEquals(look, WidgetLook.of(JSONObject(look.json().toString()))); assertEquals(WidgetLook(), WidgetLook.of(JSONObject("""{"part":"?","every":7,"games":99}""")).copy(games = 8))
        safe.change { listOf(real) }; safe.save("real", g); safe.save("gone", g); safe.save(3, look); safe.save(4, WidgetLook())
        assertNull(safe.glance("gone"))
        safe.renumber(intArrayOf(3), intArrayOf(9)); assertEquals(look, safe.look(9)); assertEquals(WidgetLook(), safe.look(3))
        safe.change { emptyList() }; safe.tidy(listOf(9)); assertNull(safe.glance("real")); assertEquals(look, safe.look(9))
        safe.tidy(emptyList()); assertEquals(WidgetLook(), safe.look(9))
    }

    @Test fun moreRoomMoreGames() {
        fun plan(w: Int, h: Int, look: WidgetLook = WidgetLook(), n: Int = 32) = WidgetPlan.of(w, h, look, n)
        assertEquals(WidgetPlan.Shape.Strip, plan(300, 60).shape); assertEquals(WidgetPlan.Shape.Wide, plan(360, 180).shape); assertEquals(WidgetPlan.Shape.Tall, plan(360, 400).shape)
        assertTrue(plan(360, 400).rows > plan(360, 300).rows); assertEquals(8, plan(360, 900).rows); assertEquals(2, plan(360, 900, n = 2).rows)
        assertEquals(WidgetPlan.Shape.Tall, plan(360, 180, WidgetLook(games = 0)).shape)
    }

    /** Switched off in the settings, nobody asks Steam for a picture. */
    @Test fun withoutPicturesFromSteam() = runBlocking {
        assertTrue(portrait(620).isNotEmpty())
        safe.save(Prefs(covers = false), Prefs()); assertFalse(safe.prefs().covers)
        view(WidgetLook(), 360, 200); assertTrue(portrait(620).isEmpty())
        safe.save(Prefs(), Prefs(covers = false)); view(WidgetLook(), 360, 200); assertTrue(portrait(620).isNotEmpty())
    }

    // ---- with Android around it ----
    private fun place(): Int = shadowOf(manager).createWidget(Widget::class.java, R.layout.widget_tall).also { shadowOf(manager).addBoundWidget(it, manager.installedProviders.firstOrNull() ?: android.appwidget.AppWidgetProviderInfo().apply { provider = ComponentName(app, Widget::class.java) }); manager.updateAppWidgetOptions(it, Bundle().apply { putInt(AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH, 360); putInt(AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT, 420) }) }
    private fun painted(id: Int) = shadowOf(manager).getViewFor(id).words()
    private fun work(name: String) = WorkManager.getInstance(app).getWorkInfosForUniqueWork(name).get().filter { it.state == WorkInfo.State.ENQUEUED }

    @Test fun inTheDemoTheRealPcIsNotThere() = runBlocking {
        safe.change { listOf(real, Demo.pc()) }
        val id = place(); safe.save(id, WidgetLook(pc = "real")); Widgets.refresh(app)
        Widgets.tell(app, "real", status(), NOON); assertTrue(painted(id).any { "REAL-PC" in it })
        safe.demo(true); Widgets.refresh(app)
        assertTrue("${painted(id)}", painted(id).none { "REAL-PC" in it || "Portal 2" in it })
        Widgets.tell(app, "real", status(), NOON + 99_000); assertTrue(painted(id).none { "REAL-PC" in it }) // an answer that was still on its way
        Widgets.pressed(app, id, ""); assertTrue("${painted(id)}", painted(id).any { t("ios_demo_pc") in it })
        safe.demo(false); Widgets.refresh(app)
        assertTrue(painted(id).any { "REAL-PC" in it } && painted(id).none { t("ios_demo_pc") in it })
    }

    @Test fun withoutAWidgetNothingRuns() = runBlocking {
        safe.change { listOf(real) }; Widgets.refresh(app)
        assertTrue(work("widget").isEmpty()); Widgets.tell(app, "real", status()); assertNull(safe.glance("real"))
        val id = place(); Widgets.refresh(app)
        assertEquals(1, work("widget").size); assertEquals(30 * 60_000L, work("widget").single().periodicityInfo!!.repeatIntervalMillis); assertTrue(work("widget").single().constraints.requiresBatteryNotLow())
        safe.save(id, WidgetLook(every = 0)); Widgets.refresh(app); assertTrue(work("widget").isEmpty())
    }

    @Test fun manyAnswersFewPictures() = runBlocking {
        safe.change { listOf(real) }; place(); Widgets.refresh(app)
        Widgets.tell(app, "real", status(), NOON); assertEquals(NOON, safe.glance("real")!!.time)
        Widgets.tell(app, "real", status(progress = 0.74), NOON + 3000); assertEquals(NOON, safe.glance("real")!!.time)
        Widgets.tell(app, "real", status(running = false), NOON + 4000); assertEquals(NOON + 4000, safe.glance("real")!!.time) // stopped: at once
        Widgets.tell(app, "real", status(running = false), NOON + 30_000); assertEquals(NOON + 4000, safe.glance("real")!!.time) // nothing new
        Widgets.tell(app, "real", status(running = false), NOON + 70_000); assertEquals(NOON + 70_000, safe.glance("real")!!.time)
    }

    @Test fun aPcThatIsAwayIsAskedAndSaidSo() = runBlocking {
        safe.change { listOf(real) }; val id = place(); Widgets.refresh(app)
        Widgets.look(app); assertEquals(Glance.OFF, safe.glance("real")!!.trouble); assertEquals(listOf(t("wg_off")), painted(id))
        val tried = safe.glance("real")!!.tried
        Widgets.look(app, tried + 60_000); assertEquals(tried, safe.glance("real")!!.tried) // not again so soon
    }

    /** The real way through the mailbox: SIA_FAKE_PC_ROAD, see CoreTest. */
    @Test fun itAsksAPretendPcAndPressesItsButton() = runBlocking {
        val (host, port) = (System.getenv("SIA_FAKE_PC") ?: return@runBlocking).split(':')
        safe.change { listOf(Pc("real", host, port.toInt(), "TESTTEST")) }; val id = place(); Widgets.refresh(app)
        Widgets.pressed(app, id, ""); val before = safe.glance("real")!!; assertEquals("", before.trouble); assertTrue(before.known)
        val act = Widgets.act("playtime", before); Widgets.pressed(app, id, act)
        assertEquals(!before.playtime.running, safe.glance("real")!!.playtime.running)
        Widgets.pressed(app, id, Widgets.act("playtime", safe.glance("real")!!))
        Api.forgetWays()
    }

    /** SIA_SHOTS=folder: the widget in several sizes, light and dark. */
    @Test fun pictures() {
        val folder = System.getenv("SIA_SHOTS") ?: return
        val g = Glance(status(), NOON)
        val shots = listOf(Triple(WidgetLook(), 360, 200) to g, Triple(WidgetLook(), 170, 200) to g, Triple(WidgetLook(), 360, 70) to g, Triple(WidgetLook(), 360, 400) to g, Triple(WidgetLook(part = "all"), 360, 200) to g,
            Triple(WidgetLook(part = "achievements", value = "hours"), 360, 200) to g, Triple(WidgetLook(clear = 60, covers = false, size = 120), 360, 200) to offline, Triple(WidgetLook(part = "free"), 170, 200) to g)
        val density = app.resources.displayMetrics.density; val gap = (16 * density).toInt()
        val views = listOf("light", "dark").map { scheme -> shots.map { (s, glance) -> view(s.first.copy(scheme = scheme), s.second, s.third, glance) } }
        val preview = android.view.LayoutInflater.from(app).inflate(R.layout.widget_preview, null).apply { measure(View.MeasureSpec.makeMeasureSpec((360 * density).toInt(), View.MeasureSpec.EXACTLY), View.MeasureSpec.makeMeasureSpec((180 * density).toInt(), View.MeasureSpec.EXACTLY)); layout(0, 0, measuredWidth, measuredHeight) }
        val columns = views.map { it + if (it === views[0]) listOf(preview) else emptyList() }
        val wide = (360 * density).toInt() + 2 * gap
        val sheet = Bitmap.createBitmap(wide * 2, columns.maxOf { c -> c.sumOf { it.height + gap } } + gap, Bitmap.Config.ARGB_8888)
        val c = Canvas(sheet); c.drawColor(Color.rgb(96, 125, 139))
        columns.forEachIndexed { i, column -> var y = gap; for (v in column) { c.save(); c.translate((i * wide + gap).toFloat(), y.toFloat()); v.draw(c); c.restore(); y += v.height + gap } }
        File(folder, "widgets.png").outputStream().use { sheet.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }

    private companion object {
        const val NOON = 1_798_372_800_000
        const val GAMES = """[{"appid":-1,"name":"Hades","mode":"playtime","state":"running","hours":6,"target_hours":20,"progress":0.3},{"appid":-2,"name":"Portal 2","mode":"playtime","state":"running","hours":16,"target_hours":20,"progress":0.8},
            {"appid":-3,"name":"Terraria","mode":"playtime","state":"running","hours":11,"target_hours":20,"progress":0.55},{"appid":-4,"name":"Celeste","mode":"achievements","state":"running","progress":0.5,"ach_unlocked":15,"ach_total":30}]"""
    }
}
