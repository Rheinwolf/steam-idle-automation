package io.github.rheinwolf.steamidle.remote.core

import android.util.AtomicFile
import io.github.rheinwolf.steamidle.remote.BuildConfig
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import okhttp3.OkHttpClient
import okhttp3.Request
import org.json.JSONArray
import org.json.JSONObject
import java.io.File
import java.io.IOException
import java.util.concurrent.TimeUnit

object Versions : Comparator<String> {
    private val form = Regex("(\\d+)\\.(\\d+)(?:\\.(\\d+))?")
    private fun parse(s: String) = form.find(s)?.groupValues?.drop(1)?.map { it.toIntOrNull() ?: 0 } ?: listOf(0, 0, 0)
    override fun compare(one: String, other: String): Int = parse(one).zip(parse(other)).map { (a, b) -> a.compareTo(b) }.firstOrNull { it != 0 } ?: 0
    fun isNewer(latest: String, current: String) = compare(latest, current) > 0
}

/** One version. [parts] = program to Markdown text; empty: nothing changed in what is shown. */
data class LogEntry(val version: String, val date: String = "", val parts: List<Pair<String, String>> = emptyList()) {
    /** Every word of the search is somewhere in this version. */
    fun matches(words: String): Boolean {
        val text = (listOf(version, date) + parts.map { it.second }).joinToString(" ").lowercase()
        return words.lowercase().split(Regex("\\s+")).all { it in text }
    }
}

/** kind: h2 version, h3 program, h4 heading, li item, p text; spans: text to style '', b, code, i */
data class MdLine(val kind: String, val spans: List<Pair<String, String>>)

/** Reads the project's change logs. Same rules as `src/steam_idle/changelog.py`, checked against `tests/fixtures/shared/changelog.json`. */
object ChangeLogs {
    val files = linkedMapOf("shared" to "CHANGELOG.md", "python" to "CHANGELOG-Python.md", "flutter" to "CHANGELOG-Flutter.md", "mobile" to "CHANGELOG-Mobile.md")
    private val languages = setOf("de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi", "id", "vi", "th", "bn", "ur", "es-419", "pt-PT", "ms", "cs", "hu", "ro", "sv", "el", "bg", "da", "fi", "nb", "hr", "sk", "lt", "sl", "lv", "et", "ga")
    private val head = Regex("^## \\[(\\d{1,9}\\.\\d{1,9}\\.\\d{1,9})](.*)$")
    private val date = Regex("\\d{4}-\\d{2}-\\d{2}")
    private val testLine = Regex("^- \\*\\*[^*]{1,30}\\*\\*\\s*[:：]?\\s*\\+\\d")
    private val link = Regex("\\[([^]]+)]\\(([^)\\s]+)\\)")
    private val inline = Regex("\\*\\*(.+?)\\*\\*|`([^`]+)`|\\*([^*\\s][^*]*)\\*")
    private val heading = Regex("^(#{1,6}) +(.*)$")
    private val item = Regex("^\\s*[-*] +(.*)$")

    /** A dialect has no change logs of its own: those of its language. */
    fun path(kind: String, language: String) =
        (Texts.dialects[language]?.of ?: language).let { if (it in languages) "docs/i18n/$it/${files[kind]}" else (if (kind == "shared") "" else "docs/") + files.getValue(kind) }

    /** Who a part concerns, '' = says nothing. */
    fun title(kind: String, version: String): String = when (kind) {
        "python" -> "🖥️ ${t("app_desktop")}"
        "flutter" -> "🎯 ${t("app_desktop")} (Flutter)"
        "mobile" -> "📱 ${t("app_phone")}"
        else -> if (Versions.isNewer(version, "2.2.8")) "✨ ${t("app_desktop")} + ${t("app_phone")}" else ""
    }

    /** version -> (date, text) of one change log */
    fun parse(text: String): Map<String, Pair<String, String>> {
        val out = LinkedHashMap<String, Pair<String, String>>()
        var version = ""; var day = ""; var lines = ArrayList<String>()
        for (line in text.lines() + "## [0.0.0]") {
            val h = head.find(line)
            if (h == null) { lines.add(line); continue }
            if (version.isNotEmpty() && version !in out) out[version] = day to lines.joinToString("\n").trim()
            version = h.groupValues[1]; day = date.find(h.groupValues[2])?.value.orEmpty(); lines = ArrayList()
        }
        return out
    }

    /** Without the sentence that only points to the shared log and, unless wanted, without the test lines. */
    fun tidy(text: String, tests: Boolean = false): String = text.lines()
        .filter { !("CHANGELOG.md)" in it && it.firstOrNull() !in setOf('-', '#', ' ')) && (tests || !testLine.containsMatchIn(it)) }
        .joinToString("\n").trim()
        .replace(link) { if (it.groupValues[2].startsWith("https://")) it.value else it.groupValues[1] }

    /** All versions up to [upto], newest first. A version that only changed another program stays in, without text. */
    fun build(texts: Map<String, String>, upto: String, own: String = "mobile", others: Boolean = false, tests: Boolean = false): List<LogEntry> {
        val logs = files.keys.associateWith { parse(texts[it].orEmpty()) }
        val shown = listOf("shared", own) + if (others) files.keys.filter { it != "shared" && it != own } else emptyList()
        return logs.values.flatMap { it.keys }.distinct().filter { !Versions.isNewer(it, upto) }.sortedWith(Versions.reversed()).map { v ->
            LogEntry(
                v, logs.values.firstNotNullOfOrNull { log -> log[v]?.first?.ifEmpty { null } }.orEmpty(),
                shown.mapNotNull { kind -> tidy(logs.getValue(kind)[v]?.second.orEmpty(), tests).ifEmpty { null }?.let { kind to it } },
            )
        }
    }

    /** What a version brings, in one line: its headings without the "Added –" in front, else the first thing that stands there. */
    fun gist(text: String): String {
        fun plain(line: MdLine) = line.spans.joinToString("") { it.first }.trim()
        val all = lines(tidy(text))
        val heads = all.filter { it.kind == "h3" }.map { plain(it).substringAfter(" – ", "").trim() }.filter(String::isNotEmpty)
        val one = if (heads.isNotEmpty()) heads.joinToString(" · ") else all.firstOrNull { it.kind == "li" || it.kind == "p" }?.let(::plain).orEmpty()
        return if (one.length <= GIST) one else one.take(GIST - 1).trimEnd() + "…"
    }
    private const val GIST = 160

    fun lines(text: String): List<MdLine> = text.lines().map { raw -> raw.replace(link) { it.groupValues[1] }.trimEnd() }.filter { it.isNotBlank() }.map { line ->
        val h = heading.find(line); val li = item.find(line)
        val body = h?.groupValues?.get(2) ?: li?.groupValues?.get(1) ?: line.trim()
        val spans = ArrayList<Pair<String, String>>()
        var pos = 0
        for (m in inline.findAll(body)) {
            if (m.range.first > pos) spans += body.substring(pos, m.range.first) to ""
            val which = (1..3).first { m.groups[it] != null }
            spans += m.groupValues[which] to listOf("b", "code", "i")[which - 1]
            pos = m.range.last + 1
        }
        if (pos < body.length) spans += body.substring(pos) to ""
        MdLine(if (h != null) "h${h.groupValues[1].length.coerceIn(2, 4)}" else if (li != null) "li" else "p", spans)
    }
}

/** What lies on this phone: the files by path, their ETags and which versions are not finished yet. */
class LogCache(val files: MutableMap<String, String> = HashMap(), val tags: MutableMap<String, String> = HashMap(), var unfinished: Set<String> = emptySet()) {
    /** The texts to show in [language], English where there is no translation (then the second value is true). */
    fun texts(language: String): Pair<Map<String, String>, Boolean> {
        var english = false
        val out = ChangeLogs.files.keys.mapNotNull { kind ->
            val own = files[ChangeLogs.path(kind, language)].orEmpty(); val en = files[ChangeLogs.path(kind, "en")].orEmpty()
            if (own.isEmpty() && en.isEmpty()) return@mapNotNull null
            if (own.isEmpty()) english = true
            kind to own.ifEmpty { en }
        }.toMap()
        return out to english
    }
    fun json(): JSONObject = JSONObject().put("files", JSONObject(files as Map<*, *>)).put("tags", JSONObject(tags as Map<*, *>)).put("unfinished", JSONArray(unfinished))

    companion object {
        fun of(j: JSONObject): LogCache {
            fun map(key: String) = j.obj(key).let { o -> o.keys().asSequence().associateWithTo(HashMap()) { k -> o.text(k) } }
            return LogCache(map("files"), map("tags"), j.optJSONArray("unfinished")?.let { a -> (0 until a.length()).mapTo(HashSet()) { a.optString(it) } }.orEmpty())
        }
    }
}

/** Fetches the change log from GitHub. Nothing about the user or the PC is sent along. */
class LogLoader(folder: File, private val fetch: suspend (url: String, tag: String) -> Answer = ::github) {
    private val file = AtomicFile(File(folder, "changelog.json"))

    suspend fun stored(): LogCache = withContext(Dispatchers.IO) { runCatching { LogCache.of(JSONObject(String(file.readFully()))) }.getOrElse { LogCache() } }

    /** The newest texts. true = at least one file could not be fetched; what was there stays. */
    suspend fun load(language: String, others: Boolean): Pair<LogCache, Boolean> {
        val cache = stored()
        var offline = false
        for (kind in ChangeLogs.files.keys) {
            if (!others && kind != "shared" && kind != "mobile") continue
            for (path in setOf(ChangeLogs.path(kind, language), ChangeLogs.path(kind, "en"))) {
                val got = try {
                    fetch(BuildConfig.LOG_FILES + path, if (path in cache.files) cache.tags[path].orEmpty() else "")
                } catch (_: IOException) { offline = true; break }
                if (got.code == 404) { cache.files.remove(path); cache.tags.remove(path); continue } // no translation: the English one
                if (got.code == 200) { cache.files[path] = String(got.body); cache.tags[path] = got.tag } else if (got.code != 304) offline = true
                break
            }
        }
        if (!offline) runCatching { // a "pre-release" on GitHub is still being built; without an answer the marks stay as they were
            val got = fetch(BuildConfig.UPDATE_LIST, "") // the same list the updates come from, on the emulator the pretend one
            if (got.code == 200) cache.unfinished = JSONArray(String(got.body)).objects().filter { it.optBoolean("prerelease") }.mapTo(HashSet()) { it.text("tag_name").removePrefix("v") }
        }.onFailure { if (it is kotlinx.coroutines.CancellationException) throw it }
        withContext(Dispatchers.IO) {
            runCatching { val out = file.startWrite(); out.write(cache.json().toString().toByteArray()); file.finishWrite(out) }
        }
        return cache to offline
    }
}

private val line = OkHttpClient.Builder().callTimeout(30, TimeUnit.SECONDS).build()
private fun ask(url: String) = Request.Builder().url(url).header("User-Agent", "SteamIdleRemote")
internal suspend fun github(url: String, tag: String): Answer = line.newCall(ask(url).apply { if (tag.isNotEmpty()) header("If-None-Match", tag) }.build()).answer(4L * 1024 * 1024)
/** A file may take longer than a text. */
internal suspend fun githubFile(url: String, to: File, most: Long, progress: (Long) -> Unit) = line.newBuilder().callTimeout(15, TimeUnit.MINUTES).build().newCall(ask(url).build()).save(to, most, progress)
