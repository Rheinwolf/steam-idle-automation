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
    private var awake: PowerManager.WakeLock? = null

    override fun onBind(intent: Intent?): IBinder? = null

    override fun onCreate() {
        super.onCreate()
        val store = Store.of(this)
        ServiceCompat.startForeground(this, NOTE, Notes.line(this, emptyList()), if (Build.VERSION.SDK_INT >= 34) ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE else 0)
        running = true
        desk = Desk(store, news(this, store), scope) { lines ->
            if (running) try { NotificationManagerCompat.from(this).notify(NOTE, Notes.line(this, lines)) } catch (_: SecurityException) { }
        }
    }

    @SuppressLint("WakelockTimeout") // the user's own choice, held as long as the line is
    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        scope.launch {
            val want = Store.of(this@LineService).prefs().liveAwake
            synchronized(this@LineService) {
                if (want && running && awake == null) awake = getSystemService(PowerManager::class.java).newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "sia:line").apply { acquire() }
                if (!want) { awake?.release(); awake = null }
            }
            desk.sync()
        }
        return START_STICKY
    }

    override fun onDestroy() {
        running = false
        scope.cancel()
        synchronized(this) { awake?.release(); awake = null }
        super.onDestroy()
    }

    companion object {
        private const val NOTE = 4707
        @Volatile var running = false; private set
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

    fun sync(context: Context) {
        val store = Store.of(context)
        val any = store.pcs().any { it.watched }
        val work = WorkManager.getInstance(context)
        if (any) work.enqueueUniquePeriodicWork(
            "news", ExistingPeriodicWorkPolicy.KEEP,
            PeriodicWorkRequestBuilder<Check>(15, TimeUnit.MINUTES).setConstraints(Constraints.Builder().setRequiredNetworkType(NetworkType.CONNECTED).build()).build(),
        ) else work.cancelUniqueWork("news")
        val service = Intent(context, LineService::class.java)
        if (any && store.prefs().live) try {
            ContextCompat.startForegroundService(context, service)
        } catch (_: IllegalStateException) { // not allowed from the background right now: the check every 15 minutes goes on
        } else context.stopService(service)
    }
}

/** Looks at every PC once; does nothing while the open line tells everything anyway. */
class Check(context: Context, params: WorkerParameters) : CoroutineWorker(context, params) {
    override suspend fun doWork(): Result {
        if (!LineService.running) {
            news(applicationContext).checkAll()
            Watching.sync(applicationContext)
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
