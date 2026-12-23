# iPhone app: TestFlight and AltStore PAL (v4.4.9)

For the owner of the Apple developer account. Without keys everything here is off and the unsigned `.ipa` for Sideloadly is built as before.

## Why not the App Store
Apple checks App Store apps against all rules, also 3.2.2 (vii), "artificially increasing the visibility, status, or rank". For notarization (AltStore PAL) that rule is not marked as applying. TestFlight without outside testers has no review, but Apple's contract still expects test apps to follow the rules. The app, its description and the notes for the reviewers say openly what the PC program does.

## Once, by hand
1. Join the Apple Developer Program, accept the current contracts, declare the trader status.
2. Create the App IDs, the App Group (if the app has a widget) and the app in App Store Connect: name `Idle Remote – für Steam`, bundle ID `io.github.rheinwolf.steamidle.remote`.
3. App Store Connect > Users and Access > Integrations: request API access, create a **team key** with the role *Admin* (cloud signing needs it). The `.p8` file can be downloaded only once.
4. GitHub > Settings > Environments > `apple`, only for the branch `main`, with the secrets `APPLE_API_KEY_P8` (whole file as text), `APPLE_API_KEY_ID`, `APPLE_API_ISSUER_ID`.
5. **Last:** GitHub > Settings > Secrets and variables > Actions > Variables: `APPLE_TEAM_ID`. This is the main switch; deleting it switches everything off. Optional: `APPLE_DEVELOPER_NAME`, the name shown in AltStore.
6. For AltStore: register at AltStore, enter its token under Integrations > Marketplace, GitHub > Settings > Pages > Source: *GitHub Actions*.

## For every version
- **TestFlight:** by itself, together with the other iPhone files (`mac-files.yml`, job `testflight`), only for the newest release. By hand: part `testflight`.
- **AltStore PAL:** Actions > *iPhone app for AltStore*. `submit to Apple` hands one version to Apple; after Apple's mail, `publish` fetches the finished package and puts it with `altstore.json` on the website. Only a person starts this; Apple reviews every single version, so not every small release is worth it.

## Parts
| File | Does |
|---|---|
| `packaging/build_ios_signed.sh` | archive, signature by Apple's cloud, upload; `--no-upload` tries it without keys |
| `packaging/apple_connect.py` | `look`, `has-build`, `submit`, `site` |
| `mobile/ios-native/SIARemote/Core/Demo.swift` | the built-in demo, also for the reviewers |
| `docs/PRIVACY-iPhone.md` | privacy policy, linked in the app and at Apple |

Not tried yet: everything that needs the real keys (signature, upload, submission, AltStore package).
