package io.github.rheinwolf.steamidle.tour

import android.content.Intent
import android.os.Build
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import androidx.test.uiautomator.By
import androidx.test.uiautomator.BySelector
import androidx.test.uiautomator.Configurator
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.UiObject2
import androidx.test.uiautomator.Until
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import java.io.File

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

    private fun see(what: BySelector, wait: Long = 15_000): UiObject2 {
        val found = phone.wait(Until.findObject(what), wait)
        if (found == null) shoot("missing")
        assertNotNull("not on the screen: $what", found)
        return found
    }

    private fun tap(text: String) = see(By.text(text)).click()

    private fun page(tile: String, name: String, proof: BySelector) {
        val down = phone.displayWidth / 2
        for (i in 0..6) {
            if (phone.wait(Until.hasObject(By.text(tile)), 1500)) break
            phone.swipe(down, phone.displayHeight * 2 / 3, down, phone.displayHeight / 3, 25)
        }
        tap(tile); see(proof); shoot(name)
        phone.pressBack(); see(By.text("Lists"))
    }

    @Test
    fun everyPage() {
        // the hours count every second, so the screen never comes to rest
        Configurator.getInstance().waitForIdleTimeout = 0
        val pc = InstrumentationRegistry.getArguments().getString("pc").orEmpty()
        assertTrue("SIA_TOUR_PC is the link of the pretend PC", pc.startsWith("https://"))
        if (Build.VERSION.SDK_INT >= 33) phone.executeShellCommand("pm grant $app android.permission.POST_NOTIFICATIONS")
        if (Build.VERSION.SDK_INT >= 37) phone.executeShellCommand("pm grant $app android.permission.ACCESS_LOCAL_NETWORK")
        val context = tests.context
        context.startActivity(context.packageManager.getLaunchIntentForPackage(app)!!.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TASK))

        see(By.text("Add PC"), 60_000); shoot("start")
        tap("Add PC"); see(By.text("Scan QR code")); shoot("pair")
        phone.findObject(By.clazz("android.widget.EditText")).text = pc
        see(By.text("Connect").enabled(true)).click()
        see(By.text("GAMING-PC"), 30_000); see(By.desc("Stop Playtime")); shoot("home")

        tap("Lists"); see(By.textContains("Portal 2")); shoot("lists")
        tap("Log"); shoot("log")
        tap("Settings"); shoot("pc-settings")
        tap("Overview"); see(By.text("GAMING-PC"))
        for ((tile, name) in listOf("Playtime" to "playtime", "Achievements" to "achievements", "Free packages" to "free", "Library" to "library")) page(tile, name, By.desc("Back"))

        // press the stop button of the running playtime mode: the PC follows and the button turns into "start"
        repeat(2) { phone.swipe(phone.displayWidth / 2, phone.displayHeight / 3, phone.displayWidth / 2, phone.displayHeight * 2 / 3, 10) }
        see(By.desc("Stop Playtime")).click(); see(By.desc("Start Playtime")).click(); see(By.desc("Stop Playtime"))
        see(By.desc("App settings")).click(); see(By.text("App settings")); shoot("app-settings")
        phone.pressBack()

        // the pairing survives a restart: it lies sealed in the phone's key store
        phone.executeShellCommand("am force-stop $app")
        context.startActivity(context.packageManager.getLaunchIntentForPackage(app)!!.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TASK))
        see(By.text("GAMING-PC"), 60_000); shoot("again")
    }
}
