// The native Android app: Kotlin, Jetpack Compose and Google's Material 3 Expressive.
pluginManagement {
    repositories {
        google()
        maven("https://maven-central.storage-download.googleapis.com/maven2/") // Google's mirror, does not throttle builds
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositories {
        google()
        maven("https://maven-central.storage-download.googleapis.com/maven2/")
        mavenCentral()
    }
}
rootProject.name = "SteamIdleRemote"
include(":app", ":tour")
