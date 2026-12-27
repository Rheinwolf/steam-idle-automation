package io.github.rheinwolf.steamidle.remote.watch

import android.app.KeyguardManager
import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.content.res.Configuration
import android.os.Build
import android.os.Bundle
import android.util.SizeF
import android.util.TypedValue
import android.view.View
import android.widget.RemoteViews
import androidx.annotation.ColorRes
import androidx.work.Constraints
import androidx.work.CoroutineWorker
import androidx.work.ExistingPeriodicWorkPolicy
import androidx.work.ExistingWorkPolicy
import androidx.work.NetworkType
import androidx.work.OneTimeWorkRequestBuilder
import androidx.work.OutOfQuotaPolicy
import androidx.work.PeriodicWorkRequestBuilder
import androidx.work.WorkManager
import androidx.work.WorkerParameters
import androidx.work.workDataOf
import kotlinx.coroutines.NonCancellable
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.MainActivity
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.ApiError
import io.github.rheinwolf.steamidle.remote.core.Game
import io.github.rheinwolf.steamidle.remote.core.Glance
import io.github.rheinwolf.steamidle.remote.core.Offline
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.RoadError
import io.github.rheinwolf.steamidle.remote.core.SignedOut
import io.github.rheinwolf.steamidle.remote.core.Status
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.WidgetLook
import io.github.rheinwolf.steamidle.remote.core.WidgetPlan
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.ui.Pictures
import io.github.rheinwolf.steamidle.remote.ui.hours
import io.github.rheinwolf.steamidle.remote.ui.number
import io.github.rheinwolf.steamidle.remote.ui.percent
import io.github.rheinwolf.steamidle.remote.ui.recent
import io.github.rheinwolf.steamidle.remote.ui.waitText
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.async
import kotlinx.coroutines.awaitAll
import kotlinx.coroutines.coroutineScope
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import kotlinx.coroutines.withContext
import java.util.concurrent.TimeUnit

/** The widget on the home screen (v3.1.0): Android asks it for a picture, a tap on its buttons arrives here. */
class Widget : AppWidgetProvider() {
    /** The work is short: anything that asks the PC goes to [LookWork], which may take its time. */
    private fun soon(work: suspend () -> Unit) {
        val done = goAsync()
        CoroutineScope(Dispatchers.IO).launch { try { work() } finally { done?.finish() } }
    }

    override fun onUpdate(context: Context, manager: AppWidgetManager, ids: IntArray) = soon { Widgets.refresh(context) }
    override fun onAppWidgetOptionsChanged(context: Context, manager: AppWidgetManager, id: Int, options: Bundle) = soon { Widgets.paint(context, listOf(id)) }
    override fun onDeleted(context: Context, ids: IntArray) = soon { Widgets.refresh(context) }
    override fun onRestored(context: Context, old: IntArray, new: IntArray) = soon { Store.of(context).renumber(old, new); Widgets.refresh(context) }

    override fun onReceive(context: Context, intent: Intent) {
        when (intent.action) {
            Widgets.LOOK -> soon { Widgets.press(context, intent.getIntExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, 0), "") }
            // on the lock screen anybody could press it
            Widgets.PLAY -> if (!context.getSystemService(KeyguardManager::class.java).isDeviceLocked)
                soon { Widgets.press(context, intent.getIntExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, 0), intent.getStringExtra(Widgets.ACT).orEmpty()) }
            Intent.ACTION_LOCALE_CHANGED -> { Texts.load(context.applicationContext); soon { Widgets.paint(context) } }
            else -> super.onReceive(context, intent)
        }
    }
}

/** Asks the PCs of the widgets: by itself every so often, or because somebody pressed a button. */
class LookWork(context: Context, params: WorkerParameters) : CoroutineWorker(context, params) {
    override suspend fun doWork(): Result {
        val widget = inputData.getInt("widget", 0)
        if (widget == 0) Widgets.look(applicationContext) else Widgets.pressed(applicationContext, widget, inputData.getString("act").orEmpty())
        return Result.success()
    }
}

/** Everything about the widgets. They show [Store.inView] only: in the demo the real PC does not appear, and the other way round. */
object Widgets {
    const val LOOK = "io.github.rheinwolf.steamidle.remote.LOOK"
    const val PLAY = "io.github.rheinwolf.steamidle.remote.PLAY"
    const val ACT = "act"
    /** While the app is open the numbers move all the time; more often than this nobody looks. */
    private const val PACE = 10_000L

    private val one = Mutex()
    /** Widgets that wait for an answer: what was pressed. */
    private val waiting = HashMap<Int, String>()
    private val painted = HashMap<String, Long>()
    /** Asked every few seconds while the app is open, so Android is not. null = not looked up yet. */
    @Volatile private var placed: List<Int>? = null

    private fun manager(context: Context): AppWidgetManager? = AppWidgetManager.getInstance(context) // null on devices without widgets
    fun ids(context: Context): List<Int> = manager(context)?.getAppWidgetIds(ComponentName(context, Widget::class.java))?.toList().orEmpty()

    private fun wanted(context: Context): Set<String> {
        val all = placed ?: ids(context).also { placed = it }
        if (all.isEmpty()) return emptySet()
        val store = Store.of(context)
        return all.mapNotNull { store.pcOf(store.look(it))?.id }.toSet()
    }

    /** PCs, settings or widgets have changed: paints anew and sets the clock. Without a widget nothing runs. */
    suspend fun refresh(context: Context) {
        val store = Store.of(context); val ids = ids(context)
        placed = ids
        store.tidy(ids)
        val work = WorkManager.getInstance(context)
        val looks = ids.map(store::look); val every = looks.map { it.every }.filter { it > 0 }.minOrNull()
        if (every == null) work.cancelUniqueWork("widget") else work.enqueueUniquePeriodicWork(
            "widget", ExistingPeriodicWorkPolicy.UPDATE,
            PeriodicWorkRequestBuilder<LookWork>(every.toLong(), TimeUnit.MINUTES)
                .setConstraints(Constraints.Builder().setRequiredNetworkType(NetworkType.CONNECTED).setRequiresBatteryNotLow(looks.filter { it.every > 0 }.all { it.spare }).build()).build(),
        )
        if (ids.isEmpty()) return
        paint(context, ids)
        // a new widget, or another PC: do not wait for the clock
        if (wanted(context).any { store.glance(it)?.known != true }) work.enqueueUniqueWork("widget-first", ExistingWorkPolicy.KEEP, OneTimeWorkRequestBuilder<LookWork>().build())
    }

    fun sync(context: Context) { CoroutineScope(Dispatchers.IO).launch { refresh(context.applicationContext) } }

    // ---- where the numbers come from ----
    /** The open line asks the PC anyway, so the widgets listen in. */
    fun glances(context: Context): Glances = object : Glances {
        override fun wants(pc: String) = pc in wanted(context)
        override suspend fun seen(pc: String, status: Status) = tell(context, pc, status)
        override suspend fun lost(pc: String, why: ApiError) { if (wants(pc)) lose(context, pc, why) }
    }

    /** Fresh numbers, from wherever. */
    suspend fun tell(context: Context, pc: String, status: Status, now: Long = System.currentTimeMillis()) {
        if (pc !in wanted(context)) return
        val store = Store.of(context); val old = store.glance(pc); val new = Glance(status, now)
        val last = synchronized(painted) { painted[pc] ?: 0 }
        if (old != null && !new.turned(old) && now - last in 0 until if (new.face() == old.face()) 60_000 else PACE) return
        keep(context, store, pc, new)
    }

    private suspend fun lose(context: Context, pc: String, why: ApiError, now: Long = System.currentTimeMillis()) {
        val store = Store.of(context)
        val text = if (why is Offline && (why as? RoadError)?.code !in setOf("key", "limit", "gone")) Glance.OFF else AppModel.reason(why)
        keep(context, store, pc, Glance.without(store.glance(pc), text, now))
    }

    private suspend fun keep(context: Context, store: Store, pc: String, g: Glance) {
        store.save(pc, g)
        synchronized(painted) { painted[pc] = g.tried }
        paint(context, ids(context).filter { store.pcOf(store.look(it))?.id == pc })
    }

    /** Asks every PC whose numbers are older than its widgets want. The open line and the app may have been faster. */
    suspend fun look(context: Context, now: Long = System.currentTimeMillis()) {
        val store = Store.of(context)
        val due = ids(context).map(store::look).filter { it.every > 0 }.mapNotNull { look -> store.pcOf(look)?.let { it to look.every } }.groupBy({ it.first.id }, { it.second })
        val fresh = ids(context).mapNotNull { store.pcOf(store.look(it))?.id }.filter { store.glance(it) == null }
        // a little early is fine: Android calls when it suits the phone
        val ask = due.filter { (pc, every) -> now - (store.glance(pc)?.tried ?: 0) !in 0 until every.min() * 45_000L }.keys + fresh
        coroutineScope { ask.forEach { launch { ask(context, it) } } }
    }

    private suspend fun ask(context: Context, id: String, act: String = "") {
        val store = Store.of(context); val pc = store.inView().firstOrNull { it.id == id } ?: return
        if (pc.gone) return lose(context, id, SignedOut())
        Api.use(store.prefs())
        val api = news(context, store).api(pc)
        try {
            if (act.isNotEmpty()) { api.action(act); delay(1000) } // the PC needs a moment to begin
            keep(context, store, id, Glance(api.status(), System.currentTimeMillis()))
        } catch (e: ApiError) {
            lose(context, id, e)
        }
    }

    // ---- the buttons ----
    /** Shows at once that the tap has arrived; the PC is asked by [LookWork]. */
    suspend fun press(context: Context, widget: Int, act: String) {
        if (widget !in ids(context) || act.isNotEmpty() && act !in acts) return
        synchronized(waiting) { waiting[widget] = act }
        paint(context, listOf(widget))
        val work = OneTimeWorkRequestBuilder<LookWork>().setInputData(workDataOf("widget" to widget, "act" to act))
        if (Build.VERSION.SDK_INT >= 31) work.setExpedited(OutOfQuotaPolicy.RUN_AS_NON_EXPEDITED_WORK_REQUEST) // before that it would need a notification
        WorkManager.getInstance(context).enqueueUniqueWork("widget-$widget", ExistingWorkPolicy.APPEND_OR_REPLACE, work.build())
    }

    suspend fun pressed(context: Context, widget: Int, act: String) {
        val store = Store.of(context)
        try {
            store.pcOf(store.look(widget))?.let { ask(context, it.id, act) }
        } finally {
            synchronized(waiting) { waiting -= widget }
            withContext(NonCancellable) { paint(context, listOf(widget)) }
        }
    }

    private val acts = setOf("playtime_start", "playtime_stop", "achievements_stop", "free_start", "free_stop")

    /** Unlocking achievements cannot be undone and the app asks before it starts, so a widget only stops that. */
    fun act(part: String, g: Glance): String = when {
        !g.may || !g.known -> ""
        part == "achievements" -> if (g.achievements.running) "achievements_stop" else ""
        part == "free" -> if (g.free.running) "free_stop" else if (g.free.available) "free_start" else ""
        else -> if (g.playtime.running) "playtime_stop" else "playtime_start"
    }

    // ---- the picture ----
    /** One after the other: whoever paints last has read the newest numbers. */
    suspend fun paint(context: Context, ids: List<Int> = ids(context)) = one.withLock {
        withContext(Dispatchers.IO) {
            val manager = manager(context) ?: return@withContext
            for (id in ids) runCatching { manager.updateAppWidget(id, views(context, id, Store.of(context).look(id), manager.getAppWidgetOptions(id))) }
        }
    }

    private suspend fun views(context: Context, id: Int, look: WidgetLook, o: Bundle): RemoteViews {
        val store = Store.of(context); val pc = store.pcOf(look); val g = pc?.let { store.glance(it.id) } ?: Glance.none
        val busy = synchronized(waiting) { waiting[id] }
        val brush = Brush(context, id, look, pc, g, busy)
        brush.load()
        @Suppress("DEPRECATION")
        val sizes = if (Build.VERSION.SDK_INT >= 31) o.getParcelableArrayList<SizeF>(AppWidgetManager.OPTION_APPWIDGET_SIZES).orEmpty().distinct().take(16) else emptyList()
        if (Build.VERSION.SDK_INT >= 31 && sizes.isNotEmpty()) return RemoteViews(sizes.associateWith { brush.paint(it.width.toInt(), it.height.toInt()) })
        fun size(key: String, other: Int) = o.getInt(key).takeIf { it > 0 } ?: other
        val low = size(AppWidgetManager.OPTION_APPWIDGET_MIN_HEIGHT, 110); val slim = size(AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH, 250)
        val upright = brush.paint(slim, size(AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT, low))
        val across = brush.paint(size(AppWidgetManager.OPTION_APPWIDGET_MAX_WIDTH, slim), low)
        return RemoteViews(across, upright)
    }

    /** Asks a PC that has never been asked, for the page with the settings. false: there was nothing to ask. */
    suspend fun first(context: Context, look: WidgetLook): Boolean = withContext(Dispatchers.IO) {
        val store = Store.of(context); val pc = store.pcOf(look)
        if (pc == null || store.glance(pc.id) != null) false else { ask(context, pc.id); true }
    }

    /** The same picture for the page with the settings. */
    suspend fun sample(context: Context, id: Int, look: WidgetLook, width: Int, height: Int): RemoteViews = withContext(Dispatchers.IO) {
        val store = Store.of(context); val pc = store.pcOf(look)
        Brush(context, id, look, pc, pc?.let { store.glance(it.id) } ?: Glance.none, null).apply { load() }.paint(width, height)
    }
}

/** Paints one widget in any size. */
class Brush(private val context: Context, private val id: Int, private val look: WidgetLook, private val pc: Pc?, private val g: Glance, private val busy: String?) {
    private val games = look.pick(g)
    private val scale = look.size / 100f
    private var covers = emptyMap<Int, android.graphics.Bitmap>()

    suspend fun load() {
        if (!look.covers || pc == null) return
        Pictures.on = Store.of(context).prefs().covers // the app may not have run yet
        covers = coroutineScope { games.take(look.games).map { game -> async { game.appid to Covers.of(context, game, look.fill) } }.awaitAll().toMap() }
    }

    /**
     * Painted every time: the launcher keeps the views of the last picture, with their old colours. From Android 12 on the
     * launcher looks the colour up itself, so it follows the phone from light to dark and the wallpaper at once.
     */
    private fun RemoteViews.tint(view: Int, how: String, role: Role) {
        val id = if (look.wallpaper) role.wall else role.plain
        if (look.scheme == "system" && Build.VERSION.SDK_INT >= 31) setColor(view, how, id)
        else setInt(view, how, (if (look.scheme == "system") context else if (look.scheme == "dark") night else day).getColor(id))
    }
    private val day by lazy { context.lit(Configuration.UI_MODE_NIGHT_NO) }
    private val night by lazy { context.lit(Configuration.UI_MODE_NIGHT_YES) }
    private fun Context.lit(mode: Int) = createConfigurationContext(Configuration(resources.configuration).apply { uiMode = uiMode and Configuration.UI_MODE_NIGHT_MASK.inv() or mode })

    private enum class Role(@param:ColorRes val wall: Int, @param:ColorRes val plain: Int) {
        Ground(R.color.wg_ground, R.color.wp_ground), Text(R.color.wg_text, R.color.wp_text), Soft(R.color.wg_soft, R.color.wp_soft),
        Accent(R.color.wg_accent, R.color.wp_accent), Track(R.color.wg_track, R.color.wp_track), Error(R.color.wg_error, R.color.wp_error),
    }

    private fun RemoteViews.words(view: Int, text: String, size: Float, role: Role) {
        setViewVisibility(view, if (text.isEmpty()) View.GONE else View.VISIBLE)
        setTextViewText(view, text)
        setTextViewTextSize(view, TypedValue.COMPLEX_UNIT_SP, size * scale)
        tint(view, "setTextColor", role)
    }

    private fun RemoteViews.bar(track: Int, fill: Int, share: Float) {
        tint(track, "setColorFilter", Role.Track); tint(fill, "setColorFilter", Role.Accent)
        setInt(fill, "setImageLevel", (share.coerceIn(0f, 1f) * 10_000).toInt())
    }

    private fun send(action: String, act: String = ""): PendingIntent = PendingIntent.getBroadcast(
        context, id, Intent(context, Widget::class.java).setAction(action).putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, id).putExtra(Widgets.ACT, act),
        PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
    )

    /** To the page, or to one game. */
    private fun open(game: Game? = null): PendingIntent {
        val page = if (look.tap == "page" && look.part != "all") look.part else ""
        val go = Intent(context, MainActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_SINGLE_TOP)
            .putExtra(MainActivity.PAGE, if (game == null) page else MainActivity.GAME).putExtra(MainActivity.PC, pc?.id.orEmpty())
        if (game != null) go.putExtra(MainActivity.GAME, game.appid).putExtra(MainActivity.NAME, game.name)
        return PendingIntent.getActivity(context, "widget $id $page ${game?.appid}".hashCode(), go, PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT)
    }

    private fun title(part: String) = t("sec_$part")
    private class Numbers(val on: Boolean, val big: String, val share: Float, val line: String, val eta: String, val wait: String = "")

    private fun numbers(part: String): Numbers {
        val p = g.playtime; val a = g.achievements; val f = g.free
        fun left(eta: String) = if (eta.isEmpty()) "" else "${t("k_eta")}: $eta"
        return when (part) {
            "achievements" -> Numbers(a.running, number(a.unlocked), a.progress, t("d_of_n", number(a.total)), left(a.eta), waitText(a.paused))
            "free" -> Numbers(f.running, number(f.claimed), if (f.claimed + f.waiting > 0) f.claimed.toFloat() / (f.claimed + f.waiting) else 0f, "${t("k_claimed")} · ${t("k_waiting")}: ${number(f.waiting)}", "")
            else -> Numbers(p.running, percent(p.progress), p.progress, t("d_done_of", p.done, p.total), left(p.eta), if (p.standby && p.paused.isEmpty()) t("state_standby") else waitText(p.paused))
        }
    }

    fun paint(width: Int, height: Int): RemoteViews {
        if (pc == null || !g.known) return note(when {
            pc == null -> t("in_no_pc")
            g.trouble.isEmpty() || busy != null -> t("wg_loading")
            g.trouble == Glance.OFF -> t("wg_off")
            else -> g.trouble
        })
        val part = if (look.part == "all") "playtime" else look.part
        val n = numbers(part)
        val lines = if (look.part == "all") listOf("achievements", "free") else emptyList()
        val writing = scale * context.resources.configuration.fontScale
        val plan = WidgetPlan.of(width, height, if (look.part == "all") look.copy(covers = false, games = 2) else look, if (look.part == "all") 2 else games.size, writing)
        val v = RemoteViews(context.packageName, when (plan.shape) { WidgetPlan.Shape.Strip -> R.layout.widget_strip; WidgetPlan.Shape.Tall -> R.layout.widget_tall; WidgetPlan.Shape.Wide -> R.layout.widget_wide })
        ground(v)
        val trouble = when (g.trouble) { "" -> ""; Glance.OFF -> t("wg_off"); else -> g.trouble }
        val state = t(if (n.on) "state_live" else "state_idle")
        val running = when (part) { "playtime" -> g.playtime.active; "achievements" -> g.achievements.active; else -> 0 }
        v.words(R.id.wg_label, listOfNotNull(title(part), pc.name.takeIf { look.name || pc.demo }).joinToString(" · "), 13f, Role.Soft)
        v.setContentDescription(R.id.wg_label, listOf(pc.name, title(part), trouble.ifEmpty { state }).joinToString(", "))
        v.tint(R.id.wg_dot, "setColorFilter", if (trouble.isNotEmpty()) Role.Error else if (n.on) Role.Accent else Role.Soft)
        // as large as it fits beside its button
        val strip = plan.shape == WidgetPlan.Shape.Strip
        val room = plan.room - if (strip || !look.button) 0 else 40
        v.words(R.id.wg_big, n.big, minOf(if (strip) 24f else 34f, room / (n.big.length * 0.62f * writing)), Role.Text)
        v.bar(R.id.wg_track, R.id.wg_fill, n.share)
        val line = if (n.on && running > 0 && (strip || plan.room >= 200)) "${n.line} · ${t("k_active")}: ${number(running)}" else n.line
        val time = if (look.time) t("wg_as_of", recent(g.time / 1000)) else ""
        if (strip) {
            v.setViewVisibility(R.id.wg_words, if (plan.words) View.VISIBLE else View.GONE)
            v.words(R.id.wg_line, trouble.ifEmpty { n.wait.ifEmpty { line } }, 12f, if (trouble.isEmpty()) Role.Soft else Role.Error)
        } else {
            // trouble takes the first line there is
            val said = trouble.ifEmpty { n.wait }; val color = if (trouble.isEmpty()) Role.Soft else Role.Error
            v.words(R.id.wg_line, if (!plan.line) "" else if (said.isNotEmpty() && !plan.eta) said else line, 13f, if (said.isNotEmpty() && !plan.eta) color else Role.Soft)
            v.words(R.id.wg_eta, if (!plan.eta) "" else said.ifEmpty { if (n.on) n.eta else state }, 13f, if (said.isEmpty()) Role.Soft else color)
            v.words(R.id.wg_foot, if (plan.foot) time else "", 12f, Role.Soft)
            v.removeAllViews(R.id.wg_rows)
            v.setViewVisibility(R.id.wg_rows, if (plan.rows > 0) View.VISIBLE else View.GONE)
            if (lines.isEmpty()) games.take(plan.rows).forEach { v.addView(R.id.wg_rows, row(it)) }
            else lines.take(plan.rows).forEach { p -> val other = numbers(p); v.addView(R.id.wg_rows, row(title(p), if (p == "free") other.big else percent(other.share), other.share, null)) }
        }
        buttons(v, part, plan)
        v.setOnClickPendingIntent(android.R.id.background, open())
        return v
    }

    private fun buttons(v: RemoteViews, part: String, plan: WidgetPlan) {
        val act = if (look.button && plan.play) Widgets.act(part, g) else ""
        v.setViewVisibility(R.id.wg_wait, if (busy != null && plan.play) View.VISIBLE else View.GONE)
        v.setViewVisibility(R.id.wg_look, if (look.refresh && plan.look && busy == null) View.VISIBLE else View.GONE)
        v.setViewVisibility(R.id.wg_play, if (act.isNotEmpty() && busy.isNullOrEmpty()) View.VISIBLE else View.GONE)
        v.tint(R.id.wg_look, "setColorFilter", Role.Soft); v.tint(R.id.wg_play, "setColorFilter", Role.Accent)
        v.setContentDescription(R.id.wg_look, t("wg_now")); v.setContentDescription(R.id.wg_wait, t("wg_loading"))
        v.setOnClickPendingIntent(R.id.wg_look, send(Widgets.LOOK))
        if (act.isEmpty()) return
        val stop = act.endsWith("_stop")
        v.setImageViewResource(R.id.wg_play, if (stop) R.drawable.ic_stop else R.drawable.ic_play_arrow)
        v.setContentDescription(R.id.wg_play, t(if (stop) "in_stop_sum" else "in_start_sum", title(part)))
        v.setOnClickPendingIntent(R.id.wg_play, send(Widgets.PLAY, act))
    }

    private fun row(game: Game): RemoteViews {
        val goal = game.targetHours; val has = game.hours
        val value = when {
            game.mode == "achievements" && game.achTotal > 0 && look.value != "share" -> "${game.achUnlocked} / ${game.achTotal}"
            look.value == "hours" && has != null && goal != null -> "${hours(has)} / ${hours(goal)} h"
            look.value == "left" && has != null && goal != null -> "${hours((goal - has).coerceAtLeast(0.0))} h"
            else -> percent(game.progress)
        }
        return row(game.name, value, game.progress, covers[game.appid]).apply { if (look.tap == "page") setOnClickPendingIntent(R.id.wg_row, open(game)) }
    }

    private fun row(name: String, value: String, share: Float, cover: android.graphics.Bitmap?) = RemoteViews(context.packageName, R.layout.widget_row).apply {
        words(R.id.wg_name, name, 13f, Role.Text); words(R.id.wg_value, value, 13f, Role.Soft)
        bar(R.id.wg_row_track, R.id.wg_row_fill, share)
        setViewVisibility(R.id.wg_cover, if (cover == null) View.GONE else View.VISIBLE)
        if (cover != null) setImageViewBitmap(R.id.wg_cover, cover)
    }

    private fun note(text: String) = RemoteViews(context.packageName, R.layout.widget_note).apply {
        ground(this)
        words(R.id.wg_note, text, 14f, Role.Text)
        setOnClickPendingIntent(android.R.id.background, if (pc == null || busy != null || g.trouble.isEmpty()) open() else send(Widgets.LOOK))
    }

    private fun ground(v: RemoteViews) {
        v.tint(R.id.wg_ground, "setColorFilter", Role.Ground)
        v.setInt(R.id.wg_ground, "setImageAlpha", 255 * (100 - look.clear) / 100)
    }
}
