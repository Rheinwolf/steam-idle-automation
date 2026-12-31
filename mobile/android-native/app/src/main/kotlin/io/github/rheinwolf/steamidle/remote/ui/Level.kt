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
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.FilterChip
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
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
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.LevelPage
import io.github.rheinwolf.steamidle.remote.core.LevelRow
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.joined
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class LevelTable(private val m: AppModel) {
    var page by mutableStateOf<LevelPage?>(null); private set
    var items by mutableStateOf<List<LevelRow>>(emptyList()); private set
    /** counts what was started from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked = -1
    private var shown = -1
    private var opened = false

    suspend fun load(goal: Int, offset: Int = 0): LevelPage? {
        asked = goal
        val same = shown == goal
        val got = m.level(goal, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50, !opened) ?: return null
        if (asked != goal) return null // something else is wanted by now
        opened = true; shown = goal; page = got
        items = joined(if (same) items else emptyList(), got.items, offset, got.total) { it.key }
        return got
    }

    suspend fun more() { val goal = shown; if (goal == asked && items.size < (page?.total ?: 0)) load(goal, items.size) }
    suspend fun tell(what: String, goal: Int = 0) { if (m.command("level_$what", if (goal > 0) mapOf("goal" to goal) else emptyMap(), quiet = true)) round++ }
}

/** Where the XP come from, how fast they grow and what the goal is good for. */
fun levelStory(p: LevelPage): List<String> = if (p.at == 0L) emptyList() else listOfNotNull(
    t("sl_from", number(p.badges), number(p.cardsXp), number(p.foilXp), number(p.otherXp)),
    if (p.rare.isEmpty()) null else t("sl_rare", p.rare, number(p.rarePeople)),
    if (p.gained <= 0 || p.days <= 0) null else t("sl_pace", number(p.gained), number(p.days)) + if (p.on.isEmpty()) "" else ", " + t("sl_when", number(p.goal), p.on),
    t("sl_gives", number(p.goal), number(p.friends), number(p.showcases), number(p.booster)),
)

/** What the way to the goal takes, and what is still in the dark. */
fun levelPlan(p: LevelPage): List<String> = when {
    p.at == 0L -> emptyList()
    p.need == 0 -> listOf(t("sl_reached", number(p.goal)))
    else -> listOfNotNull(
        t("sl_need", number(p.goal), number(p.need)),
        if (p.steps > 0) t("sl_plan", number(p.steps), number(p.free), money(p.cents / 100.0, p.currency), number(p.reaches)) else null,
        if (!p.login) t("sl_login") else if (p.cardsAt == 0L) t("sl_first") else if (p.held) t("sl_held")
        else if (p.steps == 0 && p.out != null && (p.unpriced > 0 || p.out.isEmpty())) t(if (p.unpriced > 0) "sl_ask" else "sl_none") else null,
        *(if (p.login) p.out.orEmpty() else emptyList()).map { (why, n) -> t("sl_out_$why", number(n)) }.toTypedArray(),
        if (p.opened > 0) t("sl_opened", number(p.opened)) else null,
        if (p.unpriced > 0) t("sl_unknown", number(p.unpriced)) else null,
    )
}

/** The Steam level (v3.3.5): how far it is, and which badges are the cheapest way to the next one. */
@Composable
fun LevelScreen(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    var goal by rememberSaveable { mutableIntStateOf(0) } // 0 = as the PC wants it
    var typing by remember { mutableStateOf(false) }
    val table = remember(m.openId) { LevelTable(m) }; val p = table.page; val scope = rememberCoroutineScope()
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, goal, table.round, m.levelOn) {
        if (m.levelOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            val pulse = Pulse()
            while (true) { val got = pulse.next { table.load(goal) }; pulse.rest(if (got?.busy == false) 60_000 else if (m.reach == Reach.Cloudflare) 6000 else 2000) }
        }
    }
    if (typing) OwnGoal(p?.goal ?: 100, { typing = false }) { typing = false; goal = it }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding) {
        item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                if (p != null && p.at > 0) {
                    Text(t("sl_now", number(p.level), number(p.xp)), style = MaterialTheme.typography.titleLarge)
                    LinearProgressIndicator({ p.into.toFloat() / p.span }, Modifier.fillMaxWidth())
                    Note(t("sl_left", number(p.left), number(p.level + 1)))
                    levelStory(p).forEach { Note(it) }
                    Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                        val kind = LevelPage.kind(p.goal, p.level)
                        for (key in LevelPage.GOALS) FilterChip(kind == key, {
                            when (key) { LevelPage.NEXT -> goal = p.level + 1; LevelPage.TEN -> goal = LevelPage.ten(p.level); else -> typing = true }
                        }, { Text(t("sl_goal_$key") + if (key == LevelPage.OWN && kind == key) " (${number(p.goal)})" else "") })
                    }
                }
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note("…")
                if (p.error.isNotEmpty()) note(t("sl_err_${p.error}"), warn = true)
                val plan = levelPlan(p)
                if (plan.isNotEmpty()) free { plan.forEach { Note(it) } }
                if (p.wait > 0) note(t("buy_waiting", number(p.wait)))
                else if (p.reading) note(if (p.of > 0) t("buy_reading", number(p.done), number(p.of)) else t("buy_loading"))
                else if (p.trouble.isNotEmpty()) note(t("buy_err_${p.trouble}"), warn = true)
                if (p.running) note(t("sl_reading"))
                else if (m.can("level_look")) row(t("sl_look"), icon = R.drawable.ic_refresh, end = 0) { scope.launch { table.tell("look") } }
                if (p.reading && m.can("level_stop")) row(t("stop"), icon = R.drawable.ic_stop, end = 0) { scope.launch { table.tell("stop") } }
                else if (p.at > 0 && p.login && !p.reading && (p.unpriced > 0 || p.cardsAt == 0L) && m.can("level_prices")) row(t("sl_prices"), icon = R.drawable.ic_search, end = 0) { scope.launch { table.tell("prices", p.goal) } }
            }
        }
        itemsIndexed(table.items, key = { _, r -> r.key }) { i, r ->
            LevelLine(r, p?.currency ?: "EUR", if (m.buyOn) ({ open(Page.BuyOne(r.key, r.name)) }) else null)
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        item { Note(t("wp_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: the badge on the left, what its missing cards cost on the right. */
@Composable
private fun LevelLine(r: LevelRow, currency: String, open: (() -> Unit)?) {
    val c = MaterialTheme.colorScheme
    Surface(onClick = { open?.invoke() }, enabled = open != null, color = c.surface) {
        Row(side.fillMaxWidth().padding(vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
            Column(Modifier.weight(1f)) {
                Text(r.name + if (r.foil) " ✨" else "", style = MaterialTheme.typography.bodyLarge)
                Text("${number(r.level)} → ${number(r.level + r.more)}  ·  +${number(r.more * 100)} XP" + if (r.cents == 0) "  ·  " + t("sl_free") else "", style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
            }
            Column(horizontalAlignment = Alignment.End) {
                Text(if (r.cents > 0) money(r.cents / 100.0, currency) else "✓", style = MaterialTheme.typography.bodyLarge)
                Text(if (r.cents == 0) "" else "${number(r.pieces)} ×" + if (r.current) "" else " · " + t("sl_old"), style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
            }
        }
    }
}

/** A goal of one's own; the options of the PC stay as they are. */
@Composable
private fun OwnGoal(from: Int, close: () -> Unit, take: (Int) -> Unit) {
    var words by remember { mutableStateOf("$from") }
    val level = LevelPage.typed(words)
    AlertDialog(
        onDismissRequest = close, title = { Text(t("sl_goal")) },
        text = { OutlinedTextField(words, { words = it }, Modifier.fillMaxWidth(), label = { Text(t("sl_own")) }, singleLine = true, isError = level == null, keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number)) },
        confirmButton = { TextButton({ level?.let(take) }, enabled = level != null) { Text(t("pcset_save")) } },
        dismissButton = { TextButton(close) { Text(t("cancel")) } },
    )
}
