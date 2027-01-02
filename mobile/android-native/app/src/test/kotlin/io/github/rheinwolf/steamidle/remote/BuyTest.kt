package io.github.rheinwolf.steamidle.remote

import androidx.activity.ComponentActivity
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.ui.test.assertIsOff
import androidx.compose.ui.test.assertIsOn
import androidx.compose.ui.test.isToggleable
import androidx.compose.ui.test.junit4.v2.createAndroidComposeRule
import androidx.compose.ui.test.onAllNodesWithText
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performScrollTo
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.ui.AppTheme
import io.github.rheinwolf.steamidle.remote.ui.BuyPage
import kotlinx.coroutines.Dispatchers
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.shadows.ShadowLooper
import java.util.Locale

@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35], qualifiers = "w412dp-h1600dp-420dpi")
class BuyTest {
    @get:Rule val rule = createAndroidComposeRule<ComponentActivity>()
    @get:Rule val temp = TemporaryFolder()

    @Before fun texts() = Texts.load(rule.activity, Locale.GERMAN)

    /** v3.3.2: a set whose page was opened loses its tick, or a second tap would put it into the basket again. */
    @Test fun anOpenedSetLosesItsTick() {
        val m = AppModel(store(temp.root), disk = Dispatchers.Unconfined)
        fun wait(what: String, until: () -> Boolean) { for (i in 0 until 200) { ShadowLooper.idleMainLooper(); rule.waitForIdle(); if (until()) return; Thread.sleep(20) }; assertTrue(what, until()) }
        fun boxes() = rule.onAllNodes(isToggleable())
        fun shows(text: String) = rule.onAllNodesWithText(text).fetchSemanticsNodes().isNotEmpty()
        m.openDemo()
        wait("demo") { m.status != null && m.buyOn }
        rule.setContent { AppTheme(false) { BuyPage(m, PaddingValues()) { } } }
        wait("the list") { boxes().fetchSemanticsNodes().size > 1 }
        // v4.0.1: the list is for one badge of each set, and the phone may look at it in another way
        assertTrue(rule.onAllNodesWithText("noch 300 XP", substring = true).fetchSemanticsNodes().isNotEmpty())
        rule.onNodeWithText(t("buy_order_cheap")).performScrollTo().performClick(); wait("the cheapest first") { m.buyOrder == "cheap" }
        rule.onNodeWithText(t("buy_goal_level")).performScrollTo().performClick(); wait("the other goal") { m.buyGoal == "level" && shows("45 ×") }
        rule.onNodeWithText(t("buy_goal_set")).performScrollTo().performClick(); wait("one badge") { shows("5 ×") && !shows("45 ×") }
        boxes()[0].performClick(); boxes()[0].assertIsOn()
        rule.onNodeWithText(t("buy_cart")).performClick()
        wait("the question") { shows(t("buy_yes")) }
        rule.onNodeWithText(t("buy_yes")).performClick()
        for (i in 1..20) { val b = m.basket ?: break; m.openBasket { true }; wait("page $i") { m.basket !== b || m.basketAt > i } }
        wait("empty") { m.basket == null && m.basketThrough.isEmpty() }
        boxes()[0].assertIsOff()
    }
}
