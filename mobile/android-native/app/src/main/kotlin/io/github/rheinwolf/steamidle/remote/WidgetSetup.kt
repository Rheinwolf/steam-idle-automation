package io.github.rheinwolf.steamidle.remote

import android.appwidget.AppWidgetManager
import android.content.Intent
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.lifecycle.lifecycleScope
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Prefs
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.core.WidgetLook
import io.github.rheinwolf.steamidle.remote.ui.AppTheme
import io.github.rheinwolf.steamidle.remote.ui.BarsLike
import io.github.rheinwolf.steamidle.remote.ui.WidgetPage
import io.github.rheinwolf.steamidle.remote.watch.Widgets
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

/** The settings of one widget: from the home screen (press and hold the widget) or from the settings of the app. */
class WidgetSetup : ComponentActivity() {
    private class Now(val prefs: Prefs, val pcs: List<Pc>, val look: WidgetLook)

    override fun onCreate(savedInstanceState: Bundle?) {
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)
        val id = intent.getIntExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, 0)
        // Android before 12 asks right after placing it and takes the widget away again without this answer
        setResult(RESULT_OK, Intent().putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, id))
        if (id !in Widgets.ids(this)) return finish() // any app may call this page, but only our own widgets have one
        var now by mutableStateOf<Now?>(null)
        val store = Store.of(this)
        lifecycleScope.launch { now = withContext(Dispatchers.IO) { Now(store.prefs(), store.inView(), store.look(id)) } }
        setContent {
            val n = now ?: return@setContent
            val dark = when (n.prefs.scheme) { "light" -> false; "dark" -> true; else -> isSystemInDarkTheme() }
            BarsLike(dark)
            AppTheme(dark, wallpaper = n.prefs.wallpaper) {
                WidgetPage(id, n.look, n.pcs, ::finish) { look ->
                    now = Now(n.prefs, n.pcs, look)
                    line.launch { store.save(id, look); Widgets.refresh(applicationContext) }
                }
            }
        }
    }

    private companion object {
        /** One after the other, and to the end even if the page is closed at once. */
        val line = CoroutineScope(SupervisorJob() + Dispatchers.IO.limitedParallelism(1))
    }
}
