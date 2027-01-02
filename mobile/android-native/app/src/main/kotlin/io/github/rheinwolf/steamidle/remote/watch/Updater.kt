package io.github.rheinwolf.steamidle.remote.watch

import android.annotation.SuppressLint
import android.app.PendingIntent
import android.content.ActivityNotFoundException
import android.content.BroadcastReceiver
import android.content.ContentValues
import android.content.Context
import android.content.Intent
import android.content.pm.PackageInfo
import android.content.pm.PackageInstaller
import android.content.pm.PackageManager
import android.net.ConnectivityManager
import android.net.Uri
import android.os.BatteryManager
import android.os.Build
import android.provider.MediaStore
import android.provider.Settings
import androidx.annotation.RequiresApi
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
import io.github.rheinwolf.steamidle.remote.core.Back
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

/** The way back to an older version, as the dialog shows it. [saved]: its file lies in the downloads and the rest is up to the user; [web]: the browser fetches it. */
data class BackView(val version: String, val step: Step = Step.Looking, val part: Float = 0f, val error: String = "", val saved: String = "", val web: Boolean = false)

/**
 * The app keeps itself up to date (v2.5.2): it looks at the releases on GitHub, fetches the APK, compares its checksum and its
 * signature and hands it to Android. From Android 12 on an app may replace itself without a question, once the user allowed
 * it to install apps; older phones ask each time. A build for Google Play has none of this (BuildConfig.UPDATER).
 */
object Updater {
    private const val EVERY = "update"
    internal const val BACK = "back"
    internal const val ONCE = "update-once"
    private val scope = CoroutineScope(SupervisorJob() + Dispatchers.IO)
    private val one = Mutex()
    private val shown = MutableStateFlow(UpdateView())
    val view: StateFlow<UpdateView> get() = shown
    private val backShown = MutableStateFlow<BackView?>(null)
    val back: StateFlow<BackView?> get() = backShown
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
    @androidx.annotation.VisibleForTesting fun pretend(v: BackView?) { pretends = true; backShown.value = v }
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

    // ---- back to an older version (v2.7.5) ----
    /** Fetches [version] and puts it in the place of this one, or into the downloads when Android wants this app gone first. */
    fun back(context: Context, version: String) {
        val app = context.applicationContext
        if (!BuildConfig.UPDATER || pretends) return
        backShown.value = BackView(version)
        scope.launch { one.withLock { goBack(app, box(app), version) } }
    }

    /** The dialog was closed. What is already handed to Android goes on. */
    fun backClosed() { if (!pretends) backShown.value = null }

    private suspend fun goBack(context: Context, b: Updates, version: String) {
        fun fail(text: String) { backShown.value = BackView(version, Step.Rest, error = text) }
        val swaps = Back.swaps(version)
        var size = 0L
        try {
            val u = b.find(version) ?: return fail(t("back_missing", version))
            size = u.size
            if (!swaps && Build.VERSION.SDK_INT < 29) { // no way into the downloads without one more permission: the browser does it
                context.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(u.url)).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK))
                backShown.value = BackView(version, Step.Rest, saved = Update.file(version), web = true)
                return
            }
            backShown.value = BackView(version, Step.Loading)
            val good = b.load(u, b.old) { part -> backShown.value = BackView(version, Step.Loading, part) } && ours(context, b.old, u, over = swaps)
            show(b) // a loaded update had to make room
            if (!good) { b.clean(); return fail(t("upd_err_file")) }
            if (!swaps && Build.VERSION.SDK_INT >= 29) {
                val name = keep(context, b.old, Update.file(version))
                b.clean()
                backShown.value = BackView(version, Step.Rest, saved = name)
                return
            }
        } catch (e: IOException) {
            return fail(t(if (size > 0 && context.filesDir.usableSpace < size * 2) "upd_err_space" else "upd_err_net"))
        } catch (e: ActivityNotFoundException) { return fail(t("upd_err_net")) }
        backShown.value = BackView(version, Step.Installing)
        try {
            Store.of(context).goBack(version, BuildConfig.VERSION_NAME)
            commit(context, b.old, version, back = true)
        } catch (e: Exception) { // as in install; everything stays as it was
            stayed(context); fail(t("upd_err_install", e.message.orEmpty()))
        }
    }

    private fun stayed(context: Context) { runCatching { Store.of(context).comeBack(BuildConfig.VERSION_NAME) } }

    /** Into the phone's downloads, where it outlives this app. Returns the name it got there. */
    @RequiresApi(29)
    private fun keep(context: Context, file: File, name: String): String {
        val all = MediaStore.Downloads.EXTERNAL_CONTENT_URI; val files = context.contentResolver
        runCatching { files.delete(all, "${MediaStore.Downloads.DISPLAY_NAME} = ?", arrayOf(name)) } // our own from an earlier try
        val row = files.insert(all, ContentValues().apply {
            put(MediaStore.Downloads.DISPLAY_NAME, name); put(MediaStore.Downloads.MIME_TYPE, "application/vnd.android.package-archive"); put(MediaStore.Downloads.IS_PENDING, 1)
        }) ?: throw IOException("no downloads")
        try {
            (files.openOutputStream(row) ?: throw IOException("no downloads")).use { out -> file.inputStream().use { it.copyTo(out) } }
            files.update(row, ContentValues().apply { put(MediaStore.Downloads.IS_PENDING, 0) }, null, null)
        } catch (e: IOException) { files.delete(row, null, null); throw e }
        return files.query(row, arrayOf(MediaStore.Downloads.DISPLAY_NAME), null, null, null)?.use { if (it.moveToFirst()) it.getString(0) else null } ?: name
    }

    /** Android asks whether this app may go. */
    fun uninstall(context: Context) = context.startActivity(Intent(Intent.ACTION_DELETE, Uri.parse("package:${context.packageName}")).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK))

    // ---- by itself ----
    /** One round as the settings want it. */
    suspend fun round(context: Context): Wait? = one.withLock {
        val p = Store.of(context).prefs(); val b = box(context)
        if (!BuildConfig.UPDATER || p.updateMode == "off") return null
        val known = b.notes.update != null && System.currentTimeMillis() - b.notes.checked < TimeUnit.MINUTES.toMillis(30)
        if (!known && !look(b) && b.notes.update == null) return null
        val u = b.notes.update?.takeIf { it.version != p.updateSkip && it.version != b.notes.failed } ?: return null
        if (p.updateMode == "tell") { if (!Store.of(context).told(u.version)) tell(context, b, u, t("upd_new", u.version)); return null } // the PC was faster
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

    /** Android would refuse a foreign file too, but only after its question. [over]: it has to fit over this version. */
    private fun ours(context: Context, apk: File, u: Update, over: Boolean = true): Boolean {
        val pm = context.packageManager
        @Suppress("DEPRECATION") val flag = if (Build.VERSION.SDK_INT >= 28) PackageManager.GET_SIGNING_CERTIFICATES else PackageManager.GET_SIGNATURES
        val new = pm.getPackageArchiveInfo(apk.path, flag) ?: return false
        val own = pm.getPackageInfo(context.packageName, flag)
        return new.packageName == context.packageName && new.versionName == u.version &&
            (!over || PackageInfoCompat.getLongVersionCode(new) >= PackageInfoCompat.getLongVersionCode(own)) && signers(own).let { it.isNotEmpty() && it == signers(new) }
    }

    @Suppress("DEPRECATION")
    private fun signers(p: PackageInfo): Set<String> = (if (Build.VERSION.SDK_INT >= 28) p.signingInfo?.apkContentsSigners else p.signatures).orEmpty().mapTo(HashSet()) { it.toCharsString() }

    private fun install(context: Context, b: Updates) {
        val u = b.notes.update ?: return
        show(b, Step.Installing)
        try {
            b.note { it.copy(going = u.version) }
            commit(context, b.apk, u.version, back = false)
        } catch (e: Exception) { // IOException, SecurityException, IllegalStateException
            b.note { it.copy(going = "") }
            show(b, error = t("upd_err_install", e.message.orEmpty()))
        }
    }

    /** Hands the file to Android. [InstallAnswer] hears how it went. */
    @SuppressLint("RequestInstallPackagesPolicy") // only in the build that is not for Google Play
    private fun commit(context: Context, apk: File, version: String, back: Boolean) {
        val installer = context.packageManager.packageInstaller
        installer.mySessions.forEach { s -> runCatching { installer.abandonSession(s.sessionId) } } // left over from a question nobody answered
        val params = PackageInstaller.SessionParams(PackageInstaller.SessionParams.MODE_FULL_INSTALL).apply {
            setAppPackageName(context.packageName); setSize(apk.length())
            if (Build.VERSION.SDK_INT >= 31) setRequireUserAction(PackageInstaller.SessionParams.USER_ACTION_NOT_REQUIRED)
        }
        val id = installer.createSession(params)
        installer.openSession(id).use { s ->
            s.openWrite("app.apk", 0, apk.length()).use { out -> apk.inputStream().use { it.copyTo(out) }; s.fsync(out) }
            // Android writes its answer into the intent, so it has to be changeable; it names our own receiver
            val answer = Intent(context, InstallAnswer::class.java).apply { if (back) putExtra(BACK, version) }
            s.commit(PendingIntent.getBroadcast(context, id, answer, PendingIntent.FLAG_UPDATE_CURRENT or if (Build.VERSION.SDK_INT >= 31) PendingIntent.FLAG_MUTABLE else 0).intentSender)
        }
    }

    /** Android's answer. After a success this process is usually gone already and [arrived] speaks. */
    internal fun answer(context: Context, intent: Intent) {
        val status = intent.getIntExtra(PackageInstaller.EXTRA_STATUS, PackageInstaller.STATUS_FAILURE)
        intent.getStringExtra(BACK)?.let { return answerBack(context, intent, status, it) }
        val b = box(context); val u = b.notes.update
        when (status) {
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

    private fun answerBack(context: Context, intent: Intent, status: Int, version: String) {
        if (status == PackageInstaller.STATUS_SUCCESS) return
        val question = if (status == PackageInstaller.STATUS_PENDING_USER_ACTION) IntentCompat.getParcelableExtra(intent, Intent.EXTRA_INTENT, Intent::class.java) else null
        if (question != null && visible) { context.startActivity(question.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); return }
        stayed(context)
        backShown.value = if (status == PackageInstaller.STATUS_FAILURE_ABORTED) null // the user said no
        else BackView(version, Step.Rest, error = if (status == PackageInstaller.STATUS_FAILURE_STORAGE) t("upd_err_space") else t("upd_err_install", intent.getStringExtra(PackageInstaller.EXTRA_STATUS_MESSAGE).orEmpty()))
    }

    /** The first start of a new version: say so and throw the file away. */
    internal fun arrived(context: Context) {
        if (!BuildConfig.UPDATER) return
        val b = box(context); val own = BuildConfig.VERSION_NAME
        val store = Store.of(context); val text = if (store.wentBackTo == own) "back_done" else if (b.notes.going == own) "upd_done" else ""
        if (text.isNotEmpty() && store.prefs().updateTellAfter) Notes.update(context, t(text, own))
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
