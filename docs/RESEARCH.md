# Investigation notes

## Input and native layout

The tested original APK is old ARK Mobile 2.0.29, versionCode 152, target SDK 33, Unreal Engine 4.17.2. APK and native SHA-256 values are recorded in `patches/input.json`; that file identifies the specific tested input, not a publisher authenticity guarantee.

The game expects OBB version 150; the difference between APK versionCode 152 and OBB filename 150 is not by itself an error.

Both supplied OBB ZIP containers passed their internal CRC checks. The two PAK indexes passed their SHA-1 checks. All 57,894 PAK entries passed stored-data SHA-1 and uncompressed-length checks. This demonstrated internal consistency against their own metadata, not absence of every possible semantic asset bug.

The inspected save had its inventory component reference, 18 inventory item references and ten hotbar slots. Missing inventory records were therefore not established as the cause.

## Earlier runtime failure

The original reload tombstone pointed to:

```text
AShooterCharacter::Tick
  -> UPrimalInventoryComponent::ActivePlayerInventoryTick
  -> UWorld::TimeSince
```

The world argument was null. The character inventory field was at offset `0x1070`; the inventory cached world was at `0x1e0`, with owner at `0x1a8` and UObject outer at `0x20`.

A dump around the stale inventory pointer showed a zeroed object header. That did not prove garbage collection caused it. A GC-clustering configuration experiment did not solve the issue.

## What the first recovery test established

A later phone trace logged an intact inventory at saved-world load, with matching owner and outer. Several seconds later the character field held a different invalid pointer. Registry scanning found exactly one live inventory belonging to that same character and restored the field to the earlier valid instance. The log explicitly recorded `reconnected-owned-inventory`.

This is evidence that the narrow recovery executed, not proof that the code which originally corrupted or replaced the pointer has been identified.

## Tracing bug removed in v2

The first test's later crash was in added diagnostic code, not the original TimeSince call. The generic UObject destructor observer inspected a bogus class pointer whose bits included `0x3e99999a3f400000`, then attempted a parent-class read at `+0x30`.

Both generic destruction observers were removed and their original game entry instructions restored. Pointer plausibility was tightened. The registry cache was also changed from a raw item pointer to an index resolved against the current registry allocation.

The specific inventory lifecycle hooks remain. Native hooks preserve x0-x18/x30, all vector registers, NZCV and stack alignment. Generated C reserves Android's x18. An additional non-executable RW zeroed state region and appended RX code stay in separate load segments.

## Still unresolved

The main-menu save/leave/re-enter sequence is reported to crash in v2. No claim is made that every world teardown, streaming, actor lifecycle, multiplayer, cloud save or purchase path works.

This repository documents an experimental mitigation and a reproducible local patch, not a complete source-level repair of the original game.
