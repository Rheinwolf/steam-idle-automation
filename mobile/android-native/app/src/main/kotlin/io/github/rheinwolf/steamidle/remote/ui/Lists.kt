@file:OptIn(ExperimentalMaterial3ExpressiveApi::class, ExperimentalMaterial3Api::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.material3.ButtonGroupDefaults
import androidx.compose.material3.CircularWavyProgressIndicator
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.FilterChip
import androidx.compose.material3.IconButton
import androidx.compose.material3.ListItemDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.SegmentedListItem
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TextField
import androidx.compose.material3.TextFieldDefaults
import androidx.compose.material3.ToggleButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.hapticfeedback.HapticFeedbackType
import androidx.compose.ui.platform.LocalHapticFeedback
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Game
import io.github.rheinwolf.steamidle.remote.core.GameList
import io.github.rheinwolf.steamidle.remote.core.t

@Composable
fun ListsPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    LaunchedEffect(Unit) { m.openLists() }
    Follow(m.openId, m.list, m.filter, m.query) { m.freshList() }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
        item {
            Column(Modifier.padding(horizontal = 16.dp).padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(m.query, t("search_hint")) { m.show(q = it) }
                Row(Modifier.fillMaxWidth(), Arrangement.spacedBy(ButtonGroupDefaults.ConnectedSpaceBetween)) {
                    GameList.entries.forEachIndexed { i, l ->
                        ToggleButton(
                            m.list == l, { m.show(l) }, Modifier.weight(1f), contentPadding = PaddingValues(horizontal = 8.dp),
                            shapes = when (i) {
                                0 -> ButtonGroupDefaults.connectedLeadingButtonShapes()
                                GameList.entries.lastIndex -> ButtonGroupDefaults.connectedTrailingButtonShapes()
                                else -> ButtonGroupDefaults.connectedMiddleButtonShapes()
                            },
                        ) { Text(t(l.title), maxLines = 1, overflow = TextOverflow.Ellipsis) }
                    }
                }
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                    m.list.filters.forEach { f -> FilterChip(m.filter == f, { m.show(f = f) }, { Text(t("f_$f")) }) }
                }
                Row(Modifier.fillMaxWidth(), Arrangement.SpaceBetween, Alignment.CenterVertically) {
                    Text(t("list_count", m.found), color = MaterialTheme.colorScheme.onSurfaceVariant, style = MaterialTheme.typography.labelLarge)
                    val hidden = m.status?.hidden ?: 0
                    if (hidden > 0 && m.canHide) TextButton({ open(Page.Hidden) }) { Text(t("hide_count", hidden)) }
                }
            }
        }
        itemsIndexed(m.games, key = { _, g -> "${g.appid}-${g.mode}" }) { i, g ->
            GameRow(g, i, m.games.size, Modifier.padding(horizontal = 16.dp).animateItem(),
                toggle = if (m.list == GameList.Playtime && m.can("game_toggle")) ({ want: String -> m.toggle(g.appid, want) }) else null) { open(Page.GameInfo(g.appid, g.name)) }
            if (i >= m.games.size - 5) LaunchedEffect(m.games.size) { m.more() } // the next page comes before the end is reached
        }
    }
}

/** Google's round search field. */
@Composable
fun Search(value: String, hint: String, change: (String) -> Unit) = TextField(
    value, change, Modifier.fillMaxWidth(), singleLine = true, shape = MaterialTheme.shapes.extraLarge, leadingIcon = { Sym(R.drawable.ic_search) }, placeholder = { Text(hint) },
    colors = TextFieldDefaults.colors(
        focusedIndicatorColor = Color.Transparent, unfocusedIndicatorColor = Color.Transparent,
        focusedContainerColor = MaterialTheme.colorScheme.surfaceContainerHigh, unfocusedContainerColor = MaterialTheme.colorScheme.surfaceContainerHigh,
    ),
)

/** A game as one part of a segmented list; the ring shows how far it is. With [toggle] the ring is a button that starts or stops the game. */
@Composable
fun GameRow(g: Game, index: Int, count: Int, modifier: Modifier = Modifier, toggle: ((String) -> Unit)? = null, open: () -> Unit) {
    val c = MaterialTheme.colorScheme; val feel = LocalHapticFeedback.current
    SegmentedListItem(
        onClick = open, shapes = ListItemDefaults.segmentedShapes(index, count), modifier = modifier,
        colors = ListItemDefaults.segmentedColors(containerColor = if (g.running) c.secondaryContainer else c.surfaceContainer, contentColor = if (g.running) c.onSecondaryContainer else c.onSurface,
            supportingContentColor = if (g.running) c.onSecondaryContainer.copy(alpha = 0.8f) else c.onSurfaceVariant, trailingContentColor = if (g.running) c.onSecondaryContainer else c.onSurfaceVariant),
        leadingContent = { Art(small(g.appid), g.name, Modifier.width(100.dp).height(47.dp).clip(MaterialTheme.shapes.medium)) },
        supportingContent = { Text(gameLine(g), maxLines = 2, overflow = TextOverflow.Ellipsis) },
        trailingContent = {
            if (g.state == "done" || g.state == "claimed") Sym(R.drawable.ic_check_circle, Modifier.size(32.dp), tint = c.primary)
            else if (toggle != null) Box(contentAlignment = Alignment.Center) {
                val word = "${t(if (g.running) "stop" else "start")} ${g.name}"
                val tap = asking(g.running, g.name, toggle)
                CircularWavyProgressIndicator({ g.progress }, Modifier.size(48.dp), trackColor = c.onSurface.copy(alpha = 0.16f))
                IconButton({ feel.performHapticFeedback(if (g.running) HapticFeedbackType.ToggleOff else HapticFeedbackType.ToggleOn); tap() }, Modifier.size(48.dp)) {
                    Sym(if (g.running) R.drawable.ic_stop else R.drawable.ic_play_arrow, label = word)
                }
            } else if (g.targetHours != null) Box(contentAlignment = Alignment.Center) {
                CircularWavyProgressIndicator({ g.progress }, Modifier.size(44.dp), trackColor = c.onSurface.copy(alpha = 0.16f))
                Text("${Math.round(g.progress * 100)}", style = MaterialTheme.typography.labelMedium)
            }
        },
    ) { Text(g.name, style = MaterialTheme.typography.titleMedium, maxLines = 1, overflow = TextOverflow.Ellipsis) }
}
