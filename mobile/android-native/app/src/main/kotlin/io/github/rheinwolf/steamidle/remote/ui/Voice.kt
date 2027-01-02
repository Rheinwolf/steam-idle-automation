@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import android.app.Activity
import android.content.ActivityNotFoundException
import android.content.Intent
import android.os.Build
import android.speech.RecognizerIntent
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts.StartActivityForResult
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.FilledIconButton
import androidx.compose.material3.IconButton
import androidx.compose.material3.IconButtonDefaults
import androidx.compose.material3.LoadingIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalFocusManager
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Heard
import io.github.rheinwolf.steamidle.remote.core.Order
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Voice
import io.github.rheinwolf.steamidle.remote.core.short
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.withTimeoutOrNull

/**
 * Voice commands (v3.1.1). The phone's own speech recognition listens in its own window, so this app needs no permission for the
 * microphone; the PC says what the sentence means, and this page shows it before anything happens.
 */
@Composable
fun VoicePage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    val p = m.prefs
    var trouble by rememberSaveable { mutableStateOf("") }
    var typed by rememberSaveable { mutableStateOf("") }
    var began by rememberSaveable { mutableStateOf(false) }
    val focus = LocalFocusManager.current
    val listen = rememberLauncherForActivityResult(StartActivityForResult()) { got ->
        val text = got.data?.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS)?.firstOrNull().orEmpty()
        if (text.isNotBlank()) m.understand(text) else if (got.resultCode != Activity.RESULT_CANCELED) trouble = "vo_nothing"
    }
    fun speak() {
        m.forget(); trouble = ""; focus.clearFocus()
        try { listen.launch(question(p, m.voiceHints)) } catch (_: ActivityNotFoundException) { trouble = "vo_none" } catch (_: SecurityException) { trouble = "vo_none" }
    }
    fun ask(text: String) { trouble = ""; focus.clearFocus(); m.understand(text) }
    fun go(order: Order) {
        val game = order.game
        if (order.action.isEmpty() && game != null) { m.forget(); open(Page.GameInfo(game.appid, game.name)) } else m.obey(order)
        typed = ""
    }
    LaunchedEffect(Unit) {
        withTimeoutOrNull(1500) { m.loadVoiceHints() } // the names of the games help the recognition, but nobody waits long for them
        if (!began && p.voiceAuto) speak()
        began = true
    }
    DisposableEffect(Unit) { onDispose { m.forget() } } // a countdown must not go on behind another page

    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(16.dp)) {
        item {
            Column(Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 8.dp), Arrangement.spacedBy(12.dp), Alignment.CenterHorizontally) {
                val label = t(if (m.heard == null) "vo_speak" else "vo_again")
                FilledIconButton(::speak, modifier = Modifier.size(88.dp), shapes = IconButtonDefaults.shapes()) { Sym(R.drawable.ic_mic, Modifier.size(40.dp), label) }
                Text(if (trouble.isEmpty()) if (m.heard == null) t("vo_say") else label else t(trouble), style = MaterialTheme.typography.bodyLarge, textAlign = TextAlign.Center)
            }
        }
        item {
            OutlinedTextField(
                typed, { typed = it.short(200) }, Modifier.fillMaxWidth().padding(horizontal = 16.dp), label = { Text(t("vo_type")) }, singleLine = true, shape = MaterialTheme.shapes.large,
                keyboardOptions = KeyboardOptions(imeAction = ImeAction.Send), keyboardActions = KeyboardActions(onSend = { ask(typed) }),
                trailingIcon = if (typed.isBlank()) null else ({ IconButton({ ask(typed) }, shapes = IconButtonDefaults.shapes()) { Sym(R.drawable.ic_send, label = t("vo_type")) } }),
            )
        }
        val heard = m.heard
        if (m.understanding) item { Column(Modifier.fillMaxWidth(), horizontalAlignment = Alignment.CenterHorizontally) { LoadingIndicator() } }
        if (heard != null) {
            item { Understood(m, heard, ::go) }
            if (heard.others.isNotEmpty()) item {
                Rows(t("vo_else")) { for (o in heard.others) if (o.note.isEmpty()) row(o.title, end = R.drawable.ic_chevron_right) { go(o) } else about(o.title, o.note) }
            }
        }
        if (!m.understanding && (heard == null || heard.kind == "unknown")) item {
            Rows(t("vo_examples")) { for (e in Voice.examples(m.voiceHints)) row(e) { ask(e) } }
        }
        item { Note(t("vo_privacy"), modifier = Modifier.padding(horizontal = 32.dp)) }
    }
}

/** The question for the phone's own speech recognition. */
private fun question(p: Prefs, hints: List<String>) = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH)
    .putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
    .putExtra(RecognizerIntent.EXTRA_LANGUAGE, Voice.spoken(p))
    .putExtra(RecognizerIntent.EXTRA_PROMPT, t("vo_say"))
    .putExtra(RecognizerIntent.EXTRA_MAX_RESULTS, 1)
    .apply {
        if (p.voiceLocal) putExtra(RecognizerIntent.EXTRA_PREFER_OFFLINE, true)
        if (Build.VERSION.SDK_INT >= 33 && hints.isNotEmpty()) putStringArrayListExtra(RecognizerIntent.EXTRA_BIASING_STRINGS, ArrayList(hints))
    }

/** What was heard and what it means, with the button that does it. */
@Composable
private fun Understood(m: AppModel, heard: Heard, go: (Order) -> Unit) {
    val order = remember(heard) { heard.order(m.status) } // as it was when the PC answered: the button must not change under the finger
    val wait = remember(heard) { order?.let { Voice.wait(m.prefs, heard, it) } }
    var left by remember(heard) { mutableIntStateOf(wait ?: 0) }
    var stopped by remember(heard) { mutableStateOf(false) }
    if (order != null && wait != null && !stopped) LaunchedEffect(heard) {
        while (left > 0) { delay(1000); left-- }
        go(order)
    }
    Rows(t("vo_heard")) {
        free {
            Text("„${heard.text}“", style = MaterialTheme.typography.bodyLarge, color = MaterialTheme.colorScheme.onSurfaceVariant)
            val s = m.status
            when {
                order != null -> {
                    Text(order.title, style = MaterialTheme.typography.headlineSmall)
                    if (order.careful) Note(t("ach_confirm_text"), warn = true)
                    if (order.note.isNotEmpty()) Note(order.note)
                    else Button({ stopped = true; go(order) }, modifier = Modifier.fillMaxWidth(), shapes = ButtonDefaults.shapes()) { Text(t(if (order.careful) "ach_confirm_ok" else "vo_go")) }
                    if (wait != null && !stopped && left > 0) Text(t("vo_in", left), Modifier.fillMaxWidth(), textAlign = TextAlign.Center)
                    TextButton({ stopped = true; m.forget() }, modifier = Modifier.fillMaxWidth(), shapes = ButtonDefaults.shapes()) { Text(t("cancel")) }
                }
                heard.kind == "status" && s != null -> Text(Voice.sentence(m.current?.name.orEmpty(), s), style = MaterialTheme.typography.titleLarge)
                else -> Text(t("vo_unknown"), style = MaterialTheme.typography.titleLarge)
            }
        }
    }
}

@Composable
fun VoiceSettings(p: Prefs, put: (Prefs) -> Unit) {
    var more by rememberSaveable { mutableStateOf(false) }
    val best = Prefs()
    fun <T> marked(all: List<Pair<T, String>>, value: T) = all.map { (v, label) -> v to if (v == value) "$label ${t("ios_recommended")}" else label }
    Rows(t("vo_title")) {
        switch(t("vo_button"), p.voiceButton) { put(p.copy(voiceButton = it)) }
        choice(t("vo_ask"), p.voiceAsk, marked(Voice.asks.map { it to t("vo_ask_$it") }, best.voiceAsk), t("vo_ask_hint")) { put(p.copy(voiceAsk = it)) }
        choice(t("vo_lang"), p.voiceLang, marked(listOf("app" to t("vo_lang_app")) + Voice.languages.keys.map { it to Voice.name(it) }, best.voiceLang)) { put(p.copy(voiceLang = it)) }
        row(t("ios_advanced"), end = if (more) R.drawable.ic_expand_less else R.drawable.ic_expand_more) { more = !more }
        if (!more) return@Rows
        switch(t("vo_auto"), p.voiceAuto) { put(p.copy(voiceAuto = it)) }
        switch(t("vo_local"), p.voiceLocal, t("vo_local_hint")) { put(p.copy(voiceLocal = it)) }
        note(t("vo_privacy"))
    }
}
