package io.github.rheinwolf.steamidle.remote.watch

import android.annotation.SuppressLint
import android.app.Service
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.pm.ServiceInfo
import android.net.Uri
import android.os.Build
import android.os.IBinder
import android.os.PowerManager
import android.provider.Settings
import androidx.core.app.NotificationManagerCompat
import androidx.core.app.ServiceCompat
import androidx.core.content.ContextCompat
import androidx.work.Constraints
import androidx.work.CoroutineWorker
import androidx.work.ExistingPeriodicWorkPolicy
import androidx.work.NetworkType
import androidx.work.PeriodicWorkRequestBuilder
import androidx.work.WorkManager
import androidx.work.WorkerParameters
import io.github.rheinwolf.steamidle.remote.BuildConfig
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.ui.openAppSettings
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.launch
import java.util.concurrent.TimeUnit

/**
 * News at once, without Google, Firebase or a second app: a service that keeps a line to every PC, like staying on the phone
 * with it instead of calling every quarter of an hour. The [Check] every 15 minutes stays as the safety net.
 */
class LineService : Service() {
    private val scope = CoroutineScope(SupervisorJob() + Dispatchers.IO)
    private lateinit var desk: Desk
    private var alive = true
    private var awake: PowerManager.WakeLock? = null

    override fun onBind(intent: Intent?): IBinder? = null

    override fun onCreate() {
        super.onCreate()
        val store = Store.of(this)
        ServiceCompat.startForeground(this, NOTE, Notes.line(this, emptyList(), Prefs()), if (Build.VERSION.SDK_INT >= 34) ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE else 0)
        here = this
        desk = Desk(store, news(this, store), scope, Widgets.glances(this)) { lines ->
            val note = Notes.line(this, lines, store.prefs())
            // never after the end: that would bring back a note nobody can get rid of
            synchronized(this) { if (alive) try { NotificationManagerCompat.from(this).notify(NOTE, note) } catch (_: SecurityException) { } }
        }
    }

    @SuppressLint("WakelockTimeout") // the user's own choice, held as long as the line is
    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        scope.launch {
            val store = Store.of(this@LineService)
            if (!Watching.lineWanted(store)) { stopSelf(startId); return@launch } // Android starts the service again by itself, and the settings may have changed
            val want = store.prefs().liveAwake
            synchronized(this@LineService) {
                if (want && alive && awake == null) awake = getSystemService(PowerManager::class.java).newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "sia:line").apply { acquire() }
                if (!want) { awake?.release(); awake = null }
            }
            desk.sync()
        }
        return START_STICKY
    }

    override fun onDestroy() {
        here = null
        scope.cancel()
        synchronized(this) { alive = false; awake?.release(); awake = null }
        super.onDestroy()
    }

    companion object {
        private const val NOTE = 4707
        @SuppressLint("StaticFieldLeak") // let go in onDestroy
        @Volatile private var here: LineService? = null
        val running get() = here != null

        /**
         * Only a line whose note is up is stopped from outside. Stopped between its start and its note, Android ends the whole app;
         * one that is still starting looks by itself whether it is wanted.
         */
        fun stop() { here?.stopSelf() }
    }
}

/** Starts, stops or refreshes everything that watches the PCs, as the PCs and the settings want it. */
object Watching {
    /** false = Android may cut the line at night. */
    fun spared(context: Context) = context.getSystemService(PowerManager::class.java).isIgnoringBatteryOptimizations(context.packageName)

    @SuppressLint("BatteryLife") // the line to the PC is what the app is for; asked only when the user taps the button
    fun askToSpare(context: Context) {
        // Google Play only allows few apps to ask directly, so there the user finds the switch on the page of the app
        if (!BuildConfig.UPDATER) { context.openAppSettings(); return }
        runCatching { context.startActivity(Intent(Settings.ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS, Uri.parse("package:${context.packageName}"))) }
    }

    fun lineWanted(store: Store) = store.prefs().live && store.inView().any { it.watched }

    /** One at a time: a round that saw no PC yet must not stop the line a later one has just started. */
    @Synchronized fun sync(context: Context) {
        val store = Store.of(context)
        val any = store.pcs().any { it.watched } // also while the demo is open: this round is what finds a forgotten one
        val work = WorkManager.getInstance(context)
        if (any) work.enqueueUniquePeriodicWork(
            "news", ExistingPeriodicWorkPolicy.KEEP,
            PeriodicWorkRequestBuilder<Check>(15, TimeUnit.MINUTES).setConstraints(Constraints.Builder().setRequiredNetworkType(NetworkType.CONNECTED).build()).build(),
        ) else work.cancelUniqueWork("news")
        if (lineWanted(store)) try {
            ContextCompat.startForegroundService(context, Intent(context, LineService::class.java))
        } catch (_: IllegalStateException) { // not allowed from the background right now: the check every 15 minutes goes on
        } else LineService.stop()
        Widgets.sync(context)
    }
}

/** Looks at every PC once; does nothing while the open line tells everything anyway. */
class Check(context: Context, params: WorkerParameters) : CoroutineWorker(context, params) {
    override suspend fun doWork(): Result {
        val store = Store.of(applicationContext)
        if (!Updater.visible && store.demoForgotten()) { store.demo(false); Watching.sync(applicationContext) }
        if (!LineService.running) {
            news(applicationContext).checkAll()
            Watching.sync(applicationContext)
            Widgets.look(applicationContext) // the phone is awake and online anyway
        }
        return Result.success()
    }
}

/** After a restart of the phone and after an update of the app. */
class StartAgain : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        if (intent.action != Intent.ACTION_BOOT_COMPLETED && intent.action != Intent.ACTION_MY_PACKAGE_REPLACED) return
        val done = goAsync()
        CoroutineScope(Dispatchers.IO).launch { try {
            if (intent.action == Intent.ACTION_MY_PACKAGE_REPLACED) Updater.arrived(context.applicationContext)
            Watching.sync(context.applicationContext); Updater.sync(context.applicationContext)
        } finally { done.finish() } }
    }
}
