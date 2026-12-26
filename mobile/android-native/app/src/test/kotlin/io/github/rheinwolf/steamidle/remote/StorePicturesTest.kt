package io.github.rheinwolf.steamidle.remote

import android.graphics.Bitmap
import androidx.activity.ComponentActivity
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onRoot
import com.materialkolor.dynamicColorScheme
import com.materialkolor.dynamiccolor.ColorSpec
import io.github.rheinwolf.steamidle.remote.core.Demo
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.Sheet
import io.github.rheinwolf.steamidle.remote.ui.App
import io.github.rheinwolf.steamidle.remote.ui.AppTheme
import io.github.rheinwolf.steamidle.remote.ui.Page
import org.junit.Assume.assumeNotNull
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import org.junit.runner.RunWith
import org.robolectric.ParameterizedRobolectricTestRunner
import org.robolectric.ParameterizedRobolectricTestRunner.Parameters
import org.robolectric.annotation.Config
import org.robolectric.shadows.ShadowLooper
import java.io.File
import java.util.Locale

/**
 * The raw pictures for Google Play, from the demo, so that no real name, game or address is on them:
 *   SIA_STORE_SHOTS=/some/folder SIA_LANG=de gradle :app:testDebugUnitTest --tests '*StorePictures*'
 */
abstract class StorePictures(private val size: String, private val name: String, private val page: Page) {
    @get:Rule val rule = createAndroidComposeRule<ComponentActivity>()
    @get:Rule val temp = TemporaryFolder()

    @Test fun picture() {
        val folder = System.getenv("SIA_STORE_SHOTS")
        assumeNotNull(folder)
        Texts.load(rule.activity, Locale.forLanguageTag(System.getenv("SIA_LANG") ?: "en"))
        val m = AppModel(store(temp.root).apply { change { if (page == Page.Pcs) emptyList<Pc>() else listOf(Demo.pc()) }; save(Prefs(termSpeed = 0, start = "last", lastOpen = Demo.ID)) })
        rule.mainClock.autoAdvance = false
        rule.setContent { AppTheme(true, dynamicColorScheme(Color(0xFF4C6FBF), true, specVersion = ColorSpec.SpecVersion.SPEC_2025)) { App(m, page) } }
        repeat(80) {
            Thread.sleep(40); ShadowLooper.idleMainLooper(); rule.mainClock.advanceTimeBy(80)
            if (it == 40 && page is Page.Talk) for (text in listOf("Is everything running?", "Good night, PC.")) m.talk { chat -> chat.write(page.id, text) }
        }
        val file = File(folder, "$size-$name.png").apply { parentFile!!.mkdirs() }
        file.outputStream().use { rule.onRoot().captureToImage().asAndroidBitmap().compress(Bitmap.CompressFormat.PNG, 100, it) }
    }
}

private val shown = listOf(
    arrayOf<Any>("home", Page.Home), arrayOf("lists", Page.Lists), arrayOf("game", Page.GameInfo(900_000_002, "Dungeons & Deadlines")), arrayOf("log", Page.Log),
    arrayOf("review", Page.Review(Sheet.Card)), arrayOf("talk", Page.Talk("pc")), arrayOf("library", Page.Library), arrayOf("fleet", Page.Fleet), arrayOf("start", Page.Pcs), arrayOf("settings", Page.PcSettings),
)

@RunWith(ParameterizedRobolectricTestRunner::class)
@Config(sdk = [35], qualifiers = "w400dp-h800dp-440dpi")
class PhoneStorePicturesTest(name: String, page: Page) : StorePictures("phone", name, page) {
    companion object { @JvmStatic @Parameters(name = "{0}") fun all() = shown }
}

@RunWith(ParameterizedRobolectricTestRunner::class)
@Config(sdk = [35], qualifiers = "w800dp-h1280dp-hdpi")
class TabletStorePicturesTest(name: String, page: Page) : StorePictures("tablet", name, page) {
    companion object { @JvmStatic @Parameters(name = "{0}") fun all() = shown.take(6) }
}
