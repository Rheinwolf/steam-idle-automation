package io.github.rheinwolf.steamidle.remote

import android.graphics.Bitmap
import androidx.activity.ComponentActivity
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.junit4.v2.createAndroidComposeRule
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.hasClickAction
import androidx.compose.ui.test.onNodeWithContentDescription
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.performClick
import androidx.compose.ui.unit.Density
import io.github.rheinwolf.steamidle.remote.core.Back
import io.github.rheinwolf.steamidle.remote.core.ChatClient
import io.github.rheinwolf.steamidle.remote.core.Demo
import io.github.rheinwolf.steamidle.remote.core.Game
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.Voice
import io.github.rheinwolf.steamidle.remote.core.WidgetLook
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.ui.AppTheme
import io.github.rheinwolf.steamidle.remote.ui.ChatSettingsPage
import io.github.rheinwolf.steamidle.remote.ui.Fact
import io.github.rheinwolf.steamidle.remote.ui.GameRow
import io.github.rheinwolf.steamidle.remote.ui.LocalAsksToStop
import io.github.rheinwolf.steamidle.remote.ui.Page
import io.github.rheinwolf.steamidle.remote.ui.Rows
import io.github.rheinwolf.steamidle.remote.ui.SamePage
import io.github.rheinwolf.steamidle.remote.ui.SettingsPage
import io.github.rheinwolf.steamidle.remote.ui.WidgetPage
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import java.io.File
import java.util.Locale

/** A long value must not press the words before it into one letter per line (v2.9.3). On a narrow phone with large writing. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35], qualifiers = "w360dp-h9000dp-420dpi")
class RowsTest {
    @get:Rule val rule = createAndroidComposeRule<ComponentActivity>()

    @get:Rule val temp = TemporaryFolder()

    @Test fun everySettingInEveryLanguage() {
        val m = AppModel(store(temp.root))
        val languages = rule.activity.assets.list("strings").orEmpty().filter { it.endsWith(".tsv") }.map { it.removeSuffix(".tsv") }
        assertEquals(41, languages.size) // 38 and three dialects (v3.6.9), which are picked by hand
        var now by mutableStateOf("en" to Page.Settings as Page)
        Texts.load(rule.activity, Locale.ENGLISH)
        rule.setContent {
            CompositionLocalProvider(LocalDensity provides Density(LocalDensity.current.density, 1.3f)) {
                AppTheme(false) { key(now) { when (now.second) { Page.Settings -> SettingsPage(m, PaddingValues()) { }; Page.Same -> SamePage(m, PaddingValues()); else -> ChatSettingsPage(m, PaddingValues()) { } } } }
            }
        }
        val bad = ArrayList<String>()
        for (language in languages) for (page in listOf(Page.Settings, Page.ChatSettings, Page.Same)) {
            rule.runOnIdle { Texts.load(rule.activity, Locale.forLanguageTag(language), if (language in Texts.dialects) language else ""); now = language to page }
            assertEquals(language, Texts.language)
            if (page == Page.Settings) for (n in 0..1) rule.onAllNodes(hasText(t("ios_advanced")) and hasClickAction())[n].performClick() // the voice commands and the updates
            for (i in 0..6) { // every value of every choice
                fun <T> List<T>.at() = this[i % size]
                rule.runOnIdle {
                    m.set(Prefs(
                        scheme = listOf("system", "light", "dark").at(), termReplay = listOf("once", "always").at(), termSpeed = listOf(60, 150, 400, 0).at(),
                        termColor = listOf("green", "amber", "white", "app").at(), logLines = Prefs.logChoices.at(), logSource = listOf("file", "app").at(), logEvery = Prefs.logPaces.at(),
                        updateBack = Back.choices.at(), updateHours = Prefs.updateChoices.at(), updateWhen = listOf("unused", "night").at(),
                        chatNote = Prefs.chatNotes.at(), chatBurn = ChatClient.BURN.at(), chatKeepDays = Prefs.chatKeeps.at(), chatKeyDays = ChatClient.KEY_DAYS.at(),
                        voiceAsk = Voice.asks.at(), voiceLang = Voice.languages.keys.toList().at(),
                    ))
                }
                if (page == Page.Settings) rule.onNodeWithText(t("back_updates_${Back.choices.at()}"), substring = true).assertExists()
                rule.crushed().mapTo(bad) { "$language: $it" }
            }
        }
        assertEquals(emptyList<String>(), bad.distinct())
    }

    /** The settings of one widget, the same way. */
    @Test @Config(application = android.app.Application::class) fun everyWidgetSettingInEveryLanguage() {
        Store.pretend(store(temp.root))
        val pcs = listOf(Pc("a", "10.0.0.2", 1, name = "DESKTOP-WOHNEN"), Pc("b", "10.0.0.3", 1, name = "LAPTOP"))
        var look by mutableStateOf(WidgetLook()); var now by mutableStateOf("")
        rule.setContent {
            CompositionLocalProvider(LocalDensity provides Density(LocalDensity.current.density, 1.3f)) {
                AppTheme(false) { key(now) { WidgetPage(1, look, pcs, { }) { look = it } } }
            }
        }
        val bad = ArrayList<String>()
        for (language in rule.activity.assets.list("strings").orEmpty().map { it.removeSuffix(".tsv") }) {
            rule.runOnIdle { Texts.load(rule.activity, Locale.forLanguageTag(language), if (language in Texts.dialects) language else ""); now = language }
            rule.onNodeWithText(t("ios_advanced")).performClick()
            for (i in 0..5) {
                fun <T> List<T>.at() = this[i % size]
                rule.runOnIdle {
                    look = WidgetLook(pc = listOf("auto", "a", "b").at(), part = WidgetLook.parts.at(), scheme = listOf("system", "light", "dark").at(), clear = i * 20, size = 80 + i * 10,
                        order = WidgetLook.orders.at(), value = WidgetLook.values.at(), tap = listOf("page", "home").at(), every = WidgetLook.paces.at())
                }
                rule.crushed().mapTo(bad) { "$language: $it" }
            }
        }
        Store.pretend(null)
        assertEquals(emptyList<String>(), bad.distinct())
    }

    /** SIA_SHOTS=folder: the settings of a widget. */
    @Test @Config(application = android.app.Application::class, qualifiers = "w412dp-h2000dp-420dpi") fun widgetPicture() {
        val folder = System.getenv("SIA_SHOTS") ?: return
        Texts.load(rule.activity, Locale.forLanguageTag(System.getenv("SIA_LANG") ?: "de")); Store.pretend(store(temp.root).apply { change { listOf(Demo.pc()) }; demo(true) })
        rule.setContent { AppTheme(true) { WidgetPage(1, WidgetLook(), listOf(Demo.pc()), { }) { } } }
        rule.onNodeWithText(t("ios_advanced")).performClick()
        repeat(20) { Thread.sleep(100); rule.waitForIdle() } // the picture is painted beside the screen
        File(folder, "widget-settings.png").outputStream().use { rule.onRoot().captureToImage().asAndroidBitmap().compress(Bitmap.CompressFormat.PNG, 100, it) }
        Store.pretend(null)
    }

    @Test fun aShortValueStaysBesideAndALongOneGoesBelow() {
        Texts.load(rule.activity, Locale.GERMAN)
        rule.setContent { AppTheme(false) { Rows { free { Fact("Kurz", "15 min"); Fact("Automatische Updates nach einem Downgrade", "Aus, aber über neue Versionen Bescheid sagen") } } } }
        fun box(text: String) = rule.onNodeWithText(text, useUnmergedTree = true).fetchSemanticsNode().boundsInRoot
        assertTrue(box("15 min").left > box("Kurz").right && box("15 min").top < box("Kurz").bottom)
        val label = box("Automatische Updates nach einem Downgrade"); val value = box("Aus, aber über neue Versionen Bescheid sagen")
        assertEquals(label.bottom, value.top, 1f); assertEquals(label.left, value.left, 1f)
        assertEquals(emptyList<String>(), rule.crushed())
    }

    /** v3.1.9: "Ask before stopping" also holds for the button of a single game, and the button says what it wants. */
    @Test fun aSingleGameAsksBeforeItStops() {
        Texts.load(rule.activity, Locale.GERMAN)
        val wants = ArrayList<String>(); var asks by mutableStateOf(true); var state by mutableStateOf("running")
        rule.setContent { AppTheme(false) { CompositionLocalProvider(LocalAsksToStop provides asks) { GameRow(Game(7, "Hades", state = state), 0, 1, toggle = { wants += it }) { } } } }
        fun press(word: String) = rule.onNodeWithContentDescription("${t(word)} Hades").performClick()
        press("stop")
        rule.onNodeWithText(t("ios_stop_confirm", "Hades")).assertExists(); assertEquals(emptyList<String>(), wants)
        rule.onNodeWithText(t("cancel")).performClick()
        rule.onNodeWithText(t("ios_stop_confirm", "Hades")).assertDoesNotExist(); assertEquals(emptyList<String>(), wants)
        press("stop"); rule.onNodeWithText(t("stop")).performClick()
        assertEquals(listOf("stop"), wants)
        rule.runOnIdle { state = "queued" }; press("start") // a start is never asked about
        rule.runOnIdle { state = "running"; asks = false }; press("stop")
        assertEquals(listOf("stop", "start", "stop"), wants)
    }

    /** SIA_SHOTS=folder: the settings with the long value. */
    @Test @Config(qualifiers = "w412dp-h3600dp-420dpi") fun picture() {
        val folder = System.getenv("SIA_SHOTS") ?: return
        Texts.load(rule.activity, Locale.forLanguageTag(System.getenv("SIA_LANG") ?: "de"))
        val m = AppModel(store(temp.root))
        rule.setContent { AppTheme(true) { SettingsPage(m, PaddingValues()) { } } }
        for (n in 0..1) rule.onAllNodes(hasText(t("ios_advanced")) and hasClickAction())[n].performClick()
        rule.waitForIdle()
        File(folder, "settings-long.png").outputStream().use { rule.onRoot().captureToImage().asAndroidBitmap().compress(Bitmap.CompressFormat.PNG, 100, it) }
    }
}
