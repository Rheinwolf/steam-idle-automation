package io.github.rheinwolf.steamidle.remote

import android.content.Context
import android.content.Intent
import android.content.pm.PackageInstaller
import androidx.test.core.app.ApplicationProvider
import io.github.rheinwolf.steamidle.remote.core.Answer
import io.github.rheinwolf.steamidle.remote.core.Back
import io.github.rheinwolf.steamidle.remote.core.LogLoader
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.Update
import io.github.rheinwolf.steamidle.remote.core.Updates
import io.github.rheinwolf.steamidle.remote.core.Versions
import io.github.rheinwolf.steamidle.remote.core.hex
import io.github.rheinwolf.steamidle.remote.core.sha256
import io.github.rheinwolf.steamidle.remote.watch.BackView
import io.github.rheinwolf.steamidle.remote.watch.InstallAnswer
import io.github.rheinwolf.steamidle.remote.watch.Step
import io.github.rheinwolf.steamidle.remote.watch.Updater
import kotlinx.coroutines.runBlocking
import org.json.JSONArray
import org.json.JSONObject
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertThrows
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import java.io.IOException
import java.util.Locale

/** Back to an older version (v2.7.5). That Android really does it is proved on emulators (packaging/android_tour.sh). */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35])
class BackTest {
    @get:Rule val temp = TemporaryFolder()

    @Test fun onlyOlderAndFinishedVersionsWithAnAndroidApp() {
        fun possible(v: String) = Back.possible(v, "2.7.6", setOf("2.7.3"))
        assertEquals(listOf("2.7.5", "2.7.2", "0.6.5"), listOf("9.0.0", "2.7.6", "2.7.5", "2.7.3", "2.7.2", "0.6.5", "0.6.4").filter(::possible))
    }

    @Test fun theWarningNamesWhatIsLost() {
        assertEquals(listOf("back_data", "back_swap", "back_note"), Back.warnings("2.7.5"))
        assertEquals(listOf("back_gone", "back_again", "back_climb"), Back.warnings("2.7.4"))
        assertEquals(listOf("back_gone", "back_again"), Back.warnings("2.5.1")) // it does not update itself
    }

    /** Android replaces an app only by one whose inner number is not lower. If this ever rises, nobody can go back any more. */
    @Test fun theInnerNumberStaysTheSame() {
        if (!Versions.isNewer(Back.FREE, BuildConfig.VERSION_NAME)) assertEquals(1, BuildConfig.VERSION_CODE)
        assertEquals("2.7.5", Back.FREE)
    }

    @Test fun updatesAfterwardsAsTheUserWants() {
        assertEquals(listOf("tell", "tell", "off"), listOf("auto", "tell", "off").map { Back.held(it, "stay") })
        assertEquals("off", Back.held("auto", "quiet"))
        assertEquals("auto", Back.held("auto", "keep"))
        assertEquals("stay", Prefs.of(JSONObject("""{"updateBack":"x"}""")).updateBack)
        assertEquals("quiet", Prefs.of(Prefs(updateBack = "quiet").json()).updateBack)
    }

    @Test fun settingsComeBackWithTheNewerVersion() {
        val s = store(temp.root)
        s.change { listOf(Pc("a", "10.0.0.2", 8765, "CODE", secret = "secret")) }
        s.save(Prefs(updateMode = "auto", updateHours = 24))
        s.goBack("2.7.5", "2.8.1")
        assertEquals("tell", s.prefs().updateMode); assertEquals("2.7.5", s.wentBackTo)
        assertFalse("the old version must leave the note alone", store(temp.root).comeBack("2.7.5"))
        assertTrue(store(temp.root).comeBack("2.8.2"))
        val again = store(temp.root)
        assertEquals("auto" to 24, again.prefs().let { it.updateMode to it.updateHours })
        assertEquals("secret", again.pcs().single().secret)
        assertEquals("", again.wentBackTo); assertFalse(again.comeBack("2.8.2"))
    }

    @Test fun whatTheOldVersionDroppedIsFilledIn() {
        val note = Back.note(JSONObject("""{"updateMode":"auto","new":1,"both":1}"""), JSONArray("""[{"id":"a","new":1,"relay":"r"},{"id":"gone"}]"""), "2.7.5", "stay", "2.8.1")
        assertEquals("""{"both":2,"new":1,"updateMode":"auto"}""", sorted(Back.restored(JSONObject("""{"updateMode":"tell","both":2}"""), note)))
        assertEquals("the user chose this in the old version", "off", Back.restored(JSONObject("""{"updateMode":"off"}"""), note).getString("updateMode"))
        val pcs = Back.filled(JSONArray("""[{"id":"a"},{"id":"b"}]"""), note.getJSONArray("pcs"))
        assertEquals(listOf("""{"id":"a","new":1}""", """{"id":"b"}"""), (0 until pcs.length()).map { sorted(pcs.getJSONObject(it)) })
    }

    @Test fun twoStepsDownRememberTheFirst() {
        val first = Back.note(JSONObject("""{"updateMode":"auto","new":1}"""), JSONArray(), "2.7.7", "stay", "2.8.1")
        val second = Back.note(JSONObject("""{"updateMode":"tell"}"""), JSONArray(), "2.7.5", "stay", "2.7.7", first)
        assertEquals("2.8.1", second.getString("from")); assertEquals("auto", second.getString("mode")); assertEquals(1, second.getJSONObject("prefs").getInt("new"))
        assertFalse(Back.due(second, "2.7.7")); assertTrue(Back.due(second, "2.8.1"))
    }

    /** The pairs in the order of their names. */
    private fun sorted(j: JSONObject) = j.keys().asSequence().toList().sorted().joinToString(",", "{", "}") { "\"$it\":" + if (j.get(it) is String) JSONObject.quote(j.getString(it)) else j.get(it) }

    @Test fun findsExactlyThatRelease() = runBlocking {
        val file = ByteArray(1000) { it.toByte() }; val asked = ArrayList<String>()
        fun release(v: String, pre: Boolean = false) = JSONObject().put("tag_name", "v$v").put("prerelease", pre).put("assets", JSONArray().put(JSONObject().put("name", Update.file(v)).put("size", file.size)
            .put("digest", "sha256:" + sha256(file).hex()).put("browser_download_url", "${BuildConfig.UPDATE_FILES}v$v/${Update.file(v)}")))
        fun updates(answer: Answer) = Updates(temp.root, "2.8.1", { url, _ -> asked += url; answer }) { _, to, _, _ -> to.writeBytes(file) }
        fun ok(j: JSONObject) = Answer(200, j.toString().toByteArray())
        val u = updates(ok(release("2.7.5")))
        val found = u.find("2.7.5")
        assertEquals("2.7.5", found?.version); assertTrue(asked.single().endsWith("/releases/tags/v2.7.5"))
        assertTrue(u.load(found, u.old) { }); assertTrue(u.old.exists()); assertFalse(u.apk.exists())
        assertNull(updates(ok(release("2.7.5", pre = true))).find("2.7.5")) // still being built
        assertNull(updates(ok(release("2.7.6"))).find("2.7.5"))
        assertNull(updates(Answer(404, ByteArray(0))).find("1.6.0")) // never had an Android file
        assertThrows(IOException::class.java) { runBlocking { updates(Answer(403, ByteArray(0))).find("2.7.5") } }
        Unit
    }

    /** The marks "(Preview)" come from the list the updates come from. A fixed address once made the emulator's test ask the real GitHub. */
    @Test fun unfinishedVersionsComeFromTheListOfUpdates() = runBlocking {
        val asked = ArrayList<String>()
        fun loader(list: Answer) = LogLoader(temp.root) { url, _ -> asked += url; if (url.startsWith(BuildConfig.LOG_FILES)) Answer(404, ByteArray(0)) else list }
        val list = JSONArray().put(JSONObject().put("tag_name", "v2.8.0").put("prerelease", true)).put(JSONObject().put("tag_name", "v2.7.9").put("prerelease", false))
        val (cache, offline) = loader(Answer(200, list.toString().toByteArray())).load("en", others = false)
        assertFalse(offline); assertEquals(setOf("2.8.0"), cache.unfinished)
        assertEquals(listOf(BuildConfig.UPDATE_LIST), asked.filterNot { it.startsWith(BuildConfig.LOG_FILES) })
        assertFalse(Back.possible("2.8.0", "2.8.1", cache.unfinished)); assertTrue(Back.possible("2.7.9", "2.8.1", cache.unfinished))
        assertEquals("without an answer the marks stay", setOf("2.8.0"), loader(Answer(403, ByteArray(0))).load("en", others = false).first.unfinished)
    }

    @Test fun androidsAnswerIsShown() {
        val app = ApplicationProvider.getApplicationContext<Context>()
        Texts.load(app, Locale.ENGLISH)
        fun answer(status: Int) = InstallAnswer().onReceive(app, Intent().putExtra("back", "2.7.5").putExtra(PackageInstaller.EXTRA_STATUS, status).putExtra(PackageInstaller.EXTRA_STATUS_MESSAGE, "blocked by X"))
        answer(PackageInstaller.STATUS_FAILURE_BLOCKED)
        assertEquals(BackView("2.7.5", Step.Rest, error = "Android did not install the update. blocked by X"), Updater.back.value)
        answer(PackageInstaller.STATUS_FAILURE_ABORTED) // the user said no: the dialog closes
        assertNull(Updater.back.value)
        assertEquals("", Updater.view.value.error)
    }

    /** Every text of the way back exists in every language. */
    @Test fun textsInEveryLanguage() {
        val app = ApplicationProvider.getApplicationContext<Context>()
        for (tag in listOf("en", "de", "fr", "es", "it", "pt-BR", "nl", "pl", "ru", "uk", "tr", "ja", "zh-CN", "zh-TW", "ko", "ar", "hi", "id", "vi", "th", "bn", "ur", "es-419", "pt-PT", "ms", "cs", "hu", "ro", "sv", "el", "bg", "da", "fi", "nb", "hr", "sk", "lt", "sl", "lv", "et", "ga")) {
            Texts.load(app, Locale.forLanguageTag(tag))
            assertTrue(tag, io.github.rheinwolf.steamidle.remote.core.t("back_gone", "2.7.2", Back.FREE).let { "2.7.2" in it && "2.7.5" in it })
            assertTrue(tag, io.github.rheinwolf.steamidle.remote.core.t("back_head", "2.8.1", "2.7.5").let { it.indexOf("2.8.1") >= 0 && "2.7.5" in it })
        }
    }
}
