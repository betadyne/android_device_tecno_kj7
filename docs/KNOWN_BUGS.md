# Known Bugs & Workarounds (LineageOS 23.2 on KJ7)

This list tracks all confirmed issues observed during physical testing on **TECNO Spark 20 Pro+ (`KJ7`)**.

---

## 1. Settings Page Navigation Lag (LineageOS 23.2 Specific)

- **Symptom:** Opening subpages in the Settings app feels stuttery (`SurfaceFlinger: trackPendingFrame: Too many pending frames`).
- **Scope:** Observed on LineageOS 23.2 regardless of `is_expressive_design_enabled` state, even with 120 Hz active and Power HAL + ADPF running.
- **Status:** Unresolved on `lineage-23.2`. Does **not** reproduce on the [`axion-23.2`](https://github.com/betadyne/android_device_tecno_kj7/tree/axion-23.2) branch (AxionOS 2.9 NOESIS Settings navigation was verified smooth on the same device).

---

## 2. NFC (ST21NFC) Not Working

- **Symptom:** NFC toggle/service does not function properly.
- **Technical Notes:**
  - The 5 NFC feature permission XMLs are installed under `/vendor/etc/permissions/` and `android.hardware.nfc@1.2-service-st` is shipped from stock vendor.
  - On unformatted `/data`, `com.android.nfc` can also remain cached as `enabled=2` (disabled).
- **Status:** Known issue across KJ7 custom ROMs; pending further ST21NFC HAL/firmware bring-up on Android 16.

---

## 3. In-Display Optical Fingerprint (FOD / UDFPS) Not Working

- **Symptom:** Fingerprint enrollment and unlock are unavailable.
- **Cause:** KJ7 uses a Transsion Goodix/Silead HIDL 2.1 under-display optical fingerprint stack (`tran_fp.ko`, `vendor.silead.hardware.fingerprintext@1.0`, `gf_fingerprint.default.so`) requiring custom UDFPS HBM/dim-layer framework wiring on Android 16.
- **Status:** Intentionally deferred; known community limitation on KJ7 AOSP ROMs.

---

## 4. Stock Prebuilt GKI Kernel `5.10.237` Missing Android 16 Syscalls

- **Symptom when booting with stock `boot.img` (`5.10.237-android12-9`):**
  1. **Wi-Fi Hotspot with SIM fails (`Broken pipe` / `EREMOTEIO 121`):** `bionic/libc/bionic/spawn.cpp` calls `close_range(..., CLOSE_RANGE_CLOEXEC)` when `netd` spawns `dnsmasq`; stock `5.10.237` returns `EINVAL`, causing `dnsmasq` to exit before `execve`.
  2. **Heavy logcat flood (`BLASTBufferQueue: epoll_wait error errno=38`):** `frameworks/native` calls `epoll_pwait2`; stock `5.10.237` returns `ENOSYS`, causing `RenderThread` to busy-spin at ~38,939 errors/sec.
- **Design Decision & Verified Workaround:**
  - `bionic` and `frameworks/native` are kept 100% unmodified upstream.
  - Flash a custom GKI 5.10 kernel that backports both `CLOSE_RANGE_CLOEXEC` and `epoll_pwait2` via AnyKernel3 after flashing the ROM.
  - **Verified Kernel:** **Aetherium 4.5C (`5.10.269`, ReSukiSU + SuSFS)** from `kaminarich/GKI-Kernel` (`aetherium` branch) resolves both issues completely (SIM hotspot works to PC and `BLASTBufferQueue` error count drops to `0`).

---

## 5. Face Unlock Unavailable

- **Cause:** Upstream LineageOS does not ship camera-based Face Unlock.
- **Alternative:** Use the [`axion-23.2`](https://github.com/betadyne/android_device_tecno_kj7/tree/axion-23.2) branch (AxionOS 2.9 NOESIS), where built-in Face Unlock is verified working on KJ7.

---

## 6. SELinux Enforcing & Third-Party Zygisk Modules

- **ROM SELinux Status:** Full vendor SELinux policies (domain transitions for all Transsion HALs/daemons including `hal_light_default`, `hal_trancam_default`, `hal_fingerprint_default`, `vendor_transsion_daemon`, plus camera, audio, sensors, GPU boost, PQ, `fsck` `tranfs`, and `vendor_public_prop` camera properties) were ported from live Stage 1 `Enforcing` verification on `axion-23.2`, and `androidboot.selinux=permissive` has been removed from `BoardConfig.mk` (ready for next full build).
- **Third-Party Module Caveat (`hma_oss_zygisk`):** Under SELinux Enforcing, third-party Zygisk modules that open `/data/adb/modules/*` (`adb_data_file`) from `zygote64` can cause newly forked apps to `SIGABRT`. Fix at the module level via the module's own `sepolicy.rule` or disable the module, never in ROM sepolicy.

---

## 7. OrangeFox Recovery Format Data Quirk on Android 16

- **Symptom:** Running "Format Data" in OrangeFox V2098 may leave Android 16 `/data` intact (old gallery photos and stale package states persist across flashes).
- **Workaround:** Use the built-in **LineageOS Recovery** (`vendor_boot.img` from the build output) -> *Factory reset -> Format data/factory reset* whenever a true clean wipe is required.
