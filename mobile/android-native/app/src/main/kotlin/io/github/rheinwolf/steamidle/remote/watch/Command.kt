package io.github.rheinwolf.steamidle.remote.watch

import android.app.Activity
import android.app.KeyguardManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.os.Build
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.widget.Toast
import androidx.core.content.pm.ShortcutInfoCompat
import androidx.core.content.pm.ShortcutManagerCompat
import androidx.core.graphics.drawable.IconCompat
import androidx.work.CoroutineWorker
import androidx.work.ExistingWorkPolicy
import androidx.work.OneTimeWorkRequestBuilder
import androidx.work.OutOfQuotaPolicy
import androidx.work.WorkManager
import androidx.work.WorkerParameters
import androidx.work.workDataOf
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.ApiError
import io.github.rheinwolf.steamidle.remote.core.Offline
import io.github.rheinwolf.steamidle.remote.core.Refused
import io.github.rheinwolf.steamidle.remote.core.Status
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay

/** What the phone can tell a PC without opening the app (v3.1.4): the counterpart of Siri and Shortcuts on the iPhone. */
object Command {
    const val STATUS = "status"
    const val PLAYTIME = "playtime"
    const val FREE = "free"
    const val STOP = "stop"

    /** What to send to the PC for [name], going by what it does right now. */
    fun actions(name: String, s: Status): List<String> = when (name) {
        PLAYTIME -> listOf(if (s.playtime.running) "playtime_stop" else "playtime_start")
        FREE -> listOf(if (s.free.running) "free_stop" else "free_start")
        STOP -> listOfNotNull("playtime_stop".takeIf { s.playtime.running }, "achievements_stop".takeIf { s.achievements.running }, "free_stop".takeIf { s.free.running })
        else -> emptyList()
    }

    /** The state of the PC as one or two sentences. */
    fun sentence(name: String, s: Status): String {
        val p = s.playtime
        if (!p.running && !s.achievements.running && !s.free.running) return t("lv_nothing")
        return listOf(t("lv_sentence", name, Math.round(p.progress * 100), p.done, p.total), if (p.eta.any { it.isDigit() }) t("lv_left", p.eta) else "").filter { it.isNotEmpty() }.joinToString(" ")
    }

    /** Does it and says what came of it. [pc]: '' = the one the app would open. */
    suspend fun run(context: Context, name: String, pc: String = ""): String {
        val store = Store.of(context); val prefs = store.prefs(); val pcs = store.inView()
        val one = if (pc.isNotEmpty()) pcs.firstOrNull { it.id == pc } else pcs.firstOrNull { it.id == prefs.startPc(pcs.map { p -> p.id }) } ?: pcs.firstOrNull { it.id == prefs.lastOpen } ?: pcs.firstOrNull()
        one ?: return t("in_no_pc")
        Api.use(prefs)
        return try {
            val api = news(context, store).api(one); val s = api.status()
            if (name == STATUS) return sentence(one.name, s)
            val said = actions(name, s).map { api.action(it) }
            if (said.isEmpty()) return t("lv_nothing")
            "${one.name}: ${said.last().ifEmpty { t("sent") }}"
        } catch (e: ApiError) {
            when (e) { is Refused -> e.message.orEmpty(); is Offline -> t("err_offline"); else -> t("fleet_out_title") }
        }
    }

    /** In the background: Android may close the app any moment, but not this. */
    fun send(context: Context, name: String, pc: String = "") {
        val work = OneTimeWorkRequestBuilder<CommandWork>().setInputData(workDataOf("name" to name, "pc" to pc))
        if (Build.VERSION.SDK_INT >= 31) work.setExpedited(OutOfQuotaPolicy.RUN_AS_NON_EXPEDITED_WORK_REQUEST) // before that it would need a notification
        WorkManager.getInstance(context).enqueueUniqueWork("command", ExistingWorkPolicy.APPEND_OR_REPLACE, work.build())
    }

    /** The button on the live progress. Android asks for the phone's lock first. */
    fun stopButton(context: Context, pc: String): PendingIntent = PendingIntent.getBroadcast(
        context, pc.hashCode(), Intent(context, StopAll::class.java).putExtra(Notes.EXTRA_PC, pc), PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
    )
}

class CommandWork(context: Context, params: WorkerParameters) : CoroutineWorker(context, params) {
    override suspend fun doWork(): Result {
        val name = inputData.getString("name").orEmpty()
        val said = Command.run(applicationContext, name, inputData.getString("pc").orEmpty())
        Handler(Looper.getMainLooper()).post { Toast.makeText(applicationContext, said, Toast.LENGTH_LONG).show() }
        if (name != Command.STATUS) { delay(700); Watching.sync(applicationContext) } // by then the PC shows it
        return Result.success()
    }
}

/** "Stop everything" on the live progress. */
class StopAll : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        // on the lock screen anybody could press it
        if (!context.getSystemService(KeyguardManager::class.java).isDeviceLocked) Command.send(context.applicationContext, Command.STOP, intent.getStringExtra(Notes.EXTRA_PC).orEmpty())
    }
}

/** A long press on the app's icon offers these; the user can also drag them out as icons of their own. Not open to other apps. */
class ShortcutActivity : Activity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        intent.getStringExtra(NAME)?.let { Command.send(applicationContext, it) }
        finish()
    }
    companion object { const val NAME = "name" }
}

object Shortcuts {
    /** Also gives them their names again after a change of the phone's language. */
    fun offer(context: Context) {
        val all = listOf(
            Triple(Command.STATUS, "in_status", R.drawable.ic_shortcut_status), Triple(Command.PLAYTIME, "in_switch_playtime", R.drawable.ic_shortcut_play),
            Triple(Command.FREE, "in_switch_free", R.drawable.ic_shortcut_free), Triple(Command.STOP, "in_stop_all", R.drawable.ic_shortcut_stop),
        ).mapIndexed { i, (name, label, icon) ->
            ShortcutInfoCompat.Builder(context, name).setShortLabel(t(label)).setLongLabel(t(label)).setIcon(IconCompat.createWithResource(context, icon)).setRank(i)
                .setIntent(Intent(context, ShortcutActivity::class.java).setAction(Intent.ACTION_VIEW).putExtra(ShortcutActivity.NAME, name).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TASK)).build()
        }
        runCatching { ShortcutManagerCompat.setDynamicShortcuts(context, all.take(ShortcutManagerCompat.getMaxShortcutCountPerActivity(context))) } // some launchers have none
    }
}
