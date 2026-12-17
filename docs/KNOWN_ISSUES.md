# Known issues

## Main-menu world re-entry still crashes

Reported on the private v2 test after the initial wake-up crash was avoided:

1. Load a world and play.
2. Save.
3. Leave the world for the main menu without fully terminating the app.
4. Enter a world again.
5. A crash is reported.

The reporter considers the game playable otherwise. A crash trace for this particular v2 sequence has not yet been analyzed. Do not label it fixed.

Suggested interim workflow: save, fully close the app, then relaunch before entering the world again. This is an interim workflow based on the user's report, not a verified universal solution. Keep backups.

A next investigation should compare world teardown and re-entry: character and inventory object-table entries, owner/outer/world pointers, controller references and world-scoped caches. It must distinguish retained references from a previous world from the first-load pointer corruption. There is not yet evidence proving the specific root cause.

## Device and build coverage

- One reported S25 Ultra / Android 17 test; no claim for all phones or Android versions.
- ARM64 only. The local builder omits ARMv7 libraries.
- Exact original APK/native hashes are required. No automatic adaptation to other versions.
- Fullscreen behavior is experimental and not fully verified on every orientation/cutout setting.
- Re-signing and changing package identity can affect Google Play sign-in, purchases and cloud features. Those are not validated by this project.

## Public builder versus private test app

The public source builder creates a new local package with the user's own key. The same native bytes have been checked against the private v2 build, but the new public package itself needs real-device validation. It does not update somebody else's already installed private test app.
