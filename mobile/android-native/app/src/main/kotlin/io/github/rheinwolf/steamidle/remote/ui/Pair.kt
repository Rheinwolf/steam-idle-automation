@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)

package io.github.rheinwolf.steamidle.remote.ui

import android.Manifest
import android.util.Size
import androidx.camera.compose.CameraXViewfinder
import androidx.camera.core.CameraSelector
import androidx.camera.core.ImageAnalysis
import androidx.camera.core.ImageProxy
import androidx.camera.core.Preview
import androidx.camera.core.SurfaceRequest
import androidx.camera.core.resolutionselector.ResolutionSelector
import androidx.camera.core.resolutionselector.ResolutionStrategy
import androidx.camera.lifecycle.ProcessCameraProvider
import androidx.camera.lifecycle.awaitInstance
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.LoadingIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.input.KeyboardCapitalization
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.LocalLifecycleOwner
import com.google.zxing.BinaryBitmap
import com.google.zxing.DecodeHintType
import com.google.zxing.PlanarYUVLuminanceSource
import com.google.zxing.ReaderException
import com.google.zxing.common.HybridBinarizer
import com.google.zxing.qrcode.QRCodeReader
import io.github.rheinwolf.steamidle.remote.AppModel
import io.github.rheinwolf.steamidle.remote.R
import io.github.rheinwolf.steamidle.remote.core.PairTarget
import io.github.rheinwolf.steamidle.remote.core.Pairing
import io.github.rheinwolf.steamidle.remote.core.t
import kotlinx.coroutines.awaitCancellation
import kotlinx.coroutines.launch
import java.util.concurrent.Executors

/** Pairs a PC by its QR code, by the link or by hand. */
@Composable
fun PairPage(m: AppModel, padding: PaddingValues, scan: () -> Unit, done: () -> Unit) {
    var link by rememberSaveable { mutableStateOf("") }
    var host by rememberSaveable { mutableStateOf("") }
    var port by rememberSaveable { mutableStateOf("${Pairing.PORT}") }
    var code by rememberSaveable { mutableStateOf("") }
    val scope = rememberCoroutineScope()
    fun pair(target: PairTarget?) { if (!m.pairing) scope.launch { if (m.pair(target)) done() } }
    LaunchedEffect(Unit) { if (m.scanned == null) m.pairError = "" }
    LaunchedEffect(m.scanned) { m.scanned?.let { m.scanned = null; link = it; pair(Pairing.parse(it)) } }
    fun connect() = pair(if (link.isNotBlank()) Pairing.parse(link, code) else Pairing.parse("${host.trim()}:${port.ifBlank { "${Pairing.PORT}" }}", code))

    m.compare?.let { target ->
        // a typed address of an encrypted PC: compare the fingerprint with the PC's screen
        AlertDialog(
            onDismissRequest = { m.compare = null }, icon = { Sym(R.drawable.ic_lock) }, title = { Text(t("fp_title")) },
            text = {
                Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                    Text(t("fp_text"))
                    Text(Pairing.pretty(target.fp), style = MaterialTheme.typography.titleLarge.copy(fontFamily = FontFamily.Monospace), color = MaterialTheme.colorScheme.primary)
                }
            },
            confirmButton = { Button({ pair(target) }, shapes = ButtonDefaults.shapes()) { Text(t("fp_ok")) } },
            dismissButton = { TextButton({ m.compare = null }) { Text(t("cancel")) } },
        )
    }
    val big = ButtonDefaults.MediumContainerHeight
    Column(Modifier.fillMaxSize().imePadding().verticalScroll(rememberScrollState()).padding(padding).padding(horizontal = 20.dp), Arrangement.spacedBy(14.dp)) {
        if (m.oldApp) Note(t("pair_again"))
        HomeNetworkCard()
        Button(scan, modifier = Modifier.fillMaxWidth().height(big), enabled = !m.pairing, shapes = ButtonDefaults.shapesFor(big)) {
            Sym(R.drawable.ic_qr_code_scanner)
            Text(t("pair_scan"), Modifier.padding(start = 10.dp), style = MaterialTheme.typography.titleMedium)
        }
        Note(t("pair_or_manual"))
        val plain = KeyboardOptions(autoCorrectEnabled = false, keyboardType = KeyboardType.Uri, imeAction = ImeAction.Next)
        OutlinedTextField(link, { link = it }, Modifier.fillMaxWidth(), enabled = !m.pairing, label = { Text(t("pair_link")) }, singleLine = true, keyboardOptions = plain, shape = MaterialTheme.shapes.large)
        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            OutlinedTextField(host, { host = it }, Modifier.weight(2f), enabled = !m.pairing, label = { Text(t("pair_host")) }, singleLine = true, keyboardOptions = plain, shape = MaterialTheme.shapes.large)
            OutlinedTextField(port, { v -> port = v.filter(Char::isDigit).take(5) }, Modifier.weight(1f), enabled = !m.pairing, label = { Text(t("pair_port")) }, singleLine = true, keyboardOptions = plain.copy(keyboardType = KeyboardType.Number), shape = MaterialTheme.shapes.large)
        }
        OutlinedTextField(
            code, { code = it }, Modifier.fillMaxWidth(), enabled = !m.pairing, label = { Text(t("pair_code")) }, placeholder = { Text("K7QM-3XRP") }, singleLine = true, shape = MaterialTheme.shapes.large,
            keyboardOptions = KeyboardOptions(KeyboardCapitalization.Characters, false, KeyboardType.Ascii, ImeAction.Done), keyboardActions = KeyboardActions(onDone = { connect() }),
        )
        FilledTonalButton({ connect() }, modifier = Modifier.fillMaxWidth().height(big), enabled = !m.pairing, shapes = ButtonDefaults.shapesFor(big)) {
            if (m.pairing) LoadingIndicator(Modifier.size(32.dp).padding(end = 6.dp))
            Text(t(if (m.pairing) "pair_checking" else "pair_connect"), style = MaterialTheme.typography.titleMedium)
        }
        if (m.pairError.isNotEmpty()) Note(m.pairError, warn = true)
        Note(t("pair_tailscale"))
    }
}

/** The camera; hands over the first QR code it sees. */
@Composable
fun ScanPage(found: (String) -> Unit) {
    val ask = rememberAsk(Manifest.permission.CAMERA)
    LaunchedEffect(Unit) { if (!ask.granted) ask.ask() }
    if (!ask.granted) return Box(Modifier.fillMaxSize().padding(20.dp), Alignment.Center) { Hint(t("err_scan"), t("allow"), act = ask.ask) }
    val context = LocalContext.current; val owner = LocalLifecycleOwner.current
    val tell by rememberUpdatedState(found)
    var picture by remember { mutableStateOf<SurfaceRequest?>(null) }
    var broken by remember { mutableStateOf(false) }
    LaunchedEffect(owner) {
        val worker = Executors.newSingleThreadExecutor()
        var camera: ProcessCameraProvider? = null
        try {
            camera = ProcessCameraProvider.awaitInstance(context)
            val preview = Preview.Builder().build().apply { setSurfaceProvider { picture = it } }
            val eye = ImageAnalysis.Builder().setBackpressureStrategy(ImageAnalysis.STRATEGY_KEEP_ONLY_LATEST)
                .setResolutionSelector(ResolutionSelector.Builder().setResolutionStrategy(ResolutionStrategy(Size(1280, 720), ResolutionStrategy.FALLBACK_RULE_CLOSEST_HIGHER_THEN_LOWER)).build()).build()
            var done = false
            eye.setAnalyzer(worker) { image ->
                val text = image.use { it.qr() }
                if (text != null) launch { if (!done) { done = true; tell(text) } }
            }
            val side = if (camera.hasCamera(CameraSelector.DEFAULT_BACK_CAMERA)) CameraSelector.DEFAULT_BACK_CAMERA else CameraSelector.DEFAULT_FRONT_CAMERA
            camera.bindToLifecycle(owner, side, preview, eye)
            awaitCancellation()
        } catch (e: kotlinx.coroutines.CancellationException) {
            throw e
        } catch (_: Exception) { // no camera, or another app holds it
            broken = true
        } finally {
            camera?.unbindAll()
            worker.shutdown()
        }
    }
    Box(Modifier.fillMaxSize().padding(16.dp).clip(MaterialTheme.shapes.extraLarge), Alignment.Center) {
        if (broken) Text(t("err_scan")) else picture?.let { CameraXViewfinder(it, Modifier.fillMaxSize()) } ?: LoadingIndicator(Modifier.size(72.dp))
    }
}

private fun ImageProxy.qr(): String? = planes[0].run {
    val grey = ByteArray(rowStride * height)
    buffer.get(grey, 0, minOf(buffer.remaining(), grey.size))
    readQr(grey, rowStride, width, height)
}

/** Reads a QR code from a picture's brightness, also a light one on a dark screen. */
fun readQr(grey: ByteArray, stride: Int, width: Int, height: Int): String? {
    val image = PlanarYUVLuminanceSource(grey, stride, height, 0, 0, width, height, false)
    for (source in listOf(image, image.invert())) try {
        return QRCodeReader().decode(BinaryBitmap(HybridBinarizer(source)), mapOf(DecodeHintType.TRY_HARDER to true)).text
    } catch (_: ReaderException) { }
    return null
}
