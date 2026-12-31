@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.text.selection.SelectionContainer
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.FilterChip
import androidx.compose.material3.LinearWavyProgressIndicator
import androidx.compose.material3.ListItemDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.SegmentedListItem
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.LocalUriHandler
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.NewsAsk
import io.github.rheinwolf.steamidle.remote.core.NewsPost
import io.github.rheinwolf.steamidle.remote.core.NewsText
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.delay

private val side = Modifier.padding(horizontal = 16.dp)

/** Patch notes and news of the own games (v3.2.4). The PC collects them, the phone only asks the PC. */
@Composable
fun NewsPage(m: AppModel, page: Page.News, padding: PaddingValues, open: (Page) -> Unit) {
    val ask = m.newsAsk; val news = m.news; val one = page.appid > 0
    LaunchedEffect(page.appid) { m.showNews(if (ask.appid == page.appid) ask else NewsAsk(page.appid)) }
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(news?.running) { owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) { while (true) { delay(if (news?.running == true) 3000 else 30_000); m.followNews() } } }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = padding, verticalArrangement = Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
        item {
            Column(side.padding(bottom = 12.dp), Arrangement.spacedBy(8.dp)) {
                Search(ask.words, t("search_hint")) { m.showNews(ask.copy(words = it)) }
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp)) {
                    for (v in listOf("all", "patch", "news", "press")) if (v != "press" || news?.press == true) FilterChip(ask.view == v, { m.showNews(ask.copy(view = v)) }, { Text(t("nw_$v")) })
                }
                Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp)) {
                    FilterChip(ask.unread, { m.showNews(ask.copy(unread = !ask.unread)) }, { Text(t("nw_unread")) })
                    if (!one) FilterChip(ask.stars, { m.showNews(ask.copy(stars = !ask.stars)) }, { Text(t("nw_stars")) })
                }
                if (news != null) Note(t("nw_sum", number(news.total), number(news.unread)))
                if (m.newsBusy && news == null) LinearWavyProgressIndicator(Modifier.fillMaxWidth())
            }
        }
        val posts = news?.items.orEmpty()
        itemsIndexed(posts, key = { _, p -> p.id }) { i, p ->
            PostRow(p, i, posts.size, one) { open(Page.Post(p)) }
            if (i >= posts.size - 5) LaunchedEffect(posts.size) { m.moreNews() }
        }
        if (news != null) item {
            Column(side.padding(top = 12.dp), Arrangement.spacedBy(10.dp)) {
                if (posts.isEmpty() && one && news.error.isEmpty() && ask == NewsAsk(page.appid)) Note(t("nw_none"))
                if (posts.isEmpty() && !one && news.read == 0) Note(t("nw_empty"))
                if (!one || news.error.isNotEmpty()) news.line.takeIf { it.isNotEmpty() }?.let { Note(it) }
                if (!one) Row(Modifier.horizontalScroll(rememberScrollState()), Arrangement.spacedBy(8.dp)) {
                    if (m.can("game_toggle")) FilledTonalButton(m::lookForNews, enabled = !news.running, shapes = ButtonDefaults.shapes()) { Text(t("nw_look")) }
                    OutlinedButton(m::readAllNews, enabled = news.unread > 0, shapes = ButtonDefaults.shapes()) { Text(t("nw_read_all")) }
                }
            }
        }
    }
}

@Composable
private fun PostRow(p: NewsPost, index: Int, count: Int, one: Boolean, open: () -> Unit) {
    val c = MaterialTheme.colorScheme
    SegmentedListItem(
        onClick = open, shapes = ListItemDefaults.segmentedShapes(index, count), modifier = side,
        colors = ListItemDefaults.segmentedColors(containerColor = c.surfaceContainer, contentColor = if (p.read) c.onSurfaceVariant else c.onSurface),
        leadingContent = if (one) null else ({ Art(small(p.appid), p.game, Modifier.width(100.dp).height(47.dp).clip(MaterialTheme.shapes.medium)) }),
        overlineContent = { Text(listOf(day(p.date), t("nw_${p.kind}")).joinToString(" · "), maxLines = 1, overflow = TextOverflow.Ellipsis) },
        supportingContent = if (one) null else ({ Text((if (p.star) "★ " else "") + p.game, maxLines = 1, overflow = TextOverflow.Ellipsis) }),
    ) { Text((if (p.read) "" else "● ") + p.title, style = MaterialTheme.typography.titleMedium, fontWeight = if (p.read) FontWeight.Normal else null, maxLines = 3, overflow = TextOverflow.Ellipsis) }
}

/** One post, as plain text. */
@Composable
fun PostPage(m: AppModel, first: NewsPost, padding: PaddingValues) {
    var text by remember { mutableStateOf<NewsText?>(null) }
    var busy by remember { mutableStateOf(true) }
    LaunchedEffect(first.id) {
        text = m.newsPost(first.appid, first.id)
        busy = false
        if (text?.opens == true && text?.post?.read == false) m.readNews(first)
    }
    val p = m.news?.items?.firstOrNull { it.id == first.id } ?: first
    val c = MaterialTheme.colorScheme; val links = LocalUriHandler.current; val type = MaterialTheme.typography
    Column(Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(padding).then(side), Arrangement.spacedBy(12.dp)) {
        SelectionContainer {
            Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                Text(text?.post?.title ?: p.title, style = type.headlineSmall)
                Text(listOf(day(p.date), t("nw_${p.kind}"), p.source).filter { it.isNotEmpty() }.joinToString(" · "), style = type.labelLarge, color = c.onSurfaceVariant)
                val blocks = text?.blocks ?: listOf(NewsText.Block("p", p.text)).filter { it.text.isNotEmpty() }
                blocks.forEach { b ->
                    when (b.kind) {
                        "h" -> Text(b.text, Modifier.padding(top = 8.dp), style = type.titleLarge)
                        "li" -> Row(Modifier.padding(start = 8.dp), Arrangement.spacedBy(10.dp)) { Text("•", style = type.bodyLarge); Text(b.text, Modifier.weight(1f), style = type.bodyLarge) }
                        "q" -> Text(b.text, Modifier.padding(start = 16.dp), style = type.bodyLarge, color = c.onSurfaceVariant)
                        else -> Text(b.text, style = type.bodyLarge)
                    }
                }
            }
        }
        if (busy) { Note(t("nw_loading")); LinearWavyProgressIndicator(Modifier.fillMaxWidth()) }
        else if (text != null && text?.blocks.isNullOrEmpty()) Note(t("nw_no_text"))
        else if (text?.cut == true) Note(t("nw_cut"))
        if (!m.demo && p.url.isNotEmpty()) FilledTonalButton({ links.openUri(p.url) }, shapes = ButtonDefaults.shapes()) { Text(t("nw_web")) }
        if (m.can("game_toggle")) OutlinedButton({ m.starNews(p.appid, !p.star) }, shapes = ButtonDefaults.shapes()) { Text(t(if (p.star) "nw_unstar" else "nw_star")) }
        OutlinedButton({ m.readNews(p, !p.read) }, shapes = ButtonDefaults.shapes()) { Text(t(if (p.read) "nw_mark_unread" else "nw_mark_read")) }
        Spacer(Modifier.height(8.dp))
    }
}
