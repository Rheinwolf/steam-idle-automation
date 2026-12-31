package io.github.rheinwolf.steamidle.remote.ui

import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.repeatOnLifecycle
import io.github.rheinwolf.steamidle.remote.core.Pulse

/** As long as somebody looks at the page: [load], and again with every change on the PC (v3.7.1). Where the PC cannot wait for one, every [millis]. */
@Composable
fun Follow(vararg keys: Any?, millis: () -> Long = { 30_000 }, load: suspend () -> Unit) {
    val owner = LocalLifecycleOwner.current
    LaunchedEffect(*keys) {
        owner.lifecycle.repeatOnLifecycle(Lifecycle.State.RESUMED) {
            val pulse = Pulse()
            while (true) { pulse.next { load() }; pulse.rest(millis()) }
        }
    }
}
