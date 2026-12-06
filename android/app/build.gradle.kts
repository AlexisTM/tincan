plugins {
    id("com.android.application")
    // The Flutter Gradle Plugin must be applied after the Android Gradle plugin.
    id("dev.flutter.flutter-gradle-plugin")
}

// Signing, Java 17 and plugin versions come from flauk (android/build-logic).
android {
    namespace = "com.aukmind.tincan"
    compileSdk = 37 // flutter_secure_storage needs it
    ndkVersion = flutter.ndkVersion

    compileOptions {
        // flutter_local_notifications needs it.
        isCoreLibraryDesugaringEnabled = true
    }

    defaultConfig {
        applicationId = "com.aukmind.tincan"
        minSdk = 28 // Android 9; the transport needs nothing newer
        targetSdk = flutter.targetSdkVersion
        versionCode = flutter.versionCode
        versionName = flutter.versionName
    }
}

flutter {
    source = "../.."
}

dependencies {
    coreLibraryDesugaring("com.android.tools:desugar_jdk_libs:2.1.4")
}
