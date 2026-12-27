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
import androidx.compose.ui.semantics.SemanticsActions
import androidx.compose.ui.semantics.SemanticsNode
import androidx.compose.ui.semantics.getOrNull
import androidx.compose.ui.test.SemanticsMatcher
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.junit4.v2.createAndroidComposeRule
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.performClick
import androidx.compose.ui.text.TextLayoutResult
import androidx.compose.ui.unit.Density
import io.github.rheinwolf.steamidle.remote.core.Back
import io.github.rheinwolf.steamidle.remote.core.ChatClient
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.ui.AppTheme
import io.github.rheinwolf.steamidle.remote.ui.ChatSettingsPage
import io.github.rheinwolf.steamidle.remote.ui.Fact
import io.github.rheinwolf.steamidle.remote.ui.Page
import io.github.rheinwolf.steamidle.remote.ui.Rows
import io.github.rheinwolf.steamidle.remote.ui.SamePage
import io.github.rheinwolf.steamidle.remote.ui.SettingsPage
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

    private fun layout(n: SemanticsNode): TextLayoutResult? =
        ArrayList<TextLayoutResult>().also { n.config.getOrNull(SemanticsActions.GetTextLayoutResult)?.action?.invoke(it) }.firstOrNull()

    /** Texts with a line that ends inside a word; in writing without spaces: with lines of one or two signs. */
    private fun crushed(): List<String> = rule.onAllNodes(SemanticsMatcher.keyIsDefined(SemanticsActions.GetTextLayoutResult), useUnmergedTree = true).fetchSemanticsNodes().mapNotNull(::layout).filter { l ->
        val text = l.layoutInput.text.text; val dense = Texts.language in setOf("ja", "ko", "zh-CN", "zh-TW")
        (0 until l.lineCount - 1).any { i ->
            val end = l.getLineEnd(i)
            if (dense) end - l.getLineStart(i) < 3 else text[end - 1].isLetter() && text[end].isLetter()
        }
    }.map { it.layoutInput.text.text }

    @Test fun everySettingInEveryLanguage() {
        val m = AppModel(store(temp.root))
        val languages = rule.activity.assets.list("strings").orEmpty().map { it.removeSuffix(".tsv") }
        assertEquals(17, languages.size)
        var now by mutableStateOf("en" to Page.Settings as Page)
        Texts.load(rule.activity, Locale.ENGLISH)
        rule.setContent {
            CompositionLocalProvider(LocalDensity provides Density(LocalDensity.current.density, 1.3f)) {
                AppTheme(false) { key(now) { when (now.second) { Page.Settings -> SettingsPage(m, PaddingValues()) { }; Page.Same -> SamePage(m, PaddingValues()); else -> ChatSettingsPage(m, PaddingValues()) { } } } }
            }
        }
        val bad = ArrayList<String>()
        for (language in languages) for (page in listOf(Page.Settings, Page.ChatSettings, Page.Same)) {
            rule.runOnIdle { Texts.load(rule.activity, Locale.forLanguageTag(language)); now = language to page }
            assertEquals(language, Texts.language)
            if (page == Page.Settings) rule.onNodeWithText(t("ios_advanced")).performClick()
            for (i in 0..6) { // every value of every choice
                fun <T> List<T>.at() = this[i % size]
                rule.runOnIdle {
                    m.set(Prefs(
                        scheme = listOf("system", "light", "dark").at(), termReplay = listOf("once", "always").at(), termSpeed = listOf(60, 150, 400, 0).at(),
                        termColor = listOf("green", "amber", "white", "app").at(), logLines = Prefs.logChoices.at(), logSource = listOf("file", "app").at(), logEvery = Prefs.logPaces.at(),
                        updateBack = Back.choices.at(), updateHours = Prefs.updateChoices.at(), updateWhen = listOf("unused", "night").at(),
                        chatNote = Prefs.chatNotes.at(), chatBurn = ChatClient.BURN.at(), chatKeepDays = Prefs.chatKeeps.at(), chatKeyDays = ChatClient.KEY_DAYS.at(),
                    ))
                }
                if (page == Page.Settings) rule.onNodeWithText(t("back_updates_${Back.choices.at()}"), substring = true).assertExists()
                crushed().mapTo(bad) { "$language: $it" }
            }
        }
        assertEquals(emptyList<String>(), bad.distinct())
    }

    @Test fun aShortValueStaysBesideAndALongOneGoesBelow() {
        Texts.load(rule.activity, Locale.GERMAN)
        rule.setContent { AppTheme(false) { Rows { free { Fact("Kurz", "15 min"); Fact("Automatische Updates nach einem Downgrade", "Aus, aber über neue Versionen Bescheid sagen") } } } }
        fun box(text: String) = rule.onNodeWithText(text, useUnmergedTree = true).fetchSemanticsNode().boundsInRoot
        assertTrue(box("15 min").left > box("Kurz").right && box("15 min").top < box("Kurz").bottom)
        val label = box("Automatische Updates nach einem Downgrade"); val value = box("Aus, aber über neue Versionen Bescheid sagen")
        assertEquals(label.bottom, value.top, 1f); assertEquals(label.left, value.left, 1f)
        assertEquals(emptyList<String>(), crushed())
    }

    /** SIA_SHOTS=folder: the settings with the long value. */
    @Test @Config(qualifiers = "w412dp-h3600dp-420dpi") fun picture() {
        val folder = System.getenv("SIA_SHOTS") ?: return
        Texts.load(rule.activity, Locale.forLanguageTag(System.getenv("SIA_LANG") ?: "de"))
        val m = AppModel(store(temp.root))
        rule.setContent { AppTheme(true) { SettingsPage(m, PaddingValues()) { } } }
        rule.onNodeWithText(t("ios_advanced")).performClick()
        rule.waitForIdle()
        File(folder, "settings-long.png").outputStream().use { rule.onRoot().captureToImage().asAndroidBitmap().compress(Bitmap.CompressFormat.PNG, 100, it) }
    }
}
