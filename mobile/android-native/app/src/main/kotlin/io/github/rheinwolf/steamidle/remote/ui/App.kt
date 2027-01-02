@file:OptIn(ExperimentalMaterial3ExpressiveApi::class, ExperimentalMaterial3Api::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.activity.compose.BackHandler
import androidx.annotation.DrawableRes
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.text.TextAutoSize
import androidx.compose.material3.Badge
import androidx.compose.material3.BadgedBox
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.ExtendedFloatingActionButton
import androidx.compose.material3.FilledTonalIconButton
import androidx.compose.material3.IconButton
import androidx.compose.material3.IconButtonDefaults
import androidx.compose.material3.LocalTextStyle
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.MediumFlexibleTopAppBar
import androidx.compose.material3.Scaffold
import androidx.compose.material3.ShortNavigationBar
import androidx.compose.material3.ShortNavigationBarItem
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.material3.TopAppBarDefaults
import androidx.compose.material3.TopAppBarScrollBehavior
import androidx.compose.material3.pulltorefresh.PullToRefreshBox
import androidx.compose.material3.pulltorefresh.PullToRefreshDefaults
import androidx.compose.material3.pulltorefresh.rememberPullToRefreshState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.snapshotFlow
import androidx.compose.runtime.saveable.rememberSaveableStateHolder
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.input.nestedscroll.nestedScroll
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.Conn
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.AchPerson
import io.github.rheinwolf.steamidle.remote.core.FriendRow
import io.github.rheinwolf.steamidle.remote.core.NewsPost
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.Sheet
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.watch.mayUseHome
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.launch
import kotlinx.coroutines.withTimeoutOrNull

sealed interface Page {
    // the four tabs of a PC
    data object Home : Page
    data object Lists : Page
    data object Log : Page
    data object PcSettings : Page

    data object Playtime : Page
    data object Achievements : Page
    data object Free : Page
    data object Library : Page
    data object Rank : Page
    data object Ladder : Page
    data object Party : Page
    data class Review(val first: Sheet = Sheet.Cover) : Page
    data object Friends : Page
    data class OneFriend(val who: FriendRow) : Page
    data object FriendAch : Page
    data object Paid : Page
    data object Wishes : Page
    data object Saves : Page
    data object Shots : Page
    data class ShotsOf(val game: String, val name: String) : Page
    data object Room : Page
    data object Diary : Page
    data object Trophies : Page
    data object Pile : Page
    data object Downloads : Page
    data object Gone : Page
    data object Addons : Page
    data object Launch : Page
    data object Night : Page
    data object Players : Page
    data object Cloud : Page
    data object Jotter : Page
    data object Shops : Page
    data object Companions : Page
    data object Mods : Page
    data object Level : Page
    data object SteamCheck : Page
    data class OneFriendAch(val who: AchPerson) : Page
    /** One game beside the friend [with], "" = the one with the most. */
    data class GameAch(val appid: Int, val name: String, val with: String = "") : Page
    /** News of the own games, [appid] > 0: of one game. */
    data class News(val appid: Int = 0, val name: String = "") : Page
    data class Post(val post: NewsPost) : Page
    data object Tripwire : Page
    data object Events : Page
    data object Cards : Page
    data object Perfect : Page
    data object Buy : Page
    /** the cards of one set */
    data class BuyOne(val key: String, val name: String) : Page
    data object Pings : Page
    data object Internet : Page
    data object Fleet : Page
    data object Options : Page
    data object Voice : Page
    data object Hidden : Page
    data class OptionGroup(val key: String, val title: String) : Page
    data class GameInfo(val appid: Int, val name: String) : Page
    data object Chats : Page
    data class Talk(val id: String) : Page
    data object ChatSettings : Page
    /** the same settings on all devices */
    data object Same : Page
    data object ChatSafe : Page

    // the app itself
    data object Pcs : Page
    data object Settings : Page
    data object ChangeLog : Page
    data object Pair : Page
    data object Scan : Page
}

private class Tab(val page: Page, val title: String, @param:DrawableRes val icon: Int, @param:DrawableRes val chosen: Int)

private val tabs = listOf(
    Tab(Page.Home, "tab_home", R.drawable.ic_dashboard_line, R.drawable.ic_dashboard),
    Tab(Page.Lists, "tab_lists", R.drawable.ic_view_list_line, R.drawable.ic_view_list),
    Tab(Page.Log, "tab_log", R.drawable.ic_terminal_line, R.drawable.ic_terminal),
    Tab(Page.PcSettings, "tab_settings", R.drawable.ic_tune_line, R.drawable.ic_tune),
)
private val alone = setOf(Page.Pcs, Page.Settings, Page.Same, Page.ChangeLog, Page.Pair, Page.Scan) // no tabs of a PC below
private val fresh = setOf(Page.Home, Page.Playtime, Page.Achievements, Page.Free, Page.Library, Page.Rank, Page.Ladder, Page.Party, Page.Tripwire, Page.Events, Page.Cards, Page.Perfect) // pull down for new numbers

@Composable
fun App(m: AppModel, start: Page = Page.Home) {
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(m.loaded) {
        if (m.loaded) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            m.resume()
            val pulse = Pulse()
            while (true) { pulse.next { m.refresh() }; pulse.rest(m.prefs.refreshSeconds * 1000L) }
        }
    }
    LaunchedEffect(m.openId, m.chatOn, m.chat) {
        if (m.chatOn && m.chat != null) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            while (true) { m.syncChat(); withTimeoutOrNull(30_000) { delay(if (m.reach == Reach.Cloudflare && !m.detailsFollow) 8000 else 3000); snapshotFlow { m.chatting }.first { it } } }
        }
    }
    val notes = remember { SnackbarHostState() }
    LaunchedEffect(m.message) { m.message?.let { m.message = null; notes.showSnackbar(it) } }
    Surface(Modifier.fillMaxSize(), color = MaterialTheme.colorScheme.surface) { if (m.loaded) key(m.openId) { Pages(m, if (m.openId == null && start !in alone) Page.Pcs else start, notes) } }
    m.board?.let { r -> NetBoard(r, { m.markRead(r) }, m::closeBoard) }
    m.armed?.let { BoomAlarm(m, it) }
    if (m.spared) BoomSpared { m.spared = false }
    val scope = rememberCoroutineScope()
    AskForNotifications(m.pcs.any { it.notify }) { scope.launch { m.resume() } }
}

@Composable
private fun Pages(m: AppModel, start: Page, notes: SnackbarHostState) {
    val stack = remember { mutableStateListOf(start) }
    val page = stack.last()
    val open: (Page) -> Unit = { stack.add(it) }
    val back: () -> Unit = { if (stack.size > 1) stack.removeAt(stack.lastIndex) }
    val away = if (m.openId == null) null else if (stack.size == 1 && page != Page.Home) ({ stack[0] = Page.Home }) else m.backTo
    BackHandler(stack.size > 1 || away != null) { if (stack.size > 1) back() else away?.invoke() }
    LaunchedEffect(m.jump) { m.jump?.let { m.jump = null; if (page != it) open(it) } }
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(page) {
        if (page in fresh) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            val pulse = Pulse()
            while (true) {
                val young = 20_000 - (System.currentTimeMillis() - m.read)
                if (pulse.follows || young <= 0) { pulse.next { m.loadDetails() }; m.detailsFollow = pulse.follows; pulse.rest(60_000) } else delay(young)
            }
        }
    }
    LaunchedEffect(m.wantedChat) { // from a notification
        val id = m.wantedChat ?: return@LaunchedEffect
        m.wantedChat = null
        stack.clear(); stack += Page.Home; stack += Page.Chats
        if (id.isNotEmpty()) stack += Page.Talk(id)
    }
    LaunchedEffect(page) { m.chatting = page == Page.Chats || page is Page.Talk }
    val own = page is Page.GameInfo || page is Page.Talk // brings its own bar
    val kept = rememberSaveableStateHolder() // a list stays where it was while another page lies on top

    key(page) {
        val scroll = TopAppBarDefaults.exitUntilCollapsedScrollBehavior()
        Scaffold(
            Modifier.nestedScroll(scroll.nestedScrollConnection),
            topBar = { if (!own) TopBar(m, page, scroll, if (stack.size > 1) back else if (page == Page.Home && m.prefs.overview) m::close else null, open) },
            snackbarHost = { SnackbarHost(notes) },
            floatingActionButton = {
                if (page == Page.Pcs) ExtendedFloatingActionButton(onClick = { open(Page.Pair) }) {
                    // the version with text = and icon = hides the text from screen readers
                    Sym(R.drawable.ic_add); Spacer(Modifier.width(12.dp)); Text(t("add_pc"))
                }
            },
            bottomBar = {
                if (page !in alone && page !is Page.Talk) ShortNavigationBar {
                    tabs.forEach { tab ->
                        val on = tab.page == stack.first()
                        ShortNavigationBarItem(on, { stack.clear(); stack.add(tab.page) }, { Sym(if (on) tab.chosen else tab.icon) }, {
                            // As Android's own bars do: past 1.2 the names of the tabs stop growing, so that all four stay whole and equal.
                            val own = LocalTextStyle.current; val grown = LocalDensity.current.fontScale
                            OneLine(t(tab.title), own.copy(fontSize = own.fontSize * (1.2f / grown).coerceAtMost(1f), letterSpacing = 0.sp))
                        })
                    }
                }
            },
        ) { inner ->
            Column(Modifier.fillMaxSize().padding(top = if (own) 0.dp else inner.calculateTopPadding()), horizontalAlignment = Alignment.CenterHorizontally) {
                if (page !in alone && !own) Banner(m)
                val pad = PaddingValues(top = 4.dp, bottom = inner.calculateBottomPadding() + if (page == Page.Pcs) 96.dp else 16.dp)
                Refreshing(m, page in fresh, Modifier.widthIn(max = 840.dp).weight(1f)) {
                    kept.SaveableStateProvider("${stack.size} $page") {
                        if (m.conn == Conn.Out && page !in alone && page != Page.PcSettings) SignedOutPage(m, pad) { open(Page.Pair) }
                        else when (page) {
                            Page.Home -> HomePage(m, pad, open)
                            Page.Lists -> ListsPage(m, pad, open)
                            Page.Log -> LogPage(m, pad)
                            Page.PcSettings -> PcSettingsPage(m, pad, open)
                            Page.Playtime -> PlaytimePage(m, pad, open)
                            Page.Achievements -> AchievementsPage(m, pad, open)
                            Page.Free -> FreePage(m, pad)
                            Page.Library -> LibraryPage(m, pad, open)
                            Page.Rank -> RankPage(m, pad, open)
                            Page.Ladder -> LadderScreen(m, pad)
                            Page.Party -> PartyPage(m, pad)
                            is Page.Review -> ReviewPage(m, pad, page.first)
                            Page.Friends -> FriendsPage(m, pad, open)
                            is Page.OneFriend -> OneFriendPage(m, page.who, pad, open)
                            Page.FriendAch -> FriendAchPage(m, pad, open)
                            Page.Paid -> PaidPricesPage(m, pad, open)
                            Page.Wishes -> WishesPage(m, pad)
                            Page.Saves -> SavesPage(m, pad)
                            Page.Shots -> ShotsPage(m, pad, open)
                            is Page.ShotsOf -> ShotsOfPage(m, page.game, pad)
                            Page.Room -> RoomScreen(m, pad)
                            Page.Diary -> DiaryScreen(m, pad)
                            Page.Trophies -> TrophyScreen(m, pad)
                            Page.Pile -> PileScreen(m, pad)
                            Page.Downloads -> DownloadsScreen(m, pad)
                            Page.Gone -> GoneScreen(m, pad)
                            Page.Addons -> AddonScreen(m, pad)
                            Page.Launch -> LaunchScreen(m, pad)
                            Page.Night -> NightScreen(m, pad, open)
                            Page.Players -> PlayersScreen(m, pad)
                            Page.Cloud -> CloudScreen(m, pad)
                            Page.Jotter -> JotterScreen(m, pad)
                            Page.Shops -> OtherShopsScreen(m, pad)
                            Page.Companions -> CompanionsScreen(m, pad)
                            Page.Mods -> ModsScreen(m, pad)
                            Page.Level -> LevelScreen(m, pad, open)
                            Page.SteamCheck -> SteamCheckPage(m, pad)
                            is Page.OneFriendAch -> OneFriendAchPage(m, page.who, pad, open)
                            is Page.GameAch -> GameAchPage(m, page, pad)
                            is Page.News -> NewsPage(m, page, pad, open)
                            is Page.Post -> PostPage(m, page.post, pad)
                            Page.Tripwire -> TripwirePage(m, pad)
                            Page.Events -> EventsPage(m, pad)
                            Page.Cards -> CardsPage(m, pad, open)
                            Page.Buy -> BuyPage(m, pad, open)
                            is Page.BuyOne -> BuyOnePage(m, page.key, pad, open)
                            Page.Perfect -> PerfectPage(m, pad, open)
                            Page.Pings -> PingPage(m, pad)
                            Page.Internet -> InternetPage(m, pad)
                            Page.Fleet -> FleetPage(m, pad)
                            Page.Options -> OptionMenuPage(m, pad, open)
                            Page.Voice -> VoicePage(m, pad, open)
                            Page.Hidden -> HiddenPage(m, pad, open)
                            is Page.OptionGroup -> OptionGroupPage(m, page.key, pad)
                            Page.Chats -> ChatsPage(m, pad, open)
                            is Page.Talk -> TalkPage(m, page.id, back) { Banner(m) }
                            Page.ChatSettings -> ChatSettingsPage(m, pad, open)
                            Page.ChatSafe -> ChatSafePage(pad)
                            Page.Same -> SamePage(m, pad)
                            is Page.GameInfo -> GameInfoPage(m, page, pad, back, open)
                            Page.Pcs -> PcsPage(m, pad)
                            Page.Settings -> SettingsPage(m, pad, open)
                            Page.ChangeLog -> ChangeLogPage(m, pad)
                            Page.Pair -> PairPage(m, pad, { open(Page.Scan) }) { stack.clear(); stack.add(if (m.openId == null) Page.Pcs else Page.Home) }
                            Page.Scan -> ScanPage { m.scanned = it; back() }
                        }
                    }
                }
            }
        }
    }
}

/** Pull down for new numbers, with Google's morphing shapes. */
@Composable
private fun Refreshing(m: AppModel, on: Boolean, modifier: Modifier, content: @Composable () -> Unit) {
    if (!on) return Box(modifier.fillMaxWidth()) { content() }
    var busy by remember { mutableStateOf(false) }
    val scope = rememberCoroutineScope(); val state = rememberPullToRefreshState()
    PullToRefreshBox(
        busy, { scope.launch { busy = true; m.refresh(); m.loadDetails(); busy = false } }, modifier.fillMaxWidth(), state,
        indicator = { PullToRefreshDefaults.LoadingIndicator(state, busy, Modifier.align(Alignment.TopCenter)) },
    ) { content() }
}

/** Stays as long as the demo is open. */
@Composable
fun DemoBanner(modifier: Modifier = Modifier) = Surface(modifier.padding(vertical = 4.dp), CircleShape, MaterialTheme.colorScheme.tertiaryContainer) {
    Text(t("ios_demo_banner"), Modifier.padding(horizontal = 14.dp, vertical = 6.dp), style = MaterialTheme.typography.labelLarge)
}

/** Says why the PC does not answer, and what helps. */
@Composable
private fun Banner(m: AppModel) {
    if (m.demo) return DemoBanner()
    val text = when (m.conn) {
        Conn.Offline -> AppModel.road(m.roadError)
        Conn.Auth -> t("err_auth"); Conn.Locked -> t("err_locked"); Conn.TooNew -> t("err_api"); Conn.Cert -> t("conn_cert")
        else -> return
    }
    val c = MaterialTheme.colorScheme
    Column(Modifier.padding(horizontal = 16.dp, vertical = 6.dp), Arrangement.spacedBy(8.dp)) {
        if (m.conn == Conn.Offline && !LocalContext.current.mayUseHome) HomeNetworkCard()
        else Surface(Modifier.fillMaxWidth().semantics { liveRegion = LiveRegionMode.Polite }, MaterialTheme.shapes.large, c.errorContainer) {
            Row(Modifier.padding(14.dp), Arrangement.spacedBy(12.dp), Alignment.CenterVertically) { Sym(R.drawable.ic_warning); Text(text) }
        }
    }
}

@Composable
private fun TopBar(m: AppModel, page: Page, scroll: TopAppBarScrollBehavior, back: (() -> Unit)?, open: (Page) -> Unit) {
    val st = m.status; val home = page == Page.Home
    val title: @Composable () -> Unit = {
        Text(
            when (page) {
                Page.Home -> m.current?.name ?: "…"
                Page.Lists -> t("tab_lists"); Page.Log -> t("tab_log"); Page.PcSettings -> t("tab_settings")
                Page.Playtime -> t("sec_playtime"); Page.Achievements -> t("sec_achievements"); Page.Free -> t("sec_free"); Page.Library -> t("sec_library")
                Page.Rank -> t("d_hours"); Page.Ladder -> t("d_ladder_all"); Page.Party -> t("pty_window"); Page.Friends -> t("fc_title"); is Page.OneFriend -> page.who.name; Page.FriendAch -> t("fa_title"); Page.Night -> t("ng_title"); Page.Paid -> t("pay_title"); Page.Wishes -> t("wp_title"); Page.Saves -> t("sv_title"); Page.Shots -> t("sh_title"); is Page.ShotsOf -> page.name; Page.Room -> t("rm_title"); Page.Diary -> t("dy_title"); Page.Trophies -> t("tr_title"); Page.Pile -> t("pl_title"); Page.Downloads -> t("dn_title"); Page.Gone -> t("go_title"); Page.Addons -> t("ad_title"); Page.Launch -> t("ln_title"); Page.Players -> t("pn_title"); Page.Cloud -> t("cf_title"); Page.Jotter -> t("jo_title"); Page.Shops -> t("os_title"); Page.Companions -> t("cp_title"); Page.Mods -> t("mo_title"); Page.Level -> t("sl_title"); Page.SteamCheck -> t("ck_title"); is Page.OneFriendAch -> page.who.name; is Page.GameAch -> page.name; Page.Tripwire -> t("d_tripwire"); Page.Events -> t("d_events"); Page.Cards -> t("cards_open"); Page.Buy -> t("buy_title"); is Page.BuyOne -> page.name; Page.Perfect -> t("pf_title"); Page.Pings -> t("ping_title"); Page.Internet -> t("net_group"); Page.Fleet -> t("fleet_title")
                Page.Options -> t("pcset_title"); Page.Voice -> t("vo_title"); Page.Hidden -> t("hide_title"); is Page.OptionGroup -> page.title
                Page.Pcs -> t("pcs_title"); Page.Settings -> t("settings_title"); Page.ChangeLog -> t("cl_title"); Page.Pair -> t("pair_title"); Page.Scan -> t("pair_scan")
                Page.Chats, Page.ChatSettings -> t("ch_title"); Page.ChatSafe -> t("ch_safe"); Page.Same -> t("ch_sync")
                is Page.Review -> t("rv_button"); is Page.News -> page.name.ifEmpty { t("nw_title") }; is Page.Post -> page.post.game; is Page.GameInfo -> page.name; is Page.Talk -> ""
            },
            // a long title gets smaller before it is cut off
            autoSize = LocalTextStyle.current.fontSize.let { TextAutoSize.StepBased(it * 0.6f, it, 1.sp) }, maxLines = 1, overflow = TextOverflow.Ellipsis,
        )
    }
    val arrow: @Composable () -> Unit = {
        if (back != null) FilledTonalIconButton(back, modifier = Modifier.padding(horizontal = 8.dp), shapes = IconButtonDefaults.shapes()) { Sym(R.drawable.ic_arrow_back, label = t("back")) }
    }
    val actions: @Composable () -> Unit = {
        if (home && m.voiceOn && m.prefs.voiceButton) IconButton({ open(Page.Voice) }, shapes = IconButtonDefaults.shapes()) { Sym(R.drawable.ic_mic, label = t("vo_title")) }
        if (home && m.chatOn) IconButton({ open(Page.Chats) }, shapes = IconButtonDefaults.shapes()) {
            val unread = m.chat?.state?.collectAsState()?.value?.unread ?: 0
            BadgedBox({ if (unread > 0) Badge { Text("$unread") } }) { Sym(R.drawable.ic_chat, label = t("ch_title")) }
        }
        if (page == Page.Chats) IconButton({ open(Page.ChatSettings) }, shapes = IconButtonDefaults.shapes()) { Sym(R.drawable.ic_tune, label = t("tab_settings")) }
        if (home || page == Page.Pcs || page == Page.PcSettings) IconButton({ open(Page.Settings) }, shapes = IconButtonDefaults.shapes()) { UpdateDot(m) { Sym(R.drawable.ic_settings, label = t("settings_title")) } }
        if (page == Page.ChangeLog) ChangeLogMenu(m)
    }
    if (page == Page.Log || page == Page.Scan || page is Page.Review) TopAppBar(title, navigationIcon = arrow) // these pages need the height
    else MediumFlexibleTopAppBar(
        title, navigationIcon = arrow, actions = { actions() }, scrollBehavior = scroll,
        subtitle = if (!home || st == null) null else ({
            Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                Box(Modifier.size(10.dp).background(if (m.online) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.error, CircleShape))
                Text(listOfNotNull(t("d_rate", st.playtime.active), m.reach?.label).joinToString(" · "), maxLines = 1, overflow = TextOverflow.Ellipsis)
            }
        }),
    )
}
