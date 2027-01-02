package io.github.rheinwolf.steamidle.remote.core

import android.content.Context
import android.security.keystore.KeyGenParameterSpec
import android.security.keystore.KeyProperties
import android.util.AtomicFile
import io.github.rheinwolf.steamidle.remote.BuildConfig
import org.json.JSONArray
import org.json.JSONObject
import java.io.File
import java.io.IOException
import java.security.GeneralSecurityException
import java.security.KeyStore
import javax.crypto.Cipher
import javax.crypto.KeyGenerator
import javax.crypto.SecretKey
import javax.crypto.spec.GCMParameterSpec

/** Locks and unlocks what lies on the phone. */
interface Lock {
    fun seal(plain: ByteArray): ByteArray
    fun open(sealed: ByteArray): ByteArray
}

/** AES-256-GCM with a key that never leaves the phone's security chip: a copy of the files alone is useless. */
class ChipLock : Lock {
    private val key: SecretKey by lazy {
        val store = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
        (store.getKey("sia", null) as SecretKey?) ?: KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore").run {
            init(
                KeyGenParameterSpec.Builder("sia", KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT)
                    .setBlockModes(KeyProperties.BLOCK_MODE_GCM).setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE).setKeySize(256).build(),
            )
            generateKey()
        }
    }
    override fun seal(plain: ByteArray): ByteArray = Cipher.getInstance("AES/GCM/NoPadding").run { init(Cipher.ENCRYPT_MODE, key); iv + doFinal(plain) }
    override fun open(sealed: ByteArray): ByteArray = Cipher.getInstance("AES/GCM/NoPadding").run {
        init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(128, sealed, 0, 12))
        doFinal(sealed, 12, sealed.size - 12)
    }
}

private val version = Regex("\\d{1,9}\\.\\d{1,9}\\.\\d{1,9}")

/** What the watch in the background knows about a PC: the last event, the last sign of life, and whether the alarm has rung. */
data class Watch(val lastSeq: Int = -1, val lastOkMs: Long = 0, val alerted: Boolean = false)

/** The paired PCs and the settings. App, service, widget and tile share one [Store]; every change happens in one piece. */
class Store(private val folder: File, private val lock: Lock, private val old: File? = null) {
    companion object {
        @Volatile private var one: Store? = null
        /** Only for the tests: they have no security chip. */
        fun pretend(store: Store?) { one = store }
        fun of(context: Context): Store = one ?: synchronized(this) {
            one ?: context.applicationContext.let { Store(it.noBackupFilesDir, ChipLock(), File(it.applicationInfo.dataDir, "shared_prefs/FlutterSecureStorage.xml")).apply { runCatching { comeBack(BuildConfig.VERSION_NAME) } } }.also { one = it }
        }
    }

    /** The app before v2.5.0 kept its PCs in a safe this one cannot open: they have to be paired once more. */
    val cameFromOldApp get() = old?.exists() == true && pcs().isEmpty()

    private val known = HashMap<String, JSONObject>()

    private fun read(name: String): JSONObject = known.getOrPut(name) {
        runCatching { JSONObject(String(lock.open(AtomicFile(File(folder, name)).readFully()))) }.getOrElse { JSONObject() }
    }

    private fun write(name: String, j: JSONObject) {
        known[name] = j
        val file = AtomicFile(File(folder, name))
        val out = file.startWrite()
        try {
            out.write(lock.seal(j.toString().toByteArray()))
            file.finishWrite(out)
        } catch (e: Exception) {
            file.failWrite(out)
            throw e
        }
    }

    /** Every PC gets a secret of this phone's own right here, so that app and service can never make two. */
    @Synchronized fun pcs(): List<Pc> = read("pcs").list("pcs").map(Pc::of).let { l -> if (l.any { it.key.isEmpty() }) write(l) else l }
    @Synchronized fun change(work: (List<Pc>) -> List<Pc>): List<Pc> = write(work(pcs()))
    private fun write(pcs: List<Pc>) = pcs.map { if (it.key.isEmpty()) it.copy(key = random(32).b64()) else it }.also { list -> write("pcs", JSONObject().put("pcs", JSONArray(list.map(Pc::json)))) }
    fun update(id: String, work: (Pc) -> Pc): List<Pc> = change { l -> l.map { if (it.id == id) work(it) else it } }

    // ---- the demo (v2.9.9) ----
    /** When the user was last seen in the demo, 0 = it is not open. Never written down: a restart of the app always ends it. */
    @Volatile private var demoAt = 0L
    val demoOpen get() = demoAt > 0

    /** The PCs that count right now. While the demo lies open nobody hears of the real ones, and otherwise they hear nothing of the demo. */
    fun inView(): List<Pc> = pcs().partition { it.demo }.let { (demo, real) -> if (demoOpen || real.isEmpty()) demo else real }

    /** The PC that a tile or a widget is about when nobody chose one. */
    fun mainPc(): Pc? {
        val pcs = inView(); val prefs = prefs()
        return pcs.firstOrNull { it.id == prefs.startPc(pcs.map { p -> p.id }) } ?: pcs.firstOrNull { it.id == prefs.lastOpen } ?: pcs.firstOrNull()
    }

    // ---- the widgets on the home screen (v3.1.0) ----
    @Synchronized fun glance(pc: String): Glance? = read("glance").optJSONObject(pc)?.let(::Glance)
    @Synchronized fun save(pc: String, g: Glance) { if (pcs().any { it.id == pc }) write("glance", read("glance").put(pc, g.json())) }
    @Synchronized fun look(widget: Int): WidgetLook = WidgetLook.of(read("widgets").obj("$widget"))
    @Synchronized fun save(widget: Int, look: WidgetLook) = write("widgets", read("widgets").put("$widget", look.json()))
    /** Forgets the numbers of PCs that are gone and the settings of widgets that are gone. */
    @Synchronized fun tidy(widgets: Collection<Int>) {
        val pcs = if (widgets.isEmpty()) emptySet() else pcs().map { it.id }.toSet()
        for ((name, stay) in listOf("glance" to pcs, "widgets" to widgets.map { "$it" }.toSet())) {
            val all = read(name); val gone = all.keys().asSequence().filter { it !in stay }.toList()
            if (gone.isNotEmpty()) { gone.forEach(all::remove); write(name, all) }
        }
    }
    /** The home screen gave its widgets new numbers, after a move to a new launcher or a backup. */
    @Synchronized fun renumber(old: IntArray, new: IntArray) {
        val all = read("widgets"); val looks = old.map { all.optJSONObject("$it") }
        old.forEach { all.remove("$it") }
        looks.zip(new.toList()).forEach { (look, id) -> if (look != null) all.put("$id", look) }
        write("widgets", all)
    }

    /** The PC [look] wants, as long as it is one that counts right now (in the demo: none but the invented one). */
    fun pcOf(look: WidgetLook): Pc? = inView().firstOrNull { it.id == look.pc } ?: mainPc()

    /** The demo was opened, seen again or left; true = that is new. The real PCs were not asked meanwhile, so their offline alarm starts afresh. */
    @Synchronized fun demo(open: Boolean, now: Long = System.currentTimeMillis()): Boolean {
        val new = open != demoOpen
        demoAt = if (open) now else 0
        if (new && !open) for (pc in pcs()) if (!pc.demo) watch(pc.id).let { if (it.lastOkMs > 0 && !it.alerted) save(pc.id, it.copy(lastOkMs = now)) }
        return new
    }

    /** The app went out of sight long ago with the demo open: the real PCs must not stay silent for ever because of that. */
    fun demoForgotten(now: Long = System.currentTimeMillis()) = demoOpen && now - demoAt > 3_600_000

    @Synchronized fun prefs(): Prefs = Prefs.of(read("prefs"))
    @Synchronized fun save(p: Prefs) { write("prefs", p.json()); chats.values.forEach { it.tune(p) } }

    /** The user changed [old] to [new]. What another device has set meanwhile, while the app still showed the old value, stays. */
    @Synchronized fun save(new: Prefs, old: Prefs) {
        val was = old.shared()
        save(new.sharing(prefs(), new.shared().filter { (name, text) -> was[name] != text }.keys))
    }

    /** Last step before the older version [to] starts: write everything down, then keep it from climbing up again. */
    @Synchronized fun goBack(to: String, own: String) {
        pcs() // every PC has its own secret now
        val prefs = prefs()
        write("back", Back.note(prefs.json(), JSONArray(read("pcs").list("pcs")), to, prefs.updateBack, own, read("back").takeIf { it.length() > 0 }))
        write("prefs", prefs.copy(updateMode = read("back").text("held")).json())
    }

    /** The older version this app was sent to, '' = none. */
    @get:Synchronized val wentBackTo get() = read("back").text("to")

    /** This version or a newer one is here again: fills in what an older one dropped. Also when the way back did not work out. */
    @Synchronized fun comeBack(own: String): Boolean {
        val note = read("back")
        if (note.length() == 0 || !Back.due(note, own)) return false
        write("prefs", Back.restored(read("prefs"), note))
        write("pcs", JSONObject().put("pcs", Back.filled(JSONArray(read("pcs").list("pcs")), note.optJSONArray("pcs") ?: JSONArray())))
        known.remove("back")
        AtomicFile(File(folder, "back")).delete()
        return true
    }

    private val chats = HashMap<String, ChatClient>()

    /** The messenger of a PC. App and service share this one, otherwise they would overwrite each other's letters. */
    @Synchronized fun chat(id: String): ChatClient = chats.getOrPut(id) {
        if (id == Demo.ID) return@getOrPut ChatClient(JSONObject()).also { it.tune(prefs()) } // invented people, new ones each time: nothing is kept
        val name = "chat-$id"
        lateinit var one: ChatClient
        ChatClient(read(name), keep = { state -> keep(id, one, state) }).also { one = it; it.trusts = true; it.tune(prefs()); known.remove(name) }
    }

    @Synchronized private fun keep(id: String, who: ChatClient, state: JSONObject) {
        if (chats[id] !== who) return // forgotten meanwhile
        try { write("chat-$id", state) } catch (e: GeneralSecurityException) { throw IOException(e) } finally { known.remove("chat-$id") }
    }

    @Synchronized fun forgetChat(id: String) { chats.remove(id); AtomicFile(File(folder, "chat-$id")).delete() }

    private fun ChatClient.tune(p: Prefs) {
        receipts = p.chatReceipts; keyDays = p.chatKeyDays; keepDays = p.chatKeepDays
        own(p.shared(), p.kept(), Circle.GROUPS in p.chatSyncWhat)
    }

    /**
     * Sets here what another device has changed (v2.9.5), after a round with the PC [id]. The settings count for the whole
     * phone, so its other PCs hear of it too. Returns the settings when something is new.
     */
    @Synchronized fun follow(id: String): Prefs? {
        val from = chat(id).now.sync
        var p = prefs(); val took = HashMap<String, Shared>()
        for ((name, text) in from.wanted) p.with(name, text)?.let { p = it; took[name] = from.values.getValue(name) }
        if (took.isEmpty()) return null
        if (id != Demo.ID) for (pc in pcs()) chat(pc.id)
        chats.values.forEach { it.follow(took) }
        save(p)
        return p
    }

    /** Those of [versions] this phone has not told about yet, newest first; from now on it has. Several PCs find the same ones. */
    @Synchronized fun untold(versions: List<String>): List<String> {
        val told = read("told").text("version")
        val new = versions.filter { version.matches(it) && Versions.isNewer(it, told) }.distinct().sortedWith(Versions.reversed())
        if (new.isNotEmpty()) write("told", JSONObject().put("version", new.first()))
        return new
    }
    /** Somebody has read about this version in a notification already. */
    @Synchronized fun told(one: String): Boolean = read("told").text("version").let { it.isNotEmpty() && !Versions.isNewer(one, it) }

    @Synchronized fun watch(id: String): Watch = read("watch").obj(id).let { Watch(it.optInt("seq", -1), it.optLong("ok"), it.optBoolean("alerted")) }
    @Synchronized fun save(id: String, w: Watch?) =
        write("watch", read("watch").apply { if (w == null) remove(id) else put(id, JSONObject().put("seq", w.lastSeq).put("ok", w.lastOkMs).put("alerted", w.alerted)) })
}
