package io.github.rheinwolf.steamidle.remote.core

import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import okhttp3.HttpUrl.Companion.toHttpUrl
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.RequestBody.Companion.toRequestBody
import org.json.JSONObject
import java.io.IOException
import java.util.concurrent.TimeUnit

/** One PC over the remote API. Still to come from the Flutter app: pinned certificate, one-time codes, the way on the road. */
class Api(private val base: String, private val code: String) {
    private val http = OkHttpClient.Builder().callTimeout(10, TimeUnit.SECONDS).build()

    private suspend fun call(path: String, query: Map<String, String> = emptyMap(), body: JSONObject? = null): JSONObject = withContext(Dispatchers.IO) {
        val url = "$base/api/v1/$path".toHttpUrl().newBuilder().apply { query.forEach { (k, v) -> addQueryParameter(k, v) } }.build()
        val request = Request.Builder().url(url).header("Authorization", "Bearer $code")
        if (body != null) request.post(body.toString().toRequestBody("application/json".toMediaType()))
        http.newCall(request.build()).execute().use { r ->
            val json = runCatching { JSONObject(r.body.string()) }.getOrElse { JSONObject() }
            if (!r.isSuccessful) throw IOException(json.text("error").ifEmpty { "HTTP ${r.code}" })
            json
        }
    }

    suspend fun status() = Status(call("status"))
    suspend fun details() = call("details")
    suspend fun game(appid: Int) = call("game", mapOf("appid" to "$appid"))
    suspend fun achievements(appid: Int) = call("achievements", mapOf("appid" to "$appid")).list("items")
    suspend fun games(list: GameList, filter: String, query: String): Pair<Int, List<Game>> {
        val j = call("games", mapOf("list" to list.api, "filter" to filter, "q" to query, "offset" to "0", "limit" to "100"))
        return j.optInt("total") to j.list("items").map(::Game)
    }
    suspend fun action(name: String, extra: Map<String, Any> = emptyMap()): String =
        call("action", body = JSONObject(extra).put("action", name)).text("message")
}
