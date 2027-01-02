@file:OptIn(ExperimentalTextApi::class, ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import android.graphics.Color
import android.os.Build
import androidx.activity.ComponentActivity
import androidx.activity.SystemBarStyle
import androidx.activity.compose.LocalActivity
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.ColorScheme
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.MaterialExpressiveTheme
import androidx.compose.material3.MotionScheme
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.dynamicDarkColorScheme
import androidx.compose.material3.dynamicLightColorScheme
import androidx.compose.material3.expressiveLightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.ExperimentalTextApi
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontVariation
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.mirrored

/** Google Sans Flex, the typeface of the Pixel: one file, every weight, width and roundness. */
private fun face(weight: Int, width: Float = 100f, round: Float = 0f) = Font(
    R.font.google_sans_flex, FontWeight(weight),
    variationSettings = FontVariation.Settings(FontVariation.weight(weight), FontVariation.width(width), FontVariation.Setting("ROND", round)),
)

private val Sans = FontFamily(face(400), face(500), face(600), face(700))
private val Loud = FontFamily(face(700, 118f, 100f), face(800, 118f, 100f))

/** Large numbers: wide, heavy and round. Arabic digits stay as they are: Android measures them too narrow when they move closer, and "26.0" broke in two. */
fun figure(size: Int) = TextStyle(fontFamily = Loud, fontWeight = FontWeight(800), fontSize = size.sp, lineHeight = (size * 1.05f).sp, letterSpacing = if (Texts.mirrored) 0.sp else (-0.5).sp)

private val type = Typography().run {
    fun TextStyle.sans() = copy(fontFamily = Sans)
    fun TextStyle.loud() = copy(fontFamily = Loud, fontWeight = FontWeight(700))
    Typography(
        displayLarge = displayLarge.loud(), displayMedium = displayMedium.loud(), displaySmall = displaySmall.loud(),
        headlineLarge = headlineLarge.loud(), headlineMedium = headlineMedium.loud(), headlineSmall = headlineSmall.loud(),
        titleLarge = titleLarge.sans().copy(fontWeight = FontWeight(600)), titleMedium = titleMedium.sans().copy(fontWeight = FontWeight(600)), titleSmall = titleSmall.sans(),
        bodyLarge = bodyLarge.sans(), bodyMedium = bodyMedium.sans(), bodySmall = bodySmall.sans(),
        labelLarge = labelLarge.sans(), labelMedium = labelMedium.sans(), labelSmall = labelSmall.sans(),
    )
}

/** Colours come from the phone's wallpaper (Android 12+), light or dark as the phone is set. */
@Composable
fun AppTheme(dark: Boolean = isSystemInDarkTheme(), palette: ColorScheme? = null, wallpaper: Boolean = true, content: @Composable () -> Unit) {
    val context = LocalContext.current
    val colors = palette ?: when {
        wallpaper && Build.VERSION.SDK_INT >= 31 -> if (dark) dynamicDarkColorScheme(context) else dynamicLightColorScheme(context)
        dark -> darkColorScheme()
        else -> expressiveLightColorScheme()
    }
    MaterialExpressiveTheme(colorScheme = colors, motionScheme = MotionScheme.expressive(), typography = type, content = content)
}

/**
 * The clock above and the bar below follow the page, not the phone: a dark page on a light phone had a black clock on
 * black. Also at sunset, when the app stays open and only changes its colours. The two veils are Android's own.
 */
@Composable
fun BarsLike(dark: Boolean) {
    val activity = LocalActivity.current as? ComponentActivity ?: return
    LaunchedEffect(activity, dark) {
        activity.enableEdgeToEdge(
            SystemBarStyle.auto(Color.TRANSPARENT, Color.TRANSPARENT) { dark },
            SystemBarStyle.auto(Color.argb(0xe6, 0xFF, 0xFF, 0xFF), Color.argb(0x80, 0x1b, 0x1b, 0x1b)) { dark },
        )
    }
}
