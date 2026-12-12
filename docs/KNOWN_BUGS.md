# Known Bugs & Workarounds (AxionOS 2.9 NOESIS on KJ7)

This list tracks all confirmed issues observed during direct physical testing on **TECNO Spark 20 Pro+ (`KJ7`)** running **AxionOS 2.9 NOESIS (`axion-23.2`)**.

---

## 1. NFC (ST21NFC) Not Working

- **Symptom:** NFC does not function.
- **Technical Notes:** The 5 NFC feature permission XMLs are installed under `/vendor/etc/permissions/` and `android.hardware.nfc@1.2-service-st` is shipped from stock vendor, but ST21NFC runtime bring-up on Android 16 is still incomplete.
- **Status:** Known issue across KJ7 custom ROMs.

---

## 2. In-Display Optical Fingerprint (FOD / UDFPS) Not Working

- **Symptom:** Under-display optical fingerprint enrollment and unlock are unavailable.
- **Cause:** KJ7 uses a Transsion Goodix/Silead HIDL 2.1 optical fingerprint stack (`tran_fp.ko`, `vendor.silead.hardware.fingerprintext@1.0`, `gf_fingerprint.default.so`) requiring custom UDFPS HBM/dim-layer framework wiring.
- **Status:** Intentionally deferred; known community limitation on KJ7 AOSP ROMs. (Camera-based **Face Unlock** is available and verified working as an alternative.)

---

## 3. Mild Refresh Rate Dip on Quick Settings Window Blur

- **Symptom:** Pulling down Quick Settings with Window Blur active feels slightly below 120 Hz on Mali-G57 MC2 (even while the refresh rate overlay indicator still reads 120 Hz). Overall system and Settings navigation remain smooth.
- **Workaround (No Rebuild Required):**
  - Disable blur at runtime via **Settings -> Accessibility -> Color and motion -> Reduce blur effects** or **Developer options -> Allow window-level blurs**.
  - To remove blur support at build time, delete `ro.surface_flinger.supports_background_blur=1` and `ro.sf.blurs_are_expensive=1` from `configs/properties/system.prop`.

---

## 4. Stock Prebuilt GKI Kernel `5.10.237` Missing Android 16 Syscalls

- **Symptom when booting with stock `boot.img` (`5.10.237-android12-9`):**
  1. **Wi-Fi Hotspot with SIM fails (`Broken pipe` / `EREMOTEIO 121`):** Stock `5.10.237` lacks `CLOSE_RANGE_CLOEXEC`, causing `dnsmasq` spawned by `netd` to fail before `execve`.
  2. **Heavy `BLASTBufferQueue` `errno=38` logcat flood:** Stock `5.10.237` lacks `epoll_pwait2`, causing `RenderThread` busy-spin.
- **Verified Workaround:**
  - After flashing the AxionOS OTA zip, flash a custom GKI 5.10 kernel that backports `CLOSE_RANGE_CLOEXEC` and `epoll_pwait2` via AnyKernel3.
  - **Verified Kernel:** **Aetherium 4.5C (`5.10.269`, ReSukiSU + SuSFS)** from `kaminarich/GKI-Kernel` (`aetherium` branch).

---

## 5. SELinux Enforcing & Third-Party Zygisk Modules

- **ROM SELinux Status:** Stage 1 vendor sepolicy was live-verified in `Enforcing` mode (`setenforce 1`) with 0 vendor services remaining in `u:r:init:s0`, verified hardware brightness scaling (`29 -> 79 -> 239 -> 29`), Vibrator, Power HAL + GPU boost, Thermal, Sensors, Audio, Storage, Hotspot, and Shopee camera working. Stage 2 removes `androidboot.selinux=permissive` from `BoardConfig.mk` (pending next full VPS rebuild).
- **Third-Party Module Caveat (`hma_oss_zygisk`):** During live `Enforcing` testing, the third-party Zygisk module `/data/adb/modules/hma_oss_zygisk` triggered `SIGABRT` in `zygote64` when forking apps (`ReSukiSU`, `GCam`, `com.android.bluetooth`) because `zygote` is denied `read` on `adb_data_file` directories under AOSP SELinux. Fix at the module level (disable `hma_oss_zygisk` or add `allow zygote adb_data_file dir { read open search getattr }` to the module's `sepolicy.rule`), never in ROM sepolicy.

---

## 6. OrangeFox Recovery Format Data Quirk on Android 16

- **Symptom:** OrangeFox V2098 may fail to wipe Android 16 encrypted `/data`.
- **Workaround:** Use the built-in **Axion/Lineage Recovery** (`vendor_boot.img` from the build output) -> *Factory reset -> Format data/factory reset* for clean installation.
