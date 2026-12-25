package io.github.rheinwolf.steamidle.remote

import io.github.rheinwolf.steamidle.remote.core.Lock
import io.github.rheinwolf.steamidle.remote.core.Store
import java.io.File

/** The test machine has no security chip. */
object Plain : Lock {
    override fun seal(plain: ByteArray) = plain
    override fun open(sealed: ByteArray) = sealed
}

fun store(folder: File) = Store(folder, Plain)
