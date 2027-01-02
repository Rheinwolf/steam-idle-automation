package io.github.rheinwolf.steamidle.remote.core

import android.os.Build
import io.github.rheinwolf.steamidle.remote.BuildConfig
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.currentCoroutineContext
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import kotlinx.coroutines.withTimeoutOrNull
import okhttp3.HttpUrl.Companion.toHttpUrl
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.RequestBody.Companion.toRequestBody
import org.json.JSONArray
import org.json.JSONObject
import java.io.IOException
import java.net.DatagramPacket
import java.net.DatagramSocket
import java.net.InetAddress
import java.util.concurrent.ConcurrentHashMap
import java.util.concurrent.TimeUnit

/** Why a call failed, so the screen can say it in the user's words. */
sealed class ApiError(text: String) : IOException(text)
open class Offline(text: String = "offline") : ApiError(text)

/** The way through the mailbox failed too. code: see [RelayError] */
class RoadError(val code: String) : Offline(code) {
    /** Only these say something about the PC; the others are about the mailbox. */
    val pcOffline get() = code in setOf("offline", "silent", "net")
}

/** [serverTime]: lets the app correct its clock. [otp] false: this PC takes no one-time codes. */
class WrongCode(val serverTime: Long?, val otp: Boolean, val signedOut: Boolean = false) : ApiError("auth")

/** Somebody signed this phone off, on the PC or on an admin phone. */
class SignedOut : ApiError("signed out")
class Locked : ApiError("locked")
class TooNew : ApiError("api")

/** The PC showed another certificate than the paired one and could not prove it is its own. The user has to pair again. */
class WrongCert(val seen: String) : ApiError("cert")
class Refused(val code: Int, text: String) : ApiError(text)

/** Worth asking again: the line was gone, too slow or too full. The others stay as they are until somebody does something. */
val IOException.passes: Boolean get() = when (this) {
    is RoadError -> code in setOf("net", "offline", "silent", "limit")
    is Refused -> code >= 500 || code == 413 // 413 = more than fits into one answer
    is ApiError -> this is Offline
    else -> true
}

private class Way(val far: Boolean, val until: Long)

/**
 * The remote API v1 of one PC (docs/REMOTE_API.md).
 *
 * Only the paired certificate is accepted; for a renewed one the PC has to show a proof made with the pairing secret.
 * With a secret every call carries a one-time code instead of the pairing code. A PC that does not answer is looked for
 * in the home network, or asked through the mailbox. A command is never sent twice.
 *
 * Since v2.5.7 the shared pairing code only opens the door: the phone brings a secret of its own ([settle]) and signs
 * with that from then on, so the PC can give it rights of its own and sign off this phone alone.
 *
 * [keep] stores what the PC taught about itself.
 */
class Api(
    private var pc: Pc,
    private val keep: ((Pc) -> Pc) -> Unit = {},
) {
    private val secret get() = pc.sign
    private fun learn(work: (Pc) -> Pc) { pc = work(pc); keep(work) }

    companion object {
        /** `auto`, `home` (never through the mailbox) or `only` (never directly). */
        @Volatile var roadMode = "auto"
        /** What the user chose about the way and the name of this phone. */
        fun use(p: Prefs) { roadMode = p.road; Live.mode = p.realtime; ThisPhone.use(p) }
        private const val WAY_FOR = 60_000L
        private const val SEARCH_PAUSE = 60_000L
        private val ways = ConcurrentHashMap<String, Way>()
        private val came = ConcurrentHashMap<String, Boolean>() // the way the last answer really took; a doubt about the next one does not change it
        private val looking = ConcurrentHashMap.newKeySet<String>()
        private val clocks = ConcurrentHashMap<String, Long>()
        private val oldPcs = ConcurrentHashMap.newKeySet<String>() // no one-time codes: they get the pairing code
        private val doubted = ConcurrentHashMap.newKeySet<String>() // own keys a PC did not know, tried only once
        private val searched = ConcurrentHashMap<String, Long>()
        private val beside = CoroutineScope(SupervisorJob() + Dispatchers.IO)
        private val http = OkHttpClient.Builder().retryOnConnectionFailure(false).connectTimeout(6, TimeUnit.SECONDS).build()

        /** How the last answer came: true = through the mailbox, false = directly, null = there was none yet */
        fun wayOf(pc: Pc): Boolean? = when {
            pc.relay == null || pc.sign.isEmpty() || roadMode == "home" -> false
            roadMode == "only" -> true
            else -> came[pc.sign]
        }

        /** The phone may be in another network now: look again. */
        fun forgetWays() { ways.clear(); Tunnel.closeAll() }
        internal fun forgetAnswers() = came.clear()

        /** Looks at the PC's certificate, only for showing it to the user before pairing. */
        suspend fun probe(host: String, port: Int): String {
            val pin = Pin(null)
            val ping = Ping(Api(Pc("", host, port, fp = "x")).once("GET", "ping", auth = false, pin = pin))
            if (ping.api > API_VERSION) throw TooNew()
            return pin.seen
        }

        /** What a new phone brings to the PC: the [key] it signs with from now on, and how it is shown there. */
        private fun joining(key: String) = facts().put("do", "join").put("secret", key)
        private fun facts() = JSONObject().put("name", ThisPhone.name).put("model", ThisPhone.shown).put("os", "Android ${Build.VERSION.RELEASE}")
            .put("patch", Build.VERSION.SECURITY_PATCH.orEmpty()).put("app", BuildConfig.VERSION_NAME) // the patch since v2.9.4: Pixels only say "17", this day tells how new it is
        /** The same as one line, to notice that something of it changed. */
        fun line() = facts().let { f -> listOf("name", "model", "os", "patch", "app").joinToString("\n") { f.text(it) } }

        /** Pairs through the mailbox (v2.7.2): the PC lets this phone in with its own [key] and tells what it would have learned at home. */
        suspend fun join(invite: RelayWay, key: String): JSONObject {
            val (code, json) = try {
                Relay.call(invite, invite.access, "POST", "/api/v1/phones", joining(key), clocks[invite.url] ?: 0) { clocks[invite.url] = it }
            } catch (e: RelayError) {
                throw RoadError(e.code)
            }
            if (code == 408) throw RoadError("key")
            return checked(code, json)
        }

        private fun checked(code: Int, json: JSONObject): JSONObject {
            if (code == 429) throw Locked()
            if (code >= 400) throw Refused(code, json.text("error").ifEmpty { "HTTP $code" })
            if (!json.optBoolean("ok", true)) throw Refused(code, json.text("error"))
            return json
        }

        /** Asks the home network which address the PC with this [secret] has now. */
        suspend fun discover(secret: String, port: Int, target: String = "255.255.255.255", patience: Int = 2000): String? = withContext(Dispatchers.IO) {
            val id = Secret.pcId(secret)
            runCatching {
                DatagramSocket().use { s ->
                    s.broadcast = true
                    val ask = "SIA-DISCOVER/1 $id".padEnd(64).toByteArray() // at least as big as the answer
                    s.send(DatagramPacket(ask, ask.size, InetAddress.getByName(target), port))
                    val end = System.currentTimeMillis() + patience
                    while (true) {
                        s.soTimeout = (end - System.currentTimeMillis()).toInt().coerceAtLeast(1)
                        val got = DatagramPacket(ByteArray(2048), 2048)
                        s.receive(got) // throws when the time is over
                        val j = runCatching { JSONObject(String(got.data, 0, got.length)) }.getOrNull()
                        if (j?.optInt("sia") == 1 && j.text("id") == id) return@use got.address.hostAddress
                    }
                    @Suppress("UNREACHABLE_CODE") null
                }
            }.getOrNull()
        }
    }

    // ---- questions and commands ----
    suspend fun ping(): Ping = Ping(call("GET", "ping", auth = false)).also { if (it.api > API_VERSION) throw TooNew() }
    suspend fun status() = Status(call("GET", "status"))
    suspend fun details() = call("GET", "details")
    /** The year in review; [year] 0 = the one the PC looks back on. */
    suspend fun review(year: Int) = YearReview(call("GET", "review", if (year > 0) mapOf("year" to "$year") else emptyMap()))
    /** The hours of the friends beside the own ones (PC v3.2.1+). */
    suspend fun friends(ask: FriendAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = FriendPage(call("GET", "friends", ask.query(offset, limit, opened)))
    /** The achievements of the friends beside the own ones (PC v3.2.6+). */
    suspend fun friendAch(ask: AchAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false, again: Boolean = false) = AchPage(call("GET", "friend_ach", ask.query(offset, limit, opened, again)))
    /** What several friends can play together (PC v3.6.7+). */
    suspend fun night(ask: NightAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false, roll: Boolean = false, text: Boolean = false) = NightPage(call("GET", "night", ask.query(offset, limit, opened, roll, text)))
    /** What was paid for the games (PC v3.3.0+). */
    suspend fun paid(ask: PaidAsk, offset: Int = 0, limit: Int = 50) = PaidPage(call("GET", "paid", ask.query(offset, limit)))
    /** The wishlist with today's prices (PC v3.3.3+). */
    suspend fun wishes(ask: WishAsk, offset: Int = 0, limit: Int = 50) = WishPage(call("GET", "wishes", ask.query(offset, limit)))
    /** The savegame backups (PC v3.3.4+). */
    suspend fun saves(ask: SaveAsk, offset: Int = 0, limit: Int = 50) = SavePage(call("GET", "saves", ask.query(offset, limit)))
    /** The screenshots (PC v3.3.8+). */
    suspend fun shots(ask: ShotAsk, offset: Int = 0, limit: Int = 50) = ShotPage(call("GET", "shots", ask.query(offset, limit)))
    /** Those of one game, twelve at a time, with small pictures if the PC allows them. */
    suspend fun shotsOf(game: String, offset: Int = 0) = ShotAlbum(call("GET", "shots", mapOf("game" to game, "offset" to "$offset")))
    /** Room on full drives (PC v3.4.0+). */
    suspend fun room(ask: RoomAsk, offset: Int = 0, limit: Int = 50) = RoomPage(call("GET", "room", ask.query(offset, limit)))
    /** What was really played (PC v3.4.1+). */
    suspend fun diary(ask: DiaryAsk, offset: Int = 0, limit: Int = 50) = DiaryPage(call("GET", "diary", ask.query(offset, limit)))
    /** The rarest achievements (PC v3.4.3+). [opened]: the page has just been opened. */
    suspend fun trophies(ask: TrophyAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = TrophyPage(call("GET", "trophies", ask.query(offset, limit, opened)))
    /** What still waits to be played (PC v3.4.4+). */
    suspend fun pile(ask: PileAsk, offset: Int = 0, limit: Int = 50) = PilePage(call("GET", "pile", ask.query(offset, limit)))
    /** What Steam loads and has loaded (PC v3.4.6+). */
    suspend fun downloads(words: String = "", offset: Int = 0, limit: Int = 50) = LoadPage(call("GET", "downloads", SaveAsk(words = words).query(offset, limit) - "show"))
    /** What can no longer be bought (PC v3.4.7+). [opened]: the page has just been opened. */
    suspend fun gone(ask: GoneAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = GonePage(call("GET", "gone", ask.query(offset, limit, opened)))
    /** The DLCs of the own games (PC v3.4.9+). [opened]: the page has just been opened. */
    suspend fun addons(ask: AddonAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = AddonPage(call("GET", "addons", ask.query(offset, limit, opened)))
    /** The own notes about the games (PC v3.5.5+). */
    suspend fun jotter(ask: JotterAsk, offset: Int = 0, limit: Int = 50) = JotterPage(call("GET", "jotter", ask.query(offset, limit)))
    /** The mods from the Steam Workshop (PC v3.5.9+). [opened]: the page has just been opened. */
    suspend fun mods(ask: ModAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = ModPage(call("GET", "mods", ask.query(offset, limit, opened)))
    /** The games from other shops (PC v3.5.6+). [opened]: the page has just been opened. */
    suspend fun shops(ask: OtherAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = OtherPage(call("GET", "shops", ask.query(offset, limit, opened)))

    /** The programs that start with the games (PC v3.5.8+). */
    suspend fun companions() = CompanionPage(call("GET", "companions"))

    /** The whole ranking of Steam Ladder (PC v4.0.7+). */
    suspend fun ladder(ask: LadderList, offset: Int = 0, limit: Int = 50) = LadderPage(call("GET", "ladder", ask.query(offset, limit)))

    /** How many people are playing the own games (PC v3.5.2+). [opened]: the page has just been opened. */
    suspend fun players(ask: PlayersAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = PlayersPage(call("GET", "players", ask.query(offset, limit, opened)))
    /** Steam's launch options (PC v3.5.0+). [opened]: the page has just been opened. */
    suspend fun launch(ask: LaunchAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = LaunchPage(call("GET", "launch", ask.query(offset, limit, opened)))
    /** The savegames in the Steam Cloud (PC v3.5.3+). [opened]: the page has just been opened. */
    suspend fun cloud(ask: CloudAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = CloudPage(call("GET", "cloud", ask.query(offset, limit, opened)))
    /** The Steam level (PC v3.3.5+). [goal] 0 = as the PC wants it, [opened]: the page has just been opened. */
    suspend fun level(goal: Int = 0, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = LevelPage(call("GET", "level", buildMap {
        if (goal > 0) put("goal", "$goal")
        if (opened) put("open", "1")
        put("offset", "$offset"); put("limit", "$limit")
    }))
    /** The Steam check (PC v3.3.7+), its texts in [lang]. */
    suspend fun steamCheck(lang: String = Texts.language) = CheckPage(call("GET", "steamcheck", mapOf("lang" to lang)))
    /** News of the own games (PC v3.2.4+): a piece of the list, one whole post, or a mark. */
    suspend fun news(ask: NewsAsk, offset: Int, limit: Int) = NewsPage(call("GET", "news", buildMap {
        put("view", ask.view); put("offset", "$offset"); put("limit", "$limit")
        if (ask.words.isNotBlank()) put("q", ask.words.trim())
        if (ask.appid > 0) put("appid", "${ask.appid}")
        if (ask.unread) put("unread", "1")
        if (ask.stars) put("stars", "1")
    }))
    suspend fun newsPost(appid: Int, id: String) = NewsText(call("GET", "news", mapOf("appid" to "$appid", "id" to id)))
    suspend fun markNews(what: String, vararg more: Pair<String, Any>) { call("POST", "news", body = JSONObject(mapOf("do" to what, *more))) }
    /** Missing trading cards (PC v3.2.7+): a piece of the list, the cards of one set, or something to do for the PC. Nothing of it buys. */
    suspend fun buy(words: String = "", offset: Int = 0, limit: Int = 50, key: String = "", opened: Boolean = false, goal: String = "", order: String = "") = BuyList(call("GET", "buy", buildMap {
        if (key.isNotEmpty()) put("key", key) else { put("offset", "$offset"); put("limit", "$limit"); if (words.isNotBlank()) put("q", words.trim()) }
        if (goal.isNotEmpty()) put("goal", goal) // "" = as the PC wants it
        if (order.isNotEmpty()) put("order", order)
        if (opened) put("open", "1") // the PC may read again what is too old
    }))
    suspend fun buyDo(what: String, keys: List<String>? = null, goal: String = "", order: String = "") = call("POST", "buy", body = JSONObject().put("do", what).apply {
        if (keys != null) put("keys", JSONArray(keys))
        if (goal.isNotEmpty()) put("goal", goal)
        if (order.isNotEmpty()) put("order", order)
    })
    suspend fun game(appid: Int) = call("GET", "game", mapOf("appid" to "$appid"))
    suspend fun achievements(appid: Int) = call("GET", "achievements", mapOf("appid" to "$appid")).list("items")
    suspend fun games(list: GameList, filter: String, query: String, offset: Int = 0, limit: Int = 50): Pair<Int, List<Game>> {
        val j = call("GET", "games", mapOf("list" to list.api, "filter" to filter, "q" to query, "offset" to "$offset", "limit" to "$limit"))
        return j.optInt("total") to j.list("items").map(::Game)
    }
    /** Every hidden game (v3.2.2), however many pages that takes. */
    suspend fun hidden(): List<Game> {
        val all = ArrayList<Game>()
        do {
            val j = call("GET", "games", mapOf("list" to "hidden", "offset" to "${all.size}", "limit" to "200"))
            val page = j.list("items").map(::Game)
            all += page
        } while (page.isNotEmpty() && all.size < j.optInt("total"))
        return all.distinctBy { it.appid }
    }
    /** [n] lines after number [after], without it the newest ones. [src]: `file` or `app`. The PC may [wait] so many seconds for a new line, on every way. */
    suspend fun log(n: Int, after: Int? = null, wait: Int = 0, src: String = "") = LogPage(
        call("GET", "log", buildMap {
            put("page", "1"); put("n", "$n")
            if (after != null) put("after", "$after")
            if (src.isNotEmpty()) put("src", src)
            if (wait > 0) put("wait", "$wait")
        }, wait = wait),
    )
    /** What the PC makes of a spoken sentence (v3.1.1). It only answers, nothing happens yet. */
    suspend fun voice(heard: String, lang: String) = Heard(call("GET", "voice", mapOf("q" to heard, "lang" to lang)))
    /** Names of games, so that the speech recognition expects them. */
    suspend fun voiceHints() = call("GET", "voice").strings("hints")
    suspend fun push() = PushInfo(call("GET", "push"))
    suspend fun steamLogin() = LoginInfo(call("GET", "steam_login"))
    suspend fun road(): RelayWay? = RelayWay.of(call("GET", "relay"))
    suspend fun pairingSecret() = call("GET", "pairing").text("secret")
    /** The PC's addresses and its outages, the newest [limit] of them (PC v2.8.5+). */
    suspend fun net(limit: Int) = NetBook(call("GET", "net", mapOf("limit" to "$limit")))
    /** The report about an outage was read here. */
    suspend fun readNet(id: Long) { call("POST", "net", body = JSONObject().put("do", "read").put("id", id)) }
    suspend fun sendAddresses(body: JSONObject) { call("POST", "net", body = body) }
    suspend fun pings(since: Long, limit: Int = 200) = PingHistory(call("GET", "pings", mapOf("since" to "$since", "limit" to "$limit")))
    /** All paired phones and the shared code (null while nobody uses it); only an admin phone gets them. */
    suspend fun phones() = Fleet(call("GET", "phones"))

    // the settings of the program (v2.9.8), in the language of this phone
    private suspend fun options(vararg more: Pair<String, String>) = call("GET", "settings", mapOf("lang" to Texts.language, "parts" to "1", "saves" to "1", "steps" to "1", *more)) // this app knows buttons and what is only on the PC (v3.1.5), the Save button (v3.1.6) and the blocks of Playtime (v3.1.7)
    suspend fun optionMenu() = OptionMenu(options())
    suspend fun optionPage(key: String) = OptionPage(options("group" to key))
    suspend fun findOptions(words: String) = OptionHits(options("q" to words))
    suspend fun setOption(key: String, value: Any, sure: Boolean) = OptionAnswer(call("POST", "settings", body = JSONObject()
        .put("key", key).put("value", if (value is List<*>) JSONArray(value) else value).put("lang", Texts.language).put("sure", sure).put("parts", true).put("saves", true).put("steps", true)))
    /** v3.1.6: the page as it would look with these values ([save] = false: the PC keeps nothing), or all of them saved in one go. */
    suspend fun sendOptions(values: Map<String, Any>, group: String, save: Boolean) = OptionAnswer(call("POST", "settings", body = JSONObject()
        .put(if (save) "values" else "try", JSONObject().apply { values.forEach { (k, v) -> put(k, if (v is List<*>) JSONArray(v) else v) } })
        .put("group", group).put("lang", Texts.language).put("parts", true).put("saves", true).put("steps", true)))
    /** Presses a button of the settings on the PC (v3.1.5). */
    suspend fun pressOption(key: String) = OptionAnswer(call("POST", "settings", body = JSONObject().put("action", key).put("lang", Texts.language).put("parts", true).put("saves", true).put("steps", true)))
    /** A QR code that lets another phone in, only for an admin phone (PC v2.8.8+). The one before is void. */
    suspend fun invite(role: String, minutes: Int, count: Int) =
        Invitation(call("POST", "phones", body = JSONObject().put("do", "invite").put("role", role).put("minutes", minutes).put("count", count)).obj("invite"))
    /** `rename`, `role` or `remove` another phone, `leave` with this one. */
    suspend fun manage(what: String, id: String = "", vararg more: Pair<String, String>) { call("POST", "phones", body = JSONObject(mapOf("do" to what, "id" to id, *more))) }

    /** Gets this phone a key of its own, tells the PC when its name or Android changed (v2.8.7), and gets the way to the mailbox that belongs to it. [p] and [s]: what the PC just said. */
    suspend fun settle(p: Ping, s: Status) {
        var me = s.me
        val told = line(); val first = !pc.own
        if ((first || pc.told != told) && pc.encrypted && pc.key.isNotEmpty() && p.has("phones")) try {
            val id = call("POST", "phones", body = joining(pc.key)).obj("phone").text("id")
            if (id.isNotEmpty()) { learn { it.copy(phone = id, told = told) }; if (first) me = status().me }
        } catch (_: Refused) { } // the list is full: the shared code still works
        if (p.has("relay") && pc.encrypted && (!pc.own || me?.road != pc.road)) {
            val way = road()
            learn { it.copy(relay = way, road = me?.road.orEmpty()) }
        }
    }

    /** Brings measurements to the PC, gives a mark back or asks for one. */
    suspend fun sendPings(body: JSONObject) = call("POST", "pings", body = body)
    /** News since [since]. With [wait] (seconds) the PC answers as soon as there is some; only the direct way waits. */
    suspend fun events(since: Int, wait: Int = 0) = EventPage(call("GET", "events", mapOf("since" to "${since.coerceAtLeast(0)}"), wait = wait))
    /** Runs a command and returns the PC's own words. */
    suspend fun action(name: String, extra: Map<String, Any> = emptyMap()): String =
        call("POST", "action", body = JSONObject(extra).put("action", name)).text("message")

    /** Asks the PC for a key of the self-destruct mode; its timer starts there, right now (v2.6.6). [clock] is read after the answer. */
    suspend fun arm(clock: () -> Long): Armed = call("POST", "action", body = JSONObject().put("action", "boom_arm")).let { Armed(it, clock()) }

    /** The messenger: the PC is the post office and only sees sealed letters. */
    val post = object : ChatPost {
        override suspend fun hello(card: JSONObject) = call("POST", "chat/hello", body = JSONObject().put("card", card))
        override suspend fun people() = call("GET", "chat/people")
        override suspend fun send(to: String, n: String, letter: String, quiet: Boolean) =
            call("POST", "chat/send", body = JSONObject().put("to", to).put("n", n).put("l", letter).put("quiet", quiet)).text("refused")
        override suspend fun box() = call("GET", "chat/box").list("letters").map { BoxLetter(it.optLong("q"), it.text("from"), it.text("l")) }
        override suspend fun got(numbers: List<Long>) { call("POST", "chat/got", body = JSONObject().put("q", JSONArray(numbers))) }
    }

    /** The next call goes through the mailbox. */
    val far get() = pc.relay != null && secret.isNotEmpty() && roadMode != "home" && (roadMode == "only" || ways[secret]?.far == true)

    // ---- which way ----
    private fun fresh(w: Way?) = w != null && w.until > System.currentTimeMillis()
    private fun remember(far: Boolean) { ways[secret] = Way(far, System.currentTimeMillis() + WAY_FOR) }

    private suspend fun call(method: String, path: String, query: Map<String, String> = emptyMap(), body: JSONObject? = null, auth: Boolean = true, wait: Int = 0): JSONObject {
        if (pc.demo) return withContext(Dispatchers.Default) { Demo.one.answer(method, path, query, body, wait) }
        val way = pc.relay
        val live = if (method == "GET") currentCoroutineContext()[Live] else null
        val page = "$secret|${pc.base}|$path|$query"
        suspend fun near() = if (live == null) near(method, path, query, body, auth, wait)
            else live.through(page, Live.HOME) { near(method, path, query + it, body, auth, it.getValue("wait").toInt()) }
        if (way == null || secret.isEmpty() || roadMode == "home") return near()
        suspend fun far(): JSONObject {
            if (live == null || Live.mode == "home") return far(way, method, path, query, body, Tunnel.ready(way), wait)
            val line = Tunnel.of(way)
            return live.through(page, if (line != null) Live.ROAD else 0) {
                try {
                    far(way, method, path, query + it, body, line, it.getValue("wait").toInt())
                } catch (e: RoadError) {
                    if (line == null || e.code != "net") throw e
                    far(way, method, path, query + it + ("wait" to "0"), body) // the open line broke: ask once without it before anybody sees that
                }
            }
        }
        val known = ways[secret]
        if (roadMode == "only" || known?.far == true) {
            if (roadMode != "only" && !fresh(known)) beside.launch { lookNear() }
            return try { far() } catch (e: RoadError) { ways.remove(secret); throw e }
        }
        // Before a command it has to be sure who answers.
        if (!fresh(known) && !knock()) {
            try {
                return far().also { remember(true) }
            } catch (e: RoadError) {
                if (!lookNear()) throw e // the PC may just have a new address at home
            } catch (e: Refused) {
                remember(true) // the PC did answer
                throw e
            }
        }
        return try {
            near()
        } catch (e: ApiError) {
            if (e !is Offline && e !is WrongCert) throw e
            ways.remove(secret)
            if (method != "GET") throw e
            far().also { remember(true) }
        }
    }

    /** One round trip with a stopwatch, over the way every call takes right now; true = through the mailbox. */
    suspend fun timedPing(): Pair<Double, Boolean> {
        suspend fun stop(work: suspend () -> Unit): Double { val t = System.nanoTime(); work(); return (System.nanoTime() - t) / 1e6 }
        if (pc.demo) return stop { ping() } to false
        val way = pc.relay.takeIf { secret.isNotEmpty() && roadMode != "home" }
        val known = ways[secret]
        var direct = way == null || roadMode != "only" && known?.far != true
        if (direct && way != null && !fresh(known)) direct = knock()
        if (direct) {
            try {
                return stop { pinned("GET", "ping", auth = false) } to false
            } catch (e: ApiError) {
                if (way == null || e !is Offline && e !is WrongCert) throw e
                ways.remove(secret)
            }
        }
        try {
            val ms = stop { far(way!!, "GET", "ping") }
            if (roadMode != "only" && ways[secret] == null) remember(true)
            return ms to true
        } catch (e: RoadError) {
            ways.remove(secret)
            throw e
        }
    }

    /** Does the PC answer directly? Quick, so the way through the mailbox starts soon. */
    private suspend fun knock(): Boolean {
        val ok = withTimeoutOrNull(2500) { try { pinned("GET", "ping", auth = false); true } catch (_: IOException) { false } } == true
        if (ok) remember(false)
        return ok
    }

    /** Back home? Runs beside the calls through the mailbox. */
    private suspend fun lookNear(): Boolean {
        if (!looking.add(secret)) return false
        try {
            if (knock() || findMoved() && knock()) return true
            if (ways[secret]?.far == true) remember(true)
            return false
        } finally {
            looking.remove(secret)
        }
    }

    private suspend fun far(way: RelayWay, method: String, path: String, query: Map<String, String> = emptyMap(), body: JSONObject? = null, line: Tunnel? = null, wait: Int = 0): JSONObject {
        val url = "http://x/api/v1/$path".toHttpUrl().newBuilder().apply { query.forEach { (k, v) -> addQueryParameter(k, v) } }.build()
        val full = url.encodedPath + (url.encodedQuery?.let { "?$it" } ?: "")
        val (code, json) = try {
            Relay.call(way, secret, method, full, body, clocks[way.url] ?: 0, line, wait) { clocks[way.url] = it }
        } catch (e: RelayError) {
            if (e.code == "out") signedOut()
            throw RoadError(e.code)
        }
        if (code == 401 && json.optBoolean("signed_out")) signedOut()
        if (code == 401 || code == 408) throw RoadError("key")
        came[secret] = true
        return checked(code, json)
    }

    // ---- the direct way ----
    private suspend fun near(method: String, path: String, query: Map<String, String>, body: JSONObject?, auth: Boolean, wait: Int): JSONObject = try {
        authed(method, path, query, body, auth, wait)
    } catch (e: Offline) {
        if (!findMoved()) throw e
        authed(method, path, query, body, auth, wait)
    }

    private suspend fun authed(method: String, path: String, query: Map<String, String>, body: JSONObject?, auth: Boolean, wait: Int): JSONObject {
        suspend fun go() = pinned(method, path, query, body, auth, wait)
        try {
            return go()
        } catch (e: WrongCode) {
            if (!auth) throw e
            if (!corrected(e)) return shared(e, ::go)
        }
        return try { go() } catch (e: WrongCode) { shared(e, ::go) }
    }

    /** Was it only the clock, or a PC without one-time codes? false = the PC really does not take this code. */
    private fun corrected(e: WrongCode): Boolean {
        if (e.signedOut || !otp) return false
        if (e.serverTime == null || !e.otp) return !pc.own && oldPcs.add(pc.base)
        val offset = e.serverTime - now()
        if (Math.abs(offset - (clocks[pc.base] ?: 0)) < 20) return false
        clocks[pc.base] = offset
        return true
    }

    /** The PC does not know this phone's own key: signed off, or an older program or older settings are back. Then the shared code may still open. */
    private suspend fun shared(e: WrongCode, go: suspend () -> JSONObject): JSONObject {
        if (e.signedOut) signedOut()
        val own = pc
        // paired through the mailbox it has no shared code to fall back to
        if (!own.own || own.token.isEmpty() && own.secret.isEmpty() || !doubted.add(own.phone)) throw e
        pc = own.copy(phone = "")
        return try { go().also { learn { it.copy(phone = "") } } } catch (x: ApiError) { pc = own; throw x }
    }

    private fun signedOut(): Nothing {
        learn { it.copy(gone = true, relay = null, road = "") }
        throw SignedOut()
    }

    private suspend fun pinned(method: String, path: String, query: Map<String, String> = emptyMap(), body: JSONObject? = null, auth: Boolean = true, wait: Int = 0): JSONObject = try {
        once(method, path, query, body, auth, wait)
    } catch (e: WrongCert) {
        if (secret.isEmpty()) throw e
        val fp = renewed(e.seen)
        learn { it.copy(fp = fp) }
        once(method, path, query, body, auth, wait)
    }

    /** The PC has a new certificate: accept it only with a valid proof made with the pairing secret. */
    private suspend fun renewed(seen: String): String {
        var last = seen
        for (own in if (pc.own) listOf(true, false) else listOf(false)) { // an older program only knows the shared secret
            if (!own && pc.secret.isEmpty()) continue // a proof made with nothing is one that everybody can make
            val pin = Pin(null)
            val j = try { once("GET", "cert", if (own) mapOf("phone" to pc.phone) else emptyMap(), auth = false, pin = pin) } catch (_: Refused) { continue }
            val proof = Secret.certProof(if (own) pc.key else pc.secret, pin.seen)
            if (pin.seen.isNotEmpty() && j.text("fingerprint").equals(pin.seen, true) && java.security.MessageDigest.isEqual(j.text("proof").lowercase().toByteArray(), proof.toByteArray())) return pin.seen
            last = pin.seen.ifEmpty { last }
        }
        throw WrongCert(last)
    }

    private suspend fun findMoved(): Boolean {
        if (secret.isEmpty() || pc.port <= 0) return false
        val t = System.currentTimeMillis()
        if (t - (searched[secret] ?: 0) < SEARCH_PAUSE) return false
        searched[secret] = t
        val host = discover(secret, pc.port) ?: return false
        if (host == pc.host) return false
        learn { it.copy(host = host) } // the router gave the PC another address
        return true
    }

    private val otp get() = secret.isNotEmpty() && pc.base !in oldPcs
    internal fun ticket(): String {
        val code by lazy { Secret.otp(secret, now() + (clocks[pc.base] ?: 0)) }
        return if (pc.own) "SIA-PHONE ${pc.phone} $code" else if (otp) "SIA-OTP $code" else "Bearer ${pc.token}"
    }

    private suspend fun once(
        method: String, path: String, query: Map<String, String> = emptyMap(), body: JSONObject? = null, auth: Boolean = true, wait: Int = 0, pin: Pin = Pin(pc.fp),
    ): JSONObject {
        val client = http.newBuilder().readTimeout(wait + 12L, TimeUnit.SECONDS).callTimeout(wait + 24L, TimeUnit.SECONDS)
        if (pc.encrypted) pin.guard(client)
        val url = try {
            "${pc.base}/api/v1/$path".toHttpUrl().newBuilder()
        } catch (_: IllegalArgumentException) {
            throw Offline("address")
        }
        query.forEach { (k, v) -> url.addQueryParameter(k, v) }
        if (wait > 0 && "wait" !in query) url.addQueryParameter("wait", "$wait")
        val request = Request.Builder().url(url.build()).header("Accept", "application/json").header("Connection", "close")
        if (auth) request.header("Authorization", ticket())
        if (method == "POST") request.post((body ?: JSONObject()).toString().toByteArray().toRequestBody("application/json".toMediaType()))
        val got = try {
            client.build().newCall(request.build()).answer()
        } catch (e: IOException) {
            if (pc.encrypted && pin.seen.isNotEmpty() && !pin.seen.equals(pc.fp, true) && pc.fp != "x") throw WrongCert(pin.seen)
            throw Offline(e.toString())
        }
        val json = withContext(Dispatchers.Default) { runCatching { JSONObject(String(got.body)) }.getOrElse { JSONObject() } }
        if (got.code == 401) throw WrongCode(json.num("time")?.toLong(), json.optBoolean("otp", true), json.optBoolean("signed_out"))
        came[secret] = false
        return checked(got.code, json)
    }
}
