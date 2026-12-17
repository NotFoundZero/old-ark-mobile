# Old ARK Mobile: Windows download, build and installation tutorial

I tested the private compatibility build on my **Samsung Galaxy S25 Ultra running Android 17**, and it made the game playable on my phone. **There is no guarantee it will work on other devices.**

A known crash remains when saving, returning to the main menu and entering a world again in the same app session. This is an experimental workaround, not a complete fix.

The public builder produces a separate app using the same native patch bytes. That new public package has been checked offline but has not yet been separately tested on a phone. Follow this guide knowing that distinction.

## What you are downloading

This GitHub project supplies patch/build tools. It does not supply ARK itself or a ready-made game APK. You need your own original APK and both OBB files.

The supported APK is **old ARK Mobile 2.0.29, versionCode 152, ARM64**. The builder verifies the exact tested APK hash, not only the filename or version label. Other builds are refused.

## 1. Get the tools

You need:

- A Windows PC and a USB cable that supports data.
- About **3 GB free on the phone** for the separate app and OBB copies.
- [Python for Windows](https://www.python.org/downloads/windows/), version 3.10 or newer.
- [Android SDK Platform-Tools for Windows](https://developer.android.com/tools/releases/platform-tools).
- Your own original APK, main OBB and patch OBB.

Install Python. Extract the Android Platform-Tools ZIP and put its **inner `platform-tools` folder** inside Downloads. That folder should contain `adb.exe`.

Your expected ADB location will then be:

```text
C:\Users\YOUR_WINDOWS_USERNAME\Downloads\platform-tools\adb.exe
```

No Android Studio, root or virtual machine is required by these steps. The game may still be incompatible with a particular device.

## 2. Download this GitHub project

1. Open the repository's main page.
2. Click the green **Code** button.
3. Choose **Download ZIP**.
4. Right-click the downloaded ZIP and choose **Extract All**.
5. Open the extracted project folder. You should see `README.md`, `requirements.txt`, `tools`, `src` and `patches` directly inside it.

Use the extracted folder, not the compressed ZIP view.

## 3. Prepare your own game files

Inside that project folder, create a folder called **`inputs`**.

Copy your own files into it and give the **copies** these simple names:

```text
inputs\game-original.apk
inputs\main.obb
inputs\patch.obb
```

Keep your original app, game files and save backups in place. Renaming a copied OBB does not convert or modify its contents.

For reference, the tested OBB sizes were:

| File | Exact size |
| --- | ---: |
| Main OBB | 1,926,728,087 bytes |
| Patch OBB | 460,469,226 bytes |

Matching size alone does not establish that a file is authentic or compatible. The tested main and patch filenames used expansion version **150**, even though the APK's versionCode is **152**.

## 4. Open Command Prompt in the correct folder

While viewing the extracted project folder in File Explorer:

1. Click its **address bar** at the top.
2. Type **`cmd`**.
3. Press **Enter**.

The black window should now be in the project folder, where `requirements.txt` is located.

Check Python:

```cmd
python --version
```

If Windows cannot find Python, finish its installation and open a new Command Prompt. If your installation provides `py` instead, use `py` in place of the initial `python` in the commands below.

## 5. Build your separate compatibility APK

Run these commands one at a time:

```cmd
python -m pip install -r requirements.txt
```

```cmd
python tools/build_apk.py --apk "inputs\game-original.apk" --out "private\ark-compat.apk"
```

Wait for the build to finish. It should print a success message and create:

```text
private\ark-compat.apk
```

The build also creates your own local signing key and certificate under `private`. **Keep them privately for future updates.** They are not the repository maintainer's private test key.

If it says the APK is unsupported, stop. The supported input's SHA-256 is recorded in `patches/input.json`. Do not remove the hash check or substitute arbitrary native binaries.

If the output APK already exists, the builder deliberately refuses to overwrite it. For another build, choose a new output filename while keeping the same signing key.

## 6. Connect your phone

Enable **Developer options** and **USB debugging** on your phone. Android documents the process in [Configure on-device developer options](https://developer.android.com/studio/debug/dev-options); menu locations vary by phone.

Connect the phone by USB and unlock it.

In the same project Command Prompt, set the ADB location:

```cmd
set "ARK_ADB=%USERPROFILE%\Downloads\platform-tools\adb.exe"
```

Then run:

```cmd
"%ARK_ADB%" devices
```

If the phone asks whether to allow USB debugging, approve the connection to your PC and run the command again.

Continue only when your phone appears with **`device`** beside it.

- **`unauthorized`**: unlock the phone and check for its USB-debugging prompt.
- **No phone listed**: check the data cable and USB connection.
- **ADB file not found**: confirm the actual extracted `platform-tools` location and correct `ARK_ADB` accordingly.

## 7. Install the separate app

From the same window, run:

```cmd
"%ARK_ADB%" install "private\ark-compat.apk"
```

Wait for **`Success`**.

The new app is named **ARK Mobile Compat**, with package ID:

```text
local.arkmobile.compat
```

It is separate from the original ARK app and from the maintainer's private ARK Reload Test app. These commands do not uninstall either of those apps.

If Android rejects the installation, stop and inspect the exact error and any visible phone prompt. This guide does not ask you to disable Android's verification or device protections.

## 8. Copy your own OBBs to the new package

Keep the phone connected. These commands create the separate app's OBB directory and copy your local OBB files into it.

Run each line separately:

```cmd
"%ARK_ADB%" shell mkdir -p /sdcard/Android/obb/local.arkmobile.compat
```

```cmd
"%ARK_ADB%" push "inputs\main.obb" /sdcard/Android/obb/local.arkmobile.compat/main.150.local.arkmobile.compat.obb
```

```cmd
"%ARK_ADB%" push "inputs\patch.obb" /sdcard/Android/obb/local.arkmobile.compat/patch.150.local.arkmobile.compat.obb
```

The main file is large. Wait for each transfer to complete before entering the next command. Keep USB connected.

These are copied files for the new app. Do not move the originals out of another app's OBB directory.

## 9. Test the game

1. Open **ARK Mobile Compat** on the phone.
2. Allow the permissions it requests.
3. Start with a disposable new world to check that the game renders and plays.
4. Move around and open the inventory for at least five minutes.
5. Save, fully close the app, reopen it and try loading the saved world.

Existing saves are not automatically imported into this new package. This tutorial does not include save migration.

**Known issue:** the private test build can still crash when you return to the main menu and enter a world again without restarting the app. The suggested interim workflow is to save, fully close the app and then reopen it before re-entering. That workflow is not a guarantee of stability on every device.

Google Play sign-in, purchases, cloud saves, multiplayer and every graphics setting have not been verified for this locally re-signed package.

## 10. Report what happened

A useful issue should include:

- Phone model and Android version.
- APK versionCode and patch version.
- Whether a new world works.
- Whether saving and loading after a full app restart works.
- Whether returning to the main menu and re-entering is the trigger.
- The exact error or a relevant redacted crash excerpt.

To record relevant logs, open a second Command Prompt and set `ARK_ADB` there as in step 6. Then run:

```cmd
"%ARK_ADB%" logcat -v threadtime ARK_RELOAD:I ARK_DIAG:D DEBUG:F libc:F AndroidRuntime:E "*:S" > ark-compat-log.txt
```

Reproduce the problem, then press **Ctrl+C in that logging window**. Review and redact the text before sharing an excerpt. Do not publish signing keys, saves, APKs, OBBs or full personal device bugreports in an issue.

## Future updates

Keep the same repository folder, package ID and your own local key/certificate. Build to a new filename, for example:

```cmd
python tools/build_apk.py --apk "inputs\game-original.apk" --out "private\ark-compat-update.apk"
```

After backing up your saves, install an update using:

```cmd
"%ARK_ADB%" install -r "private\ark-compat-update.apk"
```

A different signing key cannot update the existing package. Keep the original local key rather than uninstalling the app to get around a mismatch.

## What to keep off GitHub

Publish the source tools and documentation. Keep `inputs`, `private`, game files, signing keys, save backups and personal logs outside your public commits. The root `.gitignore` should be present in your repository; it lists these exclusions.

This project contains an experimental compatibility patch. It does not include paid entitlement unlocking or a UE5 recreation of ARK.
