package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Address
import io.github.rheinwolf.steamidle.remote.core.Outage
import io.github.rheinwolf.steamidle.remote.core.PublicAddress
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.launch
import java.util.Locale

private const val FEW = 5
private const val ALL = 1000

/** The country in the language of the app, "" when nobody knows it. */
fun countryName(code: String): String = if (code.isEmpty()) "" else Locale.Builder().setRegion(code).build().getDisplayCountry(Texts.locale)

fun outageLine(o: Outage): String = listOf(lasted(o.seconds), if (o.verdict.isEmpty()) "" else t("net_res_${o.verdict}")).filter { it.isNotEmpty() }.joinToString(" · ")

/** Which addresses the PC and this phone have, and when the PC's internet was gone (v5.2.3). */
@Composable
fun InternetPage(m: AppModel, padding: PaddingValues) {
    val context = LocalContext.current; val scope = rememberCoroutineScope()
    var all by remember { mutableStateOf(false) }
    val kept = m.has("net"); val book = m.netBook; val p = m.prefs
    LaunchedEffect(m.ping, all) { m.loadNet(if (all) ALL else FEW) }
    LaunchedEffect(m.ping, p.netIpAsk) { m.lookAtAddresses(); if (p.netIpShare) m.tellAddresses(now = true) }

    fun RowsScope.address(title: String, ip: String, more: String = "") = row(title, listOf(ip, more).filter { it.isNotEmpty() }.joinToString(" · "), end = R.drawable.ic_content_copy) {
        context.copy(ip); m.message = t("net_ip_copied")
    }
    fun RowsScope.device(local: List<Address>?, public: PublicAddress?, asked: Boolean) {
        if (local == null) return note("…")
        local.forEach { address(t("net_ip_${it.kind}"), it.ip, it.net) }
        if (local.isEmpty()) note(t("net_ip_none"))
        if (public != null) address(t("net_ip_public"), public.ip, countryName(public.country))
        else if (asked) fact(t("net_ip_public"), t("net_ip_none"))
    }

    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item { Rows(t("net_ip_phone")) { device(m.addresses, m.publicAddress, p.netIpAsk && m.addresses != null) } }
        item {
            Rows(listOf(t("net_ip_pc"), book?.name.orEmpty()).filter { it.isNotEmpty() }.joinToString(" · ")) {
                if (!kept) note(if (m.ping == null) "…" else t("net_old_pc")) else device(book?.addresses, book?.public, book?.asks == true)
            }
        }
        item { Note(t("net_ip_hint"), modifier = Modifier.padding(horizontal = 32.dp)) }
        if (book != null) item {
            Rows(t("net_hist")) {
                if (!book.keep) note(t("net_hist_off"), warn = true)
                if (book.total == 0) return@Rows note(t("net_hist_none"))
                free {
                    Fact(t("net_hist_count"), number(book.total)); Fact(t("net_hist_total"), lasted(book.seconds)); Fact(t("net_hist_long"), lasted(book.longest))
                }
                (if (all) book.outages else book.outages.take(FEW)).forEach { fact(moment(it.start), outageLine(it)) }
                if (!all && book.total > FEW) row(t("net_hist_all"), end = R.drawable.ic_expand_more) { all = true }
            }
        }
        item {
            Rows(t("tab_settings")) {
                switch(t("net_ip_ask"), p.netIpAsk) { m.set(p.copy(netIpAsk = it), sync = false) }
                if (kept) switch(t("net_ip_share"), p.netIpShare) { m.set(p.copy(netIpShare = it), sync = false); scope.launch { m.tellAddresses(now = true) } }
            }
        }
    }
}
