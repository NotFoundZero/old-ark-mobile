# Local installation notes

These steps use a locally built APK and your own original OBBs. They do not install or publish a bundled game.

1. Build `private/ark-compat.apk` using the README.
2. Keep your original app and save backup. Install the separate app with your usual Android package installer, or with Android Platform Tools:

```sh
adb install private/ark-compat.apk
```

If Android rejects installation, inspect the exact error and relevant package-manager logs. This project does not disable a verifier or device protection setting.

3. For the default package, the new app needs these **local copies**, using your original OBB contents:

```text
/sdcard/Android/obb/local.arkmobile.compat/main.150.local.arkmobile.compat.obb
/sdcard/Android/obb/local.arkmobile.compat/patch.150.local.arkmobile.compat.obb
```

The tested originals were 1,926,728,087 bytes and 460,469,226 bytes respectively. Matching size alone does not authenticate a file. Do not rename or remove the originals from your existing app's directory; copy them for the separate app. No OBB is supplied here.

4. Launch **ARK Mobile Compat**, allow the permissions it requests and test a disposable world. Existing saves are not automatically imported.
5. Test ordinary play, saving, full app restart and reloading separately. The main-menu reload crash is still an open issue.

For a later build, retain the exact package ID and your own original local key/certificate, then install with `adb install -r`. Do not uninstall as a workaround for an update-key mismatch; that can remove app-private saves. A missing private signing key cannot be recovered from its certificate.

To collect relevant local logs while testing:

```sh
adb logcat -v threadtime ARK_RELOAD:I ARK_DIAG:D DEBUG:F libc:F AndroidRuntime:E *:S
```

Shell quoting varies; quote `*:S` if your shell expands it. Review and redact the captured text before attaching it to an issue. Avoid uploading full device bugreports or save archives publicly.
