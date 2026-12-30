package io.github.rheinwolf.steamidle.remote

import androidx.activity.ComponentActivity
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.runtime.snapshots.Snapshot
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.test.hasAnyAncestor
import androidx.compose.ui.test.hasSetTextAction
import androidx.compose.ui.test.isDialog
import androidx.compose.ui.test.junit4.v2.createAndroidComposeRule
import androidx.compose.ui.test.onAllNodesWithText
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performTextReplacement
import androidx.compose.ui.unit.Density
import androidx.lifecycle.viewModelScope
import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.Option
import io.github.rheinwolf.steamidle.remote.core.OptionPage
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.ui.AppTheme
import io.github.rheinwolf.steamidle.remote.ui.OptionGroupPage
import io.github.rheinwolf.steamidle.remote.ui.OptionMenuPage
import io.github.rheinwolf.steamidle.remote.ui.Page
import kotlinx.coroutines.launch
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Assume.assumeNotNull
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.shadows.ShadowLooper
import java.net.ServerSocket
import java.net.Socket
import java.util.Locale
import java.util.concurrent.atomic.AtomicBoolean
import kotlin.concurrent.thread

/** The settings of the program (v2.9.8) as the real server describes them, on a narrow phone. Needs SIA_FAKE_PC_ADMIN, see [PcTest]. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35], qualifiers = "w360dp-h30000dp-420dpi")
class OptionsTest {
    @get:Rule val rule = createAndroidComposeRule<ComponentActivity>()

    @get:Rule val temp = TemporaryFolder()

    /** The network needs real time, and what it brings arrives on the main thread. */
    private fun wait(done: () -> Boolean) {
        val end = System.currentTimeMillis() + 15_000
        while (!done()) { check(System.currentTimeMillis() < end) { "nothing came" }; Thread.sleep(20); ShadowLooper.idleMainLooper(); rule.mainClock.advanceTimeBy(100) }
        draw()
    }

    // told by hand: whether Compose hears of a change by itself depends on the test classes that ran before
    private fun draw() = repeat(4) { Snapshot.sendApplyNotifications(); ShadowLooper.idleMainLooper(); rule.mainClock.advanceTimeBy(200) }

    private fun model(): AppModel {
        val at = System.getenv("SIA_FAKE_PC_ADMIN")
        assumeNotNull(at)
        rule.mainClock.autoAdvance = false // the sign for loading never stands still
        val (host, port) = at.split(':')
        val pc = Pc("a", host, port.toInt(), "TESTTEST", fp = runBlocking { Api.probe(host, port.toInt()) }, secret = "test-pair-secret")
        val m = AppModel(store(temp.root).apply { change { listOf(pc) } })
        wait { m.loaded }
        m.open("a")
        wait { m.current?.phone?.isNotEmpty() == true } // the phone has introduced itself, and every new phone is an admin there
        return m
    }

    /** Long names and long values of every page must stay readable: large writing, in languages with long words and without spaces. */
    @Test fun everyPageIsReadable() {
        val m = model()
        val bad = ArrayList<String>()
        var now by mutableStateOf("")
        Texts.load(rule.activity, Locale.ENGLISH)
        rule.setContent {
            CompositionLocalProvider(LocalDensity provides Density(LocalDensity.current.density, 1.3f)) { AppTheme(false) { key(now) { if (now.isNotEmpty()) OptionGroupPage(m, now.substringAfter(' '), PaddingValues()) } } }
        }
        for (language in listOf("de", "ru", "ja", "ar", "vi", "th", "bn", "ur")) {
            rule.runOnIdle { Texts.load(rule.activity, Locale.forLanguageTag(language)) }
            runBlocking { m.loadOptionMenu() }
            for (group in m.optionMenu!!.areas.flatMap { it.second }.map { it.first } + "run") { // the Playtime page is not in the menu (v3.1.7)
                runBlocking { m.loadOptions(group) }
                rule.runOnIdle { now = "$language $group" }
                draw()
                if (m.optionPages.getValue(group).sections.any { it.advanced }) rule.onNodeWithText(t("pcset_more")).performClick().also { draw() }
                rule.crushed().mapTo(bad) { "$language $group: $it" }
            }
        }
        assertEquals(emptyList<String>(), bad.distinct())
    }

    /** v3.1.6: what builds the list anew waits here for "Save"; then all of it goes out in one go. */
    @Test fun theSaveButton() {
        val m = model()
        Texts.load(rule.activity, Locale.ENGLISH)
        fun on(page: OptionPage) = page.sections.flatMap { it.options }.associateBy { it.key }
        fun here() = on(m.optionPages.getValue("run"))
        fun onPc() = runBlocking { on(Api(m.current!!).optionPage("run")) }
        fun number(v: Any?) = (v as Number).toDouble()
        rule.setContent { AppTheme(false) { OptionGroupPage(m, "run", PaddingValues()) } }
        wait { m.optionPages["run"] != null }
        val before = onPc()
        fun Map<String, Option>.at(end: String) = entries.first { it.key.startsWith("plan.") && it.key.endsWith(".b1.$end") }.value
        val field = before.at("hours").key; val goal = before.at("goal").key
        val minutes = number(before.getValue(field).value); val new = minutes + 3
        assertTrue(before.getValue(field).save && !before.getValue("max_parallel").save)
        rule.onNodeWithText(t("pcset_drop")).assertDoesNotExist()

        listOf(new + 2, new + 1, new).forEach { v -> m.viewModelScope.launch { m.setOption(field, v.toLong()) } } // three quick taps
        wait { m.optionDrafts.size == 1 && number(here().getValue(field).value) == new }
        m.viewModelScope.launch { m.setOption(before.at("order").key, "random") }
        wait { m.optionDrafts.size == 2 && here().at("order").value == "random" }
        assertEquals(minutes, number(onPc().getValue(field).value), 0.0)
        rule.onNodeWithText(t("pcset_open", "2")).assertExists()

        rule.onNodeWithText(t("pcset_drop")).performClick()
        wait { m.optionDrafts.isEmpty() && number(here().getValue(field).value) == minutes }
        rule.onNodeWithText(t("pcset_drop")).assertDoesNotExist()

        m.viewModelScope.launch { m.setOption(field, new.toLong()) }
        wait { m.optionDrafts.size == 1 && number(here().getValue(field).value) == new }
        m.viewModelScope.launch { m.setOption(field, minutes.toLong()) } // back by hand: nothing waits
        wait { m.optionDrafts.isEmpty() }
        m.viewModelScope.launch { m.setOption(field, -4L) } // the PC refuses it
        wait { m.message != null && m.optionDrafts.isEmpty() }

        m.viewModelScope.launch { m.setOption(field, new.toLong()) }
        wait { m.optionDrafts.size == 1 && number(here().getValue(field).value) == new }
        rule.onNodeWithText(t("pcset_save")).performClick()
        wait { m.optionDrafts.isEmpty() }
        assertEquals(new, number(onPc().getValue(field).value), 0.0)
        assertEquals(new, number(here().getValue(field).value), 0.0)

        // v3.1.7: another goal brings other fields before anything is saved, and the blocks move at the press of a button
        m.viewModelScope.launch { m.setOption(goal, "random") }
        wait { m.optionDrafts.size == 1 && here().keys.any { it.endsWith(".b1.low") } }
        m.viewModelScope.launch { m.setOption("plan_active", "new:mix") }
        fun games() = m.optionPages.getValue("run").sections.flatMap { it.options }.filter { it.key.endsWith(".games") }.map { it.value }
        wait { games() == listOf("paid", "free") }
        rule.onNodeWithText(m.optionPages.getValue("run").sections.flatMap { it.options }.first { it.step == "down" }.name).performClick()
        wait { games() == listOf("free", "paid") && m.optionDrafts.keys.any { it.endsWith(".blocks") } }
        m.viewModelScope.launch { m.setOption("plan_active", "new:random") } // another new plan starts from its beginning
        wait { games() == listOf("all") && m.optionDrafts.keys.none { it.endsWith(".blocks") } }
        rule.onNodeWithText(t("pcset_drop")).performClick()
        wait { m.optionDrafts.isEmpty() }
        assertEquals(1, runBlocking { Api(m.current!!).optionPage("run") }.sections.count { s -> s.options.any { it.key.endsWith(".games") } })
    }

    /** From the menu over the search to a changed value: a switch, a number that is too large, and the question of the PC. */
    @Test fun searchAndChange() {
        val m = model()
        Texts.load(rule.activity, Locale.ENGLISH)
        fun now(key: String) = m.optionPages.values.flatMap { it.sections }.flatMap { it.options }.firstOrNull { it.key == key }?.value
        fun shows(text: String) = wait { rule.onAllNodesWithText(text).fetchSemanticsNodes().isNotEmpty() }
        var opened: Page? = null
        rule.setContent { AppTheme(false) { OptionMenuPage(m, PaddingValues()) { opened = it } } }
        wait { m.optionMenu != null }
        val (first, name) = m.optionMenu!!.areas.first().second.first()
        rule.onAllNodesWithText(name).onFirst().performClick()
        assertEquals(Page.OptionGroup(first, name), opened)

        val slots = runBlocking { m.loadOptions("run"); m.optionPages.getValue("run") }.sections.flatMap { it.options }.single { it.key == "max_parallel" }
        rule.onNode(hasSetTextAction()).performTextReplacement(slots.name)
        shows(slots.name)
        wait { m.optionHits != null }
        rule.onAllNodesWithText(slots.name)[1].performClick() // the first one is in the search field
        draw()
        rule.onNodeWithText(t("pcset_range", "1", "${slots.high.toInt()}")).assertExists()
        rule.onNode(hasSetTextAction() and hasAnyAncestor(isDialog())).performTextReplacement("5")
        rule.onNodeWithText(t("pcset_save")).performClick()
        wait { Option.same(now("max_parallel"), 5) }
        assertEquals(5.0, (m.optionHits!!.pages.flatMap { it.third }.single { it.key == "max_parallel" }.value as Number).toDouble(), 0.0)
    }

    /** v3.3.9: "Trying again" must be true. The way to the PC breaks off at first; nobody touches the phone, and yet the page comes. */
    @Test fun thePageComesByItself() {
        val at = System.getenv("SIA_FAKE_PC_ADMIN")
        val m = model()
        val (host, port) = at.split(':')
        val open = AtomicBoolean(false)
        ServerSocket(0).use { door ->
            thread(isDaemon = true) {
                runCatching {
                    while (true) {
                        val phone = door.accept()
                        if (!open.get()) { phone.close(); continue }
                        val there = Socket(host, port.toInt())
                        thread(isDaemon = true) { runCatching { phone.getInputStream().copyTo(there.getOutputStream()) }; runCatching { there.close() } }
                        thread(isDaemon = true) { runCatching { there.getInputStream().copyTo(phone.getOutputStream()) }; runCatching { phone.close() } }
                    }
                }
            }
            m.edit { it.copy(host = "127.0.0.1", port = door.localPort) }
            wait { m.current?.port == door.localPort }
            rule.setContent { AppTheme(false) { OptionMenuPage(m, PaddingValues()) { } } }
            wait { m.optionError.isNotEmpty() }
            assertEquals(null, m.optionMenu)
            open.set(true)
            wait { m.optionMenu != null }
            assertEquals("", m.optionError)
        }
    }
}
