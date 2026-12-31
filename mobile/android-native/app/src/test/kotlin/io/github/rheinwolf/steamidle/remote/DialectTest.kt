package io.github.rheinwolf.steamidle.remote

import android.content.Context
import androidx.test.core.app.ApplicationProvider
import io.github.rheinwolf.steamidle.remote.core.ChangeLogs
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.Voice
import io.github.rheinwolf.steamidle.remote.core.t
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotEquals
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import java.util.Locale

/** v3.6.9: dialects are a choice in the settings, no phone brings one up by itself. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35], application = android.app.Application::class)
class DialectTest {
    private val app = ApplicationProvider.getApplicationContext<Context>()

    @Test fun onlyWhenPicked() {
        Texts.load(app, Locale.GERMAN, "")
        val german = t("dialects_hint")
        assertEquals(listOf("bar", "nds", "gsw"), Texts.dialects.keys.toList())
        for ((code, dialect) in Texts.dialects) {
            Texts.load(app, Locale.forLanguageTag(code), "")
            assertEquals("de", Texts.language) // v3.7.0: the language it belongs to, not English
            Texts.load(app, Locale.FRENCH, code)
            assertEquals(code, Texts.language)
            assertEquals("de", dialect.of)
            assertEquals("de", Texts.locale.language)
            assertNotEquals(german, t("dialects_hint"))
            assertEquals("docs/i18n/de/CHANGELOG.md", ChangeLogs.path("shared", code))
            assertEquals("de-DE", Voice.spoken(Prefs(), Locale.FRANCE))
        }
        Texts.load(app, Locale.FRENCH, "klingon")
        assertEquals("fr", Texts.language)
    }

    @Test fun theChoiceStays() {
        Texts.speak(app, "bar")
        assertEquals("bar", Texts.dialect(app))
        Texts.load(app)
        assertEquals("bar", Texts.language)
        Texts.speak(app, "")
        assertNotEquals("bar", Texts.language)
    }
}
