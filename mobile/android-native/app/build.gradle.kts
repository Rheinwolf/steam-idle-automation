plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.plugin.compose")
}

// -Psia.version=…: only for the test of the updater, which needs a newer version (packaging/android_tour.sh)
val release = providers.gradleProperty("sia.version").getOrElse(rootDir.resolve("../../VERSION").readText().trim())
// Android refuses a lower versionCode. From this version on it stays the same, so that the app can go back as well (v5.1.3, core/Back.kt).
// Google Play wants a higher one each time, and so did every version before.
val free = "5.1.3"
fun code(version: String) = version.split(".").map(String::toInt).let { (major, minor, patch) -> major * 10_000 + minor * 100 + patch }
val store = providers.gradleProperty("sia.store").orNull == "true"

android {
    namespace = "io.github.rheinwolf.steamidle.remote"
    compileSdk { version = release(37) { minorApiLevel = 1 } }
    defaultConfig {
        applicationId = "io.github.rheinwolf.steamidle.remote" // the same as the app before v4.8.8, so it installs over it
        minSdk = 24
        targetSdk = 37
        versionCode = if (store) code(release) else minOf(code(release), code(free))
        versionName = release

        // The app updates itself from GitHub (v4.9.0). Google Play forbids that: with -Psia.store=true the updater and its permissions are left out.
        buildConfigField("boolean", "UPDATER", "${!store}")
        // -Psia.updates=http://…: a pretend GitHub, only for the test on the emulator
        val test = providers.gradleProperty("sia.updates").orNull
        buildConfigField("String", "UPDATE_LIST", "\"${test?.plus("/releases") ?: "https://api.github.com/repos/Rheinwolf/steam-idle-automation/releases?per_page=20"}\"")
        buildConfigField("String", "UPDATE_FILES", "\"${test?.plus("/") ?: "https://github.com/Rheinwolf/steam-idle-automation/releases/download/"}\"")
        buildConfigField("String", "LOG_FILES", "\"${test?.plus("/main/") ?: "https://raw.githubusercontent.com/Rheinwolf/steam-idle-automation/main/"}\"")
        buildConfigField("String", "FREE_SINCE", "\"$free\"")
    }
    // The release key only exists as a secret of the release workflow. Without it: the throw-away debug key.
    val key = System.getenv("SIA_ANDROID_KEYSTORE")?.takeIf { it.isNotEmpty() }
    if (key != null) signingConfigs.create("release") {
        storeFile = file(key)
        storePassword = System.getenv("SIA_ANDROID_STORE_PASSWORD")
        keyAlias = System.getenv("SIA_ANDROID_KEY_ALIAS")?.ifEmpty { null } ?: "steamidle"
        keyPassword = System.getenv("SIA_ANDROID_KEY_PASSWORD")?.ifEmpty { null } ?: storePassword
    }
    buildTypes {
        release {
            isMinifyEnabled = true
            isShrinkResources = true
            proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"))
            signingConfig = signingConfigs.getByName(if (key != null) "release" else "debug")
        }
        debug { applicationIdSuffix = ".preview" } // a test build sits next to the installed app and leaves it alone
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    buildFeatures {
        compose = true
        buildConfig = true
    }
    // one set of texts for the iPhone and the Android app
    sourceSets["main"].assets.directories.add("../../shared")
    if (!store) for (type in listOf("debug", "release")) sourceSets[type].manifest.srcFile("src/updater/AndroidManifest.xml")
    testOptions.unitTests {
        isIncludeAndroidResources = true
        all { test ->
            test.maxHeapSize = "3g"
            for (k in listOf("SIA_FAKE_PC", "SIA_FAKE_PC_TLS", "SIA_FAKE_PC_ROAD", "SIA_SHOTS", "SIA_STORE_SHOTS", "SIA_LANG", "SIA_WALLPAPER")) System.getenv(k)?.let { v -> test.environment(k, v) }
            test.maxParallelForks = 2
            if (System.getenv("SIA_SHOTS") != null || System.getenv("SIA_STORE_SHOTS") != null) test.outputs.upToDateWhen { false } // pictures are drawn every time
            test.systemProperty("robolectric.graphicsMode", "NATIVE")
            test.systemProperty("robolectric.dependency.repo.url", "https://maven-central.storage-download.googleapis.com/maven2")
        }
    }
}

dependencies {
    implementation(platform("androidx.compose:compose-bom:2026.12.00"))
    implementation("androidx.compose.material3:material3")
    implementation("androidx.compose.ui:ui")
    implementation("androidx.activity:activity-compose:1.13.1")
    implementation("androidx.lifecycle:lifecycle-viewmodel-compose:2.10.0")
    implementation("androidx.core:core-ktx:1.20.0")
    implementation("androidx.work:work-runtime:2.12.0")
    implementation("androidx.camera:camera-camera2:1.7.0")
    implementation("androidx.camera:camera-lifecycle:1.7.0")
    implementation("androidx.camera:camera-compose:1.7.0")
    implementation("com.google.zxing:core:3.6.0") // reads the QR code, on the phone and without Google's services
    implementation("org.bouncycastle:bcprov-jdk18on:1.87") // HPKE and Ed25519 for the messenger; Android has neither before version 13 and 15
    implementation("com.squareup.okhttp3:okhttp:5.5.1")
    implementation("io.coil-kt.coil3:coil-compose:3.6.3")
    implementation("io.coil-kt.coil3:coil-network-okhttp:3.6.3")
    testImplementation("junit:junit:4.13.2")
    testImplementation("com.materialkolor:material-kolor:5.0.1") // the palette a Pixel makes from a wallpaper
    testImplementation("org.robolectric:robolectric:4.17")
    testImplementation(platform("androidx.compose:compose-bom:2026.12.00"))
    testImplementation("androidx.compose.ui:ui-test-junit4")
    debugImplementation("androidx.compose.ui:ui-test-manifest")
}
