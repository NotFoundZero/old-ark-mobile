# Native review source

These are the original tracing/recovery routines and fixed-address wrappers for the tested ARM64 input. They are not an Unreal Engine project and are not portable to another native build without review.

The supported local APK build path in the top-level README applies the checked native delta. That delta includes the earlier Vulkan/fullscreen/slot compatibility stubs as well as this probe.

`hooks.S` is intermediate assembly. Its absolute return targets must be relocated after linking; blindly inserting raw assembler output would be incorrect. `tools/relocate_probe.py` implements that post-link step and has been compared byte for byte with the compiled private v2 probe. Source experimentation needs an AArch64 compiler and careful native-layout/ABI verification; it is not the ordinary install path.

The private v2 probe was compiled with Zig 0.17.1's C compiler, freestanding AArch64, `-O2 -ffixed-x18 -fno-stack-protector -fno-builtin -fno-unwind-tables -fno-asynchronous-unwind-tables -nostdlib`, using `src/link.ld`. Keep x18 reserved on Android. The generic UObject destruction observers from v1 are intentionally absent.

A linked probe ELF can be postprocessed with:

```sh
python tools/relocate_probe.py --elf private/probe.elf --output private/probe.bin
```

This produces only the appended code section; it does not itself install or reconstruct all native compatibility stubs. Use the hash-checked delta builder for the reproducible tested library output.
