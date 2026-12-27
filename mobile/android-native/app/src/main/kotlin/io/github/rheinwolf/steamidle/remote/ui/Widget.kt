@file:OptIn(ExperimentalMaterial3Api::class, ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import android.appwidget.AppWidgetManager
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.os.Build
import android.widget.FrameLayout
import android.widget.RemoteViews
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.FilledTonalIconButton
import androidx.compose.material3.IconButtonDefaults
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.unit.dp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.lifecycle.compose.LifecycleResumeEffect
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.WidgetSetup
import io.github.rheinwolf.steamidle.remote.core.Pc
import io.github.rheinwolf.steamidle.remote.core.WidgetLook
import io.github.rheinwolf.steamidle.remote.core.t
import io.github.rheinwolf.steamidle.remote.watch.Widget
import io.github.rheinwolf.steamidle.remote.watch.Widgets

/** In the settings of the app: put a widget on the home screen, and the way to the settings of those that are there. */
@Composable
fun WidgetRows() {
    val context = LocalContext.current
    var ids by remember { mutableStateOf(emptyList<Int>()) }
    LifecycleResumeEffect(Unit) { ids = Widgets.ids(context); onPauseOrDispose { } }
    Rows(t("wg_title")) {
        note(t("wg_hint"))
        if (context.mayPin) row(t("wg_add"), icon = R.drawable.ic_add, end = 0) { AppWidgetManager.getInstance(context)?.requestPinAppWidget(ComponentName(context, Widget::class.java), null, null) }
        ids.forEachIndexed { i, id ->
            row(t("wg_one", i + 1), t("tab_settings"), R.drawable.ic_dashboard) { context.startActivity(Intent(context, WidgetSetup::class.java).putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, id)) }
        }
    }
}

private val Context.mayPin get() = Build.VERSION.SDK_INT >= 26 && AppWidgetManager.getInstance(this)?.isRequestPinAppWidgetSupported == true

/** The settings of one widget, with the real thing on top. */
@Composable
fun WidgetPage(id: Int, look: WidgetLook, pcs: List<Pc>, back: () -> Unit, put: (WidgetLook) -> Unit) = Scaffold(topBar = {
    TopAppBar({ Text(t("wg_title")) }, navigationIcon = { FilledTonalIconButton(back, modifier = Modifier.padding(horizontal = 8.dp), shapes = IconButtonDefaults.shapes()) { Sym(R.drawable.ic_arrow_back, label = t("back")) } })
}) { inner ->
    var more by rememberSaveable { mutableStateOf(false) }
    LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(top = inner.calculateTopPadding() + 4.dp, bottom = inner.calculateBottomPadding() + 16.dp), verticalArrangement = Arrangement.spacedBy(16.dp)) {
        item { Sample(id, look) }
        item { Rows { basics(look, pcs, put) } }
        item {
            Rows {
                row(t("ios_advanced"), end = if (more) R.drawable.ic_expand_less else R.drawable.ic_expand_more) { more = !more }
                if (more) extras(look, put)
            }
        }
    }
}

private fun best(label: String) = "$label ${t("ios_recommended")}"

private fun RowsScope.basics(look: WidgetLook, pcs: List<Pc>, put: (WidgetLook) -> Unit) {
    if (pcs.size > 1) choice(t("wg_pc"), look.pc.takeIf { id -> pcs.any { it.id == id } } ?: "auto", listOf("auto" to best(t("wg_main"))) + pcs.map { it.id to it.name }) { put(look.copy(pc = it)) }
    choice(t("w_choice"), look.part, WidgetLook.parts.map { it to if (it == "all") t("wg_all") else t("sec_$it") }) { put(look.copy(part = it)) }
    switch(t("w_covers"), look.covers) { put(look.copy(covers = it)) }
    switch(t("wg_button"), look.button, if (look.part == "achievements") t("wg_button_ach") else "") { put(look.copy(button = it)) }
    choice(t("ios_scheme"), look.scheme, listOf("system" to t("scheme_system"), "light" to t("ios_scheme_light"), "dark" to t("ios_scheme_dark"))) { put(look.copy(scheme = it)) }
}

private fun RowsScope.extras(look: WidgetLook, put: (WidgetLook) -> Unit) {
    if (Build.VERSION.SDK_INT >= 31) switch(t("wallpaper"), look.wallpaper) { put(look.copy(wallpaper = it)) }
    slider(t("wg_clear"), look.clear.toFloat(), 0f..100f, 5f, { "${it.toInt()} %" }) { put(look.copy(clear = it.toInt())) }
    slider(t("wg_size"), look.size.toFloat(), 80f..140f, 5f, { "${it.toInt()} %" }) { put(look.copy(size = it.toInt())) }
    slider(t("wg_games"), look.games.toFloat(), 0f..12f, 1f, { "${it.toInt()}" }) { put(look.copy(games = it.toInt())) }
    choice(t("wg_order"), look.order, WidgetLook.orders.map { it to t("wg_order_$it") }) { put(look.copy(order = it)) }
    choice(t("wg_value"), look.value, WidgetLook.values.map { it to t("wg_value_$it") }) { put(look.copy(value = it)) }
    if (look.covers) switch(t("wg_fill"), look.fill) { put(look.copy(fill = it)) }
    switch(t("wg_name"), look.name) { put(look.copy(name = it)) }
    switch(t("k_eta"), look.eta) { put(look.copy(eta = it)) }
    switch(t("wg_time"), look.time) { put(look.copy(time = it)) }
    switch(t("wg_refresh"), look.refresh) { put(look.copy(refresh = it)) }
    choice(t("wg_tap"), look.tap, listOf("page" to t("wg_tap_page"), "home" to t("wg_tap_home"))) { put(look.copy(tap = it)) }
    choice(t("wg_every"), look.every, WidgetLook.paces.map { it to if (it == 0) t("wg_never") else if (it == 30) best(t("minutes_n", it)) else t("minutes_n", it) }, t("wg_every_hint")) { put(look.copy(every = it)) }
    if (look.every > 0) switch(t("wg_spare"), look.spare) { put(look.copy(spare = it)) }
}

/** As it will look on the home screen, painted by the same brush. */
@Composable
private fun Sample(id: Int, look: WidgetLook) = BoxWithConstraints(Modifier.fillMaxWidth().padding(horizontal = 16.dp)) {
    val context = LocalContext.current; val wide = maxWidth.value.toInt(); val high = 220
    val views by produceState<RemoteViews?>(null, look, wide) {
        value = Widgets.sample(context.applicationContext, id, look, wide, high)
        if (Widgets.first(context.applicationContext, look)) value = Widgets.sample(context.applicationContext, id, look, wide, high)
    }
    // only to look at: a button here would start or stop something on the PC
    AndroidView({ FrameLayout(it) }, Modifier.fillMaxWidth().height(high.dp).clearAndSetSemantics { }) { frame ->
        frame.removeAllViews()
        views?.let { frame.addView(it.apply(context.applicationContext, frame)) }
        fun still(v: android.view.View) { v.isClickable = false; if (v is android.view.ViewGroup) for (i in 0 until v.childCount) still(v.getChildAt(i)) }
        still(frame)
    }
}
