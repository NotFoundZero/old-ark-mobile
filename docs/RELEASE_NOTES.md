# Experimental v0.2.0

The repository owner reports that the private compatibility build made old ARK Mobile playable on their Samsung Galaxy S25 Ultra running Android 17. No other device has been verified by this project. Compatibility, stability and fullscreen behavior are not guaranteed.

The save -> main menu -> world re-entry crash remains open. A full app restart between world sessions is an interim workflow, not a universal fix.

This source release contains local patch/build tools and a small compatibility delta, without game files, saves, personal logs or signing keys. The public builder creates a separate locally signed package; its native bytes match the private tested build, but that new package itself has only been validated offline so far.

Validation: seven source-only patch-safety tests passed. A local end-to-end build from the exact original APK passed native hash matching, manifest checks, APK archive integrity, independent v2 signature/content digest checks and signing-certificate continuity. Those results do not replace real-device testing.
