package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.FilledTonalIconButton
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.core.Sale
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.t
import java.text.NumberFormat

/** Where the sale stands, in the same words as on the PC. */
fun saleLine(s: Sale): String = listOfNotNull(
    t("sp_state", number(s.done), number(s.total)),
    when {
        s.held -> t("sp_held")
        s.why == "full" -> t("sp_full", number(s.open ?: 0), number(s.limit))
        s.why == "rest" -> t("sp_rest", timer(s.next))
        s.why == "pause" -> t("sp_next", timer(s.next))
        else -> null
    },
    s.left.takeIf { it > 0 }?.let { t("sp_left", lasted(it)) },
).joinToString(" · ")

/** v3.2.5: only while the PC sells the inventory. The phone slows it down, pauses or ends it; it never starts or confirms anything. */
@Composable
fun SaleCard(m: AppModel, s: Sale) = Surface(Modifier.padding(horizontal = 16.dp).fillMaxWidth(), shape = MaterialTheme.shapes.extraLarge, color = MaterialTheme.colorScheme.surfaceContainerHigh) {
    Column(Modifier.padding(20.dp), Arrangement.spacedBy(12.dp)) {
        Text(t("sp_sale"), style = MaterialTheme.typography.titleMedium)
        Text(saleLine(s), style = MaterialTheme.typography.bodyMedium)
        LinearProgressIndicator({ if (s.total > 0) s.done.toFloat() / s.total else 0f }, Modifier.fillMaxWidth())
        if (m.can("sale_pace")) Row(Modifier.fillMaxWidth(), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
            Column(Modifier.weight(1f)) {
                Text(t("sp_title"), style = MaterialTheme.typography.labelLarge)
                Text(every(s.pause), style = MaterialTheme.typography.bodyMedium)
            }
            Step("−", s.faster) { m.act("sale_pace", mapOf("seconds" to it)) }
            Step("+", s.slower) { m.act("sale_pace", mapOf("seconds" to it)) }
        }
        Row(Modifier.fillMaxWidth(), Arrangement.spacedBy(8.dp)) {
            val hold = if (s.held) "sale_go_on" else "sale_hold"
            if (m.can(hold)) FilledTonalButton({ m.act(hold) }, Modifier.weight(1f)) { Text(t(if (s.held) "sp_go_on" else "sp_hold")) }
            if (m.can("sale_stop")) OutlinedButton({ m.act("sale_stop") }, Modifier.weight(1f)) { Text(t("stop")) }
        }
    }
}

private fun every(seconds: Number) = t("sp_every", NumberFormat.getNumberInstance(Texts.locale).format(seconds))

@Composable
private fun Step(sign: String, to: Int?, act: (Int) -> Unit) =
    FilledTonalIconButton({ to?.let(act) }, Modifier.semantics { if (to != null) contentDescription = every(to) }, enabled = to != null) { Text(sign, style = MaterialTheme.typography.titleLarge) }
