package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.list
import io.github.rheinwolf.steamidle.remote.core.obj
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.core.text
import org.json.JSONObject

/** The key of what helps with one game, "" = nothing to do. */
fun tripwireHelp(c: JSONObject): String = when {
    !c.optBoolean("can_fix") -> ""
    c.text("next") == "gave_up" -> "tw_help_gave_up"
    c.optInt("tries") > 0 -> "tw_help_tried"
    !c.optBoolean("running") -> "tw_help_ended"
    c.text("next") == "auto" -> "tw_help_auto"
    else -> "tw_help_you"
}

fun tripwireWhy(c: JSONObject): String {
    val cut = c.optJSONArray("outage")
    return if (c.text("why") == "outage" && cut != null) t("tw_why_outage", recent(cut.optLong(0)), recent(cut.optLong(1))) else t("tw_why_${c.text("why")}")
}

private fun names(w: JSONObject, key: String): List<String> = w.optJSONArray(key)?.let { a -> List(a.length()) { a.optString(it) } }.orEmpty()

private fun repair(x: JSONObject): String = listOf(
    recent(x.optLong("at")),
    listOfNotNull(if (x.optBoolean("restart")) t("tw_fixed_restart") else null, x.optInt("minutes").takeIf { it > 0 }?.let { t("tw_fixed_time", hoursMinutes(it)) }).joinToString(", "),
    t(if (x.optBoolean("ok")) "tw_fixed_ok" else "tw_fixed_wait"),
).filter { it.isNotEmpty() }.joinToString(" · ")

/** Does Steam count? Since v5.2.4 with every game that is wrong: both clocks, the offset, why, and the way out. */
@Composable
fun TripwirePage(m: AppModel, padding: PaddingValues) {
    val w = m.status?.tripwire ?: return
    val red = MaterialTheme.colorScheme.error
    val offered = names(w, "actions"); val cases = w.list("cases"); val fixed = w.list("fixed"); val unknown = names(w, "unknown")
    val wait = w.optInt("wait_minutes")
    fun may(action: String) = action in offered && m.status?.me?.may(action) != false

    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item {
            Rows(tripwire(w)) {
                note(if (wait > 0) t("tw_wait_hint", hoursMinutes(wait)) else t("d_tw_hint"))
                w.optLong("checked").takeIf { it > 0 }?.let { fact(t("d_checked"), "${recent(it)} · ${t("d_games_n", w.optInt("games"))}") }
                if (may("tripwire_check")) row(t("tw_check"), icon = R.drawable.ic_refresh, end = 0) { m.act("tripwire_check") }
                if (may("tripwire_fix") && cases.count { it.optBoolean("can_fix") } > 1) row(t("tw_fix_all"), icon = R.drawable.ic_check_circle, end = 0) { m.act("tripwire_fix") }
                if (may("tripwire_auto")) {
                    val auto = w.obj("auto")
                    switch(t("tw_auto"), auto.optBoolean("restart") && auto.optBoolean("catch_up")) { m.act("tripwire_auto", mapOf("value" to it)) }
                }
            }
        }
        cases.forEach { c ->
            item(key = "case-${c.optInt("appid")}") {
                val missing = c.optInt("missing"); val help = tripwireHelp(c); val game = mapOf("appid" to c.optInt("appid"))
                Rows(c.text("name")) {
                    free {
                        Fact(t("tw_count_app"), hoursMinutes(c.optInt("app"))); Fact(t("tw_count_steam"), hoursMinutes(c.optInt("steam")))
                        Fact(t("tw_offset"), (if (missing > 0) "−" else if (missing < 0) "+" else "") + hoursMinutes(kotlin.math.abs(missing)), if (missing > 0) red else Color.Unspecified)
                        c.optLong("stopped").takeIf { it > 0 }?.let { Fact(t("tw_since"), recent(it)) }
                    }
                    free { Note(t("tw_why")); Words(tripwireWhy(c)) }
                    if (help.isNotEmpty()) free {
                        Note(t("tw_what"))
                        Words(when (help) {
                            "tw_help_gave_up" -> t(help, c.optInt("tries"))
                            "tw_help_tried" -> t(help, c.optInt("tries"), hoursMinutes(wait))
                            else -> t(help)
                        })
                    }
                    if (c.optBoolean("can_fix") && may("tripwire_fix")) row(t(if (c.optBoolean("running")) "tw_fix" else "tw_fix_ended"), icon = R.drawable.ic_refresh, end = 0) { m.act("tripwire_fix", game) }
                    if (may("tripwire_ignore")) row(t("tw_never"), icon = R.drawable.ic_visibility_off, end = 0) { m.act("tripwire_ignore", game) }
                }
            }
        }
        if (fixed.isNotEmpty()) item { Rows(t("tw_fixed")) { fixed.forEach { x -> free { Words(x.text("name")); Note(repair(x)) } } } }
        if (unknown.isNotEmpty()) item { Note(t("tw_unknown", unknown.joinToString(", ")), modifier = Modifier.padding(horizontal = 32.dp)) }
    }
}
