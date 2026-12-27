package io.github.rheinwolf.steamidle.remote.core

import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import org.json.JSONArray
import org.json.JSONObject

/** Somebody one can write to. [new]: the device shows another key than before, nothing goes there until the user agrees. */
data class Person(val name: String, val kind: String, val card: Card, val checked: Boolean = false, val new: Card? = null, val gone: Boolean = false) {
    val canGet get() = !gone && new == null
    fun json(): JSONObject = JSONObject().put("name", name).put("kind", kind).put("card", card.json()).put("checked", checked).put("new", new?.json()).put("gone", gone)

    companion object {
        fun of(j: JSONObject) = Person(j.text("name"), j.text("kind"), card(j.obj("card")), j.optBoolean("checked"), j.optJSONObject("new")?.let(::card), j.optBoolean("gone"))
        fun card(j: JSONObject) = Card(j.text("s"), j.text("k"), j.optLong("t"), j.text("g"))
    }
}

/**
 * One message. [from] is the id of its writer, [secret] = covered until tapped, [burn] = seconds until it destroys itself
 * once it is open, [end] = when that is. [to] and [read] only for my own: whom it went to and who has read it.
 */
data class Msg(
    val id: String, val from: String, val t: Long, val text: String, val secret: Boolean = false, val burn: Int = 0,
    val open: Boolean = false, val end: Long = 0, val to: List<String> = emptyList(), val read: List<String> = emptyList(),
) {
    fun json(): JSONObject = JSONObject().put("i", id).put("f", from).put("t", t).put("x", text).put("sec", secret).put("burn", burn)
        .put("open", open).put("end", end).put("to", JSONArray(to)).put("read", JSONArray(read))

    companion object {
        fun of(j: JSONObject) = Msg(j.text("i"), j.text("f"), j.optLong("t"), j.text("x"), j.optBoolean("sec"), j.optInt("burn"), j.optBoolean("open"), j.optLong("end"), j.strings("to"), j.strings("read"))
    }
}

/** [members] (group only): the id of everybody in it with the key `s` they had. [out]: I am not in it any more. */
data class Talk(
    val name: String = "", val owner: String = "", val members: Map<String, String> = emptyMap(), val rev: Int = 0,
    val out: Boolean = false, val unread: Int = 0, val burn: Int = 0, val msgs: List<Msg> = emptyList(),
) {
    fun json(): JSONObject = JSONObject().put("name", name).put("owner", owner).put("m", JSONObject(members)).put("rev", rev)
        .put("out", out).put("unread", unread).put("burn", burn).put("msgs", JSONArray(msgs.map(Msg::json)))

    companion object {
        fun of(j: JSONObject) = Talk(
            j.text("name"), j.text("owner"), j.obj("m").let { m -> m.keys().asSequence().associateWith { m.text(it) } }, j.optInt("rev"),
            j.optBoolean("out"), j.optInt("unread"), j.optInt("burn"), j.list("msgs").map(Msg::of),
        )
    }
}

data class LetterKey(val seed: String, val t: Long)
/** On its way out: [n] stays the same when it has to be sent again. */
data class OutLetter(val n: String, val to: String, val content: JSONObject, val quiet: Boolean) { val kind get() = content.text("k") }
data class HeldLetter(val from: String, val letter: String)
data class EarlyLetter(val from: String, val content: JSONObject)

/** Everything this phone knows about the messenger of one PC. Never changed, only replaced. */
data class ChatState(
    val seed: String, val keys: List<LetterKey>, val told: Long = 0, val me: String = "", val days: Int = 30, val mayWrite: Boolean = true,
    val people: Map<String, Person> = emptyMap(), val chats: Map<String, Talk> = emptyMap(),
    val out: List<OutLetter> = emptyList(), val early: List<EarlyLetter> = emptyList(), val held: List<HeldLetter> = emptyList(), val seen: Map<String, Long> = emptyMap(),
    val sync: Circle = Circle(),
) {
    val public: String by lazy { ChatLetters.signPublic(seed) }

    fun canWrite(who: String) = people[who]?.canGet == true
    /** Whom a message in this chat goes to. */
    fun others(id: String): List<String> {
        if (!id.startsWith(GROUP)) return if (canWrite(id)) listOf(id) else emptyList()
        val chat = chats[id]?.takeIf { !it.out } ?: return emptyList()
        return chat.members.filter { (who, s) -> who != me && canWrite(who) && people[who]?.card?.s == s }.keys.toList()
    }
    fun title(id: String) = if (id.startsWith(GROUP)) chats[id]?.name.orEmpty() else people[id]?.name.orEmpty()
    /** All chats and everybody one could write to, the newest talk first. */
    val order: List<String> get() = (chats.keys + people.filter { !it.value.gone }.keys)
        .sortedWith(compareBy<String>({ -(chats[it]?.msgs?.lastOrNull()?.t ?: 0L) }, { title(it).lowercase() }, { it }))
    val unread get() = chats.values.sumOf { it.unread }
    /** The message has not left this phone yet. */
    fun waiting(msg: String) = out.any { it.kind == "text" && it.content.text("i") == msg }
    /** When the next message destroys itself, 0 = none is burning. */
    val nextBurn get() = chats.values.flatMap { c -> c.msgs.filter { it.end > 0 }.map { it.end } }.minOrNull() ?: 0L

    fun json(): JSONObject = JSONObject().put("v", 1).put("s", seed).put("keys", JSONArray(keys.map { JSONObject().put("p", it.seed).put("t", it.t) })).put("told", told)
        .put("me", me).put("days", days).put("write", mayWrite).put("people", people.toJson(Person::json)).put("chats", chats.toJson(Talk::json))
        .put("out", JSONArray(out.map { JSONObject().put("n", it.n).put("to", it.to).put("c", it.content).put("q", it.quiet) }))
        .put("early", JSONArray(early.map { JSONObject().put("f", it.from).put("c", it.content) })).put("held", JSONArray(held.map { JSONObject().put("f", it.from).put("l", it.letter) }))
        .put("seen", JSONObject(seen)).put("sync", sync.json())

    companion object {
        const val GROUP = "g:"
        /** The program itself, among the devices that write. */
        const val PC = "pc"
        fun fresh(now: Long) = ChatState(ChatLetters.newSeed(), listOf(LetterKey(ChatLetters.newSeed(), now)))
        fun of(j: JSONObject, now: Long): ChatState {
            val keys = j.list("keys").map { LetterKey(it.text("p"), it.optLong("t")) }
            if (j.optInt("v") != 1 || j.text("s").isEmpty() || keys.isEmpty()) return fresh(now)
            return ChatState(
                j.text("s"), keys, j.optLong("told"), j.text("me"), j.optInt("days", 30), j.optBoolean("write", true),
                j.map("people", Person::of), j.map("chats", Talk::of),
                j.list("out").map { OutLetter(it.text("n"), it.text("to"), it.obj("c"), it.optBoolean("q")) },
                j.list("early").map { EarlyLetter(it.text("f"), it.obj("c")) }, j.list("held").map { HeldLetter(it.text("f"), it.text("l")) },
                j.obj("seen").let { s -> s.keys().asSequence().associateWith { s.optLong(it) } }, Circle.of(j.obj("sync")),
            )
        }
    }
}

private fun <T> Map<String, T>.toJson(one: (T) -> JSONObject) = JSONObject().also { j -> forEach { (k, v) -> j.put(k, one(v)) } }
private fun <T> JSONObject.map(key: String, one: (JSONObject) -> T): Map<String, T> = obj(key).let { m -> m.keys().asSequence().associateWith { one(m.obj(it)) } }
fun JSONObject.strings(key: String): List<String> = optJSONArray(key)?.let { a -> (0 until a.length()).mapNotNull { a.opt(it) as? String } }.orEmpty()

/** A letter that waits for this phone at the PC. */
data class BoxLetter(val q: Long, val from: String, val letter: String)

/** The way to the post office, the PC. Every call may fail with an [ApiError]: then it is tried again later. */
interface ChatPost {
    suspend fun hello(card: JSONObject): JSONObject
    suspend fun people(): JSONObject
    /** "" = taken, else why not */
    suspend fun send(to: String, n: String, letter: String, quiet: Boolean): String
    suspend fun box(): List<BoxLetter>
    suspend fun got(numbers: List<Long>)
}

/** A message that just came in, with the chat it belongs to. */
data class NewMsg(val chat: String, val msg: Msg)

/**
 * One device of the messenger: its keys, who it knows, its chats. The same rules as `chat_client.py` on the PC and
 * `Chat.swift` on the iPhone. The PC only carries sealed letters; what a chat is called, who is in a group and what is
 * written there are known to the devices in it and to nobody else.
 */
class ChatClient(state: JSONObject, private val keep: (JSONObject) -> Unit = {}, private val clock: () -> Long = { System.currentTimeMillis() / 1000 }) {
    /** From the settings: say when a message was read, new letter key every so many days, delete after so many days (0 = never). */
    @Volatile var receipts = true
    @Volatile var keyDays = 7
    @Volatile var keepDays = 0
    /** Agree to the settings of the own PC without a question, see [trustSync]. */
    @Volatile var trusts = false

    private val flow = MutableStateFlow(ChatState.of(state, clock()))
    val state: StateFlow<ChatState> get() = flow
    val now get() = flow.value
    private val round = Mutex()

    @Synchronized private fun <T> change(work: (ChatState) -> Pair<ChatState, T>): T = work(flow.value).let { (s, result) -> flow.value = s; result }
    private fun edit(work: (ChatState) -> ChatState) = change { work(it) to Unit }
    @Synchronized private fun save() = keep(flow.value.json())
    private fun user(work: (ChatState) -> ChatState) { edit(work); save() }

    // ---- what the user does ----
    /** The user agrees to the new key of a device. It counts as not compared again. */
    fun accept(who: String) = user { s ->
        val p = s.people[who]; val card = p?.new ?: return@user s
        s.copy(
            people = s.people + (who to p.copy(card = card, new = null, checked = false)),
            chats = s.chats.mapValues { (_, c) -> if (c.owner == s.me && who in c.members) c.copy(members = c.members + (who to card.s)) else c },
        ).forgetSync(who)
    }

    /** The user has compared the numbers. */
    fun check(who: String, yes: Boolean = true) = user { s -> s.people[who]?.let { s.copy(people = s.people + (who to it.copy(checked = yes))) } ?: s }
    fun number(who: String): String = now.run { people[who]?.let { ChatLetters.number(public, (it.new ?: it.card).s) }.orEmpty() }

    fun write(id: String, text: String, secret: Boolean = false, burn: Int = 0): Boolean {
        val clean = clean(text)
        val sent = change { s ->
            val to = s.others(id)
            if (clean.isEmpty() || to.isEmpty()) return@change s to false
            val b = burn.takeIf { it in BURN } ?: 0
            val m = Msg(newId(), s.me, clock(), clean, secret, b, open = true, end = if (b > 0) clock() + b else 0, to = to)
            val letter = JSONObject().put("k", "text").put("i", m.id).put("c", room(id)).put("x", clean).put("sec", secret).put("burn", b)
            s.chat(id) { it.copy(msgs = it.msgs + m) }.post(to, letter, false) to true
        }
        if (sent) save()
        return sent
    }

    /** The chat is on the screen. */
    fun read(id: String) {
        val chat = now.chats[id] ?: return
        val fresh = { m: Msg -> m.from != now.me && !m.open && !m.secret }
        if (chat.unread == 0 && chat.msgs.none(fresh)) return
        user { s ->
            val c = s.chats[id] ?: return@user s
            val seen = c.msgs.filter(fresh)
            s.chat(id) { it.copy(unread = 0, msgs = it.msgs.map { m -> if (m in seen) m.opened() else m }) }.sayRead(id, seen)
        }
    }

    /** A secret message was tapped: only now it counts as read and its fuse burns. */
    fun uncover(id: String, msg: String) = user { s ->
        val m = s.chats[id]?.msgs?.firstOrNull { it.id == msg && !it.open } ?: return@user s
        s.chat(id) { it.copy(msgs = it.msgs.map { x -> if (x === m) x.opened() else x }) }.sayRead(id, listOf(m))
    }

    /** Deletes a message here; one of my own at the others too. */
    fun takeBack(id: String, msg: String) = user { s ->
        val m = s.chats[id]?.msgs?.firstOrNull { it.id == msg } ?: return@user s
        val left = s.chat(id) { it.copy(msgs = it.msgs - m) }.let { x -> x.copy(out = x.out.filter { it.content.text("i") != msg }) }
        if (m.from != s.me) left else left.post(m.to.filter(s::canWrite), JSONObject().put("k", "del").put("c", room(id)).put("ids", JSONArray(listOf(msg))), true)
    }

    /** Deletes a chat on this phone only. A group is left. */
    fun forget(id: String) = user { s ->
        val c = s.chats[id] ?: return@user s
        (if (id.startsWith(ChatState.GROUP) && !c.out) s.post(s.others(id), JSONObject().put("k", "leave").put("c", id), true) else s).let { it.copy(chats = it.chats - id) }
    }

    /** Everything written and read, on this phone. */
    fun wipe() = user { s -> s.copy(chats = s.chats.filterKeys { it.startsWith(ChatState.GROUP) }.mapValues { it.value.copy(msgs = emptyList(), unread = 0) }) }

    /**
     * With [id] = "" a new group. The one who made a group changes it, a device with the same settings asks it to.
     * Newcomers do not see what was written before.
     */
    fun setGroup(id: String, name: String, members: List<String>): String {
        val made = change { s ->
            val owner = s.chats[id]?.owner; val label = clean(name, NAME)
            if (id.isEmpty() || owner == s.me || !s.canChange(id) || owner == null) return@change s.setGroup(id, label, members)
            if (label.isEmpty()) return@change s to ""
            val hidden = s.chats.getValue(id).members.keys.filter { it != s.me && !s.canWrite(it) } // nobody could choose them here
            s.post(listOf(owner), JSONObject().put("k", "gset").put("c", id).put("name", label).put("ids", JSONArray((members + hidden).distinct().take(MAX_GROUP))), true) to id
        }
        if (made.isNotEmpty()) save()
        return made
    }

    private fun ChatState.setGroup(id: String, label: String, members: List<String>): Pair<ChatState, String> {
        val who = members.distinct().filter(::canWrite).take(MAX_GROUP - 1); val old = chats[id]
        if (label.isEmpty() || me.isEmpty() || (if (id.isEmpty()) who.isEmpty() else old == null || old.owner != me || old.out)) return this to ""
        val cid = id.ifEmpty { ChatState.GROUP + newId() }
        val all = mapOf(me to public) + who.associateWith { people.getValue(it).card.s }
        val next = chat(cid) { it.copy(name = label, owner = me, rev = it.rev + 1, members = all) }
        val news = JSONObject().put("k", "group").put("c", cid).put("name", label).put("m", JSONObject(all)).put("rev", next.chats.getValue(cid).rev)
        return next.post((others(cid) + who).distinct(), news, true) to cid
    }

    // ---- the same settings on every device ----
    /** What is set here; [skip] and, without [groups], the groups stay this phone's own. Written down only when it is new. */
    fun own(set: Map<String, String>, skip: Set<String>, groups: Boolean) {
        val before = now.sync
        edit { it.own(set, skip, groups, clock()) }
        if (now.sync != before) save()
    }
    internal fun follow(set: Map<String, Shared>) = user { it.follow(set) }
    fun startSync() = user { it.startSync(clock()) }
    fun stopSync() = user { it.stopSync(clock()) }
    fun joinSync(who: String) = user { it.joinSync(who, clock()) }
    fun refuseSync(who: String) = user { it.refuseSync(who, clock()) }
    fun seenSync() = user { it.seenSync() }
    fun widenSync(yes: Boolean) = user { it.widenSync(yes, clock()) }
    fun inviteSync(who: String) = user { it.inviteSync(who) }

    /** Burnt and old messages go. */
    fun tidy() {
        val t = clock()
        fun gone(m: Msg) = m.end in 1..t || keepDays > 0 && t - m.t > keepDays * DAY
        if (now.chats.values.any { c -> c.msgs.any(::gone) }) user { s ->
            s.copy(chats = s.chats.mapValues { (_, c) -> c.msgs.filterNot(::gone).let { left -> if (left.size == c.msgs.size) c else c.copy(msgs = left, unread = minOf(c.unread, left.count { !it.open })) } })
        }
    }

    // ---- small helpers ----
    private fun room(id: String) = if (id.startsWith(ChatState.GROUP)) id else ""
    private fun ChatState.chat(id: String, work: (Talk) -> Talk) = copy(chats = chats + (id to work(chats[id] ?: Talk())))
    private fun Msg.opened() = copy(open = true, end = if (burn > 0) clock() + burn else 0)
    private fun ChatState.post(who: List<String>, content: JSONObject, quiet: Boolean) = post(who, content, quiet, clock())
    private fun ChatState.sayRead(id: String, seen: List<Msg>): ChatState {
        if (!receipts) return this
        return seen.groupBy { it.from }.filterKeys(::canWrite).entries.fold(this) { s, (who, all) ->
            all.chunked(100).fold(s) { x, some -> x.post(listOf(who), JSONObject().put("k", "read").put("c", room(id)).put("ids", JSONArray(some.map { it.id })), true) }
        }
    }

    // ---- one round ----
    /** Brings and fetches everything and returns what is new. A letter is thrown away at the PC only once it is saved here. */
    suspend fun sync(post: ChatPost): List<NewMsg> = round.withLock {
        edit { it.turnKeys() }
        val key = now.keys[0]
        if (now.told != key.t) save() // the new private key has to be kept before anybody writes to it
        val card = ChatLetters.makeCard(now.seed, key.seed, key.t)
        var answer = if (now.told == key.t) post.people() else post.hello(card.json())
        val mine = answer.optJSONObject("card")
        if (mine?.text("s") != card.s || mine.optLong("t") != card.t) answer = post.hello(card.json()) // the PC lost it, or has somebody else's
        edit { it.copy(told = key.t).learn(answer) }
        val news = fetch(post)
        if (trusts) edit { it.trustSync(ChatState.PC, clock()) }
        edit { it.spread(clock()) }
        bring(post)
        tidy()
        edit { s ->
            val used = s.chats.values.flatMapTo(HashSet()) { it.members.keys } + s.chats.keys
            s.copy(seen = s.seen.filterValues { clock() - it < SEEN_DAYS * DAY }, people = s.people.filter { (who, p) -> !p.gone || who in used })
        }
        save()
        news
    }

    private suspend fun fetch(post: ChatPost): List<NewMsg> {
        val news = ArrayList<NewMsg>()
        news += change { s -> s.held.fold(s.copy(held = emptyList()) to emptyList<NewMsg>()) { (x, all), h -> x.open(h.from, h.letter).let { (y, m) -> y to all + listOfNotNull(m) } } }
        for (i in 0 until 50) {
            val letters = post.box()
            if (letters.isEmpty()) break
            news += change { s ->
                val opened = letters.fold(s to emptyList<NewMsg>()) { (x, all), l -> x.open(l.from, l.letter).let { (y, m) -> y to all + listOfNotNull(m) } }
                val early = opened.first.early.takeLast(MAX_EARLY)
                early.fold(opened.first.copy(early = emptyList()) to opened.second) { (x, all), e -> if (e.from !in x.people) x to all else x.put(e.from, e.content).let { (y, m) -> y to all + listOfNotNull(m) } }
            }
            save()
            post.got(letters.map { it.q })
        }
        return news
    }

    private suspend fun bring(post: ChatPost) {
        for (o in now.out) {
            val p = now.people[o.to]
            if (p != null && p.new != null && !p.gone) continue // waits until the user agrees to the new key
            if (now.out.none { it.n == o.n }) continue // taken back meanwhile
            val refused = if (p == null || p.gone) "unknown" else try {
                post.send(o.to, o.n, ChatLetters.seal(now.seed, ChatLetters.readCard(p.card.json()), o.content), o.quiet)
            } catch (_: LetterError) { "letter" }
            if (refused != "full") edit { s -> // a full box: later
                val left = s.copy(out = s.out.filter { it.n != o.n })
                // Not taken, now or later. A message without any reader is a failed one.
                if (refused.isEmpty() || o.kind != "text") left
                else left.copy(chats = left.chats.mapValues { (_, c) -> c.copy(msgs = c.msgs.map { if (it.id == o.content.text("i")) it.copy(to = it.to - o.to) else it }) })
            }
        }
    }

    /** A new letter key every [keyDays]; an old one goes when no letter for it can be waiting any more. */
    private fun ChatState.turnKeys(): ChatState {
        val t = clock()
        val all = if (t - keys[0].t >= keyDays * DAY) listOf(LetterKey(ChatLetters.newSeed(), t)) + keys else keys
        return copy(keys = all.filterIndexed { i, _ -> i == 0 || t - all[i - 1].t < (days + 1) * DAY })
    }

    /** Paired again, this phone has another number: what I wrote stays mine, the groups know only the old one. */
    private fun ChatState.moved(id: String) = if (me.isEmpty() || me == id) this else copy(chats = chats.mapValues { (room, c) ->
        c.copy(out = c.out || room.startsWith(ChatState.GROUP), msgs = c.msgs.map { if (it.from == me) it.copy(from = id) else it })
    }, sync = sync.copy(pals = sync.pals - id, asks = sync.asks - id).due())

    private fun ChatState.learn(answer: JSONObject): ChatState {
        val id = answer.text("me")
        val rows = answer.list("people").filter { it.text("id").isNotEmpty() && it.text("id") != id }
        val all = LinkedHashMap(people)
        for (row in rows) {
            val who = row.text("id"); val name = clean(row.text("name"), NAME)
            val old = all[who]?.copy(name = name, gone = false)
            if (old != null) all[who] = old
            val card = try { ChatLetters.readCard(row.optJSONObject("card")) } catch (_: LetterError) { continue } // has not opened its messenger yet
            all[who] = when {
                old == null -> Person(name, row.text("kind").ifEmpty { "phone" }, card)
                card.s != old.card.s -> old.copy(new = card)
                else -> old.copy(new = null, card = if (card.t > old.card.t) card else old.card) // never back to an older key
            }
        }
        val there = rows.mapTo(HashSet()) { it.text("id") }
        for ((who, p) in all) if (who !in there) all[who] = p.copy(gone = true)
        return moved(id).copy(me = id, days = answer.optInt("days", 30).coerceIn(1, 30), mayWrite = answer.optBoolean("write", true), people = all, out = out.filter { all[it.to]?.gone == false })
    }

    // ---- letters that came in ----
    private fun ChatState.open(who: String, letter: String): Pair<ChatState, NewMsg?> {
        val p = people[who]?.takeIf { !it.gone } ?: return this to null
        if (p.new != null) return copy(held = (held + HeldLetter(who, letter)).takeLast(MAX_EARLY)) to null // the user has to agree first
        return try { put(who, ChatLetters.unseal(seed, keys.map { it.seed }, p.card.s, letter)) } catch (_: LetterError) { this to null }
    }

    private fun ChatState.put(who: String, c: JSONObject): Pair<ChatState, NewMsg?> {
        val same = this to null
        val s = people[who]?.card?.s ?: return same
        val room = c.text("c"); val kind = c.text("k")
        if (kind == "group") return group(who, s, room, c) to null
        if (kind == "sync") return hearSync(who, c, clock()) to null
        if (room.isNotEmpty()) {
            val chat = chats[room]?.takeIf { room.startsWith(ChatState.GROUP) } ?: return copy(early = early + EarlyLetter(who, c)) to null // before its group
            if (chat.out || chat.members[who] != s) return same // not a member (any more)
        }
        val at = room.ifEmpty { who }; val ids = c.strings("ids").toSet()
        if (kind == "text") {
            val id = c.text("i"); val text = clean(c.text("x")); val t = clock()
            if (!ID.matches(id) || text.isEmpty() || id in seen) return same
            val m = Msg(id, who, ((c.opt("t") as? Number)?.toLong() ?: t).coerceIn(t - 40 * DAY, t), text, c.opt("sec") == true, (c.opt("burn") as? Int)?.takeIf { it in BURN } ?: 0)
            return chat(at) { it.copy(msgs = it.msgs + m, unread = it.unread + 1) }.copy(seen = seen + (id to t)) to NewMsg(at, m)
        }
        val chat = chats[at] ?: return same
        return when (kind) {
            "read" -> chat(at) { it.copy(msgs = it.msgs.map { m -> if (m.id in ids && m.from == me && who in m.to && who !in m.read) m.copy(read = m.read + who) else m }) }
            "del" -> chat(at) { // only what the sender wrote
                val gone = it.msgs.filter { m -> m.id in ids && m.from == who }
                it.copy(msgs = it.msgs - gone.toSet(), unread = maxOf(0, it.unread - gone.count { m -> !m.open }))
            }
            "gset" -> if (room.isEmpty() || !listensTo(who)) this else setGroup(room, clean(c.text("name"), NAME), listOf(who) + ids).first // a device with the same settings
            "leave" -> if (room.isEmpty()) this else chat(at) { if (who == chat.owner) it.copy(out = true) else it.copy(members = it.members - who) }
            else -> this
        } to null
    }

    private fun ChatState.group(who: String, s: String, id: String, c: JSONObject): ChatState {
        val m = c.optJSONObject("m") ?: return this
        val all = m.keys().asSequence().associateWith { m.text(it) }; val rev = c.opt("rev") as? Int ?: return this; val name = clean(c.text("name"), NAME)
        if (!ROOM.matches(id) || name.isEmpty() || all.size !in 1..MAX_GROUP || all[who] != s) return this
        val old = chats[id]; val inside = all[me] == public
        if (if (old == null) !inside else old.owner != who || rev <= old.rev) return this
        return chat(id) { it.copy(owner = who, rev = rev, name = name, out = !inside, members = all) }
    }

    companion object {
        const val DAY = 86400L
        const val MAX_TEXT = 4000 // bytes of UTF-8
        const val NAME = 160
        const val MAX_GROUP = 17 // the PC and 16 phones
        private const val MAX_EARLY = 50
        internal const val MAX_OUT = 500
        private const val SEEN_DAYS = 70
        val BURN = listOf(0, 10, 60, 3600, 86400)
        val KEY_DAYS = listOf(1, 7, 30)
        private val ID = Regex("^[0-9a-f]{16}$")
        private val ROOM = Regex("^g:[0-9a-f]{16}$")

        fun newId() = random(8).hex()

        /** Without control characters, cut to [limit] bytes of UTF-8 between two characters. */
        fun clean(text: String, limit: Int = MAX_TEXT): String {
            val out = text.filter { it >= ' ' && it != '\u007f' || it == '\n' || it == '\t' }.trim()
            var bytes = 0; var end = 0
            while (end < out.length) {
                val c = out.codePointAt(end)
                bytes += if (c < 0x80) 1 else if (c < 0x800) 2 else if (c < 0x10000) 3 else 4
                if (bytes > limit) break
                end += Character.charCount(c)
            }
            return out.substring(0, end)
        }
    }
}
