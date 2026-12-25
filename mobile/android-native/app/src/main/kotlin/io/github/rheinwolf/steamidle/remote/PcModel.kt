package io.github.rheinwolf.steamidle.remote

import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import io.github.rheinwolf.steamidle.remote.core.Api
import io.github.rheinwolf.steamidle.remote.core.Game
import io.github.rheinwolf.steamidle.remote.core.GameList
import io.github.rheinwolf.steamidle.remote.core.Status
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.Job
import kotlinx.coroutines.launch
import org.json.JSONObject
import java.io.IOException

/** What the pages show about the open PC. */
class PcModel(private val api: Api) : ViewModel() {
    var status by mutableStateOf<Status?>(null); private set
    var details by mutableStateOf<JSONObject?>(null); private set
    var online by mutableStateOf(true); private set
    var message by mutableStateOf<String?>(null)

    var list by mutableStateOf(GameList.Playtime); private set
    var filter by mutableStateOf("all"); private set
    var query by mutableStateOf(""); private set
    var total by mutableStateOf(0); private set
    var items by mutableStateOf<List<Game>>(emptyList()); private set
    private var listJob: Job? = null

    private suspend fun <T> ask(block: suspend () -> T): T? = try {
        block().also { online = true }
    } catch (e: CancellationException) {
        throw e
    } catch (_: IOException) {
        online = false
        null
    }

    suspend fun refresh() { ask { api.status() }?.let { status = it } }
    suspend fun loadDetails() { ask { api.details() }?.let { details = it } }
    suspend fun game(appid: Int) = ask { api.game(appid) }
    suspend fun achievements(appid: Int) = ask { api.achievements(appid) }.orEmpty()

    fun show(l: GameList = list, f: String = if (l == list) filter else "all", q: String = if (l == list) query else "") {
        list = l; filter = f; query = q
        listJob?.cancel()
        listJob = viewModelScope.launch { ask { api.games(l, f, q) }?.let { (n, found) -> total = n; items = found } }
    }

    fun act(name: String, extra: Map<String, Any> = emptyMap()) {
        viewModelScope.launch {
            message = try { api.action(name, extra) } catch (e: IOException) { e.message }
            refresh()
        }
    }
}
