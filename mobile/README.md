# SIA: Remote Control – the phone apps (Android + iPhone)

Two native apps, one for each phone. Both talk to the PC program through the remote API v1 ([docs/REMOTE_API.md](../docs/REMOTE_API.md)), the same API the built-in web page uses.

## Install

- **Android 7 or newer:** `SteamIdleAutomation-vX.Y.Z-Android.apk` from the GitHub release → open → allow *Install unknown apps*.
- **iPhone, iOS 17 or newer:** `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` → install with [Sideloadly](https://sideloadly.io/) and your Apple ID (free; renewed every 7 days, automatically while Sideloadly runs).

## Layout

| Path | What |
| --- | --- |
| `android-native/` | Kotlin, Jetpack Compose, Material 3 Expressive with the colours of the wallpaper |
| `android-native/app/…/core/` | data models, HTTP client, sealed storage of paired PCs, QR/link parsing, mailbox for the road |
| `android-native/app/…/ui/` | the pages; `App.kt` holds the navigation, `Parts.kt` the shared pieces |
| `android-native/app/…/watch/` | messages: the open line to the PC, the check in the background, the quick settings tile |
| `android-native/tour/` | walks through the finished app on an emulator |
| `ios-native/` | Swift, SwiftUI with Liquid Glass |
| `shared/strings/<lang>.tsv` | the texts of both apps in 17 languages |
| `tool/fake_pc.py` | the real Python remote server with made-up games, for development and tests |

What has to match the PC program (pairing code, certificate check, letters of the mailbox, column filter) is tested with the cases in `tests/fixtures/shared/`.

## Develop

```sh
python packaging/gen_mobile_strings.py        # after editing mobile/shared/strings/*.tsv
python mobile/tool/fake_pc.py --port 18765 --signed-in &   # a pretend PC (pair with http://<ip>:18765/?t=TESTTEST)

cd mobile/android-native                      # needs Java 17+ and the Android SDK
SIA_FAKE_PC=127.0.0.1:18765 ./gradlew :app:testDebugUnitTest    # without SIA_FAKE_PC the live tests are skipped
SIA_FAKE_PC=127.0.0.1:18765 SIA_SHOTS=/tmp/pictures ./gradlew :app:testDebugUnitTest --tests '*PicturesTest*'   # a picture of every page
./gradlew :app:installDebug                   # sits next to the installed app and leaves it alone
./gradlew :app:assembleRelease :tour:assembleRelease && ../../packaging/android_tour.sh /tmp/tour   # on a running emulator

bash packaging/build_ios_native.sh 4.8.8 app.ipa --test   # macOS only, from the top folder
```

Both apps carry the project's version (`../VERSION`). Release builds of the APK are signed with the key from the GitHub secrets `SIA_ANDROID_KEYSTORE_B64` and `SIA_ANDROID_STORE_PASSWORD`; without them the debug key is used.
