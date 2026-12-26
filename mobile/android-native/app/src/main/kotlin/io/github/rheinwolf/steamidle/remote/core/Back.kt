package io.github.rheinwolf.steamidle.remote.core

import io.github.rheinwolf.steamidle.remote.BuildConfig
import org.json.JSONArray
import org.json.JSONObject

/**
 * Going back to an older version of this app (v5.1.3), as the PC program does since v4.6.3 (`src/steam_idle/version_back.py`).
 *
 * Android never puts a lower version number over a higher one. Since [FREE] every version carries the same inner number, so these
 * replace each other in both directions and keep the data. Anything before needs the app gone first, and with it all its data.
 */
object Back {
    const val FREE = BuildConfig.FREE_SINCE
    /** On purpose no setting: nobody should skip the warning. */
    const val WAIT_SECONDS = 10
    /** The first version with an Android app. */
    const val FIRST = "3.0.8"
    /** From here on the app updates itself, and a fresh one does so by itself. */
    private const val CLIMBS = "4.9.0"
    val choices = listOf("stay", "quiet", "keep")

    fun possible(version: String, own: String, unfinished: Set<String>) =
        Versions.isNewer(own, version) && !Versions.isNewer(FIRST, version) && version !in unfinished

    /** The old version simply takes the place of this one. */
    fun swaps(version: String) = !Versions.isNewer(FREE, version)

    /** Text keys of what the user has to know, the most important first. */
    fun warnings(version: String): List<String> = if (swaps(version)) listOf("back_data", "back_swap", "back_note")
    else listOfNotNull("back_gone", "back_again", "back_climb".takeIf { !Versions.isNewer(CLIMBS, version) })

    /** How the old version treats updates. */
    fun held(mode: String, choice: String) = when {
        choice == "keep" -> mode
        choice == "quiet" || mode == "off" -> "off"
        else -> "tell"
    }

    /** Written down before the old version starts. [old]: the note of an earlier step down, which knows more than the settings of today. */
    fun note(prefs: JSONObject, pcs: JSONArray, to: String, choice: String, own: String, old: JSONObject? = null): JSONObject {
        val higher = old?.takeIf { Versions.isNewer(it.text("from"), own) }
        val mode = Prefs.of(prefs).updateMode
        return JSONObject().put("from", higher?.text("from") ?: own).put("to", to).put("held", held(mode, choice))
            // after two steps down the mode of today is only the one the first step set
            .put("mode", if (higher != null && higher.text("held") == mode) higher.text("mode") else mode)
            .put("prefs", if (higher == null) prefs else filled(prefs, higher.obj("prefs")))
            .put("pcs", if (higher == null) pcs else filled(pcs, higher.optJSONArray("pcs") ?: JSONArray()))
    }

    fun due(note: JSONObject, own: String) = !Versions.isNewer(note.text("from"), own)

    /** What the old version dropped comes back; what it knew stays as it is now. */
    fun filled(now: JSONObject, before: JSONObject): JSONObject = JSONObject(now.toString()).also { out -> before.keys().forEach { if (!out.has(it)) out.put(it, before.get(it)) } }

    /** The same for every PC that is still paired. A mailbox that was removed meanwhile stays removed. */
    fun filled(now: JSONArray, before: JSONArray): JSONArray {
        val known = before.objects().associateBy { it.text("id") }
        return JSONArray(now.objects().map { pc -> known[pc.text("id")]?.let { filled(pc, JSONObject(it.toString()).apply { remove("relay") }) } ?: pc })
    }

    /** The settings for this version again. Whoever changed the updates in the old version meant it. */
    fun restored(prefs: JSONObject, note: JSONObject): JSONObject {
        val out = filled(prefs, note.obj("prefs"))
        return if (Prefs.of(prefs).updateMode == note.text("held")) out.put("updateMode", note.text("mode")) else out
    }
}
