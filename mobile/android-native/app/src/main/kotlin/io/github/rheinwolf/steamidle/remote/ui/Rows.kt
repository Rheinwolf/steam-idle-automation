@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.annotation.DrawableRes
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.ListItemDefaults
import androidx.compose.material3.ListItemShapes
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.RadioButton
import androidx.compose.material3.SegmentedListItem
import androidx.compose.material3.Slider
import androidx.compose.material3.Surface
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.R
import kotlin.math.roundToInt

/** A group of rows as in Android's own settings: one card per row, close together, round on the outside. */
@Composable
fun Rows(title: String = "", modifier: Modifier = Modifier.padding(horizontal = 16.dp), build: RowsScope.() -> Unit) {
    val rows = RowsScope().apply(build).rows
    if (rows.isEmpty()) return
    Column(modifier.fillMaxWidth(), Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
        if (title.isNotEmpty()) Text(title, Modifier.padding(start = 16.dp, top = 8.dp, bottom = 6.dp), style = MaterialTheme.typography.titleSmall, color = MaterialTheme.colorScheme.primary)
        rows.forEachIndexed { i, row -> row(ListItemDefaults.segmentedShapes(i, rows.size)) }
    }
}

class RowsScope {
    internal val rows = ArrayList<@Composable (ListItemShapes) -> Unit>()

    private companion object {
        val colors @Composable get() = ListItemDefaults.segmentedColors(containerColor = MaterialTheme.colorScheme.surfaceContainer, selectedContainerColor = MaterialTheme.colorScheme.secondaryContainer)
        fun words(sub: String, warn: Boolean = false): (@Composable () -> Unit)? =
            if (sub.isEmpty()) null else ({ Text(sub, color = if (warn) MaterialTheme.colorScheme.error else MaterialTheme.colorScheme.onSurfaceVariant) })
        fun sign(@DrawableRes icon: Int): (@Composable () -> Unit)? = if (icon == 0) null else ({ Sym(icon, tint = MaterialTheme.colorScheme.primary) })
    }

    /** Anything else, on the same card. */
    fun free(content: @Composable ColumnScope.() -> Unit) {
        rows += { s -> Surface(Modifier.fillMaxWidth(), s.shape, MaterialTheme.colorScheme.surfaceContainer) { Column(Modifier.padding(16.dp), Arrangement.spacedBy(10.dp), content = content) } }
    }

    fun note(text: String, warn: Boolean = false) = free { Note(text, warn) }

    fun row(title: String, sub: String = "", @DrawableRes icon: Int = 0, warn: Boolean = false, @DrawableRes end: Int = R.drawable.ic_chevron_right, act: () -> Unit) {
        rows += { s ->
            SegmentedListItem(
                onClick = act, shapes = s, colors = colors, leadingContent = sign(icon), supportingContent = words(sub),
                trailingContent = if (end == 0) null else ({ Sym(end) }),
            ) { Text(title, color = if (warn) MaterialTheme.colorScheme.error else Color.Unspecified) }
        }
    }

    fun fact(title: String, value: String) = free { Fact(title, value) }
    /** like [fact], for a whole sentence: beside it the [title] would have no room left */
    fun about(title: String, text: String) = free { Column { Text(title, style = MaterialTheme.typography.titleMedium); Text(text, style = MaterialTheme.typography.bodyMedium) } }

    fun switch(title: String, on: Boolean, sub: String = "", set: (Boolean) -> Unit) {
        rows += { s -> SegmentedListItem(checked = on, onCheckedChange = set, shapes = s.copy(selectedShape = s.shape), colors = plain(), supportingContent = words(sub), trailingContent = { Switch(on, null) }) { Text(title) } }
    }

    @Composable private fun plain() = ListItemDefaults.segmentedColors(containerColor = MaterialTheme.colorScheme.surfaceContainer, selectedContainerColor = MaterialTheme.colorScheme.surfaceContainer,
        selectedContentColor = MaterialTheme.colorScheme.onSurface, selectedSupportingContentColor = MaterialTheme.colorScheme.onSurfaceVariant)

    fun radio(title: String, on: Boolean, act: () -> Unit) {
        rows += { s -> SegmentedListItem(selected = on, onClick = act, shapes = s, colors = colors, leadingContent = { RadioButton(on, null) }) { Text(title) } }
    }

    /** One of several values; a tap opens the menu. */
    fun <T> choice(title: String, value: T, all: List<Pair<T, String>>, sub: String = "", set: (T) -> Unit) {
        rows += { s ->
            var open by remember { mutableStateOf(false) }
            SegmentedListItem(
                onClick = { open = true }, shapes = s, colors = colors, supportingContent = words(sub),
            ) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Beside({ Text(title) }, Modifier.weight(1f)) {
                        Text(all.firstOrNull { it.first == value }?.second ?: "$value", style = MaterialTheme.typography.titleMedium, color = MaterialTheme.colorScheme.primary)
                    }
                    Box {
                        Sym(R.drawable.ic_expand_more, tint = MaterialTheme.colorScheme.onSurfaceVariant)
                        DropdownMenu(open, { open = false }, shape = MaterialTheme.shapes.large) {
                            all.forEach { (v, label) ->
                                DropdownMenuItem({ Text(label) }, { open = false; set(v) }, trailingIcon = if (v == value) ({ Sym(R.drawable.ic_check) }) else null)
                            }
                        }
                    }
                }
            }
        }
    }

    /** A value that a tap opens for editing. */
    fun value(title: String, value: String, sub: String = "", act: () -> Unit) {
        rows += { s ->
            SegmentedListItem(onClick = act, shapes = s, colors = colors, supportingContent = words(sub)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Beside({ Text(title) }, Modifier.weight(1f)) { Text(value, style = MaterialTheme.typography.titleMedium, color = MaterialTheme.colorScheme.primary) }
                    Sym(R.drawable.ic_edit, Modifier.padding(start = 8.dp).size(20.dp), tint = MaterialTheme.colorScheme.onSurfaceVariant)
                }
            }
        }
    }

    /** Saved when the finger lets go. */
    fun slider(title: String, value: Float, range: ClosedFloatingPointRange<Float>, step: Float, label: (Float) -> String, set: (Float) -> Unit) = free {
        var at by remember(value) { mutableFloatStateOf(value) }
        fun snap(v: Float) = ((v / step).roundToInt() * step).coerceIn(range)
        Fact(title, label(snap(at)))
        Slider(at, { at = it }, valueRange = range, onValueChangeFinished = { set(snap(at)) })
    }
}

/** A few words of explanation. */
@Composable
fun Words(text: String) = Text(text, style = MaterialTheme.typography.bodyLarge)

@Composable
fun Note(text: String, warn: Boolean = false, modifier: Modifier = Modifier) =
    Text(text, modifier, color = if (warn) MaterialTheme.colorScheme.error else MaterialTheme.colorScheme.onSurfaceVariant, style = MaterialTheme.typography.bodyMedium)
