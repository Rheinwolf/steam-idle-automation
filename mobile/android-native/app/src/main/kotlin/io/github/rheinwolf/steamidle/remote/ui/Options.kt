@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Checkbox
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.LoadingIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Option
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import java.text.DecimalFormat
import java.text.NumberFormat

private val gap = Arrangement.spacedBy(16.dp)

/** The menu of the program's settings (v2.9.8): the same pages as in its window, with a search over all of them. */
@Composable
fun OptionMenuPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    var words by rememberSaveable { mutableStateOf("") }
    LaunchedEffect(m.openId, m.rights) { m.loadOptionMenu() }
    LaunchedEffect(m.openId, words) { if (words.isNotBlank()) delay(350); m.findOptions(words) } // while somebody is still typing, nothing is asked
    val change = changer(m)
    val menu = m.optionMenu ?: return Waiting(m.optionError, padding)
    val hits = m.optionHits.takeIf { words.isNotBlank() }
    WithSave(m, "", padding) { pad -> LazyColumn(Modifier.fillMaxSize(), contentPadding = pad, verticalArrangement = gap) {
        item(key = "search") { Box(Modifier.padding(horizontal = 16.dp)) { Search(words, t("pcset_search")) { words = it } } }
        if (m.optionError.isNotEmpty()) item { Rows { note(m.optionError, warn = true) } }
        if (!menu.change) item { Rows { note(t("pcset_look")) } }
        if (words.isBlank()) {
            menu.areas.forEach { (title, pages) -> item { Rows(title) { pages.forEach { (key, name) -> row(name) { open(Page.OptionGroup(key, name)) } } } } }
            if (menu.hidden > 0) item { Rows { note(t("pcset_hidden", number(menu.hidden))) } }
        } else if (hits != null) {
            hits.pages.forEach { (key, title, all) ->
                item(key = "hits $key") {
                    Rows(title) { all.forEach { option(m, it, change) }; row(title) { open(Page.OptionGroup(key, title)) } }
                }
            }
            if (hits.pages.isEmpty()) item { Rows { note(t("pcset_none")) } }
            if (hits.more) item { Rows { note(t("pcset_many")) } }
        }
    } }
}

/** v3.1.6: below the page, as long as something is changed but not saved. */
@Composable
private fun WithSave(m: AppModel, group: String, padding: PaddingValues, page: @Composable (PaddingValues) -> Unit) {
    val scope = rememberCoroutineScope()
    var busy by remember { mutableStateOf(false) }
    val waiting = m.optionDrafts.size
    Column(Modifier.fillMaxSize()) {
        Box(Modifier.weight(1f)) { page(if (waiting == 0) padding else PaddingValues(top = padding.calculateTopPadding(), bottom = 16.dp)) }
        if (waiting > 0) Surface(Modifier.fillMaxWidth(), color = MaterialTheme.colorScheme.surfaceContainerHigh) {
            Column(Modifier.padding(start = 24.dp, end = 24.dp, top = 12.dp, bottom = padding.calculateBottomPadding()), Arrangement.spacedBy(4.dp)) {
                Text(t("pcset_open", number(waiting)), style = MaterialTheme.typography.titleMedium)
                Note(t("pcset_open_hint"))
                FlowRow(Modifier.fillMaxWidth(), Arrangement.spacedBy(8.dp, Alignment.End)) {
                    TextButton({ scope.launch { m.dropOptions(group) } }, enabled = !busy) { Text(t("pcset_drop")) }
                    Button({ scope.launch { busy = true; try { m.saveOptions(group) } finally { busy = false } } }, enabled = !busy) { Text(t("pcset_save")) }
                }
            }
        }
    }
}

/** One page: its sections, and what is meant for experts folded away as in the window. */
@Composable
fun OptionGroupPage(m: AppModel, key: String, padding: PaddingValues) {
    var advanced by rememberSaveable(key) { mutableStateOf(false) }
    LaunchedEffect(m.openId, m.rights, key) { m.loadOptions(key) }
    val change = changer(m)
    val page = m.optionPages[key] ?: return Waiting(m.optionError, padding)
    val (more, plain) = page.sections.partition { it.advanced }
    WithSave(m, key, padding) { pad -> LazyColumn(Modifier.fillMaxSize(), contentPadding = pad, verticalArrangement = gap) {
        if (m.optionError.isNotEmpty()) item { Rows { note(m.optionError, warn = true) } }
        if (!page.change) item { Rows { note(t("pcset_look")) } }
        if (page.hint.isNotEmpty()) item { Note(page.hint, modifier = Modifier.padding(horizontal = 32.dp)) }
        plain.forEach { s -> item { Rows(s.title) { if (s.hint.isNotEmpty()) note(s.hint); options(m, s.options, change) } } }
        if (more.isNotEmpty()) item {
            Rows { row(t("pcset_more"), icon = R.drawable.ic_tune, end = if (advanced) R.drawable.ic_expand_less else R.drawable.ic_expand_more) { advanced = !advanced } }
        }
        if (advanced) more.forEach { s -> item { Rows(s.title) { if (s.hint.isNotEmpty()) note(s.hint); options(m, s.options, change) } } }
        if (page.more) item { Rows { note(t("pcset_rest")) } }
    } }
}

@Composable
private fun Waiting(error: String, padding: PaddingValues) = Box(Modifier.fillMaxSize().padding(padding).padding(32.dp), Alignment.Center) {
    if (error.isEmpty()) LoadingIndicator() else Text(error, textAlign = TextAlign.Center)
}

private class Change(val set: (Option, Any) -> Unit, val press: (Option) -> Unit, val edit: (Option) -> Unit)
private class Doubt(val key: String, val value: Any, val text: String)

/** Sends changes to the PC, and shows what belongs to it: the question of the PC, and the field for a number or a text. */
@Composable
private fun changer(m: AppModel): Change {
    val scope = rememberCoroutineScope()
    var doubt by remember(m.openId) { mutableStateOf<Doubt?>(null) }
    var editing by remember(m.openId) { mutableStateOf<Option?>(null) }
    fun send(key: String, value: Any, sure: Boolean = false) {
        scope.launch { m.setOption(key, value, sure).let { if (it.isNotEmpty()) doubt = Doubt(key, value, it) } }
    }
    doubt?.let { d ->
        AlertDialog(
            onDismissRequest = { doubt = null }, text = { Text(d.text, Modifier.verticalScroll(rememberScrollState())) },
            confirmButton = { TextButton({ doubt = null; send(d.key, d.value, true) }) { Text(t("pcset_sure")) } },
            dismissButton = { TextButton({ doubt = null }) { Text(t("cancel")) } },
        )
    }
    editing?.let { o -> Editor(o, { editing = null }) { editing = null; if (!Option.same(it, o.value)) send(o.key, it) } }
    return Change({ o, v -> if (!Option.same(v, o.value)) send(o.key, v) }, { o -> if (o.save) o.value?.let { send(o.key, it) } else scope.launch { m.pressOption(o.key) } }) { editing = it }
}

@Composable
private fun Editor(o: Option, close: () -> Unit, done: (Any) -> Unit) {
    var typed by rememberSaveable(o.key) { mutableStateOf(if (o.kind == "number") typing(o, o.value) else o.text) }
    var chosen by remember(o.key) { mutableStateOf(o.several) }
    val new: Any? = when (o.kind) {
        "number" -> o.read(typed)
        "multi" -> o.choices.map { it.first }.filter { v -> chosen.any { Option.same(it, v) } } // in the order of the PC
        else -> typed.replace('\n', ',').trim()
    }
    AlertDialog(
        onDismissRequest = close, title = { Text(o.name) },
        text = {
            Column(Modifier.verticalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp)) {
                if (o.kind == "multi") o.choices.forEach { (v, label) ->
                    val on = chosen.any { Option.same(it, v) }
                    Row(
                        Modifier.fillMaxWidth().heightIn(min = 48.dp).clickable(role = Role.Checkbox) { chosen = if (on) chosen.filterNot { Option.same(it, v) } else chosen + v },
                        Arrangement.spacedBy(12.dp), Alignment.CenterVertically,
                    ) { Checkbox(on, null); Text(label) }
                } else OutlinedTextField(
                    typed, { typed = it }, Modifier.fillMaxWidth(), singleLine = o.kind == "number" || o.kind == "text", isError = new == null,
                    supportingText = if (o.kind == "number") ({ Text(t("pcset_range", shown(o, o.low), shown(o, o.high))) }) else null,
                    keyboardOptions = KeyboardOptions(autoCorrectEnabled = false, keyboardType = when { o.kind != "number" -> KeyboardType.Text; o.digits > 0 -> KeyboardType.Decimal; else -> KeyboardType.Number }),
                )
                if (o.defaultText.isNotEmpty()) TextButton({ o.default?.let(done) }) { Text("${t("pcset_back")} (${o.defaultText})") }
            }
        },
        confirmButton = { TextButton({ new?.let(done) }, enabled = new != null) { Text(t("pcset_save")) } },
        dismissButton = { TextButton(close) { Text(t("cancel")) } },
    )
}

/** A number as it is typed: without separators between the thousands. */
private fun typing(o: Option, v: Any?) = (NumberFormat.getNumberInstance(Texts.locale) as DecimalFormat).run { isGroupingUsed = false; maximumFractionDigits = o.digits; format(v as? Number ?: 0) }
private fun shown(o: Option, v: Any?): String = NumberFormat.getNumberInstance(Texts.locale).apply { maximumFractionDigits = o.digits }.format(v as? Number ?: 0)

private val hyphen = Regex("(?<=\\p{L}-)(?=\\p{L}{4})")

/** Android keeps "Windows-Benachrichtigung" together and then breaks it anywhere; now it may break after the hyphen. */
private fun loose(text: String) = text.replace(hyphen, "\u200B")

/** The value in words. */
private fun words(o: Option, v: Any?): String = loose(when (o.kind) {
    "switch" -> t(if (v == true) "in_on" else "upd_off")
    "number" -> shown(o, v)
    "choice" -> o.choices.firstOrNull { Option.same(it.first, v) }?.second ?: "$v"
    "multi" -> o.choices.filter { c -> (v as? List<*>).orEmpty().any { Option.same(it, c.first) } }.joinToString { it.second }.ifEmpty { "–" }
    "secret" -> t(if (o.stored) "pcset_set" else "pcset_unset")
    else -> (v as? String).orEmpty().let { if (it.length > 120) it.take(120) + " …" else it }.ifEmpty { "–" }
})

private val signs = mapOf("up" to R.drawable.ic_expand_less, "down" to R.drawable.ic_expand_more, "add" to R.drawable.ic_add)

/** The settings of a section; the buttons that move or remove a block stand side by side (v3.1.7). */
private fun RowsScope.options(m: AppModel, all: List<Option>, change: Change) {
    var i = 0
    while (i < all.size) {
        val steps = all.drop(i).takeWhile { it.step.isNotEmpty() }
        if (steps.isEmpty()) option(m, all[i++], change)
        else { i += steps.size; steps(steps, change) }
    }
}

private fun RowsScope.steps(all: List<Option>, change: Change) {
    val mine = all.filter { it.lock.isEmpty() }
    if (mine.isNotEmpty()) free {
        FlowRow(Modifier.fillMaxWidth(), Arrangement.spacedBy(8.dp), Arrangement.spacedBy(4.dp)) {
            mine.forEach { o ->
                val away = o.step == "drop" || o.step == "gone"
                TextButton({ change.press(o) }, colors = if (away) ButtonDefaults.textButtonColors(contentColor = MaterialTheme.colorScheme.error) else ButtonDefaults.textButtonColors()) {
                    Sym(signs[o.step] ?: R.drawable.ic_delete, Modifier.size(18.dp)); Spacer(Modifier.width(8.dp)); Text(loose(o.name))
                }
            }
        }
    }
}

/** One setting as a row. What cannot be changed from here shows its value and why. */
private fun RowsScope.option(m: AppModel, from: Option, change: Change) {
    val o = from.copy(value = m.optionDrafts[from.key] ?: m.setting[from.key] ?: from.value)
    if (o.kind == "note") return note(o.name, o.warn)
    if (o.kind == "pc") return about(loose(o.name), loose(o.hint))
    if (o.button) return if (o.lock.isEmpty()) row(loose(o.name), icon = R.drawable.ic_play_arrow, end = 0) { change.press(o) } else fact(loose(o.name), "–")
    val v = o.value; val name = loose(o.name)
    if (!o.open) return free {
        Column(Modifier.alpha(if (o.on) 1f else 0.5f), Arrangement.spacedBy(6.dp)) {
            Fact(name, words(o, v))
            if (o.hint.isNotEmpty()) Note(o.hint)
            when (o.lock) { "pc" -> "pcset_only_pc"; "admin" -> "pcset_only_admin"; "long" -> "pcset_long"; else -> null }?.let { Note(t(it)) }
        }
    }
    val hint = listOf(o.hint, if (o.recommended || o.defaultText.isEmpty()) "" else t("pcset_default", o.defaultText)).filter { it.isNotEmpty() }.joinToString("\n")
    when (o.kind) {
        "switch" -> switch(name, v == true, hint) { change.set(o, it) }
        "choice" -> choice(name, o.choices.firstOrNull { Option.same(it.first, v) }?.first ?: v ?: "", o.choices.map { (w, text) -> w to loose(text) }, hint) { change.set(o, it) }
        else -> value(name, words(o, v), hint) { change.edit(o) }
    }
}
