package io.github.rheinwolf.steamidle.remote.watch

import android.os.Build
import android.service.quicksettings.Tile
import android.service.quicksettings.TileService
import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.Store
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import java.io.IOException

/** Playtime on the main PC (in the demo: on the invented one) from Android's quick settings: shows whether it runs, a tap starts or stops it. */
class PlayTile : TileService() {
    private val scope = CoroutineScope(SupervisorJob() + Dispatchers.Main)
    private var job: Job? = null
    private var runs: Boolean? = null

    private suspend fun api(): Pair<Pc, Api>? = withContext(Dispatchers.IO) {
        val store = Store.of(this@PlayTile)
        val prefs = store.prefs()
        Api.use(prefs)
        val pcs = store.inView()
        val pc = pcs.firstOrNull { it.id == prefs.startPc(pcs.map { p -> p.id }) } ?: pcs.firstOrNull { it.id == prefs.lastOpen } ?: pcs.firstOrNull()
        pc?.let { it to news(this@PlayTile, store).api(it) }
    }

    override fun onStartListening() { job?.cancel(); job = scope.launch { look() } }

    private suspend fun look() {
        val (pc, api) = api() ?: return paint(null, t("add_pc"))
        try {
            val s = api.status(); val p = s.playtime
            paint(p.running.takeIf { s.me?.may("playtime_start") != false }, "${pc.name} · ${Math.round(p.progress * 100)} %")
        } catch (_: IOException) {
            paint(null, pc.name)
        }
    }

    private fun paint(on: Boolean?, text: String) {
        runs = on
        qsTile?.apply {
            state = when (on) { null -> Tile.STATE_UNAVAILABLE; true -> Tile.STATE_ACTIVE; false -> Tile.STATE_INACTIVE }
            label = t("sec_playtime")
            if (Build.VERSION.SDK_INT >= 29) subtitle = text else if (text.isNotEmpty()) label = text
            updateTile()
        }
    }

    override fun onClick() {
        val on = runs ?: return
        if (isLocked) unlockAndRun { press(on) } else press(on)
    }

    private fun press(on: Boolean) {
        job?.cancel()
        job = scope.launch {
            val (pc, api) = api() ?: return@launch
            paint(!on, pc.name)
            try { api.action(if (on) "playtime_stop" else "playtime_start") } catch (_: IOException) { }
            delay(800)
            look()
        }
    }

    override fun onDestroy() { scope.cancel(); super.onDestroy() }
}
