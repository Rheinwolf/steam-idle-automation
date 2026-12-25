plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.plugin.compose")
}

android {
    namespace = "io.github.rheinwolf.steamidle.remote"
    compileSdk { version = release(37) { minorApiLevel = 1 } }
    defaultConfig {
        applicationId = "io.github.rheinwolf.steamidle.remote" // the same as the app before v4.8.8, so it installs over it
        minSdk = 24
        targetSdk = 37
        versionCode = 40808
        versionName = "4.8.8"
    }
    buildTypes {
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
    testOptions.unitTests {
        isIncludeAndroidResources = true
        all { test ->
            test.maxHeapSize = "3g"
            for (k in listOf("SIA_FAKE_PC", "SIA_FAKE_PC_TLS", "SIA_FAKE_PC_ROAD", "SIA_SHOTS", "SIA_LANG", "SIA_WALLPAPER")) System.getenv(k)?.let { v -> test.environment(k, v) }
            test.maxParallelForks = 2
            if (System.getenv("SIA_SHOTS") != null) test.outputs.upToDateWhen { false } // pictures are drawn every time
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
