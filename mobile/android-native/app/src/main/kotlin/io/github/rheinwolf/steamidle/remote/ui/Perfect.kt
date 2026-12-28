package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.LostGame
import io.github.rheinwolf.steamidle.remote.core.Perfect
import io.github.rheinwolf.steamidle.remote.core.t

/** The line on the first page. */
fun perfectLine(p: Perfect): String = t("pf_sum", number(p.count), number(p.open))

fun lostWhat(g: LostGame): String = when (g.kind) {
    "new" -> "${t("pf_what_new")} (+${number(g.total - g.before)})"
    "gone" -> t("pf_what_gone")
    else -> t("pf_what_old")
}

/** What becomes of this game. */
fun lostState(p: Perfect, g: LostGame): String = listOfNotNull(
    when {
        g.back > 0 -> t("pf_state_back", day(g.back))
        g.free > 0 -> t("pf_state_free")
        p.until(g) > 0 -> t("pf_state_wait", day(p.until(g)))
        else -> t("pf_state_hand")
    },
    if (g.muted) t("pf_muted") else null,
).joinToString(" · ")

/** Games that had 100 % and lost it (PC v3.2.0): what happened, and back to the achievements mode. */
@Composable
fun PerfectPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    val p = m.perfect ?: return
    var ask by remember { mutableStateOf<List<LostGame>?>(null) }
    val waiting = p.games.filter { it.waits }
    val busy = p.busy || m.lookingPerfect
    ask?.let { games ->
        AlertDialog(
            onDismissRequest = { ask = null }, icon = { Sym(R.drawable.ic_trophy) }, title = { Text(t("pf_unlock")) },
            text = { Text(t("pf_ask", games.singleOrNull()?.name ?: number(games.size))) },
            // one game by its number; without a number the PC takes every one
            confirmButton = { TextButton({ ask = null; m.actPerfect("perfect_again", if (games.size == 1) mapOf("appid" to games[0].appid, "confirm" to true) else mapOf("confirm" to true)) }) { Text(t("pf_unlock")) } },
            dismissButton = { TextButton({ ask = null }) { Text(t("cancel")) } },
        )
    }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item {
            Rows(if (p.good > 0) perfectLine(p) else "") {
                if (p.good > 0) note(t("pf_checked", moment(p.good))) else note(t("pf_never"))
                if (busy) note(t("pf_looking")) else if (p.error.isNotEmpty()) note(t(if (p.error == "hidden") "pf_hidden" else "pf_net"), warn = true)
                if (p.good > 0 && p.games.isEmpty()) note(t("pf_none"))
                if (m.can("perfect_look") && !busy) row(t("pf_look"), icon = R.drawable.ic_refresh, end = 0) { m.lookPerfect() }
                if (m.can("perfect_again") && waiting.size > 1) row(t("pf_unlock"), number(waiting.size), icon = R.drawable.ic_trophy, end = 0) { ask = waiting }
            }
        }
        items(p.games, key = { it.appid }) { g ->
            Rows(g.name) {
                row("${lostWhat(g)} · ${day(g.at)}", "${number(g.unlocked)} / ${number(g.total)} · ${lostState(p, g)}") { open(Page.GameInfo(g.appid, g.name)) }
                if (g.waits && m.can("perfect_again")) row(t("pf_unlock"), icon = R.drawable.ic_trophy, end = 0) { ask = listOf(g) }
                if (g.back == 0L && m.can("perfect_mute")) row(t(if (g.muted) "pf_unmute" else "pf_mute"), icon = if (g.muted) R.drawable.ic_visibility else R.drawable.ic_visibility_off, end = 0) {
                    m.actPerfect("perfect_mute", mapOf("appid" to g.appid, "value" to !g.muted))
                }
            }
        }
        item { Rows { note(t("pf_hint")) } }
    }
}
