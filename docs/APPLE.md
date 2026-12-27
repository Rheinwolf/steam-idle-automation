# iPhone app: TestFlight and AltStore PAL (v2.0.6)

For the owner of the Apple developer account. Without keys everything here is off and the unsigned `.ipa` for Sideloadly is built as before. Since v3.1.3 that file carries an empty signature that names the App Group of the widgets, so that AltStore and SideStore can ask Apple for it; it is still nobody's signature.

## Why not the App Store
Apple checks App Store apps against all rules, also 0.7.8 (vii), "artificially increasing the visibility, status, or rank". For notarization (AltStore PAL) that rule is not marked as applying. TestFlight without outside testers has no review, but Apple's contract still expects test apps to follow the rules. The app, its description and the notes for the reviewers say openly what the PC program does.

## Once, by hand
1. Join the Apple Developer Program, accept the current contracts, declare the trader status.
2. Create the App IDs, the App Group (if the app has a widget) and the app in App Store Connect: name `SIA: Remote Control`, bundle ID `io.github.rheinwolf.steamidle.remote`.
3. App Store Connect > Users and Access > Integrations: request API access, create a **team key** with the role *Admin* (cloud signing needs it). The `.p8` file can be downloaded only once.
4. GitHub > Settings > Environments > `apple`, only for the branch `main`, with the secrets `APPLE_API_KEY_P8` (whole file as text), `APPLE_API_KEY_ID`, `APPLE_API_ISSUER_ID`.
5. **Last:** GitHub > Settings > Secrets and variables > Actions > Variables: `APPLE_TEAM_ID`. This is the main switch; deleting it switches everything off. Optional: `APPLE_DEVELOPER_NAME`, the name shown in AltStore.
6. For AltStore: register at AltStore, enter its token under Integrations > Marketplace, GitHub > Settings > Pages > Source: *GitHub Actions*.

## Push to your own iPhone (v2.3.7)
The key belongs in your **own** Cloudflare mailbox and nowhere else: not in the app, not in this repository, not in a chat. Whoever has it can send messages in the app's name. It works only for the person who owns the Apple account; there is no shared service for other users.

1. Apple Developer > Identifiers > `io.github.rheinwolf.steamidle.remote`: switch on *Push Notifications*.
2. Apple Developer > Keys: create a key with *Apple Push Notifications service (APNs)*, environment *Production* (or both). The `.p8` file can be downloaded only once. It is **not** the key from App Store Connect above.
3. On the PC set up the mailbox once more if the program asks for it (*Settings > Phone remote*).
4. Cloudflare > Workers > your `steam-idle-relay-…` > Settings > Variables and Secrets: add three entries of the type **Secret**: `APNS_KEY` (whole `.p8` file as text), `APNS_KEY_ID` (10 characters), `APNS_TEAM_ID` (10 characters). Setting up the mailbox again keeps them.
5. Install the app through TestFlight or AltStore PAL and open it once. A copy from Sideloadly with a free Apple ID gets no push address and goes on looking by itself.

The entitlement is in `mobile/ios-native/Entitlements/SIARemote.entitlements`. To switch it off, delete the three secrets.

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

Not tried yet: everything that needs the real keys (signature, upload, submission, AltStore package, push). The push was tested with a stand-in for Apple's server only.
