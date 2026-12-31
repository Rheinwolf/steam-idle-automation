package io.github.rheinwolf.steamidle.remote.ui

import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.util.Base64
import androidx.compose.foundation.Image
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.grid.GridCells
import androidx.compose.foundation.lazy.grid.GridItemSpan
import androidx.compose.foundation.lazy.grid.LazyVerticalGrid
import androidx.compose.foundation.lazy.grid.itemsIndexed
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.material3.FilterChip
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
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
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.Pulse
import io.github.rheinwolf.steamidle.remote.core.Reach
import io.github.rheinwolf.steamidle.remote.core.Shot
import io.github.rheinwolf.steamidle.remote.core.ShotAlbum
import io.github.rheinwolf.steamidle.remote.core.ShotAsk
import io.github.rheinwolf.steamidle.remote.core.ShotPage
import io.github.rheinwolf.steamidle.remote.core.ShotRow
import io.github.rheinwolf.steamidle.remote.core.sizeText
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

private val side = Modifier.padding(horizontal = 16.dp)

/** What the PC said, as long as the page is open. The phone keeps nothing of it. */
private class ShotTable(private val m: AppModel) {
    var page by mutableStateOf<ShotPage?>(null); private set
    var items by mutableStateOf<List<ShotRow>>(emptyList()); private set
    /** counts what was started from here: the page looks at once */
    var round by mutableIntStateOf(0); private set
    private var asked: ShotAsk? = null
    private var shown: ShotAsk? = null

    suspend fun load(ask: ShotAsk, offset: Int = 0): ShotPage? {
        asked = ask
        val same = shown == ask
        val got = m.shots(ask, offset, if (offset == 0 && same) items.size.coerceIn(50, 200) else 50) ?: return null
        if (asked != ask) return null // something else is wanted by now
        shown = ask; page = got
        items = (if (offset > 0) items.take(offset) + got.items else got.items + (if (same) items.drop(got.items.size) else emptyList()).take(maxOf(0, got.total - got.items.size))).distinctBy { it.game }
        return got
    }

    suspend fun more() { val ask = shown ?: return; if (ask == asked && items.size < (page?.total ?: 0)) load(ask, items.size) }
    suspend fun copy() { if (m.command("shots_save", quiet = true)) round++ }
}

/** The lines under the switches: does the PC copy by itself, how many are there, and how did its last look end? */
fun shotState(p: ShotPage): List<String> = listOfNotNull(
    t(if (p.on) "sh_on" else "sh_off"),
    if (p.loaded) t("sh_sum", number(p.shots), number(p.saved)) + " · " + sizeText(p.size) else null,
    if (p.last.at > 0) moment(p.last.at) + ": " + t("sh_result", number(p.last.done), sizeText(p.last.size)) + (if (p.last.bad > 0) " · " + t("sh_problems", number(p.last.bad)) else "") else null,
)

/** The screenshots (v3.3.8): which game has how many and how many have a copy; a phone that may control can have the new ones copied. */
@Composable
fun ShotsPage(m: AppModel, padding: PaddingValues, open: (Page) -> Unit) {
    var show by rememberSaveable { mutableStateOf(ShotAsk.ALL) }
    var words by rememberSaveable { mutableStateOf("") }
    val ask = ShotAsk(show, words)
    val table = remember(m.openId) { ShotTable(m) }; val p = table.page; val scope = rememberCoroutineScope()
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(table, ask, table.round, m.shotsOn) {
        if (m.shotsOn) owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            if (ask.words.isNotEmpty()) delay(250) // still typing
            val pulse = Pulse()
            while (true) { val got = pulse.next { table.load(ask) }; pulse.rest(if (got?.busy == false) 30_000 else if (m.reach == Reach.Cloudflare) 6000 else 2000) }
        }
    }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding) {
        item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(words, t("fc_search")) { words = it }
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp), Alignment.CenterVertically) {
                    for (key in ShotAsk.SHOWS) FilterChip(show == key, { show = key }, {
                        val n = when (key) { ShotAsk.OPEN -> p?.open; ShotAsk.SAVED -> p?.copied; else -> p?.games }
                        Text(t("sh_show_$key") + if (n == null) "" else " (${number(n)})")
                    })
                }
            }
        }
        item {
            Rows(modifier = side.padding(bottom = 12.dp)) {
                if (p == null) return@Rows note("…")
                if (p.error.isNotEmpty()) note(t("sh_err_${p.error}"), warn = true)
                shotState(p).forEach { note(it) }
                if (p.running) note(t("sh_running"))
                else if (m.can("shots_save")) row(t("sh_now"), icon = R.drawable.ic_download, end = 0) { scope.launch { table.copy() } }
            }
        }
        itemsIndexed(table.items, key = { _, r -> r.game }) { i, r ->
            Line(r) { open(Page.ShotsOf(r.game, r.name)) }
            if (i >= table.items.size - 5) LaunchedEffect(table.items.size) { table.more() } // the next part comes before the end is reached
        }
        if (p != null && p.total == 0 && p.loaded) item { Note(t(if (p.games == 0) "sh_none" else "cl_empty"), modifier = side) }
        item { Note(t(if (p?.pics == true) "sh_phone_pics" else "sh_phone"), modifier = side.padding(top = 12.dp)) }
    }
}

/** One plain line: the game and its pictures on the left, the newest one and the room they take on the right. */
@Composable
private fun Line(r: ShotRow, open: () -> Unit) {
    val c = MaterialTheme.colorScheme
    Surface(onClick = open, color = c.surface) {
        Row(side.fillMaxWidth().padding(vertical = 8.dp), Arrangement.spacedBy(12.dp)) {
            Column(Modifier.weight(1f)) {
                Text(r.name, style = MaterialTheme.typography.bodyLarge)
                Text(t("sh_count", number(r.count), number(r.saved)), style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
                if (r.kept > 0) Text(t("sh_kept", number(r.kept)), style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
            }
            Column(horizontalAlignment = Alignment.End) {
                Text(moment(r.last), style = MaterialTheme.typography.bodyLarge)
                Text(sizeText(r.size), style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
            }
        }
    }
}

/** The screenshots of one game: small pictures side by side, or only their dates if the PC keeps the pictures to itself. */
@Composable
fun ShotsOfPage(m: AppModel, game: String, padding: PaddingValues) {
    var album by remember(game, m.openId) { mutableStateOf<ShotAlbum?>(null) }
    var items by remember(game, m.openId) { mutableStateOf<List<Shot>>(emptyList()) }
    suspend fun load() {
        val from = items.size
        val got = m.shotsOf(game, from) ?: return
        if (items.size == from) { album = got; items = items + got.items }
    }
    LaunchedEffect(game, m.openId, m.shotsOn) { while (m.shotsOn && album == null) { load(); if (album == null) delay(3000) } }
    val a = album
    LazyVerticalGrid(
        if (a?.pics == true) GridCells.Adaptive(150.dp) else GridCells.Fixed(1), side.fillMaxSize(), contentPadding = padding,
        verticalArrangement = Arrangement.spacedBy(12.dp), horizontalArrangement = Arrangement.spacedBy(12.dp),
    ) {
        if (a == null) item(span = { GridItemSpan(maxLineSpan) }) { Note("…") }
        else if (!a.pics) item(span = { GridItemSpan(maxLineSpan) }) { Note(t("sh_no_pics")) }
        itemsIndexed(items) { i, s ->
            Picture(s, a?.pics == true)
            if (i >= items.size - 4 && items.size < (a?.total ?: 0)) LaunchedEffect(items.size) { load() }
        }
        if (a != null && a.total == 0) item(span = { GridItemSpan(maxLineSpan) }) { Note(t("cl_empty")) }
    }
}

@Composable
private fun Picture(s: Shot, pics: Boolean) {
    val c = MaterialTheme.colorScheme; val whenTaken = moment(s.at)
    Column(verticalArrangement = Arrangement.spacedBy(4.dp)) {
        if (pics) Box(Modifier.fillMaxWidth().aspectRatio(16f / 9).clip(MaterialTheme.shapes.medium)) {
            val image = remember(s.pic) { smallPicture(s.pic)?.asImageBitmap() }
            Surface(Modifier.fillMaxSize(), color = c.surfaceContainerHighest) {}
            if (image != null) Image(image, whenTaken, Modifier.fillMaxSize(), contentScale = ContentScale.Crop)
        }
        Text(whenTaken, style = MaterialTheme.typography.bodyLarge)
        Text(t(if (s.saved) "sh_show_saved" else "sh_show_open") + " · " + sizeText(s.size), style = MaterialTheme.typography.bodyMedium, color = c.onSurfaceVariant)
    }
}

/** null = there is none, it is broken, or it claims to be larger than a small picture ever is. */
fun smallPicture(text: String): Bitmap? = runCatching {
    if (text.isEmpty()) return null
    val data = Base64.decode(text, Base64.DEFAULT)
    val size = BitmapFactory.Options().apply { inJustDecodeBounds = true }
    BitmapFactory.decodeByteArray(data, 0, data.size, size)
    if (size.outWidth !in 1..1024 || size.outHeight !in 1..1024) null else BitmapFactory.decodeByteArray(data, 0, data.size)
}.getOrNull()
