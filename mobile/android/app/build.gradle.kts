import java.util.Base64

plugins {
    id("com.android.application")
    // The Flutter Gradle Plugin must be applied after the Android and Kotlin Gradle plugins.
    id("dev.flutter.flutter-gradle-plugin")
}

android {
    namespace = "io.github.rheinwolf.steam_idle_remote"
    compileSdk = maxOf(37, flutter.compileSdkVersion)
    ndkVersion = flutter.ndkVersion

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
        // flutter_local_notifications needs newer Java APIs on old Android versions.
        isCoreLibraryDesugaringEnabled = true
    }

    defaultConfig {
        applicationId = "io.github.rheinwolf.steamidle.remote"
        // Android 7.0+ (mobile_scanner and the secure storage need API 24).
        minSdk = maxOf(24, flutter.minSdkVersion)
        targetSdk = flutter.targetSdkVersion
        // Uses the version code from pubspec.yaml. When using split APKs, 1000 * ABI_VERSION
        // is added automatically by Flutter. (https://developer.android.com/studio/build/configure-apk-splits#configure-APK-versions)
        // You can force using the value of versionCode by specifying the `-P force-version-code-ignoring-abi=true`
        // flag during build.
        versionCode = flutter.versionCode
        versionName = flutter.versionName
    }

    // Release signing: the release workflow passes the keystore as GitHub secrets
    // (SIA_ANDROID_KEYSTORE_B64 + passwords). The SAME key must sign every version, otherwise
    // Android refuses the update ("App not installed"). Without the secrets (local builds)
    // the debug key is used, which is fine for trying things out.
    val ksB64 = System.getenv("SIA_ANDROID_KEYSTORE_B64").orEmpty()
    signingConfigs {
        create("release") {
            if (ksB64.isNotBlank()) {
                val f = layout.buildDirectory.file("release.jks").get().asFile
                f.parentFile.mkdirs()
                f.writeBytes(Base64.getMimeDecoder().decode(ksB64))
                storeFile = f
                storePassword = System.getenv("SIA_ANDROID_STORE_PASSWORD")
                keyAlias = System.getenv("SIA_ANDROID_KEY_ALIAS") ?: "steamidle"
                keyPassword = System.getenv("SIA_ANDROID_KEY_PASSWORD") ?: System.getenv("SIA_ANDROID_STORE_PASSWORD")
            }
        }
    }

    buildTypes {
        release {
            signingConfig = if (ksB64.isNotBlank()) signingConfigs.getByName("release") else signingConfigs.getByName("debug")
        }
    }
}

kotlin {
    compilerOptions {
        jvmTarget = org.jetbrains.kotlin.gradle.dsl.JvmTarget.JVM_17
    }
}

flutter {
    source = "../.."
}

dependencies {
    coreLibraryDesugaring("com.android.tools:desugar_jdk_libs:2.1.5")
}
