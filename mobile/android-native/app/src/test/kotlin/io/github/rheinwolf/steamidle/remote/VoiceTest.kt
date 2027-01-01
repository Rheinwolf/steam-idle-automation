package io.github.rheinwolf.steamidle.remote

import android.app.Activity
import android.content.Intent
import android.speech.RecognizerIntent
import androidx.activity.ComponentActivity
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.ui.test.junit4.v2.createAndroidComposeRule
import androidx.compose.ui.test.onNodeWithContentDescription
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.performClick
import io.github.rheinwolf.steamidle.remote.core.Demo
import io.github.rheinwolf.steamidle.remote.core.Heard
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Status
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.Voice
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.ui.AppTheme
import io.github.rheinwolf.steamidle.remote.ui.VoicePage
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.runBlocking
import org.json.JSONObject
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.Shadows.shadowOf
import org.robolectric.annotation.Config
import org.robolectric.shadows.ShadowLooper
import java.util.Locale

/** Voice commands: what the PC understood becomes a button, and nothing runs that nobody saw. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35], qualifiers = "w412dp-h1600dp-420dpi")
class VoiceTest {
    @get:Rule val rule = createAndroidComposeRule<ComponentActivity>()
    @get:Rule val temp = TemporaryFolder()
    private val demo = Demo()
    private fun ask(path: String, query: Map<String, String> = emptyMap()) = runBlocking { demo.answer("GET", path, query) }
    private fun status() = Status(ask("status"))
    private fun heard(kind: String, sure: Boolean = true, more: String = "") = Heard(JSONObject("""{"ok":true,"heard":"x","kind":"$kind","sure":$sure$more}"""))

    @Before fun texts() = Texts.load(rule.activity, Locale.GERMAN)

    @Test fun theDemoKnowsItsExamplesInEveryLanguage() {
        for (lang in Voice.languages.keys) {
            Texts.load(rule.activity, Locale.forLanguageTag(lang))
            assertEquals(lang, Texts.language)
            val games = ask("voice").getJSONArray("hints").let { a -> List(a.length()) { a.getString(it) } }
            val kinds = Voice.examples(games).map { Heard(ask("voice", mapOf("q" to it))).let { h -> assertTrue("$lang $it", h.sure); h.kind } }
            assertEquals(lang, listOf("game_start", "game_stop", "stop_all", "start", "slots", "open", "status"), kinds)
        }
    }

    @Test fun ordersForThePc() {
        val s = status()
        assertTrue(s.playtime.running)
        val game = heard("game_start", more = ""","games":[{"appid":7,"name":"Hades","state":""},{"appid":8,"name":"Hades II","state":"running"},{"appid":9,"name":"Hade","state":"excluded"}]""")
        val order = game.order(s)!!
        assertEquals("game_toggle", order.action); assertEquals(mapOf("appid" to 7, "want" to "start"), order.extra); assertEquals("Hades starten", order.title); assertEquals("", order.note)
        assertEquals(listOf(t("vo_running"), t("vo_excluded")), game.others.map { it.note })
        assertEquals(t("vo_idle"), heard("game_stop", more = ""","games":[{"appid":7,"name":"Hades","state":""}]""").order(s)!!.note)
        assertEquals(t("vo_running"), heard("start", more = ""","part":"playtime"""").order(s)!!.note)
        assertEquals("playtime_stop", heard("stop", more = ""","part":"playtime"""").order(s)!!.action)
        assertEquals(mapOf("value" to 12), heard("slots", more = ""","value":12""").order(s)!!.extra)
        assertEquals("", heard("open", more = ""","games":[{"appid":7,"name":"Hades","state":""}]""").order(s)!!.action)
        for (kind in listOf("status", "unknown", "something_new", "")) assertNull(heard(kind).order(s))
        // a game with the name of a command stays within reach
        assertEquals("game_stop" to 1, "game_stop" to heard("stop_all", more = ""","games":[{"appid":7,"name":"Everything","state":"running"}]""").others.size)
    }

    @Test fun whatRunsByItself() {
        val s = status()
        val stop = heard("stop_all"); val doubt = heard("stop_all", false); val unlock = heard("start", more = ""","part":"achievements"""")
        fun wait(ask: String, h: Heard) = Voice.wait(Prefs(voiceAsk = ask), h, h.order(s)!!)
        assertEquals("always", Prefs().voiceAsk)
        assertEquals(listOf(null, 3, 0), Voice.asks.map { wait(it, stop) })
        for (ask in Voice.asks) { assertNull(wait(ask, doubt)); assertNull(wait(ask, unlock)) }
        assertEquals(mapOf("confirm" to true), unlock.order(s)!!.extra)
    }

    @Test fun languages() {
        assertEquals("de-DE", Voice.spoken(Prefs(), Locale.US)); assertEquals("de-AT", Voice.spoken(Prefs(), Locale.forLanguageTag("de-AT")))
        assertEquals("pt-BR", Voice.spoken(Prefs(voiceLang = "pt-BR"), Locale.forLanguageTag("pt-PT"))); assertEquals("ja-JP", Voice.spoken(Prefs(voiceLang = "ja"), Locale.GERMANY))
        assertEquals(listOf("pt-BR", "pt-BR", "pt-PT", "pt-PT"), listOf("pt", "pt-BR", "pt-PT", "pt-AO").map { Texts.code(Locale.forLanguageTag(it)) })
        assertEquals("pt-PT", Voice.spoken(Prefs(voiceLang = "pt-PT"), Locale.forLanguageTag("pt-AO")))
        assertEquals(listOf("es", "es", "es", "es-419", "es-419"), listOf("es", "es-ES", "es-DE", "es-MX", "es-419").map { Texts.code(Locale.forLanguageTag(it)) })
        assertEquals(listOf("es-AR", "es-MX", "es-MX"), listOf("es-AR", "es-419", "de-DE").map { Voice.spoken(Prefs(voiceLang = "es-419"), Locale.forLanguageTag(it)) })
        assertEquals("Deutsch", Voice.name("de"))
        val p = Prefs(voiceLang = "zh-TW", voiceAsk = "soon", voiceButton = false, voiceAuto = false, voiceLocal = true)
        assertEquals(p, Prefs.of(p.json())); assertEquals(p, Prefs().sharing(p)); assertEquals("zh-tw", p.shared()["voice_lang"])
    }

    /** Who shared everything before v3.1.1 also shares this topic, who chose does not. */
    @Test fun theNewTopicOfTheSettings() {
        fun old(p: Prefs) = p.json().apply { remove("chatSyncKnown") }
        assertEquals(Prefs.topics, Prefs.of(old(Prefs(chatSyncMore = Prefs.topics - "voice"))).chatSyncMore)
        assertFalse("voice" in Prefs.of(old(Prefs(chatSyncMore = Prefs.topics - "voice" - "log"))).chatSyncMore)
        assertFalse("voice" in Prefs.of(Prefs(chatSyncMore = Prefs.topics - "voice").json()).chatSyncMore)
    }

    /** The whole way: listen, show, tap, done. */
    @Test fun aSpokenSentenceRunsOnlyAfterTheTap() {
        val m = AppModel(store(temp.root), disk = Dispatchers.Unconfined)
        fun wait(what: String, until: () -> Boolean) { for (i in 0 until 200) { ShadowLooper.idleMainLooper(); rule.waitForIdle(); if (until()) return; Thread.sleep(20) }; assertTrue(what, until()) }
        m.openDemo()
        wait("demo") { m.status != null && m.voiceOn }
        rule.setContent { AppTheme(false) { VoicePage(m, PaddingValues()) { } } }
        val app = shadowOf(rule.activity)
        var asked: org.robolectric.shadows.ShadowActivity.IntentForResult? = null
        wait("listens at once") { asked = app.nextStartedActivityForResult; asked != null }
        val intent = asked!!.intent
        assertEquals(RecognizerIntent.ACTION_RECOGNIZE_SPEECH, intent.action); assertEquals("de", intent.getStringExtra(RecognizerIntent.EXTRA_LANGUAGE)!!.take(2))
        assertTrue("Potato Farmer 2077" in intent.getStringArrayListExtra(RecognizerIntent.EXTRA_BIASING_STRINGS)!!)
        app.receiveResult(intent, Activity.RESULT_OK, Intent().putStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS, arrayListOf("Stopp alles")))
        wait("understood") { m.heard != null }
        rule.onNodeWithText(t("in_stop_all")).assertExists()
        assertTrue(m.status!!.playtime.running)
        rule.mainClock.advanceTimeBy(10_000)
        assertTrue("only a tap runs it", m.heard != null)
        rule.onNodeWithText(t("vo_go")).performClick()
        wait("stopped") { m.status?.playtime?.running == false }
        assertNull(m.heard); rule.onNodeWithContentDescription(t("vo_speak")).assertExists()
    }
}
