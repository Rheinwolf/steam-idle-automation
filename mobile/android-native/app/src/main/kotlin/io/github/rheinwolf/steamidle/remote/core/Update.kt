package io.github.rheinwolf.steamidle.remote.core

import android.util.AtomicFile
import io.github.rheinwolf.steamidle.remote.BuildConfig
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.json.JSONArray
import org.json.JSONObject
import java.io.File
import java.io.IOException

/** A newer version and its file for this phone. */
data class Update(val version: String, val url: String, val size: Long, val sha256: String) {
    fun json(): JSONObject = JSONObject().put("version", version).put("url", url).put("size", size).put("sha256", sha256)

    companion object {
        private val number = Regex("^v(\\d{1,9}\\.\\d{1,9}\\.\\d{1,9})$")
        private val hash = Regex("^sha256:([0-9a-f]{64})$")
        const val MOST = 200L * 1024 * 1024

        fun of(j: JSONObject?): Update? = j?.let { Update(it.text("version"), it.text("url"), it.optLong("size"), it.text("sha256")) }?.takeIf { it.version.isNotEmpty() && it.sha256.length == 64 }

        /**
         * The newest finished version after [own], null = there is none. A release that is still being built ("pre-release")
         * or has no Android file yet does not count, and neither does a file that lies elsewhere or has no checksum.
         */
        fun newest(releases: JSONArray, own: String, files: String = BuildConfig.UPDATE_FILES): Update? = releases.objects().mapNotNull { r ->
            finished(r, files)?.takeIf { Versions.isNewer(it.version, own) }
        }.maxWithOrNull { a, b -> Versions.compare(a.version, b.version) }

        /** The Android file of one release, by the same rules. */
        fun finished(r: JSONObject, files: String = BuildConfig.UPDATE_FILES): Update? {
            val version = number.find(r.text("tag_name"))?.groupValues?.get(1) ?: return null
            if (r.optBoolean("prerelease") || r.optBoolean("draft")) return null
            val file = r.optJSONArray("assets")?.objects()?.firstOrNull { it.text("name") == Update.file(version) } ?: return null
            val sum = hash.find(file.text("digest"))?.groupValues?.get(1) ?: return null
            return Update(version, file.text("browser_download_url"), file.optLong("size"), sum).takeIf { it.url.startsWith(files) && it.size in 1..MOST }
        }

        fun file(version: String) = "SteamIdleAutomation-v$version-Android.apk"

        /** Minutes until the quiet hours from 2 to 5 at night, 0 = they are now. */
        fun untilNight(hour: Int, minute: Int): Long = if (hour in 2..4) 0 else (((2 - hour + 24) % 24) * 60 - minute).toLong()
    }
}

/** What this phone remembers about updates. [told]: a message went out, [failed]: do not try again by itself, [going]: handed to Android. */
data class UpdateNotes(val checked: Long = 0, val update: Update? = null, val told: String = "", val failed: String = "", val going: String = "") {
    fun json(): JSONObject = JSONObject().put("checked", checked).put("update", update?.json() ?: JSONObject.NULL).put("told", told).put("failed", failed).put("going", going)

    companion object {
        fun of(j: JSONObject) = UpdateNotes(j.optLong("checked"), Update.of(j.optJSONObject("update")), j.text("told"), j.text("failed"), j.text("going"))
    }
}

/** Finds and fetches updates; installing is Android's part. Nothing about the user or the PC is sent along. */
class Updates(
    folder: File, private val own: String = BuildConfig.VERSION_NAME,
    private val fetch: suspend (url: String, tag: String) -> Answer = ::github,
    private val save: suspend (url: String, to: File, most: Long, progress: (Long) -> Unit) -> Unit = ::githubFile,
) {
    private val folder = File(folder, "update")
    private val notesFile = AtomicFile(File(this.folder, "notes.json"))
    val apk = File(this.folder, "app.apk")
    /** An older version the user wants back. */
    val old = File(this.folder, "old.apk")

    /** An update that arrived in the meantime, by whatever way, is none any more. */
    var notes: UpdateNotes = runCatching { UpdateNotes.of(JSONObject(String(notesFile.readFully()))) }.getOrElse { UpdateNotes() }
        .let { n -> if (n.update != null && !Versions.isNewer(n.update.version, own)) n.copy(update = null) else n }
        private set

    @Synchronized fun note(change: (UpdateNotes) -> UpdateNotes) {
        notes = change(notes)
        folder.mkdirs()
        runCatching { val out = notesFile.startWrite(); out.write(notes.json().toString().toByteArray()); notesFile.finishWrite(out) }
    }

    /** The file of the known update lies here, whole. */
    val ready: Boolean get() = notes.update.let { it != null && apk.length() == it.size && sum(apk) == it.sha256 }

    fun clean() { apk.delete(); old.delete(); part.delete() }
    private val part get() = File(folder, "app.part")
    private fun sum(file: File) = file.inputStream().use { sha256(it) }

    /** Asks GitHub for the newest version. */
    suspend fun look(): Update? {
        val got = fetch(BuildConfig.UPDATE_LIST, "")
        if (got.code != 200) throw IOException("HTTP ${got.code}")
        val found = try { Update.newest(JSONArray(String(got.body)), own) } catch (e: org.json.JSONException) { throw IOException(e) }
        withContext(Dispatchers.IO) { note { it.copy(checked = System.currentTimeMillis(), update = found) } }
        return found
    }

    /** The release of exactly this version, null = there is none, or none that is finished and has an Android file. */
    suspend fun find(version: String): Update? {
        val got = fetch(BuildConfig.UPDATE_LIST.substringBefore('?') + "/tags/v$version", "")
        if (got.code == 404) return null
        if (got.code != 200) throw IOException("HTTP ${got.code}")
        return try { Update.finished(JSONObject(String(got.body)))?.takeIf { it.version == version } } catch (e: org.json.JSONException) { throw IOException(e) }
    }

    /** Fetches a file; only a whole and genuine one gets its final name. false = it is not what GitHub announced. */
    suspend fun load(u: Update? = notes.update, to: File = apk, progress: (Float) -> Unit): Boolean = withContext(Dispatchers.IO) {
        if (u == null) return@withContext false
        folder.mkdirs(); clean()
        try {
            save(u.url, part, u.size) { progress((it.toFloat() / u.size).coerceIn(0f, 1f)) }
            part.length() == u.size && sum(part) == u.sha256 && part.renameTo(to)
        } finally { part.delete() }
    }
}
