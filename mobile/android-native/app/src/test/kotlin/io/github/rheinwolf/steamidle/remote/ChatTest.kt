package io.github.rheinwolf.steamidle.remote

import io.github.rheinwolf.steamidle.remote.core.BoxLetter
import io.github.rheinwolf.steamidle.remote.core.Card
import io.github.rheinwolf.steamidle.remote.core.ChatClient
import io.github.rheinwolf.steamidle.remote.core.ChatLetters
import io.github.rheinwolf.steamidle.remote.core.ChatPost
import io.github.rheinwolf.steamidle.remote.core.ChatState
import io.github.rheinwolf.steamidle.remote.core.LetterError
import io.github.rheinwolf.steamidle.remote.core.Offline
import io.github.rheinwolf.steamidle.remote.core.list
import io.github.rheinwolf.steamidle.remote.core.obj
import io.github.rheinwolf.steamidle.remote.core.text
import io.github.rheinwolf.steamidle.remote.watch.Letter
import kotlinx.coroutines.runBlocking
import org.json.JSONArray
import org.json.JSONObject
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotEquals
import org.junit.Assert.assertThrows
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import java.io.File

/** The messenger without a PC: the letters against the shared fixture, the talk with a small post office of its own. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [35])
class ChatTest {
    // ---- letters ----
    private val v = JSONObject(File("../../../tests/fixtures/shared/chat_vectors.json").readText())
    private val reader = v.obj("reader"); private val writer = v.obj("sender")
    private fun open(letter: String) = ChatLetters.unseal(reader.text("s"), listOf(ChatLetters.newSeed(), reader.text("k")), writer.text("public"), letter)

    @Test fun lettersOfThePc() {
        val card = reader.obj("card")
        assertEquals(Card(card.text("s"), card.text("k"), card.getLong("t"), card.text("g")), ChatLetters.makeCard(reader.text("s"), reader.text("k"), card.getLong("t")))
        assertEquals(card.text("s"), ChatLetters.readCard(card).s)
        assertThrows(LetterError::class.java) { ChatLetters.readCard(JSONObject("$card").put("t", 5)) }
        assertEquals(writer.text("public"), ChatLetters.signPublic(writer.text("s")))
        assertEquals(v.text("number"), ChatLetters.number(writer.text("public"), card.text("s")))
        assertEquals(v.text("number"), ChatLetters.number(card.text("s"), writer.text("public")))
        for (c in v.list("letters")) {
            val want = c.obj("content"); val got = open(c.text("letter"))
            assertEquals(want.keys().asSequence().toSet(), got.keys().asSequence().toSet())
            for (k in want.keys()) assertEquals(want.get(k).toString(), got.get(k).toString())
        }
        assertTrue(v.list("bad").isNotEmpty())
        for (b in v.list("bad")) assertThrows(b.text("why"), LetterError::class.java) { open(b.text("letter")) }
        for (junk in listOf("", "AQ", "!!", "A".repeat(200))) assertThrows(LetterError::class.java) { open(junk) }
    }

    @Test fun ownLetters() {
        val to = ChatLetters.readCard(reader.obj("card"))
        fun seal(x: String) = ChatLetters.seal(writer.text("s"), to, JSONObject().put("x", x))
        assertEquals("☢ äöü \"/\\", open(seal("☢ äöü \"/\\")).text("x"))
        assertEquals("the length gives nothing away", seal("a").length, seal("a".repeat(150)).length)
        assertNotEquals(seal("a"), seal("a"))
        assertTrue(seal("/".repeat(ChatClient.MAX_TEXT)).length <= 12000)
        assertThrows(LetterError::class.java) { ChatLetters.unseal(reader.text("s"), listOf(reader.text("k")), to.s, seal("x")) } // somebody else signed it
    }

    @Test fun cleanText() {
        assertEquals("a\nb", ChatClient.clean(" a\u0000\nb\u007f "))
        assertEquals("☢☢", ChatClient.clean("☢☢☢", 8))
        assertEquals("😀", ChatClient.clean("😀😀", 7))
    }

    // ---- talking ----
    private var time = 1_800_000_000L

    /** What the PC does, as far as the phones notice. */
    private inner class Office {
        val names = linkedMapOf("pc" to "PC", "anna" to "Pixel", "bert" to "Galaxy")
        val cards = HashMap<String, JSONObject>()
        val boxes = HashMap<String, List<BoxLetter>>()
        var refuse = ""; var down = false
        var q = 0L

        fun of(me: String) = object : ChatPost {
            override suspend fun hello(card: JSONObject): JSONObject { cards[me] = ChatLetters.readCard(card).json(); return people() }
            override suspend fun people(): JSONObject {
                if (down) throw Offline()
                return JSONObject().put("me", me).put("days", 14).put("write", true).put("card", cards[me] ?: JSONObject.NULL)
                    .put("people", JSONArray(names.filterKeys { it != me }.map { (i, n) -> JSONObject().put("id", i).put("name", n).put("kind", "phone").put("card", cards[i] ?: JSONObject.NULL) }))
            }
            override suspend fun send(to: String, n: String, letter: String, quiet: Boolean): String {
                if (refuse.isEmpty()) boxes[to] = boxes[to].orEmpty() + BoxLetter(++q, me, letter)
                return refuse
            }
            override suspend fun box() = boxes[me].orEmpty()
            override suspend fun got(numbers: List<Long>) { boxes[me] = boxes[me].orEmpty().filter { it.q !in numbers } }
        }
    }

    private val office = Office()
    private fun client(state: JSONObject = JSONObject()) = ChatClient(state, clock = { time })
    private val all = linkedMapOf("pc" to client(), "anna" to client(), "bert" to client())
    private val pc get() = all.getValue("pc"); private val anna get() = all.getValue("anna"); private val bert get() = all.getValue("bert")
    private fun round() = runBlocking { all.mapValues { (who, c) -> if (who in office.names) c.sync(office.of(who)).map { it.msg.text } else emptyList() } }
    private fun texts(c: ChatClient, chat: String) = c.now.chats[chat]?.msgs.orEmpty().map { it.text }

    @Test fun singleChat() {
        round(); round()
        assertTrue(pc.write("anna", "Kaffee?"))
        val m = pc.now.chats.getValue("anna").msgs.single()
        assertTrue(pc.now.waiting(m.id))
        assertEquals(listOf("Kaffee?"), round()["anna"])
        assertFalse(pc.now.waiting(m.id))
        assertEquals(1, anna.now.unread)
        anna.read("pc"); anna.write("pc", "Immer.")
        round(); round()
        assertEquals(0, anna.now.unread)
        assertEquals(listOf("Kaffee?", "Immer."), texts(pc, "anna"))
        assertEquals(listOf("anna"), pc.now.chats.getValue("anna").msgs[0].read)
        pc.takeBack("anna", m.id)
        round()
        assertEquals(listOf("Immer."), texts(anna, "pc"))
        assertEquals(anna.now, ChatClient(anna.now.json()).now) // survives being closed
    }

    @Test fun groupChat() {
        round(); round()
        assertEquals("", anna.setGroup("", " ", listOf("bert")))
        val g = anna.setGroup("", "Bunker", listOf("bert"))
        anna.write(g, "Codes bitte")
        round(); round()
        assertEquals("Bunker", bert.now.title(g))
        bert.write(g, "0000")
        round(); round()
        assertEquals(listOf("Codes bitte", "0000"), texts(anna, g))
        assertFalse(g in pc.now.chats)
        assertEquals("", bert.setGroup(g, "Mein", listOf("pc"))) // only its owner changes it
        assertEquals(g, anna.setGroup(g, "Bunker 2", listOf("pc")))
        round(); round()
        assertTrue(bert.now.chats.getValue(g).out)
        assertFalse(bert.write(g, "hallo?"))
        assertTrue(pc.write(g, "da"))
        round(); round()
        assertEquals("da", texts(anna, g).last())
        assertEquals(listOf("Codes bitte", "0000"), texts(bert, g))
        anna.forget(g)
        round(); round()
        assertTrue(pc.now.chats.getValue(g).out)
    }

    @Test fun textBeforeItsGroupWaits() = runBlocking {
        round(); round()
        val g = anna.setGroup("", "G", listOf("pc", "bert"))
        anna.sync(office.of("anna"))
        val late = office.boxes.remove("bert")!!
        pc.sync(office.of("pc")); pc.write(g, "zuerst da"); pc.sync(office.of("pc"))
        assertEquals(0, bert.sync(office.of("bert")).size)
        office.boxes["bert"] = late
        assertEquals(listOf("zuerst da"), bert.sync(office.of("bert")).map { it.msg.text })
    }

    @Test fun changedKeyNeedsTheUser() {
        round(); round()
        anna.write("bert", "hi"); round(); round()
        anna.check("bert")
        all["bert"] = client()
        round(); round()
        assertFalse(anna.write("bert", "nichts für Fremde"))
        bert.write("anna", "ich bin's")
        round()
        assertEquals(listOf("hi"), texts(anna, "bert"))
        assertEquals(anna.number("bert"), bert.number("anna"))
        anna.accept("bert")
        assertFalse(anna.now.people.getValue("bert").checked)
        round()
        assertEquals(listOf("hi", "ich bin's"), texts(anna, "bert"))
    }

    @Test fun secretBurningAndOld() {
        round(); round()
        pc.write("anna", "00000000", secret = true, burn = 10)
        round()
        val m = anna.now.chats.getValue("pc").msgs.single()
        anna.read("pc")
        assertFalse(anna.now.chats.getValue("pc").msgs.single().open) // looking at the chat is not enough
        time += 60; anna.tidy()
        assertEquals(1, texts(anna, "pc").size)
        anna.uncover("pc", m.id)
        assertEquals(time + 10, anna.now.nextBurn)
        time += 10; anna.tidy(); pc.tidy()
        assertEquals(emptyList<String>(), texts(anna, "pc") + texts(pc, "anna"))
        anna.keepDays = 1
        pc.write("anna", "alt"); round()
        time += 2 * ChatClient.DAY; anna.tidy()
        assertEquals(emptyList<String>(), texts(anna, "pc"))
        assertEquals(0, anna.now.unread)
    }

    @Test fun newNumberOfTheSamePhone() {
        round(); round()
        anna.write("bert", "alt"); anna.setGroup("", "Bunker", listOf("bert"))
        round(); round()
        office.names.remove("anna"); office.names["neu"] = "Pixel"; office.cards.remove("anna") // paired once more: the PC gives out a new number
        runBlocking { anna.sync(office.of("neu")) }
        assertEquals("neu", anna.now.me)
        assertEquals(listOf("neu"), anna.now.chats.getValue("bert").msgs.map { it.from }) // still an own message
        assertTrue(anna.now.chats.filterKeys { it.startsWith(ChatState.GROUP) }.values.single().out) // the group only knows the old number
        assertTrue(anna.write("bert", "neu"))
        runBlocking { anna.sync(office.of("neu")); bert.sync(office.of("bert")) }
        assertEquals(listOf("neu"), texts(bert, "neu"))
    }

    @Test fun wordsOfANotification() {
        round(); round()
        anna.write("bert", "00000000", secret = true); anna.write("bert", "Kuh gerettet")
        val news = runBlocking { anna.sync(office.of("anna")); bert.sync(office.of("bert")) }
        fun words(note: String) = Letter.of(bert.now, news, note).map { it.title to it.text }
        assertEquals(emptyList<Pair<String, String>>(), words("off"))
        assertFalse(words("some").any { "Pixel" in "$it" || "Kuh" in "$it" })
        assertTrue(words("name").any { "Pixel" in "$it" } && words("name").none { "Kuh" in "$it" })
        assertTrue(words("full").any { "Kuh gerettet" in "$it" } && words("full").none { "00000000" in "$it" }) // a secret one never
    }

    @Test fun keysAreThrownAway() = runBlocking {
        round(); round()
        val first = bert.now.keys[0]
        anna.write("bert", "alt"); anna.sync(office.of("anna"))
        time += 8 * ChatClient.DAY; round()
        assertEquals(listOf("alt"), texts(bert, "anna"))
        assertTrue(first != bert.now.keys[0] && first in bert.now.keys)
        time += 16 * ChatClient.DAY; round(); round()
        assertFalse(first in bert.now.keys)
        anna.write("bert", "neu"); round(); round()
        assertEquals(listOf("alt", "neu"), texts(bert, "anna"))
    }

    @Test fun offlineRefusedAndSignedOut() {
        round(); round()
        anna.write("pc", "später")
        office.down = true
        assertThrows(Offline::class.java) { runBlocking { anna.sync(office.of("anna")) } }
        assertEquals(1, anna.now.out.size)
        office.down = false
        round(); round()
        assertEquals(listOf("später"), texts(pc, "anna"))
        office.refuse = "rights"
        anna.write("pc", "darf ich?")
        round()
        assertEquals(emptyList<String>(), anna.now.chats.getValue("pc").msgs.last().to)
        assertTrue(anna.now.out.isEmpty())
        office.refuse = ""; office.names.remove("bert")
        round()
        assertFalse(anna.write("bert", "jemand da?"))
        assertFalse("bert" in anna.now.people)
    }
}
