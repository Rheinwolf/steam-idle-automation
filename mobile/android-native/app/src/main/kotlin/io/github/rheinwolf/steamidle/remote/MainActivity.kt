package io.github.rheinwolf.steamidle.remote

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.viewModels
import androidx.lifecycle.viewmodel.initializer
import androidx.lifecycle.viewmodel.viewModelFactory
import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.Texts
import io.github.rheinwolf.steamidle.remote.ui.App
import io.github.rheinwolf.steamidle.remote.ui.AppTheme

class MainActivity : ComponentActivity() {
    // Preview of the new look: talks to mobile/tool/fake_pc.py; pairing moves over from the Flutter app next.
    private val model: PcModel by viewModels { viewModelFactory { initializer { PcModel(Api("http://10.0.2.2:8765", "TESTTEST")) } } }

    override fun onCreate(savedInstanceState: Bundle?) {
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)
        Texts.load(this)
        setContent { AppTheme { App(model) } }
    }
}
