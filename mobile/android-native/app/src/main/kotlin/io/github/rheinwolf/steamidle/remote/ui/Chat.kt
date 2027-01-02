@file:OptIn(ExperimentalMaterial3ExpressiveApi::class, ExperimentalMaterial3Api::class, ExperimentalFoundationApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import android.content.ClipData
import android.content.ClipDescription
import android.content.ClipboardManager
import android.content.Context
import android.os.PersistableBundle
import android.os.Build
import android.view.WindowManager
import android.view.inputmethod.EditorInfo
import androidx.activity.compose.LocalActivity
import androidx.compose.foundation.ExperimentalFoundationApi
import androidx.compose.foundation.combinedClickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.consumeWindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.ime
import androidx.compose.foundation.layout.navigationBars
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.union
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.layout.windowInsetsPadding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.text.selection.SelectionContainer
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Badge as Count
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Checkbox
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.FilledIconButton
import androidx.compose.material3.FilledTonalIconButton
import androidx.compose.material3.FilterChip
import androidx.compose.material3.IconButton
import androidx.compose.material3.IconButtonDefaults
import androidx.compose.material3.ListItemDefaults
import androidx.compose.material3.LoadingIndicator
import androidx.compose.material3.MaterialShapes
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.SegmentedListItem
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TextField
import androidx.compose.material3.TextFieldDefaults
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.ExperimentalComposeUiApi
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.InterceptPlatformTextInput
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.PlatformTextInputMethodRequest
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.input.KeyboardCapitalization
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextDirection
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.LifecycleResumeEffect
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.ChatClient
import io.github.rheinwolf.steamidle.remote.core.ChatState
import io.github.rheinwolf.steamidle.remote.core.Circle
import io.github.rheinwolf.steamidle.remote.core.Msg
import io.github.rheinwolf.steamidle.remote.core.Part
import io.github.rheinwolf.steamidle.remote.core.Wide
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.asking
import io.github.rheinwolf.steamidle.remote.core.canChange
import io.github.rheinwolf.steamidle.remote.core.circleRows
import io.github.rheinwolf.steamidle.remote.core.short
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay

private const val STEP = 100
private val String.isGroup get() = startsWith(ChatState.GROUP)

/** Like any text on the clipboard, only that Android does not show it in its preview. */
private fun Context.copySecretly(text: String) = getSystemService(ClipboardManager::class.java).setPrimaryClip(
    ClipData.newPlainText("", text).apply { description.extras = PersistableBundle().apply { putBoolean("android.content.extra.IS_SENSITIVE", true) } },
)

/** While chats are on the screen, Android takes no picture of it, if the user wants that. */
@Composable
private fun NoShots(on: Boolean, shade: Boolean) {
    val activity = LocalActivity.current ?: return; val window = activity.window
    if (Build.VERSION.SDK_INT >= 33) DisposableEffect(shade) { // the list of recent apps shows an empty card instead
        activity.setRecentsScreenshotEnabled(!shade)
        onDispose { activity.setRecentsScreenshotEnabled(true) }
    }
    DisposableEffect(on) {
        if (on) window.addFlags(WindowManager.LayoutParams.FLAG_SECURE)
        onDispose { window.clearFlags(WindowManager.LayoutParams.FLAG_SECURE) }
    }
}

/** All chats, and everybody one could write to. */
@Composable
fun ChatsPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    NoShots(m.prefs.chatShots, m.prefs.chatShade)
    val chat = m.chat ?: return Box(Modifier.fillMaxSize(), Alignment.Center) { LoadingIndicator() }
    val s by chat.state.collectAsState()
    var making by remember { mutableStateOf(false) }
    if (making) GroupDialog(t("ch_group_new"), s, "", emptySet(), { making = false }) { name, who -> making = false; m.talk { it.setGroup("", name, who) } }
    val c = MaterialTheme.colorScheme
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(16.dp)) {
        val problem = m.chatError.ifEmpty { if (m.ping != null && !m.has("chat")) t("ch_missing") else "" }
        if (problem.isNotEmpty()) item { Rows { note(problem, warn = true) } }
        s.asking.firstOrNull()?.let { who -> item(key = "ask") { SyncAsk(m, s, who) } }
        if (s.sync.offersMore) item(key = "more") { MoreAsk(m, true) }
        val order = s.order
        if (order.isEmpty()) item {
            Column(Modifier.fillMaxWidth().padding(32.dp), Arrangement.spacedBy(20.dp), Alignment.CenterHorizontally) {
                Badge(R.drawable.ic_chat, MaterialShapes.Cookie12Sided, c.primaryContainer, c.onPrimaryContainer, 128.dp)
                Text(t(if (m.chatOn) "ch_empty" else "ch_hint"), textAlign = TextAlign.Center, style = MaterialTheme.typography.bodyLarge)
            }
        } else item {
            Column(Modifier.padding(horizontal = 16.dp), Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
                order.forEachIndexed { i, id ->
                    val talk = s.chats[id]; val last = talk?.msgs?.lastOrNull(); val unread = talk?.unread ?: 0
                    val line = when {
                        s.people[id]?.new != null -> t("ch_key_new", s.title(id))
                        last == null -> ""
                        last.secret && (!last.open || last.from == s.me) -> t("ch_secret")
                        else -> last.text.replace('\n', ' ')
                    }
                    SegmentedListItem(
                        onClick = { open(Page.Talk(id)) }, shapes = ListItemDefaults.segmentedShapes(i, order.size), colors = ListItemDefaults.segmentedColors(containerColor = c.surfaceContainer),
                        leadingContent = {
                            if (id.isGroup) Badge(R.drawable.ic_group, MaterialShapes.Clover4Leaf, c.tertiaryContainer, c.onTertiaryContainer)
                            else if (s.people[id]?.kind == "pc") Badge(R.drawable.ic_computer, MaterialShapes.Cookie6Sided, c.primaryContainer, c.onPrimaryContainer)
                            else Badge(R.drawable.ic_devices, MaterialShapes.Cookie9Sided, c.secondaryContainer, c.onSecondaryContainer)
                        },
                        supportingContent = if (line.isEmpty()) null else ({ Text((if (last?.from == s.me && s.people[id]?.new == null) "${t("ch_you")}: " else "") + line, maxLines = 1, overflow = TextOverflow.Ellipsis) }),
                        trailingContent = {
                            Column(horizontalAlignment = Alignment.End, verticalArrangement = Arrangement.spacedBy(4.dp)) {
                                if (last != null) Text(if (day(last.t) == day(now())) clock(last.t) else day(last.t), style = MaterialTheme.typography.labelMedium)
                                if (unread > 0) Count { Text("$unread") }
                            }
                        },
                    ) { Text(s.title(id), style = MaterialTheme.typography.titleMedium, maxLines = 1, overflow = TextOverflow.Ellipsis) }
                }
            }
        }
        item {
            Rows {
                if (s.mayWrite && s.people.values.any { it.canGet }) row(t("ch_group_new"), icon = R.drawable.ic_group, end = 0) { making = true }
                row(t("ch_safe"), icon = R.drawable.ic_verified_user) { open(Page.ChatSafe) }
                row(t("tab_settings"), icon = R.drawable.ic_tune) { open(Page.ChatSettings) }
            }
        }
    }
}

private fun now() = System.currentTimeMillis() / 1000

private class Sure(val title: String, val text: String, val yes: () -> Unit)

/** One chat. It brings its own bar at the top, and the keyboard pushes the box at the bottom up. */
@Composable
fun TalkPage(m: AppModel, id: String, back: () -> Unit, banner: @Composable () -> Unit) {
    NoShots(m.prefs.chatShots, m.prefs.chatShade)
    val chat = m.chat ?: return Box(Modifier.fillMaxSize(), Alignment.Center) { LoadingIndicator() }
    val s by chat.state.collectAsState()
    val talk = s.chats[id]; val person = s.people[id]
    val msgs = talk?.msgs.orEmpty(); val group = id.isGroup
    var number by remember { mutableStateOf("") }
    var editing by remember { mutableStateOf(false) }
    var ask by remember { mutableStateOf<Sure?>(null) }

    var here by remember { mutableStateOf(false) }
    LifecycleResumeEffect(id) { here = true; m.look(id); onPauseOrDispose { here = false; m.look(null) } }
    LaunchedEffect(here, talk?.unread, msgs.size) { if (here && talk != null && (talk.unread > 0 || msgs.any { it.from != s.me && !it.open && !it.secret })) m.talk { it.read(id) } }

    ask?.let { a ->
        AlertDialog(
            onDismissRequest = { ask = null }, icon = { Sym(R.drawable.ic_delete) }, title = { Text(a.title) }, text = { Text(a.text) },
            confirmButton = { TextButton({ ask = null; a.yes() }) { Text(t("remove"), color = MaterialTheme.colorScheme.error) } },
            dismissButton = { TextButton({ ask = null }) { Text(t("cancel")) } },
        )
    }
    if (number.isNotEmpty()) NumberDialog(m, chat, s, number) { number = "" }
    if (editing && talk != null) GroupDialog(t("ch_group_edit"), s, talk.name, talk.members.keys, { editing = false }, talk.owner) { name, who ->
        editing = false; m.talk { it.setGroup(id, name, who) }
        if (talk.owner != s.me) m.message = t("ch_sync_sent", s.title(talk.owner))
    }

    val inside = if (group) talk?.members.orEmpty().keys.filter { it != s.me } else listOf(id)
    val suspect = inside.firstOrNull { s.people[it]?.new != null }
    val reach = s.others(id)
    Column(Modifier.fillMaxSize(), horizontalAlignment = Alignment.CenterHorizontally) {
        TopAppBar(
            title = {
                Column {
                    Text(s.title(id), maxLines = 1, overflow = TextOverflow.Ellipsis)
                    val under = if (group) reach.joinToString { s.title(it) } else if (person?.gone != false) "" else t(if (person.checked) "ch_checked" else "ch_unchecked")
                    if (under.isNotEmpty()) Text("🔒 $under", style = MaterialTheme.typography.labelMedium, color = MaterialTheme.colorScheme.onSurfaceVariant, maxLines = 1, overflow = TextOverflow.Ellipsis)
                }
            },
            navigationIcon = { FilledTonalIconButton(back, modifier = Modifier.padding(horizontal = 8.dp), shapes = IconButtonDefaults.shapes()) { Sym(R.drawable.ic_arrow_back, label = t("back")) } },
            actions = {
                if (!group && person != null) IconButton({ number = id }) { Sym(R.drawable.ic_verified_user, label = t("ch_number")) }
                if (group && s.canChange(id)) IconButton({ editing = true }) { Sym(R.drawable.ic_edit, label = t("ch_group_edit")) }
                if (talk != null) IconButton({ ask = Sure(t("ch_delete_chat"), t("ch_delete_chat_ask")) { back(); m.talk { it.forget(id) } } }) { Sym(R.drawable.ic_delete, label = t("ch_delete_chat")) }
            },
        )
        banner()
        if (suspect != null) Hint(t("ch_key_new", s.title(suspect)), t("ch_number"), Modifier.padding(horizontal = 16.dp, vertical = 4.dp)) { number = suspect }
        Messages(m, s, id, msgs, Modifier.weight(1f)) { msg -> ask = Sure(t("ch_delete_msg"), t("ch_delete_msg_ask")) { m.talk { it.takeBack(id, msg) } } }
        val stop = when {
            m.chatError.isNotEmpty() -> m.chatError
            m.ping != null && !m.has("chat") -> t("ch_missing")
            !s.mayWrite -> t("ch_no_rights")
            reach.isEmpty() && suspect == null -> t(if (group && talk?.out == true) "ch_group_left" else "ch_gone")
            else -> ""
        }
        val bottom = Modifier.windowInsetsPadding(WindowInsets.navigationBars.union(WindowInsets.ime)).widthIn(max = 840.dp).fillMaxWidth()
        if (stop.isNotEmpty()) Note(stop, modifier = bottom.padding(16.dp))
        else if (reach.isNotEmpty()) Compose(m, id, bottom)
        else Box(bottom)
    }
}

@Composable
private fun Messages(m: AppModel, s: ChatState, id: String, msgs: List<Msg>, modifier: Modifier, delete: (String) -> Unit) {
    var limit by remember(id) { mutableIntStateOf(STEP) }
    val list = rememberLazyListState()
    if (msgs.isEmpty()) return Box(modifier.fillMaxWidth(), Alignment.Center) { Text(t("ch_no_msgs"), Modifier.padding(32.dp), color = MaterialTheme.colorScheme.onSurfaceVariant, textAlign = TextAlign.Center) }
    val shown = remember(msgs, limit) { msgs.takeLast(limit).asReversed() }
    // stay at the newest message unless the user has scrolled up; an own message always leads there
    LaunchedEffect(shown.first().id) { if (list.firstVisibleItemIndex <= 2 || shown.first().from == s.me) list.scrollToItem(0) }
    LazyColumn(modifier.widthIn(max = 840.dp).fillMaxWidth(), list, PaddingValues(horizontal = 16.dp, vertical = 8.dp), reverseLayout = true, verticalArrangement = Arrangement.spacedBy(3.dp)) {
        itemsIndexed(shown, { _, x -> x.id }) { i, msg ->
            val before = shown.getOrNull(i + 1)
            Column(Modifier.fillMaxWidth().animateItem()) {
                if (before == null || day(before.t) != day(msg.t))
                    Text(day(msg.t), Modifier.align(Alignment.CenterHorizontally).padding(vertical = 10.dp), style = MaterialTheme.typography.labelMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
                Bubble(m, s, id, msg, first = before?.from != msg.from) { delete(msg.id) }
            }
        }
        if (msgs.size > limit) item { TextButton({ limit += STEP }, Modifier.fillMaxWidth()) { Text(t("ch_earlier")) } }
    }
}

private fun state(s: ChatState, msg: Msg) = when {
    msg.to.isEmpty() -> t("ch_failed")
    s.waiting(msg.id) -> t("ch_waiting")
    msg.read.isEmpty() -> t("ch_sent")
    else -> t("ch_read") + if (msg.to.size > 1) " ${msg.read.size}/${msg.to.size}" else ""
}

@Composable
private fun Bubble(m: AppModel, s: ChatState, id: String, msg: Msg, first: Boolean, delete: () -> Unit) {
    val c = MaterialTheme.colorScheme; val context = LocalContext.current
    val mine = msg.from == s.me; val covered = msg.secret && !msg.open
    var menu by remember { mutableStateOf(false) }
    var left by remember(msg.end) { mutableStateOf(msg.end - now()) }
    if (msg.end > 0) LaunchedEffect(msg.end) { while (left > 0) { delay(500); left = msg.end - now() }; m.chat?.let { chat -> m.burn(chat) } }
    val color = if (covered) c.tertiaryContainer else if (mine) c.primaryContainer else c.surfaceContainerHigh
    val on = if (covered) c.onTertiaryContainer else if (mine) c.onPrimaryContainer else c.onSurface
    val far = 22.dp; val near = 6.dp
    Column(Modifier.fillMaxWidth().padding(top = if (first) 6.dp else 0.dp), horizontalAlignment = if (mine) Alignment.End else Alignment.Start) {
        if (first && !mine && id.isGroup) Text(s.title(msg.from).ifEmpty { "?" }, Modifier.padding(start = 12.dp, bottom = 2.dp), style = MaterialTheme.typography.labelLarge, color = c.primary)
        Surface(
            Modifier.widthIn(max = 320.dp).combinedClickable(onLongClick = { menu = true }, onClickLabel = if (covered) t("ch_covered") else null) { if (covered) m.talk { it.uncover(id, msg.id) } else menu = true },
            RoundedCornerShape(topStart = if (mine || first) far else near, topEnd = if (!mine || first) far else near, bottomStart = if (mine) far else near, bottomEnd = if (mine) near else far), color, on,
        ) {
            Column(Modifier.padding(horizontal = 14.dp, vertical = 8.dp)) {
                if (covered) Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(8.dp)) { Sym(R.drawable.ic_visibility_off, Modifier.size(20.dp)); Text(t("ch_covered")) }
                else Text(msg.text, style = MaterialTheme.typography.bodyLarge.copy(textDirection = TextDirection.Content))
                Row(Modifier.align(Alignment.End), Arrangement.spacedBy(4.dp), Alignment.CenterVertically) {
                    if (msg.secret) Sym(R.drawable.ic_lock, Modifier.size(12.dp), t("ch_secret"))
                    if (msg.burn > 0) {
                        Sym(R.drawable.ic_timer, Modifier.size(12.dp), t("ch_burn"))
                        if (msg.end > 0) Text(lasted(left.coerceAtLeast(0)), style = MaterialTheme.typography.labelSmall)
                    }
                    Text(listOfNotNull(clock(msg.t), if (mine) state(s, msg) else null).joinToString(" · "), style = MaterialTheme.typography.labelSmall, color = on.copy(alpha = 0.75f))
                }
            }
            DropdownMenu(menu, { menu = false }, shape = MaterialTheme.shapes.large) {
                if (!covered) DropdownMenuItem({ Text(t("ch_copy")) }, { menu = false; context.copySecretly(msg.text) }, leadingIcon = { Sym(R.drawable.ic_content_copy) })
                DropdownMenuItem({ Text(t("ch_delete_msg")) }, { menu = false; delete() }, leadingIcon = { Sym(R.drawable.ic_delete) })
            }
        }
    }
}

/** The box to write in. The keyboard is asked not to learn from it. */
@OptIn(ExperimentalComposeUiApi::class)
@Composable
private fun Compose(m: AppModel, id: String, modifier: Modifier) {
    var text by remember(id) { mutableStateOf(m.drafts[id].orEmpty()) }
    var secret by remember(id) { mutableStateOf(m.prefs.chatSecret) }
    var burn by remember(id) { mutableIntStateOf(m.prefs.chatBurn) }
    var menu by remember { mutableStateOf(false) }
    val bytes = remember(text) { text.trim().toByteArray().size }; val fits = bytes in 1..ChatClient.MAX_TEXT
    fun put(new: String) { text = new; m.drafts[id] = new }
    Column(modifier.padding(horizontal = 12.dp, vertical = 8.dp), Arrangement.spacedBy(4.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            FilterChip(secret, { secret = !secret }, { Text(t("ch_secret")) }, leadingIcon = { Sym(if (secret) R.drawable.ic_check else R.drawable.ic_lock, Modifier.size(18.dp)) })
            Box {
                FilterChip(burn > 0, { menu = true }, { Text(if (burn > 0) t("ch_burn_$burn") else t("ch_burn")) }, leadingIcon = { Sym(R.drawable.ic_timer, Modifier.size(18.dp)) })
                DropdownMenu(menu, { menu = false }, shape = MaterialTheme.shapes.large) {
                    ChatClient.BURN.forEach { n -> DropdownMenuItem({ Text(t("ch_burn_$n")) }, { burn = n; menu = false }, trailingIcon = if (n == burn) ({ Sym(R.drawable.ic_check) }) else null) }
                }
            }
            if (bytes > ChatClient.MAX_TEXT * 3 / 4) Text("$bytes / ${ChatClient.MAX_TEXT}", style = MaterialTheme.typography.labelMedium, color = if (fits) Color.Unspecified else MaterialTheme.colorScheme.error)
        }
        Row(verticalAlignment = Alignment.Bottom, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            InterceptPlatformTextInput({ request, next ->
                next.startInputMethod(PlatformTextInputMethodRequest { info -> request.createInputConnection(info).also { info.imeOptions = info.imeOptions or EditorInfo.IME_FLAG_NO_PERSONALIZED_LEARNING } })
            }) {
                TextField(
                    text, ::put, Modifier.weight(1f), placeholder = { Text(t("ch_input")) }, maxLines = 6, shape = RoundedCornerShape(28.dp), isError = bytes > ChatClient.MAX_TEXT,
                    keyboardOptions = KeyboardOptions(KeyboardCapitalization.Sentences),
                    colors = TextFieldDefaults.colors(focusedIndicatorColor = Color.Transparent, unfocusedIndicatorColor = Color.Transparent, errorIndicatorColor = Color.Transparent),
                )
            }
            FilledIconButton({ val what = text; put(""); m.talk { it.write(id, what, secret, burn) } }, modifier = Modifier.size(56.dp), enabled = fits, shapes = IconButtonDefaults.shapes()) { Sym(R.drawable.ic_send, label = t("ch_send")) }
        }
    }
}

/** The 60 digits both devices show. */
@Composable
private fun NumberDialog(m: AppModel, chat: ChatClient, s: ChatState, who: String, close: () -> Unit) {
    val p = s.people[who] ?: return
    AlertDialog(
        onDismissRequest = close, icon = { Sym(R.drawable.ic_verified_user) }, title = { Text("${t("ch_number")} · ${p.name}") },
        text = {
            Column(Modifier.verticalScroll(rememberScrollState()), Arrangement.spacedBy(14.dp)) {
                if (p.new != null) Text(t("ch_key_new", p.name), color = MaterialTheme.colorScheme.error)
                Text(t("ch_number_hint"))
                SelectionContainer(Modifier.align(Alignment.CenterHorizontally)) {
                    Text(chat.number(who).split(" ").chunked(3).joinToString("\n") { it.joinToString("  ") }, style = MaterialTheme.typography.titleLarge, fontFamily = FontFamily.Monospace)
                }
                if (p.checked && p.new == null) Text(t("ch_checked"), color = MaterialTheme.colorScheme.primary)
                if (p.new != null) TextButton({ close(); m.talk { it.accept(who) } }) { Text(t("ch_key_accept"), color = MaterialTheme.colorScheme.error) }
            }
        },
        confirmButton = { TextButton({ close(); m.talk { if (p.new != null) it.accept(who); it.check(who) } }) { Text(t("ch_number_same")) } },
        dismissButton = { TextButton(close) { Text(t("cancel")) } },
    )
}

@Composable
private fun GroupDialog(title: String, s: ChatState, old: String, inside: Set<String>, close: () -> Unit, owner: String = "", done: (String, List<String>) -> Unit) {
    var name by remember { mutableStateOf(old) }
    var who by remember { mutableStateOf(inside - s.me) }
    AlertDialog(
        onDismissRequest = close, title = { Text(title) },
        text = {
            Column(Modifier.verticalScroll(rememberScrollState())) {
                OutlinedTextField(name, { name = it.short(40) }, Modifier.fillMaxWidth(), label = { Text(t("ch_group_name")) }, singleLine = true)
                s.people.filter { it.value.canGet }.forEach { (id, p) ->
                    fun turn() { who = if (id in who) who - id else who + id }
                    val free = id != owner // without the one who made it there is no group
                    Row(Modifier.fillMaxWidth().combinedClickable(free, onClick = ::turn), verticalAlignment = Alignment.CenterVertically) { Checkbox(id in who || !free, { turn() }, enabled = free); Text(p.name) }
                }
            }
        },
        confirmButton = { TextButton({ done(name, who.toList()) }, enabled = name.isNotBlank() && who.isNotEmpty(), shapes = ButtonDefaults.shapes()) { Text(title) } },
        dismissButton = { TextButton(close) { Text(t("cancel")) } },
    )
}

/** Another device wants to have the same settings everywhere: yes or no. */
@Composable
private fun SyncAsk(m: AppModel, s: ChatState, who: String) = Surface(Modifier.fillMaxWidth().padding(horizontal = 16.dp), MaterialTheme.shapes.extraLarge, MaterialTheme.colorScheme.tertiaryContainer) {
    Column(Modifier.padding(20.dp), Arrangement.spacedBy(12.dp)) {
        Text(t("ch_sync_ask", s.title(who)), style = MaterialTheme.typography.bodyLarge)
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            Button({ m.talk { it.joinSync(who) } }, shapes = ButtonDefaults.shapes()) { Text(t("ch_sync_yes")) }
            TextButton({ m.talk { it.refuseSync(who) } }, shapes = ButtonDefaults.shapes()) { Text(t("ch_sync_no")) }
        }
    }
}

/** This phone took part by itself, because its PC shares its settings from the start (v3.1.5). Said once, and one tap takes it back. */
@Composable
fun SyncNews(m: AppModel) {
    val s = m.chat?.takeIf { m.chatOn }?.state?.collectAsState()?.value ?: return
    if (s.sync.was == null) return
    Surface(Modifier.fillMaxWidth().padding(horizontal = 16.dp), MaterialTheme.shapes.extraLarge, MaterialTheme.colorScheme.tertiaryContainer) {
        Column(Modifier.padding(20.dp), Arrangement.spacedBy(12.dp)) {
            Text(t("ch_sync_new"), style = MaterialTheme.typography.bodyLarge)
            FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                Button({ m.talk { it.seenSync() } }, shapes = ButtonDefaults.shapes()) { Text(t("ch_sync_ok")) }
                TextButton(m::undoSync, shapes = ButtonDefaults.shapes()) { Text(t("ch_sync_undo")) }
            }
        }
    }
}

/** Whether there is something to say in [SyncNews]. */
@Composable
fun syncNews(m: AppModel) = m.chat?.takeIf { m.chatOn }?.state?.collectAsState()?.value?.sync?.was != null

/** Whether the settings are the same everywhere, right above everything that belongs to the PC. The rest stands on [SamePage]. */
@Composable
fun SyncHere(m: AppModel, open: (Page) -> Unit) {
    val chat = m.chat?.takeIf { m.chatOn } ?: return Rows { same(false, open) }
    val s by chat.state.collectAsState()
    Rows(t("ch_sync")) {
        switch(t("ch_sync"), s.sync.on, t("ch_sync_hint")) { on -> m.talk { if (on) it.startSync() else it.stopSync() } }
        row(t("chat_sync_pick"), t("chat_sync_pick_sub"), R.drawable.ic_devices) { open(Page.Same) }
    }
}

/** This phone agreed when only the messenger was shared (v2.9.5): the other settings too? [no]: the question comes by itself. */
@Composable
private fun MoreAsk(m: AppModel, no: Boolean) = Surface(Modifier.fillMaxWidth().padding(horizontal = 16.dp), MaterialTheme.shapes.extraLarge, MaterialTheme.colorScheme.tertiaryContainer) {
    Column(Modifier.padding(20.dp), Arrangement.spacedBy(12.dp)) {
        Text(t("ch_sync_more"), style = MaterialTheme.typography.bodyLarge)
        FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            Button({ m.talk { it.widenSync(true) } }, shapes = ButtonDefaults.shapes()) { Text(t("ch_sync_more_yes")) }
            if (no) TextButton({ m.talk { it.widenSync(false) } }, shapes = ButtonDefaults.shapes()) { Text(t("ch_sync_no")) }
        }
    }
}

/** This phone shares its settings with other devices. */
@Composable
fun shares(m: AppModel) = m.chat?.takeIf { m.chatOn }?.state?.collectAsState()?.value?.sync?.on == true

/** The way to [SamePage], with a word on how it stands. */
fun RowsScope.same(on: Boolean, open: (Page) -> Unit) {
    row(t("ch_sync"), if (on) t("ch_sync_in") else "", R.drawable.ic_devices) { open(Page.Same) }
}

/** The switch for the same settings on every device, who takes part, and what is shared. */
@Composable
fun SamePage(m: AppModel, padding: PaddingValues) {
    val p = m.prefs
    fun put(new: Prefs) = m.set(new, sync = false)
    val chat = m.chat?.takeIf { m.chatOn }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(16.dp)) {
        if (chat == null) item { Rows { note(t("ch_sync_hint")); note(t("ch_sync_need"), warn = true) } }
        else {
            item { Same(m, chat) }
            item {
                Rows(t("chat_sync_more")) {
                    for (topic in Prefs.topics) switch(t(TOPIC_NAMES.getValue(topic)), topic in p.chatSyncMore) { on -> put(p.copy(chatSyncMore = if (on) p.chatSyncMore + topic else p.chatSyncMore - topic)) }
                }
            }
            item {
                Rows(t("chat_sync_what")) {
                    for (name in Prefs.chatShared) switch(t(SYNC_NAMES.getValue(name)), name in p.chatSyncWhat) { on -> put(p.copy(chatSyncWhat = if (on) p.chatSyncWhat + name else p.chatSyncWhat - name)) }
                }
            }
        }
    }
}

@Composable
private fun Same(m: AppModel, chat: ChatClient) {
    val s by chat.state.collectAsState()
    Column(verticalArrangement = Arrangement.spacedBy(16.dp)) {
        SyncNews(m)
        s.asking.firstOrNull()?.let { SyncAsk(m, s, it) }
        if (s.sync.on && s.sync.wide != Wide.Yes) MoreAsk(m, s.sync.offersMore)
        Rows {
            switch(t("ch_sync"), s.sync.on, t("ch_sync_hint")) { on -> m.talk { if (on) it.startSync() else it.stopSync() } }
            if (s.sync.on) for ((who, part) in s.circleRows) free {
                Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    Column(Modifier.weight(1f)) {
                        Text(s.title(who), style = MaterialTheme.typography.bodyLarge)
                        Text(t(when (part) { Part.In -> "ch_sync_in"; Part.Waits -> "ch_sync_wait"; Part.Left -> "ch_sync_out" }), style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                    if (part != Part.In && s.canWrite(who)) TextButton({ m.talk { it.inviteSync(who) } }, shapes = ButtonDefaults.shapes()) { Text(t("ch_sync_invite")) }
                }
            }
        }
    }
}

private val TOPIC_NAMES = mapOf(
    "note" to "notifications", "line" to "push_live", "island" to "live_update", "road" to "road_title", "log" to "term_title", "ping" to "ping_title", "net" to "net_group", "news" to "cl_title",
    "update" to "upd_title", "app" to "settings_title", "voice" to "vo_title",
)

private val SYNC_NAMES = mapOf(
    "note" to "chat_note", "receipts" to "chat_receipts", "secret" to "chat_secret", "burn" to "chat_burn", "keep" to "chat_keep_days", "keys" to "chat_key_days",
    "shots" to "chat_shots", "shade" to "chat_shade", Circle.GROUPS to "ch_sync_groups",
)

/** What is protected, and what is not. */
@Composable
fun ChatSafePage(padding: PaddingValues) = LazyColumn(Modifier.fillMaxSize(), contentPadding = padding) {
    item { Rows { for (i in listOf(1, 2, 3, 4, 6, 5)) free { Text(t("ch_safe_$i"), style = MaterialTheme.typography.bodyLarge) } } }
}

@Composable
fun ChatSettingsPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    val p = m.prefs
    fun put(new: Prefs) = m.set(new, sync = false)
    var ask by remember { mutableStateOf(false) }
    if (ask) AlertDialog(
        onDismissRequest = { ask = false }, icon = { Sym(R.drawable.ic_delete) }, title = { Text(t("ch_wipe")) }, text = { Text(t("ch_wipe_ask")) },
        confirmButton = { TextButton({ ask = false; m.talk(ChatClient::wipe) }) { Text(t("remove"), color = MaterialTheme.colorScheme.error) } },
        dismissButton = { TextButton({ ask = false }) { Text(t("cancel")) } },
    )
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(16.dp)) {
        item {
            Rows {
                choice(t("chat_note"), p.chatNote, Prefs.chatNotes.map { it to t("chat_note_$it") }) { put(p.copy(chatNote = it)) }
                switch(t("chat_receipts"), p.chatReceipts) { put(p.copy(chatReceipts = it)) }
                switch(t("chat_secret"), p.chatSecret) { put(p.copy(chatSecret = it)) }
                choice(t("chat_burn"), p.chatBurn, ChatClient.BURN.map { it to t("ch_burn_$it") }) { put(p.copy(chatBurn = it)) }
                choice(t("chat_keep_days"), p.chatKeepDays, Prefs.chatKeeps.map { it to t(if (it == 0) "ch_burn_0" else "ch_day_$it") }) { put(p.copy(chatKeepDays = it)) }
                choice(t("chat_key_days"), p.chatKeyDays, ChatClient.KEY_DAYS.map { it to t("ch_day_$it") }) { put(p.copy(chatKeyDays = it)) }
                switch(t("chat_shots"), p.chatShots) { put(p.copy(chatShots = it)) }
                if (Build.VERSION.SDK_INT >= 33) switch(t("chat_shade"), p.chatShade) { put(p.copy(chatShade = it)) }
            }
        }
        item {
            val shares = shares(m)
            Rows {
                same(shares, open)
                row(t("ch_safe"), icon = R.drawable.ic_verified_user) { open(Page.ChatSafe) }
                row(t("ch_wipe"), icon = R.drawable.ic_delete, warn = true, end = 0) { ask = true }
            }
        }
    }
}
