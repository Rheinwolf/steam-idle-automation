package io.github.rheinwolf.steamidle.remote

import android.graphics.Bitmap
import androidx.activity.ComponentActivity
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.junit4.v2.createAndroidComposeRule
import androidx.compose.ui.test.onRoot
import coil3.ImageLoader
import coil3.SingletonImageLoader
import coil3.decode.BitmapFactoryDecoder
import com.materialkolor.dynamicColorScheme
import com.materialkolor.dynamiccolor.ColorSpec
import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.ui.App
import io.github.rheinwolf.steamidle.remote.ui.AppTheme
import io.github.rheinwolf.steamidle.remote.ui.Page
import org.junit.Assert.assertNotNull
import org.junit.Assume.assumeNotNull
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.ParameterizedRobolectricTestRunner
import org.robolectric.ParameterizedRobolectricTestRunner.Parameters
import org.robolectric.annotation.Config
import org.robolectric.shadows.ShadowLooper
import java.io.File
import java.util.Locale

/**
 * Pictures of the real pages against mobile/tool/fake_pc.py:
 *   python mobile/tool/fake_pc.py --port 18765 &
 *   SIA_FAKE_PC=127.0.0.1:18765 SIA_SHOTS=/some/folder gradle :app:testDebugUnitTest --tests '*PicturesTest*'
 */
@Config(sdk = [35], qualifiers = "w412dp-h915dp-420dpi")
abstract class Pictures(private val name: String, private val page: Page, private val dark: Boolean) {
    @get:Rule val rule = createAndroidComposeRule<ComponentActivity>()

    @Test fun picture() {
        val pc = System.getenv("SIA_FAKE_PC"); val folder = System.getenv("SIA_SHOTS")
        assumeNotNull(pc, folder)
        Texts.load(rule.activity, Locale.forLanguageTag(System.getenv("SIA_LANG") ?: "de"))
        SingletonImageLoader.setUnsafe(ImageLoader.Builder(rule.activity).components { add(BitmapFactoryDecoder.Factory()) }.build())
        val m = PcModel(Api("http://$pc", "TESTTEST"))
        rule.mainClock.autoAdvance = false
        val wallpaper = Color((System.getenv("SIA_WALLPAPER") ?: "4C6FBF").toLong(16) or 0xFF000000)
        rule.setContent { AppTheme(dark, dynamicColorScheme(wallpaper, dark, specVersion = ColorSpec.SpecVersion.SPEC_2025)) { App(m, page) } }
        repeat(100) { // the network and the pictures need real time, the animations the test clock
            Thread.sleep(80)
            ShadowLooper.idleMainLooper()
            rule.mainClock.advanceTimeBy(50)
        }
        assertNotNull(m.status)
        val file = File(folder, "$name-${if (dark) "dark" else "light"}.png").apply { parentFile!!.mkdirs() }
        file.outputStream().use { rule.onRoot().captureToImage().asAndroidBitmap().compress(Bitmap.CompressFormat.PNG, 100, it) }
    }
}

// two classes, so that they run side by side
@RunWith(ParameterizedRobolectricTestRunner::class)
class DarkPicturesTest(name: String, page: Page) : Pictures(name, page, true) {
    companion object { @JvmStatic @Parameters(name = "{0}") fun all() = pages }
}

@RunWith(ParameterizedRobolectricTestRunner::class)
class LightPicturesTest(name: String, page: Page) : Pictures(name, page, false) {
    companion object { @JvmStatic @Parameters(name = "{0}") fun all() = pages }
}

private val pages = listOf(
    arrayOf<Any>("home", Page.Home), arrayOf("lists", Page.Lists), arrayOf("game", Page.GameInfo(1245620, "ELDEN RING")),
    arrayOf("playtime", Page.Playtime), arrayOf("library", Page.Library),
)
