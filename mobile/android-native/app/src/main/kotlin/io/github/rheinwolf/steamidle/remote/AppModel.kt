package io.github.rheinwolf.steamidle.remote

import android.os.SystemClock
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.runtime.snapshotFlow
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.ApiError
import io.github.rheinwolf.steamidle.remote.core.Armed
import io.github.rheinwolf.steamidle.remote.core.BuyBasket
import io.github.rheinwolf.steamidle.remote.core.BuyList
import io.github.rheinwolf.steamidle.remote.core.Cards
import io.github.rheinwolf.steamidle.remote.core.ChatClient
import io.github.rheinwolf.steamidle.remote.core.Demo
import io.github.rheinwolf.steamidle.remote.core.AchAsk
import io.github.rheinwolf.steamidle.remote.core.FriendAsk
import io.github.rheinwolf.steamidle.remote.core.Game
import io.github.rheinwolf.steamidle.remote.core.LadderAsk
import io.github.rheinwolf.steamidle.remote.core.LadderList
import io.github.rheinwolf.steamidle.remote.core.GameList
import io.github.rheinwolf.steamidle.remote.core.Locked
import io.github.rheinwolf.steamidle.remote.core.LogFetch
import io.github.rheinwolf.steamidle.remote.core.LogPage
import io.github.rheinwolf.steamidle.remote.core.LogTerminal
import io.github.rheinwolf.steamidle.remote.core.LoginInfo
import io.github.rheinwolf.steamidle.remote.core.Option
import io.github.rheinwolf.steamidle.remote.core.OptionHits
import io.github.rheinwolf.steamidle.remote.core.OptionMenu
import io.github.rheinwolf.steamidle.remote.core.OptionPage
import io.github.rheinwolf.steamidle.remote.core.PaidAsk
import io.github.rheinwolf.steamidle.remote.core.PairTarget
import io.github.rheinwolf.steamidle.remote.core.Pairing
import io.github.rheinwolf.steamidle.remote.core.NetReport
import io.github.rheinwolf.steamidle.remote.core.Fleet
import io.github.rheinwolf.steamidle.remote.core.Paired
import io.github.rheinwolf.steamidle.remote.core.Party
import io.github.rheinwolf.steamidle.remote.core.Invisible
import io.github.rheinwolf.steamidle.remote.core.Perfect
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Heard
import io.github.rheinwolf.steamidle.remote.core.Order
import io.github.rheinwolf.steamidle.remote.core.Voice
import io.github.rheinwolf.steamidle.remote.core.Ping
import io.github.rheinwolf.steamidle.remote.core.PingHistory
import io.github.rheinwolf.steamidle.remote.core.PingLog
import io.github.rheinwolf.steamidle.remote.core.PingShot
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.PushInfo
import io.github.rheinwolf.steamidle.remote.core.Rank
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.Reached
import io.github.rheinwolf.steamidle.remote.core.Refused
import io.github.rheinwolf.steamidle.remote.core.RelayWay
import io.github.rheinwolf.steamidle.remote.core.RoadError
import io.github.rheinwolf.steamidle.remote.core.SignedOut
import io.github.rheinwolf.steamidle.remote.core.Status
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.core.Term
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.ThisPhone
import io.github.rheinwolf.steamidle.remote.core.TooNew
import io.github.rheinwolf.steamidle.remote.core.WrongCert
import io.github.rheinwolf.steamidle.remote.core.WrongCode
import io.github.rheinwolf.steamidle.remote.core.ColumnFilter
import io.github.rheinwolf.steamidle.remote.core.Address
import io.github.rheinwolf.steamidle.remote.core.Addresses
import io.github.rheinwolf.steamidle.remote.core.NEWS_PAGE
import io.github.rheinwolf.steamidle.remote.core.NetBook
import io.github.rheinwolf.steamidle.remote.core.NewsAsk
import io.github.rheinwolf.steamidle.remote.core.NewsPage
import io.github.rheinwolf.steamidle.remote.core.NewsPost
import io.github.rheinwolf.steamidle.remote.core.NewsText
import io.github.rheinwolf.steamidle.remote.core.PublicAddress
import io.github.rheinwolf.steamidle.remote.core.b64
import io.github.rheinwolf.steamidle.remote.core.hex
import io.github.rheinwolf.steamidle.remote.core.obj
import io.github.rheinwolf.steamidle.remote.core.passes
import io.github.rheinwolf.steamidle.remote.core.random
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.core.text
import io.github.rheinwolf.steamidle.remote.core.RoomAsk
import io.github.rheinwolf.steamidle.remote.core.DiaryAsk
import io.github.rheinwolf.steamidle.remote.core.TrophyAsk
import io.github.rheinwolf.steamidle.remote.core.JotterAsk
import io.github.rheinwolf.steamidle.remote.core.ModAsk
import io.github.rheinwolf.steamidle.remote.core.OtherAsk
import io.github.rheinwolf.steamidle.remote.core.PileAsk
import io.github.rheinwolf.steamidle.remote.core.GoneAsk
import io.github.rheinwolf.steamidle.remote.core.AddonAsk
import io.github.rheinwolf.steamidle.remote.core.LaunchAsk
import io.github.rheinwolf.steamidle.remote.core.NightAsk
import io.github.rheinwolf.steamidle.remote.core.PlayersAsk
import io.github.rheinwolf.steamidle.remote.core.CloudAsk
import io.github.rheinwolf.steamidle.remote.core.SaveAsk
import io.github.rheinwolf.steamidle.remote.core.ShotAsk
import io.github.rheinwolf.steamidle.remote.core.WishAsk
import io.github.rheinwolf.steamidle.remote.core.short
import io.github.rheinwolf.steamidle.remote.ui.Page
import io.github.rheinwolf.steamidle.remote.ui.gameLine
import io.github.rheinwolf.steamidle.remote.ui.Pictures
import io.github.rheinwolf.steamidle.remote.watch.Letter
import io.github.rheinwolf.steamidle.remote.watch.News
import kotlinx.coroutines.CoroutineDispatcher
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.isActive
import kotlinx.coroutines.launch
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import kotlinx.coroutines.withContext
import org.json.JSONArray
import org.json.JSONObject
import java.io.IOException

enum class Conn { Connecting, Online, Offline, Auth, Locked, TooNew, Cert, Out }

/** What the app asks of Android; tests leave it out. */
interface Phone {
    /** The PCs or the settings changed: start, stop or refresh what watches them. */
    fun sync() {}
    val lineRuns: Boolean get() = true
    /** A VPN is on. */
    val vpn: Boolean get() = false
    suspend fun check() {}
    /** Fresh numbers of a PC, for the widgets. */
    suspend fun seen(pc: String, status: Status) {}
    /** The user reads this chat: its notification can go. */
    fun readChat(pc: String, chat: String) {}
    object None : Phone
}

/** Everything the pages show, in one place. */
class AppModel(
    private val store: Store,
    private val phone: Phone = Phone.None,
    private val disk: CoroutineDispatcher = Dispatchers.IO.limitedParallelism(1), // one after the other, so that the last change wins
) : ViewModel() {

    var loaded by mutableStateOf(false); private set
    var pcs by mutableStateOf<List<Pc>>(emptyList()); private set
    var prefs by mutableStateOf(Prefs()); private set
    /** The app before v2.5.0 was paired; this one cannot read its safe. */
    var oldApp by mutableStateOf(false); private set
    var message by mutableStateOf<String?>(null)
    /** The page a tapped notification asks for, until it is open. */
    var jump by mutableStateOf<Page?>(null)

    // ---- the open PC ----
    var openId by mutableStateOf<String?>(null); private set
    var status by mutableStateOf<Status?>(null); private set
    var details by mutableStateOf<JSONObject?>(null); private set
    /** All hours together, and only those of games that cost money (null: the PC knows no prices). */
    var rank by mutableStateOf<Rank?>(null); private set
    var paidRank by mutableStateOf<Rank?>(null); private set
    var knownRank by mutableStateOf<Rank?>(null); private set
    /** When [details] came, in milliseconds. */
    var read = 0L; private set
    var ping by mutableStateOf<Ping?>(null); private set
    var push by mutableStateOf<PushInfo?>(null); private set
    var conn by mutableStateOf(Conn.Connecting); private set
    /** Why the mailbox did not help either, '' = not asked. */
    var roadError by mutableStateOf(""); private set
    /** The board about an outage, opened again by hand. */
    private var again by mutableStateOf<NetReport?>(null)
    /** What lies over the app right now: the report about an outage, by itself only once. */
    val board: NetReport? get() = again ?: status?.net?.takeIf { it.board }?.report?.takeIf { it.done && prefs.netSeen[openId] != it.id && !isRead(it) }
    fun showBoard(r: NetReport) { again = r }
    fun isRead(r: NetReport) = prefs.netRead[openId] == r.id
    /** Gone from the first page, here at once and on the PC as soon as it hears of it. */
    fun markRead(r: NetReport) {
        val pc = current ?: return
        again = null
        set(prefs.copy(netRead = prefs.netRead + (pc.id to r.id), netSeen = prefs.netSeen + (pc.id to r.id)), sync = false)
        if (has("net")) viewModelScope.launch { ask { it.readNet(r.id) } }
    }
    fun closeBoard() {
        val id = openId; val r = board ?: return
        again = null
        if (id != null) set(prefs.copy(netSeen = prefs.netSeen + (id to r.id)), sync = false)
    }
    val terminal = LogTerminal()
    private var fails = 0

    val current get() = pcs.firstOrNull { it.id == openId }
    val online get() = conn == Conn.Online || conn == Conn.Connecting
    /** The PC offers it and this phone may do it. The PC checks that once more itself. */
    fun can(action: String) = status?.me?.may(action) != false && ping?.can(action) ?: true
    fun has(what: String) = ping?.has(what) ?: false

    /** The app came to the front again. */
    suspend fun resume() {
        if (pcs.isEmpty()) return
        pcs = withContext(disk) { store.demo(demo); phone.sync(); store.pcs() } // the service may have learned something meanwhile
    }

    /** Out of sight: from now on it counts how long a demo stays open unseen. */
    fun away() { if (demo) store.demo(true) }

    // ---- settings of the app ----
    fun set(p: Prefs, sync: Boolean = true) {
        if (p == prefs) return
        val old = prefs
        if (p.road != old.road) Api.forgetWays()
        Api.use(p)
        prefs = p; Pictures.on = p.covers
        val chats = p.shared() != old.shared() || p.kept() != old.kept() || p.chatSyncWhat != old.chatSyncWhat
        viewModelScope.launch { withContext(disk) { store.save(p, old); if (sync) phone.sync() }; if (chats) syncChat() }
    }
    val startPc get() = prefs.startPc(pcs.map { it.id })
    fun setOverview(on: Boolean) = set(prefs.withOverview(on, pcs.map { it.id }, openId))
    /** The name of a PC; the same PC paired under two addresses also gets its address. */
    fun label(pc: Pc) = if (pcs.count { it.name == pc.name } > 1) "${pc.name} (${pc.host})" else pc.name

    // ---- the PCs ----
    private suspend fun change(work: (List<Pc>) -> List<Pc>) { pcs = withContext(disk) { store.change(work) } }
    private suspend fun edit(id: String, work: (Pc) -> Pc) = change { l -> l.map { if (it.id == id) work(it) else it } }
    private fun api(pc: Pc) = Api(pc) { work -> viewModelScope.launch { edit(pc.id, work) } }

    fun edit(work: (Pc) -> Pc) {
        val id = openId ?: return
        viewModelScope.launch { edit(id, work); withContext(disk) { phone.sync() } }
    }

    /** How the open PC is reached right now, null while it does not answer. */
    val reach: Reach? get() = current?.takeIf { conn == Conn.Online && !it.demo }?.let { pc -> Api.wayOf(pc)?.let { Reach.of(pc.host, it) } }

    fun open(id: String) {
        if (pcs.none { it.id == id }) return
        show(id)
        if (prefs.lastOpen != id) set(prefs.copy(lastOpen = id), sync = false)
        dropBasket(); buyGoal = ""; buyOrder = ""
        placed = false; again = null; fleet = null; fleetError = ""; optionMenu = null; optionPages = emptyMap(); optionHits = null; optionError = ""; setting = emptyMap(); optionDrafts = emptyMap(); status = null; details = null; rank = null; paidRank = null; knownRank = null; ping = null; push = null; conn = Conn.Connecting; roadError = ""; fails = 0
        pings = PingLog(); pinging = null; pingHistory = null; unsent.clear(); netBook = null; told = null; addresses = null; publicAddress = null
        forget(); voiceHints = emptyList()
        termJob?.cancel(); terminal.reset()
        chat = null; chatError = ""; drafts.clear()
        viewModelScope.launch { val c = withContext(disk) { store.chat(id) }; if (openId == id) chat = c }
        list = GameList.Playtime; filter = "all"; query = ""; total = 0; items = emptyList()
        newsJob?.cancel(); news = null; newsAsk = NewsAsk(); newsShown = null; newsBusy = false
        viewModelScope.launch { refresh(); loadDetails() }
    }

    fun close() { show(null) }

    /** With the demo in front, everything outside the app is about the demo too: line, notifications and tile. */
    private fun show(id: String?) {
        openId = id
        viewModelScope.launch { withContext(disk) { if (store.demo(demo)) phone.sync() } }
    }

    /** Swiped away: with it the demo is over. */
    override fun onCleared() { if (demo) CoroutineScope(disk).launch { if (store.demo(false)) phone.sync() } }

    /** A PC that only exists in the app. */
    val demo get() = current?.demo == true
    fun openDemo() {
        viewModelScope.launch {
            if (pcs.none { it.demo }) change { it + Demo.pc() }
            open(Demo.ID)
        }
    }

    /** The back key on the first page: to the overview, or without it from another PC to the main PC. */
    val backTo: (() -> Unit)? get() = if (prefs.overview) ::close else startPc?.takeIf { it != openId }?.let { id -> { open(id) } }

    fun forget(id: String) {
        pcs.firstOrNull { it.id == id && it.own && !it.gone }?.let { pc -> // the PC need not keep a phone that is no longer there
            viewModelScope.launch { try { Api(pc).manage("leave") } catch (_: ApiError) { } }
        }
        viewModelScope.launch {
            change { l -> l.filter { it.id != id } }
            withContext(disk) { store.save(id, null); store.forgetChat(id) }
            set(prefs.copy(start = if (prefs.start == id) "auto" else prefs.start, hidden = prefs.hidden - id, netSeen = prefs.netSeen - id, partySeen = prefs.partySeen - id, netRead = prefs.netRead - id))
            withContext(disk) { phone.sync() }
            show(null)
            if (!prefs.overview) startPc?.let(::open)
        }
    }

    // ---- polling ----
    private suspend fun <T> ask(what: suspend (Api) -> T): T? {
        val pc = current ?: return null
        return try { what(api(pc)).takeIf { openId == pc.id } } catch (_: ApiError) { null } // the page keeps what it shows
    }

    suspend fun refresh() {
        val pc = current ?: return
        if (pc.gone) { status = null; conn = Conn.Out; return }
        try {
            val s = api(pc).status()
            if (openId != pc.id) return
            status = s; conn = Conn.Online; roadError = ""; fails = 0
            viewModelScope.launch(disk) { phone.seen(pc.id, s) }
            if (s.host.isNotEmpty() && (s.host != pc.name || s.version != pc.version || s.app != pc.app || s.os != pc.os))
                edit(pc.id) { it.copy(name = s.host, version = s.version, app = s.app, os = s.os) }
            val fresh = ping?.version != s.version // first contact, or the PC program was updated
            if (fresh) loadPing(pc)
            val p = ping
            if (p != null && (fresh || pc.own && (s.me?.road != pc.road || pc.told != Api.line()))) current?.let { settle(it, p, s) }
            tellAddresses()
        } catch (e: ApiError) {
            if (openId == pc.id) failed(e)
        }
    }

    private fun failed(e: ApiError) {
        when (e) {
            is SignedOut -> { status = null; conn = Conn.Out }
            is WrongCode -> conn = Conn.Auth
            is Locked -> conn = Conn.Locked
            is WrongCert -> conn = Conn.Cert
            is TooNew -> conn = Conn.TooNew
            else -> { roadError = (e as? RoadError)?.code.orEmpty(); if (++fails >= 2 || status == null) conn = Conn.Offline }
        }
    }

    private suspend fun loadPing(pc: Pc) {
        try {
            val p = api(pc).ping()
            if (openId != pc.id) return
            ping = p
        } catch (e: TooNew) {
            conn = Conn.TooNew
        } catch (_: ApiError) { } // again with the next poll
    }

    private suspend fun settle(pc: Pc, p: Ping, s: Status) { try { api(pc).settle(p, s) } catch (e: ApiError) { if (e is SignedOut) failed(e) } }

    // ---- the other phones, for an admin phone ----
    var fleet by mutableStateOf<Fleet?>(null); private set
    var fleetError by mutableStateOf(""); private set

    suspend fun loadFleet() {
        val pc = current ?: return
        try {
            val got = api(pc).phones()
            if (openId == pc.id) { fleet = got; fleetError = "" }
        } catch (e: ApiError) {
            if (openId == pc.id) { fleetError = reason(e); if (e is SignedOut) failed(e) }
        }
    }

    suspend fun manage(what: String, phone: Paired, vararg more: Pair<String, String>) {
        val pc = current ?: return
        try {
            api(pc).manage(what, phone.id, *more)
            if (what == "remove" && phone.id != "shared") message = t("fleet_removed", phone.name)
        } catch (e: ApiError) {
            message = reason(e)
        }
        loadFleet()
    }

    suspend fun invite(role: String, minutes: Int, count: Int) = inviting { val i = it.invite(role, minutes, count); fleet = fleet?.copy(invite = i) }
    suspend fun endInvite() = inviting { it.manage("invite_end") }

    private suspend fun inviting(work: suspend (Api) -> Unit) {
        val pc = current ?: return
        try {
            work(api(pc))
        } catch (e: ApiError) {
            if (openId == pc.id) message = reason(e)
        }
        loadFleet()
    }

    // ---- the settings of the program (v2.9.8) ----
    var optionMenu by mutableStateOf<OptionMenu?>(null); private set
    var optionPages by mutableStateOf<Map<String, OptionPage>>(emptyMap()); private set
    var optionHits by mutableStateOf<OptionHits?>(null); private set
    var optionError by mutableStateOf(""); private set
    /** What is on its way to the PC: shown at once, because the answer takes a moment through the mailbox. */
    var setting by mutableStateOf<Map<String, Any>>(emptyMap()); private set
    /** v3.1.6: changed here, but not saved yet. The PC knows nothing of it before "Save". */
    var optionDrafts by mutableStateOf<Map<String, Any>>(emptyMap()); private set
    private var searched = ""
    private val oneByOne = Mutex()
    /** Changes when this phone gets other rights: then the PC shows it other settings. */
    val rights get() = current?.phone to status?.me?.role

    /** true = no answer came through, so it is worth another try. A "no" of the PC stays one. */
    private suspend fun options(work: suspend (Api) -> Unit): Boolean {
        val pc = current ?: return false
        try {
            work(api(pc))
            if (openId == pc.id) optionError = ""
        } catch (e: ApiError) {
            if (openId == pc.id) { optionError = reason(e); if (e is SignedOut) failed(e); return e.passes }
        }
        return false
    }

    /** v3.3.9: a page that says "trying again" does so, as long as it is open: after 3 seconds, then less and less often. */
    private suspend fun untilAnswered(load: suspend () -> Boolean) {
        var wait = 3_000L
        while (load()) { delay(wait); wait = (wait * 2).coerceAtMost(30_000) }
    }
    suspend fun openOptionMenu() = untilAnswered { loadOptionMenu() }
    suspend fun openOptions(key: String) = untilAnswered { loadOptions(key) }

    suspend fun loadOptionMenu(): Boolean { val id = openId; return options { api -> val got = api.optionMenu(); if (openId == id) optionMenu = got } }
    suspend fun loadOptions(key: String): Boolean { val id = openId; return options { api ->
        val waiting = optionDrafts
        val got = if (waiting.isEmpty()) null else try { api.sendOptions(waiting, key, false) } catch (_: Refused) { null }
        val page = got?.page ?: api.optionPage(key)
        if (openId != id) return@options
        optionPages += key to page
        optionDrafts = still(waiting, got?.open.orEmpty())
    } }

    /** What waits after an answer: what the PC still calls open, and what was changed here in the meantime. */
    private fun still(sent: Map<String, Any>, open: Set<String>) = optionDrafts.filter { (k, v) -> k in open || !Option.same(sent[k], v) }

    /** An empty search shows the menu again. */
    suspend fun findOptions(words: String) {
        val id = openId
        searched = words.trim()
        if (words.isBlank()) { optionHits = null; optionError = ""; return }
        options { api -> val got = api.findOptions(words.trim()); if (openId == id) optionHits = got }
    }

    /** Changes one setting on the PC. Returns the question that the PC wants answered first, or an empty text. */
    suspend fun setOption(key: String, value: Any, sure: Boolean = false): String {
        val pc = current ?: return ""
        val group = optionPages.values.firstOrNull { p -> p.sections.any { s -> s.options.any { it.key == key && it.save } } }?.key
            ?: optionHits?.pages?.firstOrNull { p -> p.third.any { it.key == key && it.save } }?.first
        if (group != null) { draft(pc, group, key, value); return "" }
        setting += key to value
        try {
            return oneByOne.withLock {
                val got = api(pc).setOption(key, value, sure)
                if (openId != pc.id) return@withLock ""
                got.page?.let { page -> optionPages += page.key to page; optionHits = optionHits?.with(page) }
                if (got.message.isNotEmpty()) message = got.message
                got.ask
            }
        } catch (e: ApiError) {
            if (openId == pc.id) { message = reason(e); if (e is SignedOut) failed(e) }
            return ""
        } finally {
            if (openId == pc.id && setting[key] === value) setting -= key
        }
    }

    /** Keeps the change here, and shows what the page would look like with it: other options appear or go. */
    private suspend fun draft(pc: Pc, group: String, key: String, value: Any) {
        optionDrafts = Option.waiting(optionDrafts, key, value)
        try {
            oneByOne.withLock {
                val sent = optionDrafts
                if (openId != pc.id || sent[key] !== value) return // changed again meanwhile: that one asks
                val got = api(pc).sendOptions(sent, group, false)
                if (openId != pc.id) return
                got.page?.let { optionPages += it.key to it; optionHits = optionHits?.with(it) }
                optionDrafts = still(sent, got.open)
            }
        } catch (e: ApiError) {
            if (openId != pc.id) return
            message = reason(e)
            if (e is Refused && optionDrafts[key] === value) optionDrafts -= key // the PC would not take it
            if (e is SignedOut) failed(e)
        }
    }

    /** The Save button (v3.1.6): all changes in one go. The PC then stops the games and begins again once. */
    suspend fun saveOptions(group: String) {
        val pc = current ?: return
        try {
            oneByOne.withLock {
                val sent = optionDrafts
                if (sent.isEmpty()) return
                val got = api(pc).sendOptions(sent, group, true)
                if (openId != pc.id) return
                got.page?.let { optionPages += it.key to it }
                optionDrafts = still(sent, got.open)
                if (got.message.isNotEmpty()) message = got.message
            }
            if (searched.isNotEmpty()) findOptions(searched)
        } catch (e: ApiError) {
            if (openId == pc.id) { message = reason(e); if (e is SignedOut) failed(e) }
        }
    }

    suspend fun dropOptions(group: String) {
        optionDrafts = emptyMap()
        if (group.isNotEmpty()) loadOptions(group)
        if (searched.isNotEmpty()) findOptions(searched)
    }

    /** Presses a button of the PC's settings page (v3.1.5). */
    suspend fun pressOption(key: String) {
        val pc = current ?: return
        try {
            val got = oneByOne.withLock { api(pc).pressOption(key) }
            if (openId != pc.id) return
            got.page?.let { optionPages += it.key to it }
            if (got.message.isNotEmpty()) message = got.message
        } catch (e: ApiError) {
            if (openId == pc.id) { message = reason(e); if (e is SignedOut) failed(e) }
        }
    }

    /** The goals of the total playtime that are behind, and how their picture looks (PC v3.0.7+). */
    val party: Party? get() = details?.optJSONObject("party")?.let(::Party)?.takeIf { it.reached.isNotEmpty() }
    /** A goal of the last two weeks whose picture was not looked at yet. */
    val freshGoal: Reached? get() = party?.fresh(prefs.partySeen[openId] ?: 0)

    fun sawParty() {
        val id = openId ?: return; val goal = party?.newest ?: return
        if (goal.at > (prefs.partySeen[id] ?: 0)) set(prefs.copy(partySeen = prefs.partySeen + (id to goal.at)), sync = false)
    }

    /** The open page gets every change of the details by itself (v3.7.1). */
    var detailsFollow = false

    suspend fun loadDetails() {
        val got = ask { it.details() } ?: return
        val all = got.optJSONObject("rank")
        read = System.currentTimeMillis()
        rank = all?.let(::Rank); paidRank = all?.optJSONObject("paid")?.let(::Rank); knownRank = all?.optJSONObject("known")?.let(::Rank)
        details = got
    }
    /** The PC asks Steam Ladder on a thread of its own, so the answer is in one of the next details. */
    var askingLadder by mutableStateOf(false); private set
    val ladderAsk get() = details?.optJSONObject("rank")?.optJSONObject("ladder_ask")?.let(::LadderAsk)

    /** null on a PC before v3.0.4 */
    val cards get() = details?.optJSONObject("cards")?.let(::Cards)
    /** When the page was opened, in Unix seconds: what came after that stands out. */
    var cardsSince by mutableStateOf(0L); private set
    private var cardsPressed = 0L

    fun actCards(name: String) {
        viewModelScope.launch { if (command(name)) { cardsPressed = System.currentTimeMillis(); loadDetails() } }
    }

    /** While the page is open: the list once if there is none yet, then every 30 seconds, more often right after a tap. */
    suspend fun followCards() {
        cardsSince = System.currentTimeMillis() / 1000
        if (cards?.run { ready && !loaded && !loading && !on } == true && can("cards_load") && command("cards_load", quiet = true)) cardsPressed = System.currentTimeMillis()
        while (true) {
            val soon = cards?.run { loading || stopping } == true || System.currentTimeMillis() - cardsPressed < 10_000
            delay(if (soon) 2_000 else 30_000)
            if (!detailsFollow) loadDetails()
        }
    }

    /** Hidden from the Steam friends? Null = switched off on the PC, or a PC before v3.2.9. */
    val invisible get() = details?.optJSONObject("invisible")?.let(::Invisible)?.takeIf { it.on }

    /** Steam needs a few seconds for a new status, so the details are read twice. */
    fun invisible(show: Boolean) { viewModelScope.launch { if (command(if (show) "inv_show" else "inv_hide")) { loadDetails(); delay(6000); loadDetails() } } }

    /** null on a PC before v3.2.0 */
    val perfect get() = details?.optJSONObject("perfect")?.let(::Perfect)
    var lookingPerfect by mutableStateOf(false); private set

    fun actPerfect(name: String, extra: Map<String, Any>) { viewModelScope.launch { if (command(name, extra)) loadDetails() } }

    /** The PC asks Steam on a thread of its own, so the answer is in one of the next details. */
    fun lookPerfect() {
        if (lookingPerfect) return
        lookingPerfect = true
        viewModelScope.launch {
            try {
                if (command("perfect_look", quiet = true)) for (i in 1..40) {
                    delay(1500)
                    loadDetails()
                    if (perfect?.busy != true) break
                }
            } finally { lookingPerfect = false }
        }
    }

    /** [onlyLoad]: the numbers as they are, without a new reading of the profile (PC v4.0.7). */
    fun askLadder(onlyLoad: Boolean = false) {
        if (askingLadder) return
        askingLadder = true
        viewModelScope.launch {
            try {
                if (command(if (onlyLoad) "ladder_load" else "ladder_ask", quiet = true)) for (i in 1..40) {
                    delay(1500)
                    loadDetails()
                    if (ladderAsk?.busy != true) break
                }
            } finally { askingLadder = false }
        }
    }
    suspend fun ladder(ask: LadderList, offset: Int = 0, limit: Int = 50) = ask { it.ladder(ask, offset, limit) }
    suspend fun review(year: Int) = ask { it.review(year) }
    /** The PC hands the comparison with friends to this phone (v3.2.1). */
    val friendsOn get() = has("friends") && status?.me?.friends == true
    suspend fun friends(ask: FriendAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = ask { it.friends(ask, offset, limit, opened) }
    /** The same for the achievements, with a switch of its own on the PC (v3.2.6). */
    val friendAchOn get() = has("friend_ach") && status?.me?.friendAch == true
    suspend fun friendAch(ask: AchAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false, again: Boolean = false) = ask { it.friendAch(ask, offset, limit, opened, again) }
    /** What several friends can play together, with a switch of its own on the PC (v3.6.7). */
    val nightOn get() = has("night") && status?.me?.night == true
    suspend fun night(ask: NightAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false, roll: Boolean = false, text: Boolean = false) = ask { it.night(ask, offset, limit, opened, roll, text) }
    /** What the games have cost, for the phones the PC allows it (v3.3.0). */
    val paidOn get() = has("paid") && status?.me?.paid == true
    suspend fun paid(ask: PaidAsk, offset: Int = 0, limit: Int = 50) = ask { it.paid(ask, offset, limit) }
    /** The wishlist with its prices, for the phones the PC allows it (v3.3.3). */
    val wishesOn get() = has("wishes") && status?.me?.wishes == true
    suspend fun wishes(ask: WishAsk, offset: Int = 0, limit: Int = 50) = ask { it.wishes(ask, offset, limit) }

    /** The savegame backups, for the phones the PC allows it (v3.3.4). */
    val savesOn get() = has("saves") && status?.me?.saves == true
    suspend fun saves(ask: SaveAsk, offset: Int = 0, limit: Int = 50) = ask { it.saves(ask, offset, limit) }

    /** The screenshots, for the phones the PC allows it (v3.3.8). */
    val shotsOn get() = has("shots") && status?.me?.shots == true
    suspend fun shots(ask: ShotAsk, offset: Int = 0, limit: Int = 50) = ask { it.shots(ask, offset, limit) }
    suspend fun shotsOf(game: String, offset: Int = 0) = ask { it.shotsOf(game, offset) }

    /** Room on full drives, for the phones the PC allows it (v3.4.0). */
    val roomOn get() = has("room") && status?.me?.room == true
    suspend fun room(ask: RoomAsk, offset: Int = 0, limit: Int = 50) = ask { it.room(ask, offset, limit) }

    /** The play diary, for the phones the PC allows it (v3.4.1). */
    val diaryOn get() = has("diary") && status?.me?.diary == true
    suspend fun diary(ask: DiaryAsk, offset: Int = 0, limit: Int = 50) = ask { it.diary(ask, offset, limit) }

    /** The rarest achievements, for the phones the PC allows it (v3.4.3). */
    val trophiesOn get() = has("trophies") && status?.me?.trophies == true
    suspend fun trophies(ask: TrophyAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = ask { it.trophies(ask, offset, limit, opened) }

    /** The pile of shame, for the phones the PC allows it (v3.4.4). */
    val pileOn get() = has("pile") && status?.me?.pile == true
    suspend fun pile(ask: PileAsk, offset: Int = 0, limit: Int = 50) = ask { it.pile(ask, offset, limit) }

    /** Steam's downloads, for the phones the PC allows it (v3.4.6). */
    val downloadsOn get() = has("downloads") && status?.me?.downloads == true
    suspend fun downloads(words: String, offset: Int = 0, limit: Int = 50) = ask { it.downloads(words, offset, limit) }

    /** The games that can no longer be bought, for the phones the PC allows it (v3.4.7). */
    val goneOn get() = has("gone") && status?.me?.gone == true
    suspend fun gone(ask: GoneAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = ask { it.gone(ask, offset, limit, opened) }

    /** The DLCs of the own games, for the phones the PC allows it (v3.4.9). */
    val addonsOn get() = has("addons") && status?.me?.addons == true
    suspend fun addons(ask: AddonAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = ask { it.addons(ask, offset, limit, opened) }

    /** The own notes about the games, for the phones the PC allows it (v3.5.5). */
    val jotterOn get() = has("jotter") && status?.me?.jotter == true
    suspend fun jotter(ask: JotterAsk, offset: Int = 0, limit: Int = 50) = ask { it.jotter(ask, offset, limit) }

    /** The mods from the Steam Workshop, for the phones the PC allows it (v3.5.9). */
    val modsOn get() = has("mods") && status?.me?.mods == true
    suspend fun mods(ask: ModAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = ask { it.mods(ask, offset, limit, opened) }

    /** The games from other shops, for the phones the PC allows it (v3.5.6). */
    val shopsOn get() = has("shops") && status?.me?.shops == true
    suspend fun shops(ask: OtherAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = ask { it.shops(ask, offset, limit, opened) }

    /** The programs that start with the games, for the phones the PC allows it (v3.5.8). */
    val companionsOn get() = has("companions") && status?.me?.companions == true
    suspend fun companions() = ask { it.companions() }

    /** How many people are playing the own games, for the phones the PC allows it (v3.5.2). */
    val playersOn get() = has("players") && status?.me?.players == true
    suspend fun players(ask: PlayersAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = ask { it.players(ask, offset, limit, opened) }

    /** Steam's launch options, only to read, for the phones the PC allows it (v3.5.0). */
    val launchOn get() = has("launch") && status?.me?.launch == true
    suspend fun launch(ask: LaunchAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = ask { it.launch(ask, offset, limit, opened) }

    /** The savegames in the Steam Cloud, for the phones the PC allows it (v3.5.3). */
    val cloudOn get() = has("cloud") && status?.me?.cloud == true
    suspend fun cloud(ask: CloudAsk, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = ask { it.cloud(ask, offset, limit, opened) }

    /** The Steam level and the cheapest way to the next one, for the phones the PC allows it (v3.3.5). */
    val levelOn get() = has("level") && status?.me?.level == true
    suspend fun level(goal: Int, offset: Int = 0, limit: Int = 50, opened: Boolean = false) = ask { it.level(goal, offset, limit, opened) }

    /** Whether Steam still answers the PC as expected, for the phones the PC allows it (v3.3.7). */
    val checkOn get() = has("steamcheck") && status?.me?.check == true
    suspend fun steamCheck() = ask { it.steamCheck() }
    suspend fun game(appid: Int) = ask { it.game(appid) }

    // ---- news of the own games (v3.2.4) ----
    var newsAsk by mutableStateOf(NewsAsk()); private set
    /** null = nothing came yet. */
    var news by mutableStateOf<NewsPage?>(null); private set
    var newsBusy by mutableStateOf(false); private set
    private var newsJob: Job? = null
    /** What [news] answers; null = another filter, its answer is on the way. */
    private var newsShown: NewsAsk? = null

    /** While the PC asks Steam: the numbers again, but never in the way of the next piece. */
    fun followNews() { if (newsJob?.isActive != true) showNews() }

    /** The page comes up: another game or another filter starts anew, otherwise what is there stays until the answer comes. */
    fun showNews(ask: NewsAsk = newsAsk) {
        if (ask != newsAsk || news == null) {
            val typed = ask.copy(words = newsAsk.words) == newsAsk && ask.words != newsAsk.words
            if (ask.appid != newsAsk.appid) news = null
            newsShown = null
            newsAsk = ask
            loadNews(0, NEWS_PAGE, if (typed) 350 else 0)
        } else loadNews(0, (news?.items?.size ?: 0).coerceIn(NEWS_PAGE, 100))
    }

    fun moreNews() { news?.let { if (newsShown == newsAsk && it.items.size < it.total && newsJob?.isActive != true) loadNews(it.items.size) } }

    private fun loadNews(offset: Int, limit: Int = NEWS_PAGE, wait: Long = 0) {
        val wanted = newsAsk
        newsJob?.cancel()
        newsJob = viewModelScope.launch {
            delay(wait)
            newsBusy = true
            try {
                val got = ask { it.news(wanted, offset, limit) } ?: return@launch
                if (wanted != newsAsk) return@launch
                news = if (offset > 0) got.after(news) else if (newsShown == wanted) got.again(news, wanted) else got
                newsShown = wanted
            } finally { if (isActive) newsBusy = false } // else the next one is at work already
        }
    }

    suspend fun newsPost(appid: Int, id: String): NewsText? {
        val pc = current ?: return null
        return try { api(pc).newsPost(appid, id).takeIf { openId == pc.id } } catch (e: ApiError) { sorry(e); null }
    }

    /** The mark shows at once; the PC keeps it, so the window and the other phones see it too. */
    fun readNews(p: NewsPost, on: Boolean = true) {
        news = news?.marked(p.id, on)
        markNews(if (on) "read" else "unread", "appid" to p.appid, "id" to p.id)
    }
    fun readAllNews() { markNews("read", "all" to true) { showNews() } }
    fun starNews(appid: Int, on: Boolean) { news = news?.starred(appid, on); markNews("star", "appid" to appid, "on" to on) }
    fun lookForNews() { markNews("look") { delay(800); showNews() } }

    private fun markNews(what: String, vararg more: Pair<String, Any>, then: suspend () -> Unit = {}) {
        val pc = current ?: return
        viewModelScope.launch { try { api(pc).markNews(what, *more); then() } catch (e: ApiError) { sorry(e) } }
    }

    // ---- missing trading cards (v3.2.7) ----
    /** Steam's pages the PC made; the first of them is not opened before the person said yes. */
    var basket by mutableStateOf<BuyBasket?>(null); private set
    /** how many of them are open already */
    var basketAt by mutableIntStateOf(0); private set
    var basketBusy by mutableStateOf(false); private set
    /** sets whose page was opened: the list takes their ticks away, or a second tap would buy them twice */
    var basketThrough by mutableStateOf<List<String>>(emptyList())
    private var basketJob: Job? = null
    /** How this phone wants to see the list (v4.0.1), "" = as the options of the PC say. */
    var buyGoal by mutableStateOf(""); private set
    var buyOrder by mutableStateOf(""); private set
    private var basketRound = 0
    private val patience = 10 // so many answers in a row may be missing
    val buyOn get() = has("buy")
    /** Everything but looking. */
    val mayBuy get() = status?.me?.role != "read"

    suspend fun buy(words: String = "", offset: Int = 0, limit: Int = 50, key: String = "", opened: Boolean = false) = ask { it.buy(words, offset, limit, key, opened, buyGoal, buyOrder) }

    /** Other numbers or another order: what was put together for the old ones is void. */
    fun viewBuy(goal: String = buyGoal, order: String = buyOrder) { if (goal != buyGoal || order != buyOrder) { dropBasket(); buyGoal = goal; buyOrder = order } }

    suspend fun buyDo(what: String, keys: List<String>? = null): JSONObject? {
        val pc = current ?: return null
        return try { api(pc).buyDo(what, keys, buyGoal, buyOrder).takeIf { openId == pc.id } } catch (e: ApiError) {
            if (e is Refused && e.message == "nothing") message = t("buy_nothing") else if (e is Refused && e.message == "login") message = t("buy_err_login") else sorry(e)
            null
        }
    }

    /** The PC fills the basket with [keys], null = its suggestion. Prices that are too old are asked first. */
    fun fillBasket(keys: List<String>?) {
        dropBasket()
        basketBusy = true
        val round = basketRound
        basketJob = viewModelScope.launch {
            gather(keys)
            if (basketRound == round) basketBusy = false // a newer one may be at work already
        }
    }

    private suspend fun gather(keys: List<String>?) {
        for (round in 1..2) {
            val got = BuyBasket(buyDo("cart", keys) ?: return)
            if (got.ready) { if (got.pages.isEmpty()) message = t("buy_nothing") else basket = got; return }
            if (round == 2 || buyDo("prices", got.missing) == null) return
            var p: BuyList?; var missed = 0
            do {
                delay(if (reach == Reach.Cloudflare) 6000 else 1500)
                p = buy(limit = 1)
                if (p != null) missed = 0 else if (++missed == patience) { message = t("err_offline"); return } // the PC is gone: no waiting without an end
            } while (p == null || p.busy)
            if (p.error.isNotEmpty()) { message = t("buy_err_${p.error}"); return }
        }
    }

    fun dropBasket() { basketJob?.cancel(); basketJob = null; basketRound++; basket = null; basketAt = 0; basketBusy = false }

    /** The next of Steam's pages, for [go] to open; the PC notes that it was opened, so its sets are not suggested again at once. */
    fun openBasket(go: (String) -> Boolean) {
        val b = basket ?: return; val page = b.pages.getOrNull(basketAt) ?: return
        if (!demo) { if (!go(page.url)) return; message = t("buy_opened") } // the demo's sets do not exist at Steam
        basketThrough = basketThrough + b.through(basketAt)
        basketAt++
        if (basketAt == b.pages.size) { basket = null; basketAt = 0 }
        viewModelScope.launch { buyDo("opened", page.keys) }
    }

    suspend fun achievements(appid: Int) = ask { it.achievements(appid) }

    // ---- voice commands (v3.1.1) ----
    /** The PC understands sentences, and this phone may do more than look. */
    val voiceOn get() = has("voice") && can("game_toggle")
    var heard by mutableStateOf<Heard?>(null); private set
    var understanding by mutableStateOf(false); private set
    var voiceHints by mutableStateOf<List<String>>(emptyList()); private set
    private var voiceJob: Job? = null

    suspend fun loadVoiceHints() { if (voiceHints.isEmpty()) ask { it.voiceHints() }?.let { voiceHints = it } }

    /** Asks the PC what the [text] means. Nothing happens on the PC before [obey]. */
    fun understand(text: String) {
        forget()
        if (text.isBlank()) return
        understanding = true
        voiceJob = viewModelScope.launch {
            heard = ask { it.voice(text.trim().short(200), Voice.language(prefs)) }
            understanding = false
            if (heard == null && message == null) message = t("err_offline")
        }
    }

    fun forget() { voiceJob?.cancel(); heard = null; understanding = false }

    fun obey(order: Order) { forget(); act(order.action, order.extra, order.title) }

    // ---- commands ----
    suspend fun command(name: String, extra: Map<String, Any> = emptyMap(), quiet: Boolean = false, title: String = ""): Boolean {
        val pc = current ?: return false
        return try {
            val said = api(pc).action(name, extra)
            if (!quiet) message = listOf(title, said.ifEmpty { t("sent") }).filter { it.isNotEmpty() }.joinToString(": ")
            true
        } catch (e: ApiError) { sorry(e); false }
    }

    private fun sorry(e: ApiError) {
        when (e) {
            is Refused -> message = e.message
            is WrongCode, is WrongCert, is SignedOut -> failed(e)
            else -> message = t("err_offline")
        }
    }

    /** The self-destruct mode while its timer runs: lives here, so turning the phone does not start the timer again. */
    var armed by mutableStateOf<Armed?>(null); private set

    /** v3.0.2: the PC lets no phone start it. The green page lies over the app. */
    var spared by mutableStateOf(false)

    fun arm() {
        val pc = current ?: return
        if (status?.boom?.phone == false) { spared = true; return }
        viewModelScope.launch {
            try { api(pc).arm(SystemClock::elapsedRealtime).let { if (openId == pc.id) armed = it } } catch (e: ApiError) { sorry(e) }
        }
    }

    fun disarm(go: Boolean = false) {
        val key = armed ?: return
        armed = null
        if (go) act("boom_start", mapOf("token" to key.token))
        else viewModelScope.launch { command("boom_cancel", mapOf("token" to key.token), quiet = true) }
    }

    fun act(name: String, extra: Map<String, Any> = emptyMap(), title: String = "") {
        viewModelScope.launch {
            command(name, extra, title = title)
            delay(600) // by then the PC shows it
            refresh()
            if (items.isNotEmpty()) load(0)
        }
    }

    /** Starts or stops one game. [want] says which, so an old picture on the phone never does the opposite. */
    fun toggle(appid: Int, want: String) = act("game_toggle", mapOf("appid" to appid, "want" to want))

    // ---- lists ----
    var list by mutableStateOf(GameList.Playtime); private set
    var filter by mutableStateOf("all"); private set
    var query by mutableStateOf(""); private set
    var total by mutableStateOf(0); private set
    private var items by mutableStateOf<List<Game>>(emptyList())
    private var listJob: Job? = null

    /** The rules of the PC's tables (`>20`, `!demo`, `a | b`, `5..10`) are applied here, a plain word is searched by the PC itself. */
    private val rule get() = ColumnFilter.isRule(query)
    val games get() = if (rule) items.filter { ColumnFilter.matches(query, "${it.name} ${it.appid} ${gameLine(it)}") } else items
    val found get() = if (rule) games.size else total

    private var placed = false // the first list of this PC got its filter

    /** The page with the lists comes up. */
    fun openLists() = show(f = if (placed) filter else startFilter(list))

    private fun startFilter(l: GameList) = status?.startFilter(l) ?: "all"

    fun show(l: GameList = list, f: String = if (l == list) filter else startFilter(l), q: String = if (l == list) query else "") {
        val typed = q != query && l == list
        if (l != list) { items = emptyList(); total = 0 }
        list = l; filter = f; query = q
        placed = status != null
        load(0, if (typed) 350 else 0)
    }

    fun more() { if (!rule && items.size < total && listJob?.isActive != true) load(items.size) }

    private fun load(offset: Int, wait: Long = 0) {
        listJob?.cancel()
        listJob = viewModelScope.launch {
            delay(wait)
            val (n, page) = ask { it.games(list, filter, if (rule) "" else query.trim(), offset, if (rule) 200 else 50) } ?: return@launch
            total = n
            items = (if (offset == 0) page else items + page).distinctBy { it.appid }
        }
    }

    /** The list again as it is now, however far somebody has scrolled (v3.7.1). */
    suspend fun freshList() {
        listJob?.join()
        val asked = Triple(list, filter, query); val limit = if (rule) 200 else items.size.coerceIn(50, 200)
        val (n, page) = ask { it.games(list, filter, if (rule) "" else query.trim(), 0, limit) } ?: return
        if (asked != Triple(list, filter, query) || listJob?.isActive == true) return
        total = n
        items = (page + items.drop(limit)).take(n).distinctBy { it.appid }
    }

    // ---- hidden games (v3.2.2) ----
    /** Only a PC that says so can hide games: an old one that announces nothing cannot. */
    val canHide get() = has("action:game_hide") && can("game_hide")
    suspend fun hidden() = ask { it.hidden() }

    /** Hides a game or shows it again, [appid] null: all of them. True when the PC did it. */
    suspend fun hide(appid: Int?, on: Boolean): Boolean {
        val done = command(if (on) "game_hide" else "game_unhide", if (appid == null) mapOf("all" to true) else mapOf("appid" to appid))
        if (done) { refresh(); if (items.isNotEmpty()) load(0) }
        return done
    }

    // ---- the log as a terminal ----
    private var termJob: Job? = null
    private var termFor: Pair<Int, String>? = null
    /** The log page was opened. [calm]: the phone is set to less movement. */
    fun openLog(calm: Boolean) {
        val other = termFor != prefs.logLines to prefs.logSource // changed in the settings meanwhile
        if (terminal.phase == Term.Failed || terminal.phase == Term.Idle || prefs.termReplay == "always" || other) {
            if (terminal.broken && !other) resumeLog() else reloadLog(calm)
        }
    }

    /** Goes on at the line where the load broke off. */
    fun resumeLog() {
        val pc = current ?: return
        if (!terminal.broken) return
        termJob?.cancel()
        termJob = viewModelScope.launch { terminal.resume(::reason, lines(pc)) }
    }

    fun reloadLog(calm: Boolean) {
        val pc = current ?: return
        termJob?.cancel()
        termFor = prefs.logLines to prefs.logSource
        termJob = viewModelScope.launch {
            terminal.load(prefs.logLines, if (calm) 0 else prefs.termSpeed, { facts(pc, it) }, ::reason, lines(pc))
        }
    }

    private fun lines(pc: Pc) = prefs.logSource.let { src -> LogFetch { n, after, wait -> api(pc).log(n, after, wait, src) } }

    /** As long as the log is open: every new line in the moment the PC writes it. Never ends by itself. */
    suspend fun followLog(calm: Boolean) {
        while (true) {
            val pc = current
            if (pc != null && terminal.phase == Term.Live && prefs.logEvery >= 0) {
                // the mailbox has a daily limit, so there two questions per second at most: enough for 14 hours of looking
                val again = !terminal.live(prefs.logEvery, { if (Api.wayOf(pc) == true) 500 else 250 }, calm, lines(pc))
                if (again) reloadLog(calm)
            } else if (pc != null && terminal.broken) { // looked at again, or still: the line may be back
                resumeLog()
                delay(10_000)
            }
            delay(300)
        }
    }

    /** How the log comes here: the way, what seals it, and where the lines come from. */
    private fun facts(pc: Pc, head: LogPage): List<String> {
        if (pc.demo) return listOf(t("ios_demo_banner"))
        val way = Api.wayOf(pc)
        return listOfNotNull(
            way?.let { t("term_way", Reach.of(pc.host, it).label) },
            way?.let { t("term_sealed", if (it) "AES-256-GCM" else if (pc.encrypted) "TLS" else t("term_unsealed")) },
            if (head.src == "file") t("term_file", String.format(Texts.locale, "%.1f", head.size / 1e6)) else null,
            if (head.src == "file" && head.level == "important") t("term_important") else null,
            if (head.src == "app" && prefs.logSource == "file") t("term_no_file") else null,
        )
    }

    // ---- ping ----
    var pings by mutableStateOf(PingLog()); private set
    /** Since when a round trip is on its way (System.nanoTime), null = none. */
    var pinging by mutableStateOf<Long?>(null); private set
    var pingHistory by mutableStateOf<PingHistory?>(null); private set
    private val unsent = ArrayDeque<JSONObject>() // measurements the PC does not know yet, at most what fits into one call

    /** Sends one round trip after the other and notes how long each took. */
    fun measure() {
        val pc = current ?: return
        if (pinging != null) return
        viewModelScope.launch {
            pings = pings.begin()
            var way: Reach? = null
            for (n in 0 until prefs.pingCount) {
                if (n > 0) delay(200)
                pinging = System.nanoTime()
                val at = System.currentTimeMillis()
                val shot = try {
                    val (ms, far) = api(pc).timedPing()
                    way = if (pc.demo) null else Reach.of(pc.host, far)
                    unsent.addLast(JSONObject().put("t", at).put("ms", ms))
                    PingShot(ms, way)
                } catch (e: RoadError) {
                    PingShot(null, Reach.Cloudflare, e.code)
                } catch (_: ApiError) {
                    PingShot(null)
                }
                if (openId != pc.id) return@launch
                pings = pings.add(shot)
                if (shot.ms == null) break
            }
            if (pings.result != null && has("pings")) share(pc, way)
            if (openId != pc.id) return@launch
            pinging = null
            loadPings()
        }
    }

    /** Brings the measurements to the PC and lets it measure the other direction: every mark goes straight back. */
    private suspend fun share(pc: Pc, way: Reach?) {
        if (prefs.pingId.isEmpty()) set(prefs.copy(pingId = (1..8).map { ('a'..'z').random() }.joinToString("")), sync = false)
        while (unsent.size > 20) unsent.removeFirst()
        fun me() = JSONObject().put("phone", prefs.pingId).put("name", ThisPhone.name).put("way", way?.api.orEmpty())
        val rounds = if (prefs.pingBoth) prefs.pingCount else 0
        val times = ArrayList<Double>()
        try {
            var got = api(pc).sendPings(me().put("shots", JSONArray(unsent)).put("next", rounds > 0))
            if (openId != pc.id) return
            unsent.clear()
            for (n in 1..rounds) {
                val mark = got.opt("mark") as? String ?: break
                pinging = System.nanoTime()
                got = api(pc).sendPings(me().put("mark", mark).put("next", n < rounds))
                if (openId != pc.id) return
                (got.opt("ms") as? Number)?.let { times += it.toDouble() }
            }
        } catch (_: ApiError) { } // the phone's own number is there; what the PC missed goes along next time
        if (times.isNotEmpty()) pings = pings.copy(down = times.average())
    }

    suspend fun loadPings() {
        if (!has("pings")) return
        val period = prefs.pingPeriod
        ask { it.pings(PingHistory.since(period, System.currentTimeMillis())) }?.let { if (prefs.pingPeriod == period) pingHistory = it }
    }

    // ---- internet and addresses (v2.8.5) ----
    /** What the PC says about it, null = not loaded. */
    var netBook by mutableStateOf<NetBook?>(null); private set
    var addresses by mutableStateOf<List<Address>?>(null); private set
    var publicAddress by mutableStateOf<PublicAddress?>(null); private set
    private var told: Pair<List<Address>, Long>? = null // what the open PC was told last, and when (System.nanoTime)
    private var telling = false

    suspend fun loadNet(limit: Int = 100) { if (has("net")) ask { it.net(limit) }?.let { netBook = it } }

    /** Looks at this phone's own addresses, and at the public one when that is allowed. */
    suspend fun lookAtAddresses() {
        if (demo) { addresses = Demo.addresses; publicAddress = if (prefs.netIpAsk) Demo.public else null; return } // leaves the internet alone
        val mine = Addresses.mine()
        if (mine != addresses) publicAddress = null // another network, so the old one is wrong
        addresses = mine
        publicAddress = if (prefs.netIpAsk) Addresses.public() ?: publicAddress else null
    }

    /** Tells the PC which addresses this phone has: when they changed, else every quarter of an hour, or [now]. */
    suspend fun tellAddresses(now: Boolean = false) {
        while (telling) { if (!now) return; delay(200) } // a wish of the user waits for the one on its way, the clock comes back by itself
        val pc = current ?: return
        if (!has("net") || !pc.own || pc.demo || !prefs.netIpShare && !now) return
        telling = true
        try {
            val mine = if (prefs.netIpShare) Addresses.mine() else emptyList(); val before = told
            if (!now && before != null && before.first == mine && System.nanoTime() - before.second < 900_000_000_000) return
            if (prefs.netIpShare && (!now || addresses == null)) lookAtAddresses()
            told = mine to System.nanoTime() // when it does not arrive, the next time is soon enough
            ask { it.sendAddresses(if (prefs.netIpShare) Addresses.letter(mine, publicAddress) else Addresses.letter(emptyList(), null)) }
        } finally { telling = false }
    }

    // ---- messenger ----
    /** The letters and keys for the open PC; the service that waits for news uses the same ones. */
    var chat by mutableStateOf<ChatClient?>(null); private set
    /** The PC offers it, and knows this phone by its own key. */
    val chatOn get() = has("chat") && current?.own == true
    /** The messenger is on the screen: look for letters often. */
    var chatting by mutableStateOf(false)
    var chatError by mutableStateOf(""); private set
    /** What was typed and not sent, only in memory. */
    val drafts = HashMap<String, String>()
    /** A chat from a notification, until the pages have opened it; empty = the list of chats. */
    var wantedChat by mutableStateOf<String?>(null)

    fun openChat(pc: String, id: String) {
        viewModelScope.launch {
            snapshotFlow { loaded }.first { it }
            if (pcs.none { it.id == pc }) return@launch
            if (openId != pc) open(pc)
            wantedChat = id
        }
    }

    /** A tap on a widget: its PC and the page it shows, null = the first page of the PC. */
    fun goTo(pc: String, page: Page?) {
        viewModelScope.launch {
            snapshotFlow { loaded }.first { it }
            if (pcs.none { it.id == pc }) return@launch
            if (openId != pc) open(pc)
            jump = page
        }
    }

    /** Changes something in the messenger, then the letters go out. */
    fun talk(work: (ChatClient) -> Unit) {
        val c = chat ?: return
        viewModelScope.launch {
            try { withContext(disk) { work(c) } } catch (e: IOException) { message = e.message } // no room left on the phone
            syncChat()
        }
    }

    /** This phone goes its own way again, with what was set here before it took part by itself. */
    fun undoSync() {
        val c = chat ?: return
        val was = c.now.sync.was.orEmpty()
        viewModelScope.launch {
            try { withContext(disk) { c.stopSync() } } catch (e: IOException) { message = e.message }
            set(was.entries.fold(prefs) { p, (name, text) -> p.with(name, text) ?: p })
            syncChat()
        }
    }

    suspend fun syncChat() {
        val pc = current ?: return; val c = chat ?: return
        if (!chatOn) return
        try {
            val news = withContext(Dispatchers.IO) { c.sync(api(pc).post) }
            if (openId != pc.id) return
            chatError = ""
            val was = prefs.shared()
            val (took, stored) = withContext(disk) { (store.follow(pc.id) != null) to store.prefs() }
            val before = prefs
            prefs = prefs.sharing(stored, prefs.shared().filter { (name, text) -> was[name] != text }.keys) // not what the user has touched meanwhile
            if (prefs.road != before.road) Api.forgetWays()
            if (took) { Api.use(prefs); withContext(disk) { phone.sync() } }
            Letter.of(c.now, news.filter { News.looking != "${pc.id}|${it.chat}" }, if (prefs.chatNote == "off") "off" else "name").lastOrNull()?.let { message = it.text }
        } catch (e: Refused) {
            if (openId == pc.id) chatError = e.message.orEmpty()
        } catch (_: IOException) { } // the letters wait; the banner says why the PC does not answer
    }

    /** The fuse of a message has burnt down. */
    fun burn(c: ChatClient) { viewModelScope.launch { try { withContext(disk) { c.tidy() } } catch (_: IOException) { } } }

    /** This chat lies open in front of the user, or null when it is put away. */
    fun look(id: String?) {
        val pc = openId ?: return
        News.looking = if (id == null) "" else "$pc|$id"
        if (id != null) phone.readChat(pc, id)
    }

    // ---- messages ----
    suspend fun loadPush() { ask { it.push() }?.let { push = it } }

    /** The same news must not arrive twice, and the phone must never be left without any by accident. */
    suspend fun pushAction(name: String) {
        command(name)
        loadPush()
        val pc = current ?: return
        if (name == "push_on" && pc.notify && push?.enabled == true) { edit { it.copy(notify = false) }; message = t("push_twice") }
        if (name == "push_off" && !pc.notify && push?.enabled == false) { edit { it.copy(notify = true) }; message = t("push_own_on") }
    }

    /** The PC sends a test the way all news go; without the open line this app fetches it itself. */
    suspend fun testNotify() {
        val alone = !phone.lineRuns
        if (alone) phone.check() // so that the test is not taken for old news
        command("notify_test")
        if (alone) phone.check()
    }

    // ---- Steam sign-in handed to this phone ----
    suspend fun steamLogin(): LoginInfo? = ask { it.steamLogin() }

    // ---- pairing ----
    var pairing by mutableStateOf(false); private set
    var pairError by mutableStateOf("")
    /** What the camera read, until the pairing page takes it. */
    var scanned by mutableStateOf<String?>(null)
    /** The user typed an address: this certificate has to be compared with the PC's screen first. */
    var compare by mutableStateOf<PairTarget?>(null)

    /** The invitation tried last and the key made for it: when the answer gets lost, the same phone asks again and not a second one. */
    private var asked: Pair<RelayWay, String>? = null

    /** Through the mailbox, from anywhere (v2.7.2). The PC never hears of the shared code, and this phone never learns it. */
    private suspend fun join(invite: RelayWay): Pc {
        val known = pcs.firstOrNull { it.relay?.url == invite.url && !it.gone }
        val key = asked?.takeIf { it.first == invite }?.second ?: known?.key?.ifEmpty { null } ?: random(32).b64()
        asked = invite to key
        val j = Api.join(invite, key); val at = j.obj("pc"); val fp = at.text("fp"); val id = j.obj("phone").text("id")
        if (id.isEmpty() || fp.isEmpty()) throw Refused(200, "")
        val old = known ?: pcs.firstOrNull { it.fp == fp }
        val name = at.text("name").ifEmpty { old?.name ?: "PC" }
        return (old ?: Pc(random(16).hex(), "")).copy(
            host = at.text("host").ifEmpty { old?.host.orEmpty() }, port = at.optInt("port", Pairing.PORT), name = name, fp = fp,
            token = old?.token.orEmpty(), secret = old?.secret.orEmpty(), key = key, phone = id, gone = false,
            relay = RelayWay.of(at.obj("relay")), road = at.text("road"),
        )
    }

    private suspend fun keep(pc: Pc) {
        change { l -> l.filter { it.id != pc.id } + pc }
        withContext(disk) { store.save(pc.id, null); phone.sync() }
        oldApp = false
        open(pc.id)
    }

    suspend fun pair(wanted: PairTarget?): Boolean {
        if (wanted == null) { pairError = t("err_link"); return false }
        if (pairing) return false // a second tap in the same moment: one try is enough
        pairing = true; pairError = ""; compare = null
        try {
            var target: PairTarget = wanted
            if (target.invite != null) {
                keep(join(target.invite))
                asked = null
                if (prefs.road == "home") set(prefs.copy(road = "auto")) // "only directly" would lock out the way it just came in
                return true
            }
            if (target.fp.isEmpty() && target.https != false) {
                try {
                    val seen = Api.probe(target.host, target.port)
                    if (seen.isNotEmpty()) { compare = target.copy(fp = seen, https = true); return false }
                } catch (e: ApiError) {
                    if (target.https == true) throw e // a typed address may be an older PC program without encryption
                }
                target = target.copy(https = false)
            }
            val api = Api(target.pc())
            val p = api.ping()
            val s = api.status() // proves the code
            val secret = target.secret.ifEmpty { if (target.fp.isEmpty()) "" else try { api.pairingSecret() } catch (_: ApiError) { "" } }
            val old = pcs.firstOrNull { it.host == target.host && it.port == target.port }
            val pc = (old ?: Pc(random(16).hex(), target.host, target.port)).copy(
                token = target.token, name = s.host.ifEmpty { p.name.ifEmpty { target.host } }, app = p.app, os = s.os, version = p.version, fp = target.fp, secret = secret,
                phone = "", key = if (old == null || old.gone) "" else old.key, gone = false, relay = null, road = "", // the same phone again, or after a sign-off a new one
            )
            keep(pc)
            return true
        } catch (e: ApiError) {
            pairError = when (e) {
                is Refused -> if (wanted.invite != null && e.code == 410) t("err_invite") else t("err_server", e.message)
                is RoadError -> t(when (e.code) { "gone", "key", "out" -> "err_invite"; "limit" -> "road_limit"; "offline", "silent" -> "road_offline"; else -> "err_offline" })
                is WrongCode -> t("err_auth"); is Locked -> t("err_locked"); is TooNew -> t("err_api"); is WrongCert -> t("err_cert")
                else -> t(if (phone.vpn && Reach.of(wanted.host, false) == Reach.Home) "err_vpn" else "err_offline")
            }
            return false
        } finally {
            pairing = false
        }
    }

    companion object {
        /** Why the PC did not answer, in the user's words. */
        fun reason(e: Exception): String = when (e) {
            is Refused -> e.message.orEmpty() // e.g. switched off on the road
            is SignedOut -> t("fleet_out_title")
            is WrongCode -> t("err_auth"); is Locked -> t("err_locked"); is TooNew -> t("err_api"); is WrongCert -> t("conn_cert")
            is RoadError -> road(e.code)
            else -> t("offline_banner")
        }
        fun road(code: String) = t(when (code) { "offline", "silent" -> "road_offline"; "key", "limit", "gone" -> "road_$code"; else -> "offline_banner" })
    }

    // Stays at the very end: a quick phone runs this at once, and everything it touches must exist by then.
    init {
        viewModelScope.launch {
            withContext(disk) { Triple(store.pcs(), store.prefs(), store.cameFromOldApp) }.let { (list, p, old) -> pcs = list; prefs = p; Pictures.on = p.covers; oldApp = old }
            Api.use(prefs)
            loaded = true
            startPc?.let { open(it) }
            if (pcs.isNotEmpty()) withContext(disk) { store.demo(demo); phone.sync() }
        }
    }
}
