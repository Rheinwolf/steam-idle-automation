package io.github.rheinwolf.steamidle.remote

import android.content.Intent
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.viewModels
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.lifecycle.lifecycleScope
import androidx.lifecycle.viewmodel.initializer
import androidx.lifecycle.viewmodel.viewModelFactory
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.ui.App
import io.github.rheinwolf.steamidle.remote.ui.AppTheme
import io.github.rheinwolf.steamidle.remote.ui.Page
import io.github.rheinwolf.steamidle.remote.watch.LineService
import io.github.rheinwolf.steamidle.remote.watch.Notes
import io.github.rheinwolf.steamidle.remote.watch.Updater
import io.github.rheinwolf.steamidle.remote.watch.Watching
import io.github.rheinwolf.steamidle.remote.watch.news
import io.github.rheinwolf.steamidle.remote.watch.vpn
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch

class MainActivity : ComponentActivity() {
    private val model: AppModel by viewModels {
        val app = application
        viewModelFactory {
            initializer {
                AppModel(Store.of(app), object : Phone {
                    override fun sync() { Watching.sync(app); Updater.sync(app) }
                    override val lineRuns get() = LineService.running
                    override val vpn get() = app.vpn
                    override suspend fun check() = news(app).checkAll()
                    override fun readChat(pc: String, chat: String) = Notes.readChat(app, pc, chat)
                })
            }
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)
        if (savedInstanceState == null) follow(intent)
        lifecycleScope.launch(Dispatchers.IO) { Updater.sync(applicationContext) }
        setContent {
            val dark = when (model.prefs.scheme) { "light" -> false; "dark" -> true; else -> isSystemInDarkTheme() }
            AppTheme(dark, wallpaper = model.prefs.wallpaper) { App(model) }
        }
    }

    // an update by itself waits until nobody looks at the app
    override fun onStart() { super.onStart(); Updater.visible = true }
    override fun onStop() { Updater.visible = false; model.away(); super.onStop() }

    override fun onNewIntent(intent: Intent) { super.onNewIntent(intent); follow(intent) }
    /** A tap on the message about a new version leads to its page, one about a letter to its chat. */
    private fun follow(intent: Intent?) {
        if (intent?.getStringExtra(PAGE) == CHANGES) model.jump = Page.ChangeLog
        intent?.getStringExtra(Notes.EXTRA_PC)?.let { model.openChat(it, intent.getStringExtra(Notes.EXTRA_CHAT).orEmpty()) }
    }

    companion object { const val PAGE = "page"; const val CHANGES = "changes" }
}
