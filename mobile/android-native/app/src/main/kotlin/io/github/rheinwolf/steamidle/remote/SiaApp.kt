package io.github.rheinwolf.steamidle.remote

import android.app.Application
import android.os.Build
import android.provider.Settings
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.core.ThisPhone

class SiaApp : Application() {
    override fun onCreate() {
        super.onCreate()
        Texts.load(this)
        if (Build.VERSION.SDK_INT >= 25) Settings.Global.getString(contentResolver, Settings.Global.DEVICE_NAME)?.trim()?.ifEmpty { null }?.let { ThisPhone.name = it }
    }
}
