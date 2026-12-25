package io.github.rheinwolf.steamidle.remote

import android.app.Application
import io.github.rheinwolf.steamidle.remote.core.Texts

class SiaApp : Application() {
    override fun onCreate() {
        super.onCreate()
        Texts.load(this)
    }
}
