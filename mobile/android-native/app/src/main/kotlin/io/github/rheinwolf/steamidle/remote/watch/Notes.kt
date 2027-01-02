package io.github.rheinwolf.steamidle.remote.watch

import android.Manifest
import android.app.Notification
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.net.ConnectivityManager
import android.net.NetworkCapabilities
import android.os.Build
import androidx.core.app.NotificationChannelCompat
import androidx.core.app.NotificationCompat
import androidx.core.app.NotificationManagerCompat
import androidx.core.content.ContextCompat
import io.github.rheinwolf.steamidle.remote.BuildConfig
import io.github.rheinwolf.steamidle.remote.MainActivity
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Demo
import io.github.rheinwolf.steamidle.remote.core.Game
import io.github.rheinwolf.steamidle.remote.core.LogLoader
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.Status
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.t

fun Context.allowed(permission: String) = ContextCompat.checkSelfPermission(this, permission) == PackageManager.PERMISSION_GRANTED

/** Android 17 lets an app into the home network only when the user agrees. */
val Context.mayUseHome get() = Build.VERSION.SDK_INT < 37 || allowed(Manifest.permission.ACCESS_LOCAL_NETWORK)
/** A VPN is on, which often blocks the way to a PC in the same Wi-Fi. */
val Context.vpn: Boolean get() = getSystemService(ConnectivityManager::class.java).run { getNetworkCapabilities(activeNetwork)?.hasTransport(NetworkCapabilities.TRANSPORT_VPN) == true }
val Context.mayNotify get() = NotificationManagerCompat.from(this).areNotificationsEnabled()

fun news(context: Context, store: Store = Store.of(context)) = News(store, connected = { pc -> context.canReach(pc) }, ring = { pc, letter -> Notes.letter(context, pc, letter) }, changed = { Watching.sync(context); Updater.sync(context) },
    logs = { LogLoader(context.filesDir).load(Texts.language, others = true).first.texts(Texts.language).first },
    release = { Notes.version(context, it); if (store.prefs().updateMode == "tell") Notes.updateGone(context) }) { pc, id, body, alarm -> Notes.show(context, pc, id, body, alarm) }

/** Without a network, or without the permission for the home network, nothing can be said about the PC. */
private fun Context.canReach(pc: Pc): Boolean =
    getSystemService(ConnectivityManager::class.java).activeNetwork != null && (pc.relay != null || mayUseHome || Reach.of(pc.host, false) != Reach.Home)

object Notes {
    private const val ACTIVITY = "pc_activity"
    private const val OFFLINE = "pc_offline"
    private const val LINE = "pc_line"
    private const val CHAT = "pc_chat"
    const val EXTRA_PC = "pc"
    const val EXTRA_CHAT = "chat"
    private const val UPDATE = "app_update"
    private const val VERSION = "new_version"
    private const val UPDATE_NOTE = 4900

    /** Also gives the channels their names again after a change of the phone's language. */
    private fun channels(context: Context) = NotificationManagerCompat.from(context).createNotificationChannelsCompat(
        listOf(
            NotificationChannelCompat.Builder(ACTIVITY, NotificationManagerCompat.IMPORTANCE_DEFAULT).setName(t("n_channel")).build(),
            NotificationChannelCompat.Builder(OFFLINE, NotificationManagerCompat.IMPORTANCE_HIGH).setName(t("n_channel_offline")).build(),
            NotificationChannelCompat.Builder(VERSION, NotificationManagerCompat.IMPORTANCE_DEFAULT).setName(t("nt_version")).build(),
            NotificationChannelCompat.Builder(CHAT, NotificationManagerCompat.IMPORTANCE_HIGH).setName(t("ch_title")).build(),
            // the lowest that a Live Update may have: no sound, nothing jumps up
            NotificationChannelCompat.Builder(LINE, NotificationManagerCompat.IMPORTANCE_LOW).setName(t("push_line")).setShowBadge(false).build(),
        ) + if (BuildConfig.UPDATER) listOf(NotificationChannelCompat.Builder(UPDATE, NotificationManagerCompat.IMPORTANCE_LOW).setName(t("upd_title")).build()) else emptyList(),
    )

    private fun open(context: Context, page: String = "") = PendingIntent.getActivity(
        context, page.hashCode(), Intent(context, MainActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP).putExtra(MainActivity.PAGE, page), PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
    )

    fun show(context: Context, pc: Pc, id: Int, body: String, alarm: Boolean) {
        channels(context)
        val note = NotificationCompat.Builder(context, if (id == News.OFFLINE) OFFLINE else ACTIVITY)
            .setSmallIcon(R.drawable.ic_notification).setContentTitle(pc.name).setContentText(body).setStyle(NotificationCompat.BigTextStyle().bigText(body))
            .setAutoCancel(true).setContentIntent(open(context)).setSilent(id == News.OFFLINE && !alarm).build()
        try {
            NotificationManagerCompat.from(context).notify(pc.id, id, note)
        } catch (_: SecurityException) { } // not allowed: the user's choice
    }

    /** New versions of the program; a tap opens "What's new". */
    fun version(context: Context, note: VersionNote) {
        channels(context)
        try {
            NotificationManagerCompat.from(context).notify(VERSION, note.versions.first().hashCode(), NotificationCompat.Builder(context, VERSION).setSmallIcon(R.drawable.ic_notification)
                .setContentTitle(note.title).setContentText(note.text).setStyle(NotificationCompat.BigTextStyle().bigText(note.text)).setAutoCancel(true).setContentIntent(open(context, MainActivity.CHANGES)).build())
        } catch (_: SecurityException) { } // not allowed: the user's choice
    }

    private fun tag(pc: String) = "chat $pc"

    /** One per chat, a newer message takes the place of the older one. A tap opens the chat. */
    fun letter(context: Context, pc: Pc, letter: Letter) {
        channels(context)
        val go = Intent(context, MainActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP).putExtra(EXTRA_PC, pc.id).putExtra(EXTRA_CHAT, letter.chat)
        val number = letter.chat.hashCode()
        fun note() = NotificationCompat.Builder(context, CHAT).setSmallIcon(R.drawable.ic_notification).setCategory(NotificationCompat.CATEGORY_MESSAGE)
        val note = note().setContentTitle(letter.title).setContentText(letter.text).setStyle(NotificationCompat.BigTextStyle().bigText(letter.text))
            .setVisibility(NotificationCompat.VISIBILITY_PRIVATE).setPublicVersion(note().setContentTitle(t("ch_title")).setContentText(t("ch_note_one")).build())
            .setAutoCancel(true).setContentIntent(PendingIntent.getActivity(context, "${pc.id} $number".hashCode(), go, PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT)).build()
        try {
            NotificationManagerCompat.from(context).notify(tag(pc.id), number, note)
        } catch (_: SecurityException) { } // not allowed: the user's choice
    }

    /** The user reads this chat now. */
    fun readChat(context: Context, pc: String, chat: String) = NotificationManagerCompat.from(context).run { cancel(tag(pc), chat.hashCode()); cancel(tag(pc), "".hashCode()) }

    /** About a new version of this app; a tap opens "What's new", where the button is. */
    fun update(context: Context, text: String) {
        channels(context)
        try {
            NotificationManagerCompat.from(context).notify(UPDATE_NOTE, NotificationCompat.Builder(context, UPDATE).setSmallIcon(R.drawable.ic_notification)
                .setContentTitle(t("upd_title")).setContentText(text).setStyle(NotificationCompat.BigTextStyle().bigText(text)).setAutoCancel(true).setContentIntent(open(context, MainActivity.CHANGES)).build())
        } catch (_: SecurityException) { }
    }
    fun updateGone(context: Context) = NotificationManagerCompat.from(context).cancel(UPDATE_NOTE)

    /** What the live progress is about: the first thing that runs and that the user wants to see, null = nothing. */
    fun part(s: Status?, p: Prefs): String? = when {
        s == null || !p.liveUpdate -> null
        s.playtime.running && p.livePlaytime -> "playtime"
        s.achievements.running && p.liveAchievements -> "achievements"
        s.free.running && p.liveFree -> "free"
        else -> null
    }

    /** The running game that reaches its goal first, and when. */
    fun next(s: Status, now: Long): Pair<Game, Long>? = if (s.playtime.standby || s.playtime.paused.isNotEmpty()) null else s.active.filter { it.mode == "playtime" }.mapNotNull { g ->
        val left = (g.targetHours ?: return@mapNotNull null) - (g.hours ?: return@mapNotNull null)
        // the hours of the demo pass in a minute
        if (left <= 0 || left > 100_000) null else g to now + (left * if (Demo.isDemo(g.appid)) 60_000 else 3_600_000).toLong()
    }.minByOrNull { it.second }

    /** The note Android demands for the open line. While the PC works it becomes a Live Update with its progress, the way the user wants it. */
    fun line(context: Context, lines: List<Line>, prefs: Prefs, now: Long = System.currentTimeMillis()): Notification {
        channels(context)
        val names = { ok: Boolean -> lines.filter { it.ok == ok && it.name.isNotEmpty() }.joinToString { it.name } }
        val text = listOfNotNull(names(true).ifEmpty { null }?.let { t("push_line_on", it) }, names(false).ifEmpty { null }?.let { t("push_line_wait", it) }).joinToString("\n").ifEmpty { "…" }
        val b = NotificationCompat.Builder(context, LINE).setSmallIcon(R.drawable.ic_notification).setContentIntent(open(context))
            .setOngoing(true).setOnlyAlertOnce(true).setForegroundServiceBehavior(NotificationCompat.FOREGROUND_SERVICE_DEFERRED)
        val busy = lines.firstOrNull { part(it.status, prefs) != null }
        val st: Status = busy?.status ?: return b.setContentTitle(t("push_line")).setContentText(text).setStyle(NotificationCompat.BigTextStyle().bigText(text)).build()
        val p = st.playtime; val a = st.achievements; val f = st.free
        val achievements = "${t("sec_achievements")} ${a.unlocked} / ${a.total}"; val free = "${t("sec_free")} ${f.claimed} / ${f.claimed + f.waiting}"
        val also = listOfNotNull(achievements.takeIf { a.running && prefs.liveAchievements }, free.takeIf { f.running && prefs.liveFree })
        val (title, words, share) = when (part(st, prefs)) {
            "playtime" -> Triple(t("d_rate", p.active), listOf(t("d_done_of", p.done, p.total), p.eta) + also, p.progress)
            "achievements" -> Triple(achievements, listOf(a.eta) + also.drop(1), a.progress)
            else -> Triple(free, emptyList(), if (f.claimed + f.waiting > 0) f.claimed.toFloat() / (f.claimed + f.waiting) else 0f)
        }
        val part = Math.round(share * 100)
        if (prefs.liveClock && prefs.livePlaytime && p.running) next(st, now)?.let { (game, at) ->
            b.setSubText(game.name).setWhen(at).setShowWhen(true).setUsesChronometer(true).setChronometerCountDown(true)
        }
        if (prefs.liveButton && st.me?.may("playtime_stop") != false)
            b.addAction(NotificationCompat.Action.Builder(R.drawable.ic_stop, t("lv_stop"), Command.stopButton(context, busy.id)).setAuthenticationRequired(true).build())
        return b.setContentTitle("${busy.name} · $title")
            .setContentText(words.filter { it.isNotEmpty() }.joinToString(" · "))
            .setStyle(NotificationCompat.ProgressStyle().setProgress(part).setProgressSegments(listOf(NotificationCompat.ProgressStyle.Segment(100))))
            .setShortCriticalText("$part %").setRequestPromotedOngoing(true).build()
    }
}
