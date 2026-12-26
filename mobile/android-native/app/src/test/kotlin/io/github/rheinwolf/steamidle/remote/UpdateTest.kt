package io.github.rheinwolf.steamidle.remote

import android.Manifest
import android.app.NotificationManager
import android.content.Context
import android.content.Intent
import android.content.pm.PackageInstaller
import androidx.test.core.app.ApplicationProvider
import io.github.rheinwolf.steamidle.remote.core.Answer
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.Update
import io.github.rheinwolf.steamidle.remote.core.Updates
import io.github.rheinwolf.steamidle.remote.core.hex
import io.github.rheinwolf.steamidle.remote.core.sha256
import io.github.rheinwolf.steamidle.remote.core.t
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
import org.robolectric.Shadows.shadowOf
import org.robolectric.annotation.Config
import org.xmlpull.v1.XmlPullParser
import java.io.IOException
import java.util.Locale

/** The app updates itself (v4.9.0). The installation itself is proved on emulators (packaging/android_tour.sh). */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35])
class UpdateTest {
    @get:Rule val temp = TemporaryFolder()

    private val file = ByteArray(200_000) { (it * 7).toByte() }
    private fun release(v: String, change: JSONObject.() -> Unit = {}, asset: JSONObject.() -> Unit = {}) = JSONObject().put("tag_name", "v$v").put("prerelease", false).put(
        "assets", JSONArray().put(JSONObject().put("name", "SteamIdleAutomation-v$v-iOS-unsigned.ipa")).put(
            JSONObject().put("name", "SteamIdleAutomation-v$v-Android.apk").put("size", file.size).put("digest", "sha256:" + sha256(file).hex())
                .put("browser_download_url", "https://github.com/Rheinwolf/steam-idle-automation/releases/download/v$v/SteamIdleAutomation-v$v-Android.apk").apply(asset),
        ),
    ).apply(change)

    private fun newest(vararg all: JSONObject, own: String = "4.9.0") = Update.newest(JSONArray(all.toList()), own)?.version

    @Test fun onlyAFinishedReleaseWithAGenuineFileCounts() {
        assertEquals("4.9.2", newest(release("4.9.1"), release("4.9.2"), release("4.8.9")))
        assertNull(newest(release("4.9.0"), release("4.8.9")))
        assertEquals("4.9.1", newest(release("4.9.3", { put("prerelease", true) }), release("4.9.2", { put("assets", JSONArray()) }), release("4.9.1"))) // still being built
        assertNull(newest(release("4.9.1", asset = { put("digest", JSONObject.NULL) })))
        assertNull(newest(release("4.9.1", asset = { put("browser_download_url", "https://example.org/a.apk") })))
        assertNull(newest(release("4.9.1", asset = { put("size", Update.MOST + 1) })))
        assertNull(newest(release("4.9.1", { put("tag_name", "nightly") })))
    }

    private fun updates(list: () -> Answer = { Answer(200, JSONArray().put(release("99.0.1")).toString().toByteArray()) }, sent: ByteArray = file) =
        Updates(temp.root, "4.9.0", { _, _ -> list() }) { _, to, _, progress -> to.writeBytes(sent); progress(sent.size / 2L); progress(sent.size.toLong()) }

    @Test fun loadsChecksAndRemembers() = runBlocking {
        val u = updates()
        assertEquals("99.0.1", u.look()?.version)
        assertFalse(u.ready)
        val parts = ArrayList<Float>()
        assertTrue(u.load { parts += it })
        assertEquals(listOf(0.5f, 1f), parts)
        assertTrue(u.ready)
        assertTrue("lost after a restart", updates().ready)
        // the new version is there: nothing is left of the update
        assertNull(Updates(temp.root, "99.0.1").notes.update)
    }

    @Test fun aWrongFileIsThrownAway() = runBlocking {
        for (sent in listOf(file.copyOf().also { it[5]++ }, file.copyOf(100))) {
            val u = updates(sent = sent)
            u.look()
            assertFalse(u.load { })
            assertFalse(u.apk.exists()); assertFalse(u.ready)
        }
    }

    @Test fun anErrorKeepsWhatIsKnown() = runBlocking {
        updates().look()
        for (answer in listOf(Answer(403, ByteArray(0)), Answer(200, "<html>".toByteArray()))) {
            val u = updates({ answer })
            assertThrows(IOException::class.java) { runBlocking { u.look() } }
            assertEquals("99.0.1", u.notes.update?.version)
        }
    }

    @Test fun quietHours() {
        assertEquals(listOf(0L, 0L, 150L, 30L, 21 * 60L), listOf(2 to 0, 4 to 59, 23 to 30, 1 to 30, 5 to 0).map { (h, m) -> Update.untilNight(h, m) })
    }

    @Test fun settingsSurviveAndNonsenseFallsBack() {
        val p = Prefs(updateMode = "tell", updateHours = 24, updateWifi = false, updateWhen = "night", updateCharging = true, updateTellAfter = false, updateSkip = "4.9.1")
        assertEquals(p, Prefs.of(p.json()))
        assertEquals(Prefs(), Prefs.of(JSONObject("""{"updateMode":"x","updateHours":7,"updateWhen":"now"}""")))
    }

    /** What Android answers after the installation was handed over. */
    @Test fun androidsAnswerIsShown() {
        val app = ApplicationProvider.getApplicationContext<Context>()
        Texts.load(app, Locale.ENGLISH)
        shadowOf(app as android.app.Application).grantPermissions(Manifest.permission.POST_NOTIFICATIONS)
        fun answer(status: Int, message: String = "") = InstallAnswer().onReceive(app, Intent().putExtra(PackageInstaller.EXTRA_STATUS, status).putExtra(PackageInstaller.EXTRA_STATUS_MESSAGE, message))
        answer(PackageInstaller.STATUS_FAILURE_STORAGE)
        assertEquals(t("upd_err_space"), Updater.view.value.error)
        answer(PackageInstaller.STATUS_FAILURE_BLOCKED, "blocked by X")
        assertEquals("Android did not install the update. blocked by X", Updater.view.value.error)
        answer(PackageInstaller.STATUS_FAILURE_ABORTED) // the user said no: that is no error
        assertEquals("", Updater.view.value.error); assertEquals(Step.Rest, Updater.view.value.step)
        assertTrue(app.getSystemService(NotificationManager::class.java).activeNotifications.isEmpty())
    }

    /** Android 7.0 does not know Let's Encrypt, which GitHub uses. The app brings the two public roots along, exactly these. */
    @Test fun letsEncryptsRootsComeAlong() {
        val res = ApplicationProvider.getApplicationContext<Context>().resources
        fun print(id: Int) = res.openRawResource(id).use { sha256(java.security.cert.CertificateFactory.getInstance("X.509").generateCertificate(it).encoded.inputStream()) }
        assertEquals("96bcec06264976f37460779acf28c5a7cfe8a3c0aae11a8ffcee05c0bddf08c6", print(R.raw.isrg_root_x1))
        assertEquals("69729b8e15a86efc177a57afb7171dfc64add28c2fca8cf1507e34453ccb1470", print(R.raw.isrg_root_x2))
        val used = res.getXml(R.xml.network).let { x -> generateSequence { x.next() }.takeWhile { it != XmlPullParser.END_DOCUMENT }.filter { it == XmlPullParser.START_TAG && x.name == "certificates" }.map { x.getAttributeValue(null, "src") }.toList() }
        assertEquals(listOf("system", "@${R.raw.isrg_root_x1}", "@${R.raw.isrg_root_x2}"), used)
    }
}
