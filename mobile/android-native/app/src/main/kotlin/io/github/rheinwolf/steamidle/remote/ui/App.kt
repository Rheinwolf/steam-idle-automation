@file:OptIn(ExperimentalMaterial3ExpressiveApi::class, ExperimentalMaterial3Api::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.activity.compose.BackHandler
import androidx.annotation.DrawableRes
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.FilledTonalIconButton
import androidx.compose.material3.IconButtonDefaults
import androidx.compose.material3.MediumFlexibleTopAppBar
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.ShortNavigationBar
import androidx.compose.material3.ShortNavigationBarItem
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBarDefaults
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.input.nestedscroll.nestedScroll
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.PcModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay

sealed interface Page {
    data object Home : Page
    data object Lists : Page
    data object Playtime : Page
    data object Achievements : Page
    data object Free : Page
    data object Library : Page
    data class GameInfo(val appid: Int, val name: String) : Page
}

private class Tab(val page: Page, val title: String, @param:DrawableRes val icon: Int, @param:DrawableRes val chosen: Int)

private val tabs = listOf(
    Tab(Page.Home, "tab_home", R.drawable.ic_dashboard_line, R.drawable.ic_dashboard),
    Tab(Page.Lists, "tab_lists", R.drawable.ic_view_list_line, R.drawable.ic_view_list),
    Tab(Page.Home, "tab_log", R.drawable.ic_terminal_line, R.drawable.ic_terminal),
    Tab(Page.Home, "tab_settings", R.drawable.ic_tune_line, R.drawable.ic_tune),
)

@Composable
fun App(m: PcModel, start: Page = Page.Home) {
    val stack = remember { mutableStateListOf(start) }
    val page = stack.last()
    val open: (Page) -> Unit = { stack.add(it) }
    val back: () -> Unit = { if (stack.size > 1) stack.removeAt(stack.lastIndex) }
    val notes = remember { SnackbarHostState() }
    BackHandler(stack.size > 1, back)
    LaunchedEffect(Unit) {
        m.refresh(); m.loadDetails()
        while (true) { delay(3000); m.refresh() }
    }
    LaunchedEffect(m.message) { m.message?.let { m.message = null; notes.showSnackbar(it) } }

    key(page) {
        val scroll = TopAppBarDefaults.exitUntilCollapsedScrollBehavior()
        Scaffold(
            Modifier.nestedScroll(scroll.nestedScrollConnection),
            topBar = { if (page !is Page.GameInfo) TopBar(m, page, scroll, back) },
            snackbarHost = { SnackbarHost(notes) },
            bottomBar = {
                ShortNavigationBar {
                    val root = stack.first()
                    tabs.forEachIndexed { i, tab ->
                        val on = tab.page == root && i < 2
                        ShortNavigationBarItem(on, { if (i < 2) { stack.clear(); stack.add(tab.page) } }, { Sym(if (on) tab.chosen else tab.icon) }, { Text(t(tab.title)) })
                    }
                }
            },
        ) { inner ->
            val pad = PaddingValues(top = inner.calculateTopPadding() + 4.dp, bottom = inner.calculateBottomPadding() + 16.dp)
            when (page) {
                Page.Home -> HomePage(m, pad, open)
                Page.Lists -> ListsPage(m, pad, open)
                Page.Playtime, Page.Achievements, Page.Free -> PlaytimePage(m, pad, open)
                Page.Library -> LibraryPage(m, pad, open)
                is Page.GameInfo -> GameInfoPage(m, page, pad, back)
            }
        }
    }
}

@Composable
private fun TopBar(m: PcModel, page: Page, scroll: androidx.compose.material3.TopAppBarScrollBehavior, back: () -> Unit) {
    val st = m.status
    val home = page == Page.Home
    MediumFlexibleTopAppBar(
        title = {
            Text(when (page) {
                Page.Home -> st?.host ?: "…"
                Page.Lists -> t("tab_lists")
                Page.Playtime -> t("sec_playtime")
                Page.Achievements -> t("sec_achievements")
                Page.Free -> t("sec_free")
                Page.Library -> t("sec_library")
                is Page.GameInfo -> page.name
            })
        },
        subtitle = if (!home || st == null) null else ({
            Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                Box(Modifier.size(10.dp).background(if (m.online) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.error, CircleShape))
                Text(if (m.online) t("d_rate", st.playtime.active) else t("offline_banner"))
            }
        }),
        navigationIcon = { if (!home && page != Page.Lists) FilledTonalIconButton(back, modifier = Modifier.padding(start = 8.dp), shapes = IconButtonDefaults.shapes()) { Sym(R.drawable.ic_arrow_back, label = t("cancel")) } },
        scrollBehavior = scroll,
    )
}
