# Mobile and desktop apps: MOB-01 to MOB-07, DESK-01 to DESK-04

Accounts for the stores are AOSSIE's: the contributor asks the admins on Discord, **early**, because
reviews can take weeks. Signing keys never go into the repo: use CI secrets set by an admin, and
make sure that an admin keeps a backup of the Android signing key.

Incubating projects have no releases or CI of their own. Give the exact build commands in the
README, and choose the app ID (e.g. `org.aossie.<project>`), licence and dependencies so that the
stores will accept the project later.

## Mobile

- **Splash screen (MOB-01):** AOSSIE's logo at the bottom, the project's logo in the center. Android 12+
  controls its system splash screen, which supports a branding image at the bottom
  (`windowSplashScreenBrandingImage`); in Flutter, `flutter_native_splash` has a `branding` option.
  Check light, dark and small screens.
- **Releases (MOB-02, MOB-03):** a workflow on version tags that tests, builds a signed release APK
  and attaches it, with its SHA-256, to a GitHub release with readable notes. Raise the version code
  each time.
- **Stores (MOB-04 to MOB-07):** prepare the listing text, screenshots, privacy policy and data
  safety answers from what the app *really* does. Check each store's current rules, e.g. on testing
  periods for new accounts and target API level.
- **F-Droid:** everything must be free software, including dependencies: no Google Play Services,
  Firebase or proprietary analytics. Decide this at the start; removing them later is hard. Add
  Fastlane metadata (`fastlane/metadata/android/en-US/`) and submit to
  [fdroiddata](https://gitlab.com/fdroid/fdroiddata).

## Desktop

- **Releases (DESK-01, DESK-02, DESK-04):** a workflow on version tags that builds for Linux, macOS and
  Windows and attaches installers and checksums. Mark betas as pre-releases. If builds are unsigned,
  say in the README what warnings users will see.
- **Flathub (DESK-03):** the submission needs an app ID, a manifest that builds from source without
  network access, a `.desktop` file, an icon and AppStream metadata with screenshots. **Do not write
  or edit the Flathub manifest, and do not open or automate the submission:** Flathub's
  [generative AI policy](https://docs.flathub.org/docs/for-app-authors/requirements) forbids
  AI-generated or AI-assisted manifests and pull requests opened by AI agents, and asks submitters to
  disclose other AI-generated material, including the app's code. You may explain the
  [submission guide](https://docs.flathub.org/docs/for-app-authors/submission); the contributor writes and
  submits. Reviewers may still refuse an app for excessive AI-generated content. If they do,
  record that in `ProjectStatus.md`.
