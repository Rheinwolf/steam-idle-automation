// Uses the finished app (the one people install, shrunk by R8) from outside on an emulator, like a finger would.
plugins { id("com.android.test") }

android {
    namespace = "io.github.rheinwolf.steamidle.tour"
    compileSdk { version = release(37) { minorApiLevel = 1 } }
    defaultConfig {
        minSdk = 24
        targetSdk = 37
        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
    }
    buildTypes { create("release") { signingConfig = signingConfigs.getByName("debug") } }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    targetProjectPath = ":app"
    experimentalProperties["android.experimental.self-instrumenting"] = true
}

androidComponents { beforeVariants { it.enable = it.buildType == "release" } }

dependencies {
    implementation("androidx.test.uiautomator:uiautomator:2.4.1")
    implementation("androidx.test:runner:1.7.0")
    implementation("androidx.test.ext:junit:1.3.0")
}
