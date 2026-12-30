package io.github.rheinwolf.steamidle.remote

import androidx.compose.ui.semantics.SemanticsActions
import androidx.compose.ui.semantics.SemanticsNode
import androidx.compose.ui.semantics.getOrNull
import androidx.compose.ui.test.SemanticsMatcher
import androidx.compose.ui.test.SemanticsNodeInteractionsProvider
import androidx.compose.ui.text.TextLayoutResult
import io.github.rheinwolf.steamidle.remote.core.Lock
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.core.Texts
import java.io.File

/** The test machine has no security chip. */
object Plain : Lock {
    override fun seal(plain: ByteArray) = plain
    override fun open(sealed: ByteArray) = sealed
}

fun store(folder: File) = Store(folder, Plain)

private fun layout(n: SemanticsNode): TextLayoutResult? =
    ArrayList<TextLayoutResult>().also { n.config.getOrNull(SemanticsActions.GetTextLayoutResult)?.action?.invoke(it) }.firstOrNull()

/** Texts on the screen with a line that ends inside a word; in writing without spaces: with lines of one or two signs. */
fun SemanticsNodeInteractionsProvider.crushed(): List<String> = onAllNodes(SemanticsMatcher.keyIsDefined(SemanticsActions.GetTextLayoutResult), useUnmergedTree = true).fetchSemanticsNodes().mapNotNull(::layout).filter { l ->
    val text = l.layoutInput.text.text; val dense = Texts.language in setOf("ja", "ko", "zh-CN", "zh-TW", "th")
    (0 until l.lineCount - 1).any { i ->
        val end = l.getLineEnd(i)
        if (dense) end - l.getLineStart(i) < 3 else text[end - 1].isLetter() && text[end].isLetter()
    }
}.map { it.layoutInput.text.text }
