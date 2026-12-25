package io.github.rheinwolf.steamidle.remote.watch

import android.annotation.SuppressLint
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.pm.PackageInfo
import android.content.pm.PackageInstaller
import android.content.pm.PackageManager
import android.net.ConnectivityManager
import android.net.Uri
import android.os.BatteryManager
import android.os.Build
import android.provider.Settings
import androidx.core.content.IntentCompat
import androidx.core.content.pm.PackageInfoCompat
import androidx.work.Constraints
import androidx.work.CoroutineWorker
import androidx.work.ExistingPeriodicWorkPolicy
import androidx.work.ExistingWorkPolicy
import androidx.work.NetworkType
import androidx.work.OneTimeWorkRequestBuilder
import androidx.work.PeriodicWorkRequestBuilder
import androidx.work.WorkManager
import androidx.work.WorkerParameters
import io.github.rheinwolf.steamidle.remote.BuildConfig
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.core.Update
import io.github.rheinwolf.steamidle.remote.core.Updates
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.launch
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import java.io.File
import java.io.IOException
import java.util.Calendar
import java.util.concurrent.TimeUnit

enum class Step { Rest, Looking, Loading, Installing }

/** What the pages show about updates. [part]: how much is loaded, [ready]: the file lies here, checked. */
data class UpdateView(val update: Update? = null, val ready: Boolean = false, val step: Step = Step.Rest, val part: Float = 0f, val checked: Long = 0, val error: String = "")

/**
 * The app keeps itself up to date (v4.9.0): it looks at the releases on GitHub, fetches the APK, compares its checksum and its
 * signature and hands it to Android. From Android 12 on an app may replace itself without a question, once the user allowed
 * it to install apps; older phones ask each time. A build for Google Play has none of this (BuildConfig.UPDATER).
 */
object Updater {
    private const val EVERY = "update"
    internal const val ONCE = "update-once"
    private val scope = CoroutineScope(SupervisorJob() + Dispatchers.IO)
    private val one = Mutex()
    private val shown = MutableStateFlow(UpdateView())
    val view: StateFlow<UpdateView> get() = shown
    private var box: Updates? = null
    private var wanted: List<Any>? = null
    /** Somebody looks at the app right now. */
    @Volatile var visible = false

    /** What has to be there before the next step; null = nothing is left to do. */
    class Wait(val minutes: Long = 0, val wifi: Boolean = false, val charger: Boolean = false)

    @Synchronized private fun box(context: Context): Updates = box ?: Updates(context.filesDir).also { box = it; show(it) }
    private fun show(b: Updates, step: Step = Step.Rest, error: String = "") { shown.value = UpdateView(b.notes.update, b.ready, step, 0f, b.notes.checked, error) }

    /** For pictures: shows this and never asks GitHub. */
    @androidx.annotation.VisibleForTesting fun pretend(v: UpdateView) { pretends = true; shown.value = v }
    private var pretends = false

    fun mayInstall(context: Context) = Build.VERSION.SDK_INT < 26 || context.packageManager.canRequestPackageInstalls()
    /** Android asks nothing any more. */
    fun silent(context: Context) = Build.VERSION.SDK_INT >= 31 && mayInstall(context)
    fun askToAllow(context: Context) {
        if (Build.VERSION.SDK_INT >= 26) runCatching { context.startActivity(Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:${context.packageName}"))) }
    }

    /** The app opened or the settings changed: plan the looks into the future and read what is known. */
    fun sync(context: Context) {
        if (!BuildConfig.UPDATER) return
        val p = Store.of(context).prefs(); val work = WorkManager.getInstance(context)
        val b = box(context)
        val wish = listOf(p.updateMode, p.updateHours, p.updateWifi, p.updateWhen, p.updateCharging, p.updateSkip)
        val changed = synchronized(this) { (wanted != null && wanted != wish).also { wanted = wish } }
        if (p.updateMode == "off") { work.cancelUniqueWork(ONCE); work.cancelUniqueWork(EVERY); return }
        work.enqueueUniquePeriodicWork(
            EVERY, ExistingPeriodicWorkPolicy.UPDATE,
            PeriodicWorkRequestBuilder<UpdateWork>(p.updateHours.toLong(), TimeUnit.HOURS).setConstraints(Constraints.Builder().setRequiredNetworkType(NetworkType.CONNECTED).build()).build(),
        )
        if (changed && b.notes.update != null) again(context, Wait(minutes = 1), own = false)
    }

    internal fun again(context: Context, w: Wait, own: Boolean) {
        val c = Constraints.Builder().setRequiredNetworkType(if (w.wifi) NetworkType.UNMETERED else NetworkType.CONNECTED).setRequiresCharging(w.charger).build()
        WorkManager.getInstance(context).enqueueUniqueWork(
            ONCE, if (own) ExistingWorkPolicy.APPEND_OR_REPLACE else ExistingWorkPolicy.REPLACE,
            OneTimeWorkRequestBuilder<UpdateWork>().addTag(ONCE).setInitialDelay(w.minutes, TimeUnit.MINUTES).setConstraints(c).build(),
        )
    }

    // ---- by hand: runs on when the page is left ----
    /** [age]: only when the last look is so many milliseconds ago. */
    fun look(context: Context, age: Long = 0) {
        val app = context.applicationContext
        if (BuildConfig.UPDATER && !pretends) scope.launch { one.withLock { if (System.currentTimeMillis() - box(app).notes.checked >= age) look(box(app)) } }
    }

    /** Everything up to the new version, now. */
    fun get(context: Context) {
        val app = context.applicationContext
        scope.launch { one.withLock { val b = box(app); if (b.ready || load(app, b)) install(app, b) } }
    }

    // ---- by itself ----
    /** One round as the settings want it. */
    suspend fun round(context: Context): Wait? = one.withLock {
        val p = Store.of(context).prefs(); val b = box(context)
        if (!BuildConfig.UPDATER || p.updateMode == "off") return null
        val known = b.notes.update != null && System.currentTimeMillis() - b.notes.checked < TimeUnit.MINUTES.toMillis(30)
        if (!known && !look(b) && b.notes.update == null) return null
        val u = b.notes.update?.takeIf { it.version != p.updateSkip && it.version != b.notes.failed } ?: return null
        if (p.updateMode == "tell") { tell(context, b, u, t("upd_new", u.version)); return null }
        if (!b.ready) {
            if (p.updateWifi && context.getSystemService(ConnectivityManager::class.java).isActiveNetworkMetered) { tell(context, b, u, t("upd_new", u.version)); return Wait(wifi = true) }
            if (!load(context, b)) return null
        }
        if (p.updateMode == "load" || !silent(context)) { tell(context, b, u, t("upd_tap", u.version)); return null }
        waitFor(context, p)?.let { return it }
        install(context, b)
        null
    }

    private fun waitFor(context: Context, p: Prefs): Wait? {
        if (p.updateCharging && !context.getSystemService(BatteryManager::class.java).isCharging) return Wait(charger = true)
        val now = Calendar.getInstance()
        val night = if (p.updateWhen == "night") Update.untilNight(now[Calendar.HOUR_OF_DAY], now[Calendar.MINUTE]) else 0
        return if (night > 0) Wait(night, charger = p.updateCharging) else if (visible) Wait(15, charger = p.updateCharging) else null
    }

    /** Says it once per version. */
    private fun tell(context: Context, b: Updates, u: Update, text: String) {
        if (b.notes.told == text || visible) return
        Notes.update(context, text)
        b.note { it.copy(told = text) }
    }

    // ---- the steps; only one at a time ----
    private suspend fun look(b: Updates): Boolean {
        show(b, Step.Looking)
        return try { b.look(); show(b); true } catch (e: IOException) { show(b, error = t("upd_err_net")); false } catch (e: CancellationException) { show(b); throw e }
    }

    private suspend fun load(context: Context, b: Updates): Boolean {
        val u = b.notes.update ?: return false
        show(b, Step.Loading)
        return try {
            val good = b.load { part -> shown.value = shown.value.copy(part = part) } && ours(context, b.apk, u)
            if (!good) { b.clean(); b.note { it.copy(failed = u.version) } }
            show(b, error = if (good) "" else t("upd_err_file"))
            good
        } catch (e: IOException) {
            show(b, error = t(if (context.filesDir.usableSpace < u.size * 2) "upd_err_space" else "upd_err_net")); false
        } catch (e: CancellationException) { show(b); throw e }
    }

    /** Android would refuse a foreign file too, but only after its question. */
    private fun ours(context: Context, apk: File, u: Update): Boolean {
        val pm = context.packageManager
        @Suppress("DEPRECATION") val flag = if (Build.VERSION.SDK_INT >= 28) PackageManager.GET_SIGNING_CERTIFICATES else PackageManager.GET_SIGNATURES
        val new = pm.getPackageArchiveInfo(apk.path, flag) ?: return false
        val own = pm.getPackageInfo(context.packageName, flag)
        return new.packageName == context.packageName && new.versionName == u.version &&
            PackageInfoCompat.getLongVersionCode(new) > PackageInfoCompat.getLongVersionCode(own) && signers(own).let { it.isNotEmpty() && it == signers(new) }
    }

    @Suppress("DEPRECATION")
    private fun signers(p: PackageInfo): Set<String> = (if (Build.VERSION.SDK_INT >= 28) p.signingInfo?.apkContentsSigners else p.signatures).orEmpty().mapTo(HashSet()) { it.toCharsString() }

    @SuppressLint("RequestInstallPackagesPolicy") // only in the build that is not for Google Play
    private fun install(context: Context, b: Updates) {
        val u = b.notes.update ?: return
        show(b, Step.Installing)
        try {
            val installer = context.packageManager.packageInstaller
            installer.mySessions.forEach { s -> runCatching { installer.abandonSession(s.sessionId) } } // left over from a question nobody answered
            val params = PackageInstaller.SessionParams(PackageInstaller.SessionParams.MODE_FULL_INSTALL).apply {
                setAppPackageName(context.packageName); setSize(b.apk.length())
                if (Build.VERSION.SDK_INT >= 31) setRequireUserAction(PackageInstaller.SessionParams.USER_ACTION_NOT_REQUIRED)
            }
            val id = installer.createSession(params)
            installer.openSession(id).use { s ->
                s.openWrite("app.apk", 0, b.apk.length()).use { out -> b.apk.inputStream().use { it.copyTo(out) }; s.fsync(out) }
                b.note { it.copy(going = u.version) }
                // Android writes its answer into the intent, so it has to be changeable; it names our own receiver
                val answer = PendingIntent.getBroadcast(context, id, Intent(context, InstallAnswer::class.java), PendingIntent.FLAG_UPDATE_CURRENT or if (Build.VERSION.SDK_INT >= 31) PendingIntent.FLAG_MUTABLE else 0)
                s.commit(answer.intentSender)
            }
        } catch (e: Exception) { // IOException, SecurityException, IllegalStateException
            b.note { it.copy(going = "") }
            show(b, error = t("upd_err_install", e.message.orEmpty()))
        }
    }

    /** Android's answer. After a success this process is usually gone already and [arrived] speaks. */
    internal fun answer(context: Context, intent: Intent) {
        val b = box(context); val u = b.notes.update
        when (val status = intent.getIntExtra(PackageInstaller.EXTRA_STATUS, PackageInstaller.STATUS_FAILURE)) {
            PackageInstaller.STATUS_PENDING_USER_ACTION -> {
                val question = IntentCompat.getParcelableExtra(intent, Intent.EXTRA_INTENT, Intent::class.java)
                show(b)
                if (question != null && visible) context.startActivity(question.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK))
                else if (u != null) tell(context, b, u, t("upd_tap", u.version)) // nobody is there to answer: a message, the button asks again
            }
            PackageInstaller.STATUS_SUCCESS -> show(b)
            else -> {
                val own = status == PackageInstaller.STATUS_FAILURE_ABORTED // the user said no
                b.note { it.copy(going = "", failed = if (own) it.failed else u?.version.orEmpty()) }
                show(b, error = if (own) "" else if (status == PackageInstaller.STATUS_FAILURE_STORAGE) t("upd_err_space") else t("upd_err_install", intent.getStringExtra(PackageInstaller.EXTRA_STATUS_MESSAGE).orEmpty()))
            }
        }
    }

    /** The first start of a new version: say so and throw the file away. */
    internal fun arrived(context: Context) {
        if (!BuildConfig.UPDATER) return
        val b = box(context); val own = BuildConfig.VERSION_NAME
        if (b.notes.going == own && Store.of(context).prefs().updateTellAfter) Notes.update(context, t("upd_done", own))
        else Notes.updateGone(context)
        b.clean()
        b.note { it.copy(going = "", failed = "", told = "", update = it.update?.takeIf { u -> u.version != own }) }
        show(b)
    }
}

/** Looks, loads and installs as the settings want it. */
class UpdateWork(context: Context, params: WorkerParameters) : CoroutineWorker(context, params) {
    override suspend fun doWork(): Result {
        Updater.round(applicationContext)?.let { Updater.again(applicationContext, it, own = Updater.ONCE in tags) }
        return Result.success()
    }
}

/** Android tells how the installation went. */
class InstallAnswer : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) = Updater.answer(context.applicationContext, intent)
}
