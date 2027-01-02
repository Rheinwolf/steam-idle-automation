package io.github.rheinwolf.steamidle.remote

import io.github.rheinwolf.steamidle.remote.core.ThisPhone
import io.github.rheinwolf.steamidle.remote.core.firstSign
import io.github.rheinwolf.steamidle.remote.core.short
import io.github.rheinwolf.steamidle.remote.ui.initials
import org.junit.Assert.assertEquals
import org.junit.Test

/** Names with emojis: what gets cut is cut between two signs, never through one. */
class SignsTest {
    private val family = "👨\u200D👩\u200D👧"

    @Test fun nothingIsCutInHalf() {
        assertEquals("Anna", "Anna".short(40))
        assertEquals("a".repeat(39), ("a".repeat(39) + "🎮").short(40))
        assertEquals("a".repeat(38) + "🎮", ("a".repeat(38) + "🎮🎮").short(40))
        assertEquals("a".repeat(35), ("a".repeat(35) + family).short(40))
        assertEquals("🇩🇪".repeat(10), "🇩🇪".repeat(25).short(40))
        assertEquals("a".repeat(39), ThisPhone.clean("a".repeat(39) + "🎮"))
    }

    @Test fun picturesMadeOfInitials() {
        assertEquals(family, family.firstSign())
        assertEquals("", "".firstSign())
        assertEquals("👾T", initials("👾 toast"))
        assertEquals("🇩🇪", initials("🇩🇪"))
        assertEquals("HK", initials("Hollow Knight"))
    }
}
