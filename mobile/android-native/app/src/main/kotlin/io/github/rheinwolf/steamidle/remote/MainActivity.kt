package io.github.rheinwolf.steamidle.remote

import android.content.Intent
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.viewModels
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.lifecycle.viewmodel.initializer
import androidx.lifecycle.viewmodel.viewModelFactory
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.ui.App
import io.github.rheinwolf.steamidle.remote.ui.AppTheme
import io.github.rheinwolf.steamidle.remote.watch.LineService
import io.github.rheinwolf.steamidle.remote.watch.Notes
import io.github.rheinwolf.steamidle.remote.watch.Watching
import io.github.rheinwolf.steamidle.remote.watch.news

class MainActivity : ComponentActivity() {
    private val model: AppModel by viewModels {
        val app = application
        viewModelFactory {
            initializer {
                AppModel(Store.of(app), object : Phone {
                    override fun sync() = Watching.sync(app)
                    override val lineRuns get() = LineService.running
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
        setContent {
            val dark = when (model.prefs.scheme) { "light" -> false; "dark" -> true; else -> isSystemInDarkTheme() }
            AppTheme(dark, wallpaper = model.prefs.wallpaper) { App(model) }
        }
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        follow(intent)
    }

    /** A tap on the notification of a message leads to its chat. */
    private fun follow(intent: Intent) {
        model.openChat(intent.getStringExtra(Notes.EXTRA_PC) ?: return, intent.getStringExtra(Notes.EXTRA_CHAT).orEmpty())
    }
}
