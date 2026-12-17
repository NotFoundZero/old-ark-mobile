# Old ARK Mobile — experimental compatibility patch

I tested this on my **Samsung Galaxy S25 Ultra running Android 17**. It made old ARK Mobile playable on my phone, but **there is no guarantee it will work on every device**.

This is an unofficial, experimental patch for **old ARK Mobile 2.0.29, versionCode 152, ARM64**. It is not a complete or universally tested fix.

**Known issue:** after saving, returning to the main menu and entering a world again in the same app session can still crash. Fully restarting the app between world sessions is the suggested interim workflow, not a guaranteed solution.

The phone result refers to the private ARK Reload Test v2 build. The public builder uses the same native patch bytes, but its new separate package has only been validated offline so far.

This repository contains original patching tools, native recovery/tracing code and a small hash-checked binary delta. It contains **no APK, OBB, game assets, saves, device logs or signing keys**. Supply your own original game files locally.

## What changed

- Initialize missing Vulkan allocator heap entries for memory types reported by the device. This addressed the observed startup failure and allowed the world to render in the private test build.
- Recover a player character's stale inventory reference only when exactly one live inventory component belongs to that same character. The phone log confirmed that this recovery triggered.
- Retain the experimental fullscreen/cutout and slot guards used during investigation.
- Remove the generic destruction observers introduced in the first test build. One of those observers caused a separate, confirmed crash.
- Resolve the cached inventory registry index against the current registry allocation rather than keeping a raw registry-entry address.

See [known issues](docs/KNOWN_ISSUES.md) and [technical notes](docs/RESEARCH.md) before use.

## Build locally from your own APK

Use Python 3.10 or newer. From the repository directory:

```sh
python -m pip install -r requirements.txt
python tools/build_apk.py --apk "/path/to/ARK Survival Evolved-2.0.29.apk" --out private/ark-compat.apk
```

The builder accepts only the exact APK hash recorded in [patches/input.json](patches/input.json). A similarly named APK, a different versionCode or a different native library is refused.

The result is a separate ARM64 app named **ARK Mobile Compat**, package **`local.arkmobile.compat`**. The original game package is not overwritten. The builder generates a **new local signing key** under `private/`; keep that key and its certificate for subsequent updates. Do not publish them.

The public builder's new package has been validated offline for manifest structure, signature and native output. It has **not yet been separately tested on a phone**. The phone result above refers to the private ARK Reload Test v2 package with the identical native patch.

## Install and provide your own OBBs

See [installation notes](docs/INSTALL.md). The builder does not download a game, distribute its files, copy saves or unlock purchases.

To patch only an extracted native library:

```sh
python tools/patch_library.py --input libUE4.so --output private/libUE4.patched.so
```

Patching a native library alone does not produce an installable APK.

## Report a problem

Use the bug-report template. Include the build number, phone model, Android version, exact reproduction steps and whether the crash happens after a full app restart or only after returning to the main menu. Review and redact logs before sharing. Do not attach game files, save archives or signing keys to an issue.

## Verification and limits

The private build was checked for archive integrity, APK v2 signing, native segment boundaries and register preservation. Synthetic recovery tests covered unique/missing/ambiguous candidates, wrong owners, pending destruction, the malformed class pointer seen in a phone crash and registry relocation. These checks do not establish that every code path is safe or every device is supported.

For source-only tests:

```sh
python -m unittest discover -s tests -v
```

Native tracing/recovery source is in `src/`. The delta also retains earlier compatibility stubs; an exact local library hash check is required because offsets are build-specific. This is binary compatibility work, not an Unreal Engine project or a UE5 port.

## Scope and license

MIT applies to original material in this repository. ARK, Unreal Engine and the original game files remain the property of their respective owners. This is an unofficial experiment, not an official update. No Primal Pass, amber or other paid entitlement unlocking is included.
