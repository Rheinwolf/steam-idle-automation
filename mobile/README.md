# Steam Idle Remote – phone app (Android + iPhone)

One Flutter code base for both phones. It talks to the PC program through the remote API v1 ([docs/REMOTE_API.md](../docs/REMOTE_API.md)), the same API the built-in web page uses.

## Install

- **Android:** `SteamIdleAutomation-vX.Y.Z-Android.apk` from the GitHub release → open → allow *Install unknown apps*.
- **iPhone:** `SteamIdleAutomation-vX.Y.Z-iOS-unsigned.ipa` → install with [Sideloadly](https://sideloadly.io/) and your Apple ID (free; renewed every 7 days, automatically while Sideloadly runs).

## Layout

| Path | What |
| --- | --- |
| `lib/api/` | data models, HTTP client, QR/link parsing, secure storage of paired PCs |
| `lib/app_state.dart` | everything the screens show (polling, lists, actions, pairing) |
| `lib/background.dart` | background check of `GET /api/v1/events` → notifications |
| `lib/ui/` | screens: PC list, pairing (+ QR scanner), remote (overview, lists, log, settings) |
| `lib/l10n/` | texts; `strings.g.dart` is generated from `shared/strings/<lang>.tsv` |
| `tool/fake_pc.py` | the real Python remote server with made-up games, for development and tests |

`lib/shared/` holds what has to match the PC program: pairing code, API version, certificate check, letters of the mailbox, column filter. Tests: `test/shared_test.dart`.

## Develop

```sh
python packaging/gen_mobile_strings.py        # after editing mobile/shared/strings/*.tsv
python mobile/tool/fake_pc.py --port 18765 &  # a pretend PC (pair with http://<ip>:18765/?t=TESTTEST)
cd mobile
flutter pub get
SIA_FAKE_PC=127.0.0.1:18765 flutter test      # without SIA_FAKE_PC the live tests are skipped
flutter build apk --release --build-name 3.0.8 --build-number 30008
flutter build ios --release --no-codesign     # macOS only
```

The version is the project's version (`../VERSION`); a test checks `pubspec.yaml` and `lib/version.dart`. Release builds of the APK are signed with the key from the GitHub secrets `SIA_ANDROID_KEYSTORE_B64` and `SIA_ANDROID_STORE_PASSWORD`; without them the debug key is used.
