# Android app: Google Play (v5.2.8)

For the owner of the Google developer account. The app on GitHub stays as it is; Google Play gets a file of its own.

## Two builds of one app
| | GitHub (`Android.apk`) | Google Play (`Google-Play.aab`) |
|---|---|---|
| Gradle | `:app:assembleRelease` | `:app:bundleRelease -Psia.store=true` |
| Updates | the app asks GitHub and installs them | Google Play |
| `versionCode` | always 50103, so that going back works | counts up (5.2.8 = 50208), Google takes every number only once |
| Left out | – | `src/updater/AndroidManifest.xml`: installing and removing apps, asking directly to run in the background |

`release.yml` builds and signs both with the project's key and attaches them to the release. Uploading to Google Play is done by hand in the Play Console, nothing here does it.

## Keys
Google signs what it delivers. If Google makes that key itself, the app from GitHub and the one from Google Play cannot replace each other: people have to uninstall first and pair again. To avoid that, give Google the project's own key under *Manage Play app signing* **before** the first release to open testing or production. The key never goes into a chat or into this repository.

## The demo
`core/Demo.kt` answers like a PC, with invented games (host `demo.invalid`, nothing is sent). Google's reviewers have no PC with our program, so the demo is how they see the app: *Try the demo* on the empty start page. A new call to the PC has to be answered there too, as in `Core/Demo.swift` for the iPhone.

## Pictures for the store
From the demo, so that no real name, address or game picture is on them:

```
SIA_STORE_SHOTS=/some/folder SIA_LANG=de ./gradlew :app:testDebugUnitTest --tests '*StorePictures*'
```

Phones 1100 × 2200 pixels, tablets 1200 × 1920 pixels.

## Privacy policy
`docs/PRIVACY-Android.md`, linked in the app and in the store. Change it together with the app.
