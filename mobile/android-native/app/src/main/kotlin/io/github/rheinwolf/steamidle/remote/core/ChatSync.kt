package io.github.rheinwolf.steamidle.remote.core

import org.json.JSONArray
import org.json.JSONObject

/**
 * The same settings on every device (v2.9.5 the messenger, v2.9.7 the rest). One device starts, every other one is asked once, and from then
 * on a change on one of them reaches all of them. Between a PC and its own phones it is on from the start (v3.1.5, [trustSync]). The same rules as `chat_sync.py` on the PC, described in
 * `docs/REMOTE_API.md`, "The same settings everywhere". Values are texts ("1", "60", "name"), because three languages
 * have to compare them in the same way; one that nobody here knows is kept and passed on.
 * Names with an underscore ("log_lines") are the settings beyond the messenger, see [Circle.wide].
 */
enum class Part { Waits, In, Left }
enum class Wide { Open, Yes, No }

/** [due]: gets a letter with the next round. [told]: has had one. [groups]: lets others change its groups.
 * [lag]: the newest value here when it was last told for being behind. Once is enough: a version that throws a value away
 * would be behind for ever, and the two would never stop writing. */
data class Pal(val s: String, val part: Part = Part.Waits, val due: Boolean = true, val told: Boolean = false, val groups: Boolean = false, val lag: Long = 0) {
    fun json(): JSONObject = JSONObject().put("s", s).put("in", part.ordinal).put("due", due).put("told", told).put("g", groups).put("lag", lag)
    companion object { fun of(j: JSONObject) = Pal(j.text("s"), Part.entries.getOrElse(j.optInt("in")) { Part.Waits }, j.optBoolean("due"), j.optBoolean("told"), j.optBoolean("g"), j.optLong("lag")) }
}

/** A value and when it was changed. The later one wins, and at the same second the larger text. */
data class Shared(val text: String, val at: Long) : Comparable<Shared> {
    override fun compareTo(other: Shared) = compareValuesBy(this, other, Shared::at, Shared::text)
}

/** What a device says about its circle, as far as it makes sense. [members]: id and signing key. */
data class Offer(val since: Long, val values: Map<String, Shared>, val members: Map<String, String>, val groups: Boolean, val to: List<String>) {
    fun json(): JSONObject = JSONObject().put("since", since).put("v", JSONObject(values.mapValues { it.value.text })).put("w", JSONObject(values.mapValues { it.value.at }))
        .put("m", JSONObject(members)).put("g", groups).put("to", JSONArray(to))

    companion object {
        private val KEY = Regex("[a-z]{1,16}(_[a-z]{1,16})?"); private val VALUE = Regex("[a-z0-9_-]{0,16}")
        fun whole(x: Any?): Long? = when (x) { is Int -> x.toLong(); is Long -> x; else -> null }?.takeIf { it in 0 until (1L shl 40) }
        fun of(j: JSONObject): Offer {
            val v = j.obj("v"); val w = j.obj("w"); val m = j.obj("m")
            val good = v.keys().asSequence().filter { KEY.matches(it) && (v.opt(it) as? String)?.matches(VALUE) == true && whole(w.opt(it)) != null }.sorted().take(Circle.MAX_VALUES)
            return Offer(
                whole(j.opt("since")) ?: 0, good.associateWith { Shared(v.getString(it), whole(w.opt(it))!!) },
                m.keys().asSequence().filter { m.opt(it) is String }.associateWith { m.getString(it) }, j.opt("g") == true, j.strings("to"),
            )
        }
    }
}

/** [asks]: offers that wait for the user, with the key their device had. [mine]: what was set here the last time. [off]: when the user last said no. [skip]: these stay this phone's own.
 * [wide]: whether the settings beyond the messenger take part. Who said yes when there was only the messenger (v2.9.5) is asked once more.
 * [was]: what had been set here before [trustSync] agreed, until the user has seen it. */
data class Circle(
    val on: Boolean = false, val off: Long = 0, val since: Long = 0, val last: Long = 0, val pals: Map<String, Pal> = emptyMap(), val asks: Map<String, Pair<String, Offer>> = emptyMap(),
    val values: Map<String, Shared> = emptyMap(), val mine: Map<String, String> = emptyMap(), val skip: Set<String> = emptySet(), val groups: Boolean = true, val wide: Wide = Wide.Open,
    val was: Map<String, String>? = null,
) {
    /** What has to be set here, because another device changed it. */
    val wanted get() = if (!on) emptyMap() else mine.keys.filterNot(::keeps).mapNotNull { k -> values[k]?.text?.takeIf { it != mine[k] }?.let { k to it } }.toMap()

    /** This phone goes its own way with [key]. */
    fun keeps(key: String) = key in skip || '_' in key && wide != Wide.Yes
    /** The others share more than the messenger, and nobody has decided here yet. */
    val offersMore get() = on && wide == Wide.Open && values.keys.any { '_' in it }

    fun due(but: Collection<String> = emptyList()) = copy(pals = pals.mapValues { (who, p) -> if (p.part == Part.In && who !in but) p.copy(due = true) else p })
    /** What the circle has no value for yet starts with the one from here. */
    fun stamped(t: Long) = copy(values = values + mine.filterKeys { it !in values && !keeps(it) }.mapValues { Shared(it.value, t) })

    fun json(): JSONObject = JSONObject().put("on", on).put("off", off).put("since", since).put("last", last)
        .put("pals", JSONObject().also { j -> pals.forEach { (k, p) -> j.put(k, p.json()) } })
        .put("asks", JSONObject().also { j -> asks.forEach { (k, a) -> j.put(k, JSONObject().put("s", a.first).put("c", a.second.json())) } })
        .put("v", JSONObject(values.mapValues { it.value.text })).put("w", JSONObject(values.mapValues { it.value.at }))
        .put("mine", JSONObject(mine)).put("skip", JSONArray(skip.toList())).put("g", groups).put("wide", wide.ordinal)
        .put("was", was?.let(::JSONObject)) // null: not there at all

    companion object {
        const val MAX_PALS = 32
        const val MAX_VALUES = 72
        /** Names and members of the groups. */
        const val GROUPS = "groups"

        fun of(j: JSONObject): Circle {
            val pals = j.obj("pals"); val asks = j.obj("asks"); val v = j.obj("v"); val mine = j.obj("mine"); val was = j.optJSONObject("was")
            return Circle(
                j.optBoolean("on"), j.optLong("off"), j.optLong("since"), j.optLong("last"), pals.keys().asSequence().associateWith { Pal.of(pals.obj(it)) },
                asks.keys().asSequence().associateWith { asks.obj(it).let { a -> a.text("s") to Offer.of(a.obj("c")) } },
                v.keys().asSequence().associateWith { Shared(v.text(it), j.obj("w").optLong(it)) }, mine.keys().asSequence().associateWith { mine.text(it) },
                j.strings("skip").toSet(), j.optBoolean("g", true), Wide.entries.getOrElse(j.optInt("wide")) { Wide.Open },
                was?.keys()?.asSequence()?.associateWith { was.text(it) },
            )
        }
    }
}

private fun ChatState.circle(work: (Circle) -> Circle) = copy(sync = work(sync))
private fun ChatState.keyOf(who: String) = people[who]?.card?.s
/** Belongs to the circle and still shows the key it had then. */
private fun ChatState.knows(who: String) = sync.on && sync.pals[who].let { it != null && it.s == keyOf(who) }
private fun ChatState.takesPart(who: String) = knows(who) && sync.pals[who]?.part == Part.In

/** Devices that want to have the same settings and wait for a yes or no here. */
val ChatState.asking: List<String> get() = sync.asks.filter { (who, a) -> people[who]?.gone == false && keyOf(who) == a.first }.keys.sorted()

/** Everybody else by name, and whether they take part. */
val ChatState.circleRows: List<Pair<String, Part>> get() = people.filter { !it.value.gone }.keys.sortedWith(compareBy({ title(it).lowercase() }, { it }))
    .map { it to if (knows(it)) sync.pals.getValue(it).part else Part.Left }

/** The one who made a group can change it, and a device with the same settings can ask it to. */
fun ChatState.canChange(id: String): Boolean {
    val c = chats[id]?.takeIf { id.startsWith(ChatState.GROUP) && !it.out } ?: return false
    return c.owner == me || sync.groups && takesPart(c.owner) && sync.pals[c.owner]?.groups == true && c.owner in others(id)
}
/** [who] may change the groups that were made here. */
fun ChatState.listensTo(who: String) = sync.groups && takesPart(who)

internal fun ChatState.post(who: Collection<String>, content: JSONObject, quiet: Boolean, t: Long): ChatState {
    content.put("t", t)
    return copy(out = (out + who.map { OutLetter(ChatClient.newId(), it, content, quiet) }).takeLast(ChatClient.MAX_OUT))
}

/** What is set here right now. What differs from the last time was changed by the user. */
internal fun ChatState.own(set: Map<String, String>, skip: Set<String>, groups: Boolean, t: Long) = circle { was ->
    var c = was.copy(skip = skip, groups = groups); var moved = groups != was.groups
    for ((k, value) in set) {
        val before = c.mine[k]; val old = c.values[k]
        c = c.copy(mine = c.mine + (k to value))
        if (c.on && !c.keeps(k) && (old == null || value != before && value != old.text)) {
            c = c.copy(values = c.values + (k to Shared(value, maxOf(t, (old?.at ?: 0) + 1)))); moved = true
        }
    }
    if (moved) c.due() else c
}

/** These values are set here now. They came through another PC and keep their time, so that two circles never argue. */
internal fun ChatState.follow(set: Map<String, Shared>) = circle { was ->
    val later = if (was.on) set.filter { (k, x) -> !was.keeps(k) && was.values[k].let { it == null || x > it } } else emptyMap()
    was.copy(mine = was.mine + set.mapValues { it.value.text }, values = was.values + later).let { if (later.isEmpty()) it else it.due() }
}

/** Everybody is asked. If somebody has asked here already, this is the yes. */
internal fun ChatState.startSync(t: Long): ChatState {
    if (sync.on) return this
    asking.firstOrNull()?.let { return joinSync(it, t) }
    val s = circle { it.copy(on = true, since = t, last = t, values = emptyMap(), pals = emptyMap(), asks = emptyMap(), wide = Wide.Yes).stamped(t) }
    return people.keys.fold(s) { x, who -> x.inviteSync(who) }
}

internal fun ChatState.inviteSync(who: String): ChatState {
    val key = keyOf(who)?.takeIf { sync.on && canWrite(who) } ?: return this
    return circle { it.copy(pals = it.pals + (who to Pal(key))).due() }
}

/** Yes to the offer of [who], and with it to everybody who is in its circle. */
internal fun ChatState.joinSync(who: String, t: Long): ChatState {
    val (key, offer) = sync.asks[who] ?: return this
    val s = circle { it.copy(asks = it.asks - who) }
    if (keyOf(who) != key) return s
    return s.circle { c ->
        (if (c.on) c else c.copy(on = true, since = offer.since, last = t, values = emptyMap(), pals = emptyMap(), wide = Wide.Yes)).let { it.copy(pals = it.pals + (who to Pal(key))) }
    }.heard(who, offer, t).settled(t).circle { it.stamped(t).due() }
}

/** The yes to the own PC that nobody has to give. Not after a no, and it is kept what was set here. */
internal fun ChatState.trustSync(who: String, t: Long): ChatState {
    if (sync.on || sync.off != 0L || who !in asking) return this
    val was = sync.mine
    return joinSync(who, t).circle { it.copy(was = was) }
}

/** The user knows that [trustSync] agreed. */
internal fun ChatState.seenSync() = circle { it.copy(was = null) }

/** Whether the settings beyond the messenger take part as well. What the others have already counts here too. */
internal fun ChatState.widenSync(yes: Boolean, t: Long) = circle {
    if (!it.on) it else if (yes) it.copy(wide = Wide.Yes).stamped(t).due() else it.copy(wide = Wide.No)
}

internal fun ChatState.refuseSync(who: String, t: Long): ChatState =
    if (!sync.on) stopSync(t) else if (who !in sync.asks) this else circle { it.copy(asks = it.asks - who) }.no(listOf(who), t)

/** This phone goes its own way again. Everything stays as it is set right now. */
internal fun ChatState.stopSync(t: Long): ChatState {
    val them = sync.pals.filterValues { it.part != Part.Left }.keys + sync.asks.keys + sync.asks.values.flatMap { it.second.members.keys }
    return unsent(them).no(them, t).circle { Circle(off = t, mine = it.mine, skip = it.skip, groups = it.groups) }
}

private fun ChatState.no(who: Collection<String>, t: Long) = post(who.filter(::canWrite), JSONObject().put("k", "sync").put("on", false), true, t)

/** It shows another key: it is asked and has to ask like a new device. */
internal fun ChatState.forgetSync(who: String) = circle { it.copy(pals = it.pals - who, asks = it.asks - who) }

internal fun ChatState.hearSync(who: String, c: JSONObject, t: Long): ChatState {
    if (c.opt("on") != true) return circle {
        val pals = if (knows(who)) it.pals + (who to it.pals.getValue(who).copy(part = Part.Left, due = false)) else it.pals
        it.copy(asks = it.asks - who, pals = pals)
    }
    if (knows(who)) return heard(who, Offer.of(c), t).settled(t)
    val key = keyOf(who); val at = Offer.whole(c.opt("t"))
    if (key == null || at == null || at <= sync.off || who !in sync.asks && sync.asks.size >= Circle.MAX_PALS) return this
    return circle { it.copy(asks = it.asks + (who to (key to Offer.of(c)))) }
}

/** The answer for one device counts for all in its circle. */
private fun ChatState.settled(t: Long): ChatState {
    var s = this
    while (true) {
        val who = s.asking.firstOrNull { s.knows(it) } ?: return s
        val offer = s.sync.asks.getValue(who).second
        s = s.circle { it.copy(asks = it.asks - who) }.heard(who, offer, t)
    }
}

private fun ChatState.heard(who: String, o: Offer, t: Long) = circle { was ->
    val pal = was.pals.getValue(who); var due = !pal.told; var lag = pal.lag; var moved = false; var c = was
    if (o.since < c.since) { // an older circle: its values count
        c = c.copy(since = o.since, values = o.values).stamped(t); moved = true
        due = due || c.values.size > o.values.size
    } else if (o.since > c.since) due = true // it is new and takes over ours
    else {
        val all = LinkedHashMap(c.values)
        for ((k, x) in o.values) {
            val old = all[k]
            if (if (old == null) all.size < Circle.MAX_VALUES else x > old) { all[k] = x; moved = true }
        }
        c = c.copy(values = all)
        val newest = all.values.maxOfOrNull { it.at } ?: 0
        if (newest != lag && all.any { (k, x) -> o.values[k].let { it == null || x > it } }) { due = true; lag = newest }
    }
    val pals = LinkedHashMap(c.pals)
    pals[who] = pal.copy(part = Part.In, groups = o.groups, due = due, lag = lag)
    for ((w, key) in o.members) {
        val old = pals[w]
        if (w != me && if (old == null) pals.size < Circle.MAX_PALS else old.s != key && keyOf(w) == key) { pals[w] = Pal(key); moved = true }
    }
    c = c.copy(pals = pals)
    if (moved) c.due(o.to + who) else c
}

/** Puts the letters of this round on their way. */
internal fun ChatState.spread(t: Long): ChatState {
    if (!sync.on || !mayWrite) return this
    val s = circle { c ->
        val old = if (t - c.last > days * ChatClient.DAY) c.due() else c // letters may have expired meanwhile
        if (t - c.last >= 3600 || t < c.last - 3600) old.copy(last = t) else old
    }
    val c = s.sync
    val to = c.pals.filter { (w, p) -> p.due && (p.part == Part.In || p.part == Part.Waits && !p.told) && s.knows(w) && s.canWrite(w) }.keys.toList()
    if (to.isEmpty()) return s
    val members = mapOf(me to public) + c.pals.filter { (w, p) -> p.part != Part.Left && people[w]?.gone != true }.mapValues { it.value.s }
    fun letter() = Offer(c.since, c.values, members, c.groups, to).json().put("k", "sync").put("on", true)
    val (inside, asked) = to.partition { c.pals.getValue(it).part == Part.In }
    return s.unsent(to).post(inside, letter(), true, t).post(asked, letter(), false, t) // only the question itself rings
        .circle { x -> x.copy(pals = x.pals.mapValues { (w, p) -> if (w in to) p.copy(due = false, told = true) else p }) }
}

/** An older letter that has not left yet is not needed any more. */
private fun ChatState.unsent(who: Collection<String>) = copy(out = out.filter { it.kind != "sync" || it.to !in who })
