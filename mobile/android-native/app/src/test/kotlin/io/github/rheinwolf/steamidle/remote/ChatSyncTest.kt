package io.github.rheinwolf.steamidle.remote

import io.github.rheinwolf.steamidle.remote.core.BoxLetter
import io.github.rheinwolf.steamidle.remote.core.Card
import io.github.rheinwolf.steamidle.remote.core.ChatClient
import io.github.rheinwolf.steamidle.remote.core.ChatLetters
import io.github.rheinwolf.steamidle.remote.core.ChatPost
import io.github.rheinwolf.steamidle.remote.core.ChatState
import io.github.rheinwolf.steamidle.remote.core.Lock
import io.github.rheinwolf.steamidle.remote.core.Part
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Person
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Shared
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.core.Wide
import io.github.rheinwolf.steamidle.remote.core.asking
import io.github.rheinwolf.steamidle.remote.core.canChange
import io.github.rheinwolf.steamidle.remote.core.circleRows
import io.github.rheinwolf.steamidle.remote.core.hearSync
import io.github.rheinwolf.steamidle.remote.core.inviteSync
import io.github.rheinwolf.steamidle.remote.core.joinSync
import io.github.rheinwolf.steamidle.remote.core.list
import io.github.rheinwolf.steamidle.remote.core.obj
import io.github.rheinwolf.steamidle.remote.core.own
import io.github.rheinwolf.steamidle.remote.core.refuseSync
import io.github.rheinwolf.steamidle.remote.core.spread
import io.github.rheinwolf.steamidle.remote.core.startSync
import io.github.rheinwolf.steamidle.remote.core.stopSync
import io.github.rheinwolf.steamidle.remote.core.strings
import io.github.rheinwolf.steamidle.remote.core.text
import io.github.rheinwolf.steamidle.remote.core.seenSync
import io.github.rheinwolf.steamidle.remote.core.trustSync
import io.github.rheinwolf.steamidle.remote.core.widenSync
import kotlinx.coroutines.runBlocking
import org.json.JSONArray
import org.json.JSONObject
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import java.io.File

/** The same settings on every device: against what the PC has recorded, and with real letters. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35])
class ChatSyncTest {
    @get:Rule val folder = TemporaryFolder()

    /** The same text for the same content, whatever the order of its keys; "to" of a letter has no order either. */
    private fun plain(x: Any?): String = when (x) {
        is JSONObject -> x.keys().asSequence().sorted().joinToString(",", "{", "}") { k -> "$k:" + if (k == "to" && x.opt(k) is JSONArray) x.strings(k).sorted() else plain(x.opt(k)) }
        is JSONArray -> (0 until x.length()).joinToString(",", "[", "]") { plain(x.opt(it)) }
        else -> "$x"
    }

    private fun view(s: ChatState) = JSONObject().put("on", s.sync.on).put("since", s.sync.since).put("asks", JSONArray(s.asking)).put("wanted", JSONObject(s.sync.wanted))
        .put("v", JSONObject(s.sync.values.mapValues { it.value.text })).put("w", JSONObject(s.sync.values.mapValues { it.value.at }))
        .put("pals", JSONObject(s.sync.pals.mapValues { (_, p) -> JSONArray(listOf(p.part.ordinal, p.due, p.told, p.groups, p.lag)) })).put("wide", s.sync.wide.ordinal).put("more", s.sync.offersMore)
        .put("was", s.sync.was?.let { JSONObject(it) } ?: JSONObject.NULL)

    @Test fun playsLikeThePc() {
        val v = JSONObject(File("../../../tests/fixtures/shared/chat_sync_play.json").readText())
        val seeds = v.obj("seeds").let { s -> s.keys().asSequence().associateWith { s.getString(it) } }
        val plays = v.getJSONArray("plays")
        for (n in 0 until plays.length()) {
            val all = seeds.mapValues { (me, seed) ->
                ChatState.fresh(0).copy(seed = seed, me = me, people = (seeds - me).mapValues { (who, s) -> Person(who, "phone", Card(ChatLetters.signPublic(s), "", 1, "")) })
            }.toMutableMap()
            val steps = plays.getJSONArray(n)
            for (i in 0 until steps.length()) {
                val step = steps.getJSONObject(i); val at = step.text("at"); val t = step.getLong("t"); val who = step.text("who")
                var s = all.getValue(at)
                s = when (step.text("do")) {
                    "hear" -> s.hearSync(step.text("from"), step.obj("c"), t)
                    "own" -> s.own(step.obj("set").let { o -> o.keys().asSequence().associateWith { o.getString(it) } }, step.strings("skip").toSet(), step.getBoolean("groups"), t)
                    "join" -> s.joinSync(who, t)
                    "trust" -> s.trustSync(who, t)
                    "seen" -> s.seenSync()
                    "refuse" -> s.refuseSync(who, t)
                    "start" -> s.startSync(t)
                    "invite" -> s.inviteSync(who)
                    "stop" -> s.stopSync(t)
                    "widen" -> s.widenSync(step.getBoolean("yes"), t)
                    "old" -> s.copy(sync = s.sync.copy(wide = Wide.Open))
                    else -> s.spread(t).let { x ->
                        fun line(to: String, quiet: Boolean, c: JSONObject) = "$to $quiet ${plain(JSONObject("$c"))}"
                        assertEquals("$n/$i", step.list("sent").map { line(it.text("to"), it.getBoolean("quiet"), it.obj("c")) }.sorted(), x.out.map { line(it.to, it.quiet, it.content) }.sorted())
                        x.copy(out = emptyList())
                    }
                }
                assertEquals("$n/$i ${step.text("do")}", plain(step.obj("then")), plain(view(s)))
                all[at] = ChatState.of(JSONObject("${s.json()}"), 0) // survives being closed
            }
        }
    }

    // ---- with letters ----
    private var time = 1_800_000_000L
    private val cards = HashMap<String, JSONObject>()
    private val boxes = HashMap<String, List<BoxLetter>>()
    private val rung = ArrayList<String>()
    private var q = 0L
    private val names = listOf("pc", "anna", "bert")

    private fun office(me: String) = object : ChatPost {
        override suspend fun hello(card: JSONObject): JSONObject { cards[me] = ChatLetters.readCard(card).json(); return people() }
        override suspend fun people(): JSONObject = JSONObject().put("me", me).put("days", 14).put("write", true).put("card", cards[me] ?: JSONObject.NULL)
            .put("people", JSONArray((names - me).map { JSONObject().put("id", it).put("name", it).put("kind", "phone").put("card", cards[it] ?: JSONObject.NULL) }))
        override suspend fun send(to: String, n: String, letter: String, quiet: Boolean): String { if (!quiet) rung += to; boxes[to] = boxes[to].orEmpty() + BoxLetter(++q, me, letter); return "" }
        override suspend fun box() = boxes[me].orEmpty()
        override suspend fun got(numbers: List<Long>) { boxes[me] = boxes[me].orEmpty().filter { it.q !in numbers } }
    }

    private val all = names.associateWith { ChatClient(JSONObject(), clock = { time }) }
    private val prefs = names.associateWithTo(HashMap()) { Prefs() }
    private val pc get() = all.getValue("pc"); private val anna get() = all.getValue("anna"); private val bert get() = all.getValue("bert")

    private fun round(times: Int = 3) = repeat(times) {
        for ((who, c) in all) {
            val p = prefs.getValue(who)
            c.own(p.shared(), p.kept(), "groups" in p.chatSyncWhat)
            runBlocking { c.sync(office(who)) }
            val took = c.now.sync.wanted
            prefs[who] = took.entries.fold(p) { x, (name, text) -> x.with(name, text)!! }
            c.follow(took.keys.associateWith { c.now.sync.values.getValue(it) })
        }
    }

    private fun together() {
        round(2); pc.startSync(); round()
        assertEquals(setOf("anna", "bert"), rung.toSet())
        anna.joinSync("pc"); bert.joinSync("pc"); round()
        assertEquals(listOf(Part.In, Part.In), bert.now.circleRows.map { it.second })
    }

    @Test fun oneYesAndThenEverythingIsTheSame() {
        prefs["pc"] = Prefs(chatNote = "off")
        round(2); pc.startSync(); round()
        assertEquals("name", prefs.getValue("anna").chatNote)
        assertEquals(listOf("pc"), anna.now.asking)
        anna.joinSync("pc"); round(); bert.joinSync("pc"); round()
        assertEquals(setOf("off"), prefs.values.map { it.chatNote }.toSet())
        rung.clear(); time += 5
        prefs["bert"] = prefs.getValue("bert").copy(chatBurn = 60, chatShots = true)
        round()
        assertEquals(setOf(60 to true), prefs.values.map { it.chatBurn to it.chatShots }.toSet())
        assertTrue(rung.isEmpty())
        time += 5; anna.stopSync(); round()
        prefs["pc"] = prefs.getValue("pc").copy(chatBurn = 0); round()
        assertEquals(60, prefs.getValue("anna").chatBurn)
        assertEquals(0, prefs.getValue("bert").chatBurn)
        assertEquals(Part.Left, pc.now.circleRows.toMap()["anna"])
    }

    @Test fun groupsOfTheOthers() {
        together()
        val g = anna.setGroup("", "Bunker", listOf("bert"))
        round()
        assertTrue(bert.now.canChange(g))
        assertEquals(g, bert.setGroup(g, "Bunker 2", listOf("anna", "pc")))
        round()
        assertEquals(setOf("Bunker 2"), all.values.map { it.now.title(g) }.toSet())
        assertEquals("anna", pc.now.chats.getValue(g).owner)
        prefs["anna"] = Prefs(chatSyncWhat = Prefs.chatShared - "groups")
        round()
        assertFalse(bert.now.canChange(g))
    }

    /** v3.1.5: the own PC needs no yes. What was set here is kept until somebody has read the notice, and a no counts for good. */
    @Test fun thePcNeedsNoYes() {
        val anna = all.getValue("anna"); val bert = all.getValue("bert")
        anna.trusts = true
        prefs["anna"] = Prefs(chatKeepDays = 90); prefs["pc"] = Prefs(chatKeepDays = 7)
        round(); all.getValue("pc").startSync(); round()
        assertEquals(listOf(true, false), listOf(anna.now.sync.on, bert.now.sync.on))
        assertEquals(7, prefs.getValue("anna").chatKeepDays)
        assertEquals("90", anna.now.sync.was!!["keep"])
        anna.seenSync()
        assertEquals(null, anna.now.sync.was)
        anna.stopSync(); all.getValue("pc").inviteSync("anna"); time += 5; round()
        assertFalse(anna.now.sync.on)
    }

    @Test fun everythingElseToo() {
        prefs["bert"] = Prefs(chatSyncMore = Prefs.topics - "ping")
        together(); time += 5
        prefs["anna"] = prefs.getValue("anna").copy(notifyStarted = true, logEvery = -1, pingCount = 10, scheme = "dark", nameOwn = "Anna")
        round()
        val pc = prefs.getValue("pc"); val bert = prefs.getValue("bert")
        assertEquals(listOf(true, -1, 10, "system", ""), listOf(pc.notifyStarted, pc.logEvery, pc.pingCount, pc.scheme, pc.nameOwn))
        assertEquals(listOf(true, -1, 1), listOf(bert.notifyStarted, bert.logEvery, bert.pingCount))
    }

    /** Whoever agreed to v2.9.5 agreed to the messenger, not to more. */
    @Test fun askedOnceMore() {
        together()
        for (c in all.values) c.widenSync(false)
        val old = ChatClient(JSONObject("${anna.now.json()}").apply { getJSONObject("sync").remove("wide") }, clock = { time })
        assertEquals(Wide.Open, old.now.sync.wide)
        time += 5
        prefs["pc"] = prefs.getValue("pc").copy(logLines = 0, chatBurn = 10); round()
        assertEquals(500 to 10, prefs.getValue("bert").let { it.logLines to it.chatBurn })
        for (c in all.values) c.widenSync(true)
        time += 5
        prefs["bert"] = prefs.getValue("bert").copy(logLines = 100); round()
        assertEquals(setOf(100), prefs.values.map { it.logLines }.toSet())
    }

    @Test fun valuesOfTheSettings() {
        assertEquals(Prefs.topics, Prefs().shared().keys.filter { '_' in it }.map { it.substringBefore('_') }.toSet())
        for ((name, text) in Prefs().shared()) {
            assertTrue(name, Regex("[a-z]{1,16}(_[a-z]{1,16})?").matches(name) && Regex("[a-z0-9_-]{0,16}").matches(text))
            assertEquals(name, Prefs(), Prefs().with(name, text))
        }
        assertEquals(setOf("log_lines", "log_source", "log_every", "log_replay", "log_speed"), Prefs(chatSyncMore = Prefs.topics - "log").kept())
        // the same names as in AppPrefs.swift: what the phones share has to arrive on both (v3.1.4)
        for (name in listOf("island_on", "island_play", "island_ach", "island_free", "island_stop", "island_clock", "app_live", "app_refresh", "app_confirm", "app_rank", "shade")) assertTrue(name, name in Prefs().shared())
        // the topic that came with an update joins in where everything was shared, and only there
        fun before(topics: Set<String>) = Prefs.of(JSONObject().put("chatSyncMore", org.json.JSONArray(topics)))
        assertEquals(Prefs.topics, before(Prefs.topics - "island").chatSyncMore)
        assertEquals(setOf("log"), before(setOf("log")).chatSyncMore)
        assertEquals(Prefs.topics - "island", Prefs.of(Prefs(chatSyncMore = Prefs.topics - "island").json()).chatSyncMore)
        val q = Prefs(liveUpdate = false, livePlaytime = false, liveAchievements = false, liveFree = true, liveButton = false, liveClock = false, refreshSeconds = 60, confirmStop = true, rankView = "known", chatShade = false, road = "only", pingCount = 3, logSource = "app", termSpeed = 0, updateMode = "off", updateBack = "keep", roadMinutes = 60, realtime = "home", nameMaker = true, netIpAsk = false, chatSyncMore = setOf("log"))
        assertEquals(q, Prefs.of(q.json()))
        assertEquals(q.copy(chatSyncMore = Prefs.topics), Prefs().sharing(q))
        for ((name, text) in listOf("road_way" to "never", "log_lines" to "7", "log_speed" to "", "news_tests" to "yes", "island_on" to "yes")) assertNull(Prefs().with(name, text))
        val p = Prefs(chatNote = "full", chatReceipts = false, chatSecret = true, chatBurn = 3600, chatKeepDays = 90, chatKeyDays = 1, chatShots = true)
        assertEquals(p, Prefs().sharing(p))
        assertEquals(p, Prefs.of(p.json()))
        assertEquals(Prefs.chatShared, Prefs.of(JSONObject()).chatSyncWhat)
        assertEquals(emptySet<String>(), Prefs.of(Prefs(chatSyncWhat = emptySet()).json()).chatSyncWhat)
        for ((name, text) in listOf("note" to "loud", "burn" to "7", "burn" to "060", "receipts" to "yes", "shade" to "yes")) assertNull(Prefs().with(name, text))
    }

    @Test fun onePhoneWithTwoPcs() {
        val open = object : Lock { override fun seal(plain: ByteArray) = plain; override fun open(sealed: ByteArray) = sealed }
        val store = Store(folder.root, open)
        store.change { listOf(Pc("one", "h"), Pc("two", "g")) }
        for (id in listOf("one", "two")) store.chat(id).startSync()
        val shared = mapOf("note" to Shared("off", 1L shl 35))
        store.chat("one").apply { own(Prefs().shared(), emptySet(), true) }
        // a letter of a device at the first PC
        val c = store.chat("one"); val other = ChatClient(JSONObject(), clock = { time })
        cards.clear()
        runBlocking { c.sync(office("anna")); other.sync(office("pc")); c.sync(office("anna")); c.inviteSync("pc"); c.sync(office("anna")); other.sync(office("pc")) }
        other.own(Prefs().shared(), emptySet(), true)
        other.joinSync("anna")
        time = shared.getValue("note").at
        other.own(Prefs(chatNote = "off").shared(), emptySet(), true)
        runBlocking { other.sync(office("pc")); c.sync(office("anna")) }
        assertEquals("off", store.follow("one")?.chatNote)
        assertEquals("off", store.prefs().chatNote)
        assertNull(store.follow("one"))
        assertEquals(store.chat("one").now.sync.values["note"], store.chat("two").now.sync.values["note"]) // with its time
        store.save(Prefs(chatBurn = 60), Prefs()) // the app still showed the old note
        assertEquals("off" to 60, store.prefs().let { it.chatNote to it.chatBurn })
    }
}
