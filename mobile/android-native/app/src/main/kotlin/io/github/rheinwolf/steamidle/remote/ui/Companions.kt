package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.core.Companion
import io.github.rheinwolf.steamidle.remote.core.CompanionPage
import io.github.rheinwolf.steamidle.remote.core.CompanionPast
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)

/** "All games", "All games but Alpha" or "Alpha, Beta and 4 more". */
private fun gamesText(p: Companion): String {
    val names = p.games.joinToString(", ") + if (p.more > 0) " " + t("cp_more", number(p.more)) else ""
    return when { p.scope == "all" -> t("cp_games_all"); p.scope == "but" -> t("cp_games_but", names); names.isEmpty() -> t("cp_games_none"); else -> names }
}

/** Two lines below the name: how it is now, then when it starts, for which games and what happens afterwards. */
private fun words(p: Companion): String {
    val start = t(if (p.after) "cp_when_stop" else "cp_when_start") + if (p.wait > 0) ", " + t("cp_after", number(p.wait)) else ""
    return t(if (p.trouble.isEmpty()) "cp_state_${p.state}" else "cp_what_${p.trouble}") + "\n" + listOf(start, gamesText(p), if (p.after) "" else t("cp_end_${p.end}")).filter { it.isNotEmpty() }.joinToString(" · ")
}

private fun line(x: CompanionPast) = "${x.name}: " + t("cp_what_${x.what}") + "\n" + listOf(moment(x.at), x.game).filter { it.isNotEmpty() }.joinToString(" · ")

/** The programs that start and end with the games (v3.5.8). The phone keeps nothing of it. */
@Composable
fun CompanionsScreen(m: AppModel, padding: PaddingValues) {
    var page by remember(m.openId) { mutableStateOf<CompanionPage?>(null) }
    var round by remember { mutableIntStateOf(0) } // counts what was switched from here: the page looks at once
    val scope = rememberCoroutineScope(); val owner = LocalLifecycleOwner.current
    LaunchedEffect(m.openId, round, m.companionsOn) {
        if (m.companionsOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            var missed = 0; val pulse = Pulse()
            while (true) {
                val got = pulse.next { m.companions() }
                if (got != null) page = got
                missed = if (got == null) missed + 1 else 0 // a PC that does not answer is not asked every other second for ever
                pulse.rest(if (missed >= 10) 30_000 else if (got?.loaded == false) 1000 else if (m.reach == Reach.Cloudflare) 10_000 else 5000)
            }
        }
    }
    val p = page
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding) {
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null || !p.loaded) return@Rows note("…")
                if (!p.watch) note(t("cp_no_watch"), warn = true) else if (!p.auto) note(t("cp_paused"), warn = true)
                if (p.items.isEmpty()) note(t("cp_empty"))
                for (x in p.items) {
                    if (m.can("comp_set")) switch(x.name, x.on, words(x)) { on -> scope.launch { m.command("comp_set", mapOf("id" to x.id, "on" to on), quiet = true); round++ } }
                    else about(x.name, words(x))
                }
            }
        }
        if (p != null && p.past.isNotEmpty()) item {
            Rows(t("cp_past"), side.padding(bottom = 12.dp)) { for (x in p.past.take(20)) note(line(x), warn = x.what in Companion.BAD) }
        }
        item { Note(t("cp_hint"), modifier = side) }
        item { Note(t("cp_phone"), modifier = side.padding(top = 12.dp)) }
    }
}
