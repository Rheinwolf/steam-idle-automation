package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.IconButton
import androidx.compose.material3.ListItemDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.SegmentedListItem
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Game
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.launch

/** The hidden games (v3.2.2), and the way back for one or all of them. */
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun HiddenPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    var games by remember { mutableStateOf<List<Game>?>(null) }
    var asking by remember { mutableStateOf(false) }
    val work = rememberCoroutineScope()
    fun back(appid: Int?) = work.launch { if (m.hide(appid, false)) m.hidden()?.let { games = it } }
    LaunchedEffect(m.status?.hidden) { m.hidden()?.let { games = it } }
    if (asking) AlertDialog(
        onDismissRequest = { asking = false }, title = { Text(t("hide_back_all")) }, text = { Text(t("hide_count", games?.size ?: 0)) },
        confirmButton = { TextButton({ asking = false; back(null) }) { Text(t("hide_back")) } },
        dismissButton = { TextButton({ asking = false }) { Text(t("cancel")) } },
    )
    val all = games ?: return
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
        item {
            Column(Modifier.padding(horizontal = 16.dp).padding(bottom = 12.dp)) {
                Note(if (all.isEmpty()) t("hide_none") else t("hide_hint"))
                if (all.size > 1) TextButton({ asking = true }) { Text(t("hide_back_all")) }
            }
        }
        itemsIndexed(all, key = { _, g -> g.appid }) { i, g ->
            SegmentedListItem(
                onClick = { open(Page.GameInfo(g.appid, g.name)) }, shapes = ListItemDefaults.segmentedShapes(i, all.size), modifier = Modifier.padding(horizontal = 16.dp).animateItem(),
                colors = ListItemDefaults.segmentedColors(containerColor = MaterialTheme.colorScheme.surfaceContainer),
                leadingContent = { Art(small(g.appid), g.name, Modifier.width(100.dp).height(47.dp).clip(MaterialTheme.shapes.medium)) },
                supportingContent = { Text(t("hours", hours(g.hours ?: 0.0))) },
                trailingContent = { IconButton({ back(g.appid) }) { Sym(R.drawable.ic_visibility, label = "${t("hide_back")}: ${g.name}") } },
            ) { Text(g.name, style = MaterialTheme.typography.titleMedium, maxLines = 1, overflow = TextOverflow.Ellipsis) }
        }
    }
}
