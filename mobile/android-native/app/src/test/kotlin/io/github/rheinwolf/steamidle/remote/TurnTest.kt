package io.github.rheinwolf.steamidle.remote

import android.content.res.Configuration
import androidx.compose.ui.test.hasSetTextAction
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.junit4.v2.createEmptyComposeRule
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performTextInput
import androidx.core.view.WindowCompat
import androidx.work.WorkManager
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.t
import org.junit.After
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import org.junit.runner.RunWith
import org.robolectric.Robolectric
import org.robolectric.RuntimeEnvironment
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import java.util.Locale

/** The phone is turned, unfolded, gets larger writing or goes dark at sunset: the page and what was typed stay. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35], qualifiers = "w412dp-h915dp-port-notnight-420dpi", application = android.app.Application::class)
class TurnTest {
    @get:Rule val rule = createEmptyComposeRule()
    @get:Rule val temp = TemporaryFolder()

    @Before fun safe() {
        Store.pretend(store(temp.root))
        val app = RuntimeEnvironment.getApplication()
        if (!WorkManager.isInitialized()) WorkManager.initialize(app, androidx.work.Configuration.Builder().build()) // the app starts its rounds in the background
    }
    @After fun gone() { Store.pretend(null) }

    private fun stays(change: Configuration.() -> Unit) {
        Texts.load(RuntimeEnvironment.getApplication(), Locale.GERMAN) // before the page: what is drawn once keeps its language
        val made = Robolectric.buildActivity(MainActivity::class.java).setup()
        rule.waitUntil(20_000) { rule.onAllNodes(hasText(t("add_pc"))).fetchSemanticsNodes().isNotEmpty() }
        rule.onNodeWithText(t("add_pc")).performClick()
        rule.onNode(hasSetTextAction() and hasText(t("pair_host"))).performTextInput("192.168.178.20")
        val before = made.get()
        made.configurationChange(Configuration(before.resources.configuration).apply(change))
        if (made.get() !== before) made.visible() // Android made the page anew: the test has to show it itself
        rule.waitForIdle()
        rule.onNodeWithText("192.168.178.20").assertExists()
        rule.onNodeWithText(t("pair_title")).assertExists()
    }

    /** The clock and the battery at the top stay readable, also when the app is light and the phone dark. */
    @Test fun barsFollowTheAppsOwnChoice() {
        fun lightBars(scheme: String): Boolean {
            Store.pretend(store(temp.newFolder()).apply { save(Prefs(scheme = scheme)) })
            val made = Robolectric.buildActivity(MainActivity::class.java).setup()
            rule.waitUntil(20_000) { rule.onAllNodes(hasText(t("add_pc"))).fetchSemanticsNodes().isNotEmpty() }
            rule.waitForIdle()
            val w = made.get().window
            return WindowCompat.getInsetsController(w, w.decorView).isAppearanceLightStatusBars.also { made.pause().stop().destroy() }
        }
        assertTrue("dark signs on a light page", lightBars("light"))
        assertFalse("light signs on a dark page", lightBars("dark"))
    }

    @Test fun turned() = stays { orientation = Configuration.ORIENTATION_LANDSCAPE; screenWidthDp = 915; screenHeightDp = 412 }
    @Test fun unfolded() = stays { screenWidthDp = 884; screenHeightDp = 1104; smallestScreenWidthDp = 884; screenLayout = Configuration.SCREENLAYOUT_SIZE_XLARGE }
    @Test fun largerWriting() = stays { fontScale = 2f }
    @Test fun dark() = stays { uiMode = Configuration.UI_MODE_NIGHT_YES or Configuration.UI_MODE_TYPE_NORMAL }
}
