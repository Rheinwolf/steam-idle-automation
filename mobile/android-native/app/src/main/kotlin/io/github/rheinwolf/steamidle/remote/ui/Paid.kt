package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.material3.FilterChip
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.PaidAsk
import io.github.rheinwolf.steamidle.remote.core.PaidPage
import io.github.rheinwolf.steamidle.remote.core.PaidRow
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)
private fun cash(cents: Long, currency: String) = money(cents / 100.0, currency)

/** What became of it: the same words as in the list on the PC. */
fun paidState(r: PaidRow): String = when {
    r.back -> t("pay_state_back")
    r.kind == "gift" -> t("pay_kind_gift")
    r.kind == "ingame" -> t("pay_kind_ingame")
    !r.known -> t("pay_state_unknown")
    r.appid == 0 -> t("pay_state_none")
    r.extra -> t("pay_state_extra", r.of)
    r.until > 0 -> t("pay_state_until", day(r.until))
    else -> r.of
}

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class PaidTable(private val m: AppModel) {
    var page by mutableStateOf<PaidPage?>(null); private set
    var items by mutableStateOf<List<PaidRow>>(emptyList()); private set
    /** counts the taps on "Read": the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: PaidAsk? = null
    private var shown: PaidAsk? = null

    suspend fun load(ask: PaidAsk, offset: Int = 0): PaidPage? {
        asked = ask
        val same = shown == ask
        val got = m.paid(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50) ?: return null
        if (asked != ask) return null // something else is wanted by now
        shown = ask; page = got
        items = if (offset > 0) items.take(offset) + got.items else got.items + (if (same) items.drop(got.items.size) else emptyList()).take(maxOf(0, got.total - got.items.size)) // the same name can be there twice
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun look() { if (m.command("paid_look", quiet = true)) round++ }
}

/** What the games have really cost (v3.3.0), out of the purchase history the PC reads. */
@Composable
fun PaidPricesPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    var show by rememberSaveable { mutableStateOf(PaidAsk.ALL) }
    var words by rememberSaveable { mutableStateOf("") }
    val ask = PaidAsk(show, words)
    val table = remember(m.openId) { PaidTable(m) }; val p = table.page; val scope = rememberCoroutineScope()
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.paidOn) {
        if (m.paidOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            if (ask.words.isNotEmpty()) delay(250) // still typing
            val pulse = Pulse()
            while (pulse.next { table.load(ask) }?.running != false || pulse.follows) pulse.rest(if (m.reach == Reach.Cloudflare) 6000 else 2000)
        }
    }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding) {
        item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(words, t("fc_search")) { words = it }
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                    for (key in PaidAsk.SHOWS) FilterChip(show == key, { show = key }, {
                        Text(when (key) { PaidAsk.REFUND -> "${t("pay_refundable")} (${number(p?.refundable ?: 0)})"; PaidAsk.UNKNOWN -> t("pay_state_unknown"); else -> t("nw_all") })
                    })
                }
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note(t("pay_looking"))
                if (p.error.isNotEmpty()) note(t("pay_err_${p.error}"), warn = true)
                if (p.at > 0) free {
                    Words(t("pay_sum", cash(p.spent, p.currency), number(p.games)))
                    if (p.perHour >= 0) Note(t("pay_per_hour", money(p.perHour, p.currency)))
                    if (p.refunded > 0) Note(t("pay_refunded", cash(p.refunded, p.currency)))
                    if (p.years.isNotEmpty()) Note(p.years.joinToString(" · ") { (year, cents) -> "$year: ${cash(cents, p.currency)}" })
                    if (p.unknown > 0) Note(t("pay_unknown", number(p.unknown)))
                    Note(t("pay_checked", moment(p.at)))
                } else if (p.error.isEmpty() && !p.running) note(t("pay_never"))
                if (p.running) note(t("pay_looking"))
                else if (m.can("paid_look")) row(t("pay_look"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.look() } }
            }
        }
        itemsIndexed(table.items) { i, r ->
            Bought(r) { if (r.appid > 0) open(Page.GameInfo(r.appid, r.of.ifEmpty { r.name })) }
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && p.at > 0) item { Note(t("cl_empty"), modifier = side) }
        item { Note(t("pay_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: what and when on the left, the price and what an hour has cost on the right. */
@Composable
private fun Bought(r: PaidRow, open: () -> Unit) {
    val c = MaterialTheme.colorScheme
    Surface(onClick = open, enabled = r.appid > 0, color = c.surface) {
        Row(side.fillMaxWidth().padding(vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
            Column(Modifier.weight(1f)) {
                Text(r.name, style = MaterialTheme.typography.bodyLarge)
                Text(listOf(day(r.at), paidState(r)).filter { it.isNotEmpty() }.joinToString(" · "), style = MaterialTheme.typography.bodyMedium,
                    color = if (r.until > 0 && !r.back) c.primary else c.onSurfaceVariant)
            }
            Column(horizontalAlignment = Alignment.End) {
                Text((if (r.guess) "≈ " else "") + cash(r.cents, r.currency), style = MaterialTheme.typography.bodyLarge, color = if (r.back) c.onSurfaceVariant else c.onSurface)
                if (r.perHour >= 0) Text("${money(r.perHour, r.currency)} / h", style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
            }
        }
    }
}
