package io.github.rheinwolf.steamidle.remote.core

import org.bouncycastle.crypto.AsymmetricCipherKeyPair
import org.bouncycastle.crypto.InvalidCipherTextException
import org.bouncycastle.crypto.hpke.HPKE
import org.bouncycastle.crypto.params.Ed25519PrivateKeyParameters
import org.bouncycastle.crypto.params.Ed25519PublicKeyParameters
import org.bouncycastle.crypto.params.X25519PrivateKeyParameters
import org.bouncycastle.crypto.params.X25519PublicKeyParameters
import org.bouncycastle.crypto.signers.Ed25519Signer
import org.json.JSONException
import org.json.JSONObject
import java.math.BigInteger
import java.nio.ByteBuffer
import java.nio.charset.CodingErrorAction
import java.security.MessageDigest

/** Not for this phone, not from this sender, or changed on the way. */
class LetterError(why: String) : Exception(why)

/** What a device hands out: [s] who it is (never changes), [k] the key for letters to it, [t] since when, [g] signed by [s]. */
data class Card(val s: String, val k: String, val t: Long, val g: String) {
    fun json(): JSONObject = JSONObject().put("s", s).put("k", k).put("t", t).put("g", g)
}

/**
 * The letters of the messenger: sealed on one device, opened on one other, unreadable in between.
 *
 * No cryptography of our own: HPKE (RFC 9180, X25519 / HKDF-SHA256 / AES-256-GCM) seals, Ed25519 signs, both from Bouncy
 * Castle. The PC does the same in `chat_letters.py`, the iPhone in `ChatLetters.swift`; all are held against
 * `chat_vectors.json`. Format: docs/REMOTE_API.md, "Messenger".
 */
object ChatLetters {
    private val INFO = "sia-chat-v1|".toByteArray()
    private const val PAD = 256
    private const val MAX_LETTER = 9000
    private val none = ByteArray(0)

    fun b64(data: ByteArray): String = B64.encode(data)
    fun unb64(text: String, size: Int? = null): ByteArray {
        val data = B64.decode(text) ?: throw LetterError("not base64url")
        if (b64(data) != text || size != null && data.size != size) throw LetterError("wrong length")
        return data
    }

    fun newSeed(): String = b64(random(32))
    private fun signKey(seed: String) = Ed25519PrivateKeyParameters(unb64(seed, 32), 0)
    private fun letterKey(seed: String) = X25519PrivateKeyParameters(unb64(seed, 32), 0)
    fun signPublic(seed: String): String = b64(signKey(seed).generatePublicKey().encoded)
    fun letterPublic(seed: String): String = b64(letterKey(seed).generatePublicKey().encoded)

    private fun sign(seed: String, data: ByteArray): ByteArray = Ed25519Signer().run { init(true, signKey(seed)); update(data, 0, data.size); generateSignature() }
    private fun signedBy(public: ByteArray, signature: ByteArray, data: ByteArray): Boolean = try {
        Ed25519Signer().run { init(false, Ed25519PublicKeyParameters(public, 0)); update(data, 0, data.size); verifySignature(signature) }
    } catch (_: RuntimeException) { false } // not a key at all

    // ---- the card ----
    private fun cardText(k: ByteArray, t: Long) = INFO + "key|".toByteArray() + k + "$t".toByteArray()

    fun makeCard(signSeed: String, letterSeed: String, t: Long): Card {
        val k = letterPublic(letterSeed)
        return Card(signPublic(signSeed), k, t, b64(sign(signSeed, cardText(unb64(k, 32), t))))
    }

    fun readCard(j: JSONObject?): Card {
        val t = (j?.opt("t") as? Number)?.takeIf { it is Int || it is Long }?.toLong()
        if (j == null || t == null || t <= 0 || t >= 1L shl 40) throw LetterError("not a card")
        val card = Card(j.text("s"), j.text("k"), t, j.text("g"))
        if (!signedBy(unb64(card.s, 32), unb64(card.g, 64), cardText(unb64(card.k, 32), t))) throw LetterError("card not signed")
        return card
    }

    /** 60 digits both devices show: the same on both means that nobody swapped a key in between. */
    fun number(a: String, b: String): String {
        val two = listOf(unb64(a, 32), unb64(b, 32)).sortedBy { BigInteger(1, it) }
        val digest = MessageDigest.getInstance("SHA-512").digest(INFO + "number|".toByteArray() + two[0] + two[1])
        return (0 until 60 step 5).joinToString(" ") { i -> digest.copyOfRange(i, i + 5).fold(0L) { n, b -> n * 256 + (b.toLong() and 255) }.rem(100_000).toString().padStart(5, '0') }
    }

    // ---- letters ----
    private fun hpke() = HPKE(HPKE.mode_base, HPKE.kem_X25519_SHA256, HPKE.kdf_HKDF_SHA256, HPKE.aead_AES_GCM256)
    private fun keyId(k: ByteArray) = MessageDigest.getInstance("SHA-256").digest(k).copyOf(8)
    private fun info(sender: ByteArray, reader: ByteArray) = INFO + "letter|".toByteArray() + sender + reader

    /** `0x01 | key id (8) | HPKE enc (32) | ciphertext` of `signature (64) | JSON, filled up with spaces`. */
    fun seal(signSeed: String, to: Card, content: JSONObject): String {
        val info = info(unb64(signPublic(signSeed), 32), unb64(to.s, 32)); val k = unb64(to.k, 32)
        var text = content.toString().toByteArray()
        text += ByteArray((PAD - text.size % PAD) % PAD) { ' '.code.toByte() }
        val (sealed, enc) = hpke().seal(X25519PublicKeyParameters(k, 0), info, none, sign(signSeed, info + k + text) + text, null, null, null).let { it[0] to it[1] }
        val letter = byteArrayOf(1) + keyId(k) + enc + sealed
        if (letter.size > MAX_LETTER) throw LetterError("too long")
        return b64(letter)
    }

    /** [sender]: the key `s` this phone knows of the one who is said to have written it. */
    fun unseal(signSeed: String, letterSeeds: List<String>, sender: String, letter: String): JSONObject {
        val raw = unb64(letter); val writer = unb64(sender, 32)
        if (raw.size !in 106..MAX_LETTER || raw[0] != 1.toByte()) throw LetterError("not a letter")
        val key = letterSeeds.map(::letterKey).firstOrNull { keyId(it.generatePublicKey().encoded).contentEquals(raw.copyOfRange(1, 9)) } ?: throw LetterError("key is gone")
        val k = key.generatePublicKey(); val info = info(writer, unb64(signPublic(signSeed), 32))
        val plain = try {
            hpke().open(raw.copyOfRange(9, 41), AsymmetricCipherKeyPair(k, key), info, none, raw.copyOfRange(41, raw.size), null, null, null)
        } catch (_: InvalidCipherTextException) {
            throw LetterError("does not open")
        } catch (_: RuntimeException) {
            throw LetterError("does not open")
        }
        if (plain.size < 64) throw LetterError("not a letter")
        val text = plain.copyOfRange(64, plain.size)
        if (!signedBy(writer, plain.copyOf(64), info + k.encoded + text)) throw LetterError("not signed by the sender")
        return try {
            JSONObject(Charsets.UTF_8.newDecoder().onMalformedInput(CodingErrorAction.REPORT).decode(ByteBuffer.wrap(text)).toString())
        } catch (_: JSONException) {
            throw LetterError("not a letter")
        } catch (_: java.nio.charset.CharacterCodingException) {
            throw LetterError("not a letter")
        }
    }
}
