package io.github.rheinwolf.steamidle.remote

import android.graphics.Bitmap
import androidx.activity.ComponentActivity
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.semantics.SemanticsActions
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.hasScrollToNodeAction
import androidx.compose.ui.test.isDialog
import androidx.compose.ui.test.performSemanticsAction
import androidx.compose.ui.test.junit4.v2.createAndroidComposeRule
import androidx.compose.ui.test.onRoot
import androidx.lifecycle.viewModelScope
import coil3.ImageLoader
import coil3.SingletonImageLoader
import coil3.decode.BitmapFactoryDecoder
import com.materialkolor.dynamicColorScheme
import com.materialkolor.dynamiccolor.ColorSpec
import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.AchPerson
import io.github.rheinwolf.steamidle.remote.core.FriendRow
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Sheet
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.Update
import io.github.rheinwolf.steamidle.remote.ui.App
import io.github.rheinwolf.steamidle.remote.ui.AppTheme
import io.github.rheinwolf.steamidle.remote.ui.BackDialog
import io.github.rheinwolf.steamidle.remote.ui.Page
import io.github.rheinwolf.steamidle.remote.watch.BackView
import io.github.rheinwolf.steamidle.remote.watch.Step
import io.github.rheinwolf.steamidle.remote.watch.UpdateView
import io.github.rheinwolf.steamidle.remote.watch.Updater
import kotlinx.coroutines.launch
import kotlinx.coroutines.runBlocking
import org.json.JSONObject
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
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
 * Pictures of the real pages against mobile/tool/fake_pc.py:
 *   python mobile/tool/fake_pc.py --port 18765 &
 *   python mobile/tool/fake_pc.py --port 18769 --tls --admin &
 *   SIA_FAKE_PC=127.0.0.1:18765 SIA_FAKE_PC_ADMIN=127.0.0.1:18769 SIA_SHOTS=/some/folder gradle :app:testDebugUnitTest --tests '*PicturesTest*'
 */
@Config(sdk = [35], qualifiers = "w412dp-h915dp-420dpi")
abstract class Pictures(private val name: String, private val page: Page, private val dark: Boolean) {
    @get:Rule val rule = createAndroidComposeRule<ComponentActivity>()

    @get:Rule val temp = TemporaryFolder()

    private val joined = name == "pcsettings-end" || page == Page.Fleet || page == Page.Friends || page == Page.FriendAch || page == Page.Paid || page == Page.Wishes || page == Page.Saves || page == Page.Room || page == Page.Diary || page == Page.Trophies || page == Page.Pile || page == Page.Downloads || page == Page.Gone || page == Page.Addons || page == Page.Launch || page == Page.Players || page == Page.Night || page == Page.Cloud || page == Page.Jotter || page == Page.Shops || page == Page.Companions || page == Page.Mods || page == Page.Shots || page is Page.ShotsOf || page == Page.Level || page == Page.SteamCheck || page is Page.GameAch || page in chats || page in options

    @Test fun picture() {
        val pc = System.getenv(if (joined) "SIA_FAKE_PC_ADMIN" else "SIA_FAKE_PC"); val folder = System.getenv("SIA_SHOTS")
        assumeNotNull(pc, folder)
        Texts.load(rule.activity, Locale.forLanguageTag(System.getenv("SIA_LANG") ?: "de"))
        SingletonImageLoader.setUnsafe(ImageLoader.Builder(rule.activity).components { add(BitmapFactoryDecoder.Factory()) }.build())
        val safe = store(temp.root).apply {
            if (page != Page.Pcs && page != Page.Pair) change {
                val (host, port) = pc.split(':')
                val fp = if (joined) runBlocking { Api.probe(host, port.toInt()) } else ""
                listOf(Pc("a", host, port.toInt(), "TESTTEST", fp = fp, secret = if (fp.isEmpty()) "" else "test-pair-secret", gone = name == "signedoff"))
            }
            save(Prefs(termSpeed = 0, voiceAuto = false))
        }
        val m = AppModel(safe)
        if (name.startsWith("update")) Updater.pretend(UpdateView(Update("99.0.1", "https://github.com/", 3_400_000, "0".repeat(64)), step = if (name == "update-loading") Step.Loading else Step.Rest, part = 0.42f, checked = 1_766_600_000_000))
        if (name in backs) Updater.pretend(backs.getValue(name).takeIf { it.saved.isNotEmpty() || it.step != Step.Rest })
        rule.mainClock.autoAdvance = false
        val wallpaper = Color((System.getenv("SIA_WALLPAPER") ?: "4C6FBF").toLong(16) or 0xFF000000)
        rule.setContent { AppTheme(dark, dynamicColorScheme(wallpaper, dark, specVersion = ColorSpec.SpecVersion.SPEC_2025)) { App(m, if (name == "friend") toast() else if (name == "friend-ach") feats() else page); if (name in backs) BackDialog(backs.getValue(name).version, "stay") { } } }
        val talks = listOf("Steht die Leitung?", "Startcode: 00000000", "Und bitte nichts anfassen, was rot ist. ☢")
        var group = if (name == "group") "" else "-"
        repeat(if (page is Page.Talk) 150 else 60) { // the network and the pictures need real time, the animations the test clock
            Thread.sleep(60)
            ShadowLooper.idleMainLooper()
            if (name == "talk" && it == 60) talks.forEachIndexed { i, text -> m.talk { chat -> chat.write("pc", text, i == 1, if (i == 1) 60 else 0) } }
            if (group.isEmpty() && name == "group") m.chat?.now?.chats?.keys?.firstOrNull { id -> id.startsWith("g:") }?.let { id -> group = id; m.wantedChat = id }
            if (name == "invite" && it == 40) runBlocking { m.invite("control", 10, 1) }
            if (it == 25) spoken[name]?.let(m::understand)
            if (name == "pcsettings-end" && it == 50) rule.onNode(hasScrollToNodeAction()).performSemanticsAction(SemanticsActions.ScrollBy) { by -> by(0f, 100_000f) } // all the way down
            if (name == "options-save" && it == 30) m.viewModelScope.launch { m.setOption("plan_active", "new:mix") }
            if (name != "outage") m.closeBoard()
            rule.mainClock.advanceTimeBy(80)
        }
        if (name == "pcsettings-end" || page == Page.Same) { // on by itself; a PC with many phones needs a moment longer
            for (n in 1..400) if (m.chat?.now?.sync?.on != true) { Thread.sleep(60); ShadowLooper.idleMainLooper(); rule.mainClock.advanceTimeBy(80) }
            assertTrue("the same settings on all devices are not on by themselves", m.chat?.now?.sync?.on == true)
            repeat(12) { ShadowLooper.idleMainLooper(); rule.mainClock.advanceTimeBy(80) }
        }
        if (page in chats && page != Page.ChatSafe) assertTrue(m.chatOn && m.chatError.isEmpty())
        assertTrue("the made-up phones have not said hello", group.isNotEmpty())
        if (m.pcs.isNotEmpty() && name != "signedoff") assertNotNull(m.status)
        val file = File(folder, "$name-${if (dark) "dark" else "light"}.png").apply { parentFile!!.mkdirs() }
        file.outputStream().use { (if (m.board != null || name in backs) rule.onNode(isDialog()) else rule.onRoot()).captureToImage().asAndroidBitmap().compress(Bitmap.CompressFormat.PNG, 100, it) }
        if (joined) runBlocking { Api(m.current!!).manage("leave") } // a PC takes 32 phones, and every picture is a new one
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

/** An invented friend of the pretend PC. Made late: outside of a test there is no JSON. */
private fun toast() = Page.OneFriend(FriendRow(JSONObject("""{"id":"76561190000000001","name":"Captain Toast","state":"ok","place":1,"minutes":291000,"recent":2200,"games":412,"shared":96,"ahead":81000}""")))

private fun feats() = Page.OneFriendAch(AchPerson(JSONObject("""{"id":"76561190000000001","name":"Captain Toast","state":"ok","place":1,"unlocked":8120,"perfect":31,"average":64.2,"started":180,"shared":96,"ahead":2100}""")))

/** What is said to the phone in the pictures. */
private val spoken = mapOf("voice-game" to "Starte Hollow Knight", "voice-doubt" to "Starte Witcher Hollow", "voice-ach" to "Erfolge freischalten", "voice-status" to "Wie lange noch?")

/** Back to an older version: the warnings and the way there. */
private val backs = mapOf(
    "back" to BackView("2.8.1", Step.Rest), "back-gone" to BackView("2.7.2", Step.Rest), "back-loading" to BackView("2.8.1", Step.Loading, 0.42f),
    "back-steps" to BackView("2.7.2", Step.Rest, saved = Update.file("2.7.2")),
)

private val chats = setOf(Page.Chats, Page.Talk("pc"), Page.ChatSettings, Page.ChatSafe, Page.Same)

private val options = setOf(Page.Options, Page.OptionGroup("run", "Was wie lange laufen soll"), Page.OptionGroup("remote", "Handy"), Page.OptionGroup("net", "Netz"), Page.OptionGroup("look", "Design"))

private val pages = listOf(
    arrayOf<Any>("home", Page.Home), arrayOf("outage", Page.Home), arrayOf("lists", Page.Lists), arrayOf("game", Page.GameInfo(1245620, "ELDEN RING")),
    arrayOf("playtime", Page.Playtime), arrayOf("library", Page.Library), arrayOf("friends", Page.Friends), arrayOf("friend", Page.Friends), arrayOf("achs", Page.FriendAch), arrayOf("friend-ach", Page.FriendAch), arrayOf("game-ach", Page.GameAch(1245620, "ELDEN RING")), arrayOf("paid", Page.Paid), arrayOf("wishes", Page.Wishes), arrayOf("saves", Page.Saves), arrayOf("shots", Page.Shots), arrayOf("shots-game", Page.ShotsOf("1245620", "ELDEN RING")), arrayOf("room", Page.Room), arrayOf("diary", Page.Diary), arrayOf("trophies", Page.Trophies), arrayOf("pile", Page.Pile), arrayOf("downloads", Page.Downloads), arrayOf("gone", Page.Gone), arrayOf("addons", Page.Addons), arrayOf("launch", Page.Launch), arrayOf("players", Page.Players), arrayOf("night", Page.Night), arrayOf("cloud", Page.Cloud), arrayOf("jotter", Page.Jotter), arrayOf("shops", Page.Shops), arrayOf("companions", Page.Companions), arrayOf("mods", Page.Mods), arrayOf("level", Page.Level), arrayOf("steamcheck", Page.SteamCheck), arrayOf("buy", Page.Buy), arrayOf("buy-one", Page.BuyOne("620", "Portal 2")), arrayOf("news", Page.News()), arrayOf("news-game", Page.News(620, "Portal 2")),
    arrayOf("log", Page.Log), arrayOf("achievements", Page.Achievements), arrayOf("free", Page.Free), arrayOf("rank", Page.Rank), arrayOf("party", Page.Party), arrayOf("perfect", Page.Perfect),
    *Sheet.entries.map { arrayOf<Any>("review-${it.name.lowercase()}", Page.Review(it)) }.toTypedArray(),
    arrayOf("pings", Page.Pings), arrayOf("internet", Page.Internet), arrayOf("pcsettings", Page.PcSettings), arrayOf("pcsettings-end", Page.PcSettings), arrayOf("settings", Page.Settings), arrayOf("changelog", Page.ChangeLog),
    arrayOf("update", Page.ChangeLog), arrayOf("update-loading", Page.ChangeLog), arrayOf("update-settings", Page.Settings),
    *backs.keys.map { arrayOf<Any>(it, Page.ChangeLog) }.toTypedArray(),
    arrayOf("pcs", Page.Pcs), arrayOf("pair", Page.Pair), arrayOf("fleet", Page.Fleet), arrayOf("invite", Page.Fleet), arrayOf("signedoff", Page.Home), arrayOf("tripwire", Page.Tripwire), arrayOf("events", Page.Events),
    arrayOf("chats", Page.Chats), arrayOf("talk", Page.Talk("pc")), arrayOf("group", Page.Talk("pc")), arrayOf("chatsettings", Page.ChatSettings), arrayOf("chatsafe", Page.ChatSafe), arrayOf("same", Page.Same),
    arrayOf("voice", Page.Voice), arrayOf("voice-game", Page.Voice), arrayOf("voice-doubt", Page.Voice), arrayOf("voice-ach", Page.Voice), arrayOf("voice-status", Page.Voice),
    *options.zip(listOf("options", "options-run", "options-remote", "options-net", "options-look")) { page, name -> arrayOf<Any>(name, page) }.toTypedArray(),
    arrayOf("options-save", Page.OptionGroup("run", "Was wie lange laufen soll")),
)
