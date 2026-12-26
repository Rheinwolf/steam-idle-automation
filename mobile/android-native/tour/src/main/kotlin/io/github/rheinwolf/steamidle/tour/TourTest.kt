package io.github.rheinwolf.steamidle.tour

import android.os.Build
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import androidx.test.uiautomator.By
import androidx.test.uiautomator.BySelector
import androidx.test.uiautomator.Configurator
import androidx.test.uiautomator.StaleObjectException
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.UiObject2
import androidx.test.uiautomator.Until
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import java.io.File
import java.util.regex.Pattern

/** Pairs the app with a pretend PC (mobile/tool/fake_pc.py --tls) and looks at every page. The phone speaks English. */
@RunWith(AndroidJUnit4::class)
class TourTest {
    private val tests = InstrumentationRegistry.getInstrumentation()
    private val phone = UiDevice.getInstance(tests)
    private val app = "io.github.rheinwolf.steamidle.remote"
    private val pictures = File(tests.targetContext.getExternalFilesDir(null), "tour").apply { mkdirs() }
    private var number = 0

    private fun shoot(name: String) {
        Thread.sleep(1500) // pictures of the games load, movements end
        phone.takeScreenshot(File(pictures, "%02d-%s.png".format(++number, name)))
    }

    /** Like a tap on the icon. The shell does it: since Android 11 one app does not simply see the others. */
    private fun open() = phone.executeShellCommand("am start -W -n $app/.MainActivity -a android.intent.action.MAIN -c android.intent.category.LAUNCHER")

    private fun see(what: BySelector, wait: Long = 15_000): UiObject2 {
        val found = phone.wait(Until.findObject(what), wait)
        if (found == null) { shoot("missing"); phone.dumpWindowHierarchy(File(pictures, "%02d-missing.xml".format(number))) }
        assertNotNull("not on the screen: $what", found)
        return found
    }

    private val missed = mutableListOf<String>()

    /** One stop of the tour. When it fails the tour goes on with a fresh start of the app, so one run shows every problem. */
    private fun stop(name: String, visit: () -> Unit) = try { visit() } catch (e: Throwable) {
        missed += "$name: $e at ${e.stackTrace.firstOrNull { it.className == javaClass.name && it.methodName != "see" }}"
        again()
    }

    private fun again() { phone.executeShellCommand("am force-stop $app"); open(); see(By.text("GAMING-PC"), 60_000) }

    /** Looks a second time when the screen draws itself anew between looking and pressing. The click finds that out before it touches anything. */
    private fun press(what: BySelector) {
        repeat(4) { try { return see(what).click() } catch (e: StaleObjectException) { Thread.sleep(200) } }
        see(what).click()
    }

    private fun tap(text: String) = press(By.text(text))

    /** Opens a page through its tile on the start page of the PC, takes a picture and goes back. */
    private fun page(tile: String, name: String) {
        val across = phone.displayWidth / 2
        for (i in 0..8) {
            // only a tile in the upper part of the screen is safe from the bar at the bottom
            val there = phone.wait(Until.findObject(By.text(tile)), 1500)
            if (there != null && there.visibleCenter.y in phone.displayHeight / 6..phone.displayHeight * 7 / 10) break
            phone.swipe(across, phone.displayHeight * 6 / 10, across, phone.displayHeight * 4 / 10, 40)
            Thread.sleep(800) // the list rolls out
        }
        tap(tile)
        assertTrue("$tile did not open", phone.wait(Until.gone(By.text("GAMING-PC")), 15_000))
        see(By.text(tile)); shoot(name)
        phone.pressBack(); see(By.text("GAMING-PC")); see(By.text("Lists"))
    }

    @Test
    fun everyPage() {
        // the hours count every second, so the screen never comes to rest
        Configurator.getInstance().waitForIdleTimeout = 0
        val pc = InstrumentationRegistry.getArguments().getString("pc").orEmpty()
        assertTrue("SIA_TOUR_PC is the link of the pretend PC", pc.startsWith("https://"))
        if (Build.VERSION.SDK_INT >= 33) phone.executeShellCommand("pm grant $app android.permission.POST_NOTIFICATIONS")
        if (Build.VERSION.SDK_INT >= 37) phone.executeShellCommand("pm grant $app android.permission.ACCESS_LOCAL_NETWORK")
        open()

        see(By.text("Add PC"), 60_000); shoot("start")
        tap("Add PC"); see(By.text("Scan QR code")); shoot("pair")
        see(By.clazz("android.widget.EditText")).text = pc
        press(By.text("Connect").enabled(true))
        // the PC was offline: its report lies over the app, once
        see(By.text("The PC was offline, but all is well"), 30_000); see(By.text("Playtime arrived at Steam")); shoot("outage")
        tap("All right")
        // it did not survive the self-destruct mode either: that report stays on top until somebody has read it
        see(By.textContains("last game started: Hades")); shoot("crash"); tap("Got it")
        assertTrue("the report about the crash stays", phone.wait(Until.gone(By.textContains("last game started: Hades")), 15_000))
        see(By.text("GAMING-PC")); see(By.desc("Stop Playtime")); shoot("home")

        stop("lists") { tap("Lists"); see(By.textContains("Portal 2")); shoot("lists") }
        stop("log") { tap("Log"); shoot("log") }
        stop("settings of the PC") { tap("Settings"); shoot("pc-settings"); tap("Overview"); see(By.text("GAMING-PC")) }
        for ((tile, name) in listOf("Playtime" to "playtime", "Achievements" to "achievements", "Free packages" to "free", "Library" to "library"))
            stop(name) { page(tile, name) }

        // press the stop button of the running playtime mode: the PC follows and the button turns into "start"
        stop("start and stop") {
            repeat(2) { phone.swipe(phone.displayWidth / 2, phone.displayHeight / 3, phone.displayWidth / 2, phone.displayHeight * 2 / 3, 10) }
            press(By.desc("Stop Playtime")); press(By.desc("Start Playtime")); see(By.desc("Stop Playtime"))
        }
        // the way in lies at the very end of the page. Pressing "start" before the timer is over does nothing
        stop("self-destruct") {
            val across = phone.displayWidth / 2
            var more = 2 // once it shows up, on to the real end: the bar at the bottom must not cover it
            for (i in 0..12) {
                if (phone.hasObject(By.text("Self-destruct mode")) && more-- == 0) break
                phone.swipe(across, phone.displayHeight * 6 / 10, across, phone.displayHeight * 3 / 10, 40)
                Thread.sleep(800)
            }
            tap("Self-destruct mode"); see(By.textContains("ENTIRE LIBRARY AT ONCE")); see(By.textContains("unlocks in")); shoot("self-destruct")
            tap("Start everything"); Thread.sleep(3000); see(By.textContains("unlocks in"))
            tap("Cancel"); assertTrue("the warning stays", phone.wait(Until.gone(By.textContains("unlocks in")), 15_000))
            again()
        }
        // the seal of the messenger works in the finished app too, on this Android: the pretend PC repeats every message
        stop("messenger") {
            press(By.desc("Messenger")); see(By.text("What is protected")); shoot("chats")
            tap("GAMING-PC"); see(By.desc("Send"))
            see(By.clazz("android.widget.EditText")).text = "00000000"
            // a moment after typing the button is still locked, and its symbol does not say so. Pressing again is harmless: once sent, the box is empty
            for (i in 1..5) { press(By.desc("Send")); if (phone.wait(Until.hasObject(By.clazz("android.widget.TextView").text("00000000")), 3000)) break }
            assertTrue("no answer from the PC", phone.wait({ it.findObjects(By.text("00000000")).size == 2 }, 40_000)); shoot("talk")
            again()
        }
        stop("app settings") { press(By.desc("App settings")); see(By.text("App settings")); shoot("app-settings"); phone.pressBack() }

        // the pairing survives a restart: it lies sealed in the phone's key store
        stop("restart") {
            again(); shoot("again")
            assertTrue("the report about the outage came twice", !phone.hasObject(By.text("All right")))
        }
        assertTrue(missed.joinToString("\n", "missed stops:\n"), missed.isEmpty())
    }

    private fun version() = Regex("versionName=(\\S+)").find(phone.executeShellCommand("dumpsys package $app"))?.groupValues?.get(1)

    /** v4.9.0: the app finds a newer version on a pretend GitHub (mobile/tool/fake_github.py) and replaces itself. Runs after [everyPage]. */
    @Test
    fun updatesItself() {
        Configurator.getInstance().waitForIdleTimeout = 0
        val new = InstrumentationRegistry.getArguments().getString("new").orEmpty()
        val old = version()
        assertTrue("$old is not older than $new", new.isNotEmpty() && old != new)
        again()
        press(By.desc("App settings")); see(By.text("App settings"))
        // the version is the last block of the settings
        val across = phone.displayWidth / 2
        for (i in 0..25) {
            val there = phone.wait(Until.findObject(By.textStartsWith("App version $old")), 700)
            if (there != null && there.visibleCenter.y < phone.displayHeight * 8 / 10) break
            phone.swipe(across, phone.displayHeight * 7 / 10, across, phone.displayHeight * 3 / 10, 20)
        }
        shoot("update-settings")
        press(By.textStartsWith("App version $old"))
        see(By.text("Version $new is here"), 30_000); shoot("update-card")
        press(By.text("Download and install"))
        becomes(new, "update")
        // the new version starts and still knows its PC
        Thread.sleep(3000); again(); shoot("updated")
    }

    private val yes = By.res(java.util.regex.Pattern.compile(".*:id/(ok_button|button1)"))

    /** Waits until Android has put [wanted] in the place of the app, and answers its question where it asks one. */
    private fun becomes(wanted: String, name: String) {
        val question = Build.VERSION.SDK_INT < 31 // older Android asks before every update
        if (question) { see(yes, 60_000); shoot("$name-question") }
        val end = System.currentTimeMillis() + 120_000
        while (version() != wanted && System.currentTimeMillis() < end) {
            // the button may first scroll the list of permissions, so it is pressed until the new version is there
            if (question) phone.findObject(yes)?.runCatching { click() }
            Thread.sleep(2000)
        }
        if (version() != wanted) shoot("$name-missing")
        assertTrue("still ${version()}", version() == wanted)
    }

    /** Opens the change log through the settings and presses "Downgrade to …" in the entry of [version]. */
    private fun askBack(version: String) {
        again()
        press(By.desc("App settings")); see(By.text("App settings"))
        val across = phone.displayWidth / 2
        for (i in 0..25) {
            val there = phone.wait(Until.findObject(By.textStartsWith("App version ")), 700)
            if (there != null && there.visibleCenter.y < phone.displayHeight * 8 / 10) break
            phone.swipe(across, phone.displayHeight * 7 / 10, across, phone.displayHeight * 3 / 10, 20)
        }
        // a touch on a list that still rolls only stops it, so it rests first and is pressed again if the page stays away
        for (i in 0..3) {
            Thread.sleep(1000); press(By.textStartsWith("App version "))
            if (phone.wait(Until.findObject(By.text("Search the change log")), 5000) != null) break
        }
        see(By.text("Search the change log"), 30_000)
        // The field is there before the list: without waiting, the first swipe could push a short newest entry off the top (v5.1.6)
        see(By.text(Pattern.compile("v\\d+\\.\\d+\\.\\d+")), 30_000); Thread.sleep(1000)
        // the newest entries are open, the others open with a tap on their head
        for (i in 0..60) {
            if (phone.findObject(By.text("Downgrade to v$version …"))?.let { it.visibleCenter.y < phone.displayHeight * 8 / 10 } == true) break
            val head = phone.findObject(By.text("v$version"))
            if (head != null && head.visibleCenter.y < phone.displayHeight * 6 / 10 && phone.wait(Until.findObject(By.text("Downgrade to v$version …")), 500) == null && !opened) { opened = true; Thread.sleep(1000); press(By.text("v$version")); Thread.sleep(1000); continue }
            phone.swipe(across, phone.displayHeight * 7 / 10, across, phone.displayHeight * 4 / 10, 25)
            Thread.sleep(300)
        }
        shoot("back-entry"); press(By.text("Downgrade to v$version …"))
        see(By.textStartsWith("Really go back from v")); shoot("back-warning")
        val go = see(By.textStartsWith("Continue"))
        go.click(); Thread.sleep(1500) // too early: nothing may happen
        see(By.textStartsWith("Continue ("))
        press(By.text("Continue")) // the seconds are over
    }
    private var opened = false

    /** v5.1.3: back to the version before the update, right over the newer one. The pairing stays. Runs after [updatesItself]. */
    @Test
    fun goesBack() {
        Configurator.getInstance().waitForIdleTimeout = 0
        val old = InstrumentationRegistry.getArguments().getString("old").orEmpty()
        assertTrue("${version()} is not newer than $old", old.isNotEmpty() && version() != old)
        opened = true // the entry of this version is the newest one and already open
        askBack(old)
        becomes(old, "back")
        Thread.sleep(3000); again(); shoot("back-again")
    }

    /** v5.1.3: a version from before that Android does not accept over this one. The file waits in the downloads, the app goes. Runs after [goesBack]. */
    @Test
    fun goesFarBack() {
        Configurator.getInstance().waitForIdleTimeout = 0
        val old = InstrumentationRegistry.getArguments().getString("old").orEmpty()
        askBack(old)
        see(By.text("v$old: three steps left"), 60_000); see(By.textContains("SteamIdleAutomation-v$old-Android.apk")); shoot("back-steps")
        press(By.text("Uninstall the app"))
        see(yes, 30_000); shoot("back-uninstall")
        val end = System.currentTimeMillis() + 60_000
        while (version() != null && System.currentTimeMillis() < end) { phone.findObject(yes)?.runCatching { click() }; Thread.sleep(2000) }
        assertTrue("${version()} is still there", version() == null)
    }

    /** TEMPORARY: the change log comes from the real GitHub, on Android 7 only with the roots the app brings along. */
    @Test
    fun readsGitHub() {
        Configurator.getInstance().waitForIdleTimeout = 0
        val way = InstrumentationRegistry.getArguments().getString("way")
        again()
        press(By.desc("App settings")); see(By.text("App settings"))
        val across = phone.displayWidth / 2
        for (i in 0..25) {
            val there = phone.wait(Until.findObject(By.textStartsWith("App version ")), 700)
            if (there != null && there.visibleCenter.y < phone.displayHeight * 8 / 10) break
            phone.swipe(across, phone.displayHeight * 7 / 10, across, phone.displayHeight * 3 / 10, 20)
        }
        // a touch on a list that still rolls only stops it, so it rests first and is pressed again if the page stays away
        for (i in 0..3) {
            Thread.sleep(1000); press(By.textStartsWith("App version "))
            if (phone.wait(Until.findObject(By.text("Search the change log")), 5000) != null) break
        }
        see(By.text("Search the change log"), 30_000)
        val there = phone.wait(Until.findObject(By.text(Pattern.compile("v\\d+\\.\\d+\\.\\d+"))), 45_000) != null
        shoot("real-$way")
        assertTrue("change log there: $there", there == (way == "with" || Build.VERSION.SDK_INT > 24))
    }
}
