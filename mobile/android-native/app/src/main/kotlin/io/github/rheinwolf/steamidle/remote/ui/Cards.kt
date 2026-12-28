package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.CardGame
import io.github.rheinwolf.steamidle.remote.core.Cards
import io.github.rheinwolf.steamidle.remote.core.t

fun cardState(g: CardGame): String = when {
    g.state == "warming" && g.warm != null -> t("cards_state_warm", hoursMinutes(g.warm))
    g.state == "running" && g.next != null -> if (g.next > 0) t("cards_state_next", hoursMinutes(g.next)) else t("cards_state_soon")
    g.state == "waiting" -> t("cards_state_wait")
    else -> t("st_running")
}

/** The line on the first page. */
fun cardLine(c: Cards): String = when {
    c.stopping -> t("cards_stopping")
    c.on && c.paused -> t("cards_sum_paused")
    c.on && c.now != null -> "${c.now!!.name}: ${cardState(c.now!!)}"
    c.drops > 0 -> t("cards_sum", number(c.count), number(c.drops))
    else -> t("cards_title")
}

/** Every open trading card in one sweep (PC v3.0.4): what is left, when the next one comes and which have arrived. */
@Composable
fun CardsPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    val c = m.cards ?: return
    LaunchedEffect(m.openId) { m.followCards() }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item {
            Rows(if (c.games.isEmpty()) "" else t("cards_sum", number(c.count), number(c.drops))) {
                if (c.on && c.minutes != null || c.arrived > 0) free {
                    if (c.on && c.minutes != null) Words(t("cards_sum_time", hoursMinutes(c.minutes)))
                    if (c.arrived > 0) Words(t("cards_sum_now", number(c.arrived)))
                }
                if (c.on && c.paused) note(t("cards_sum_paused"))
                if (c.stopping) note(t("cards_stopping")) else if (c.loading) note(t("cards_loading"))
                else if (c.error.isNotEmpty()) note(c.error, warn = true)
                if (!c.ready) note(t("cards_login"), warn = true)
                else if (c.loaded && c.games.isEmpty() && !c.on && !c.loading) note(t("cards_none"))
                if (c.on) { if (m.can("cards_stop") && !c.stopping) row(t("cards_stop"), icon = R.drawable.ic_stop, end = 0) { m.actCards("cards_stop") } }
                else if (c.ready) {
                    if (m.can("cards_start")) row(t("cards_title"), if (c.hold) t("cards_hold_note") else "", icon = R.drawable.ic_play_arrow, end = 0) { m.actCards("cards_start") }
                    if (m.can("cards_load") && !c.loading) row(t("term_reload"), icon = R.drawable.ic_refresh, end = 0) { m.actCards("cards_load") }
                }
                if (c.on && c.hold) note(t("cards_hold_note"))
            }
        }
        if (c.games.isNotEmpty()) item {
            Rows(t("cards_col_drops")) {
                c.games.forEach { g -> free { Fact(g.name, number(g.drops)); if (c.on) Note(cardState(g)) } }
            }
        }
        item {
            Rows(t("cards_came")) {
                if (c.came.isEmpty()) note(t("cards_came_none"))
                c.came.forEach { x -> free { Fact(x.card.ifEmpty { x.name }, recent(x.at), if (x.at >= m.cardsSince) MaterialTheme.colorScheme.primary else Color.Unspecified); if (x.card.isNotEmpty()) Note(x.name) } }
            }
        }
        item {
            Rows {
                if (m.buyOn) row(t("buy_title"), icon = R.drawable.ic_shopping_cart) { open(Page.Buy) }
                note(t("cards_hint"))
            }
        }
    }
}
