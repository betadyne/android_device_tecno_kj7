# LineageOS 23.2 Verified Test Results & Bring-Up Status (KJ7)

This document records direct physical-device test results on **TECNO Spark 20 Pro+ (`KJ7`, Slot B)** running **LineageOS 23.2 (`lineage_kj7-bp4a-userdebug`)** paired with **Aetherium 4.5C (`5.10.269`, ReSukiSU + SuSFS)** on top of stock baseline `KJ7-H895MNOAk-U-OP-260112V2294` (vendor `260112V2353`).

---

## 1. Hardware & Feature Test Matrix (Direct Device Testing)

| Category | Feature / Subsystem | Status | Direct Test Evidence & Technical Notes |
| :--- | :--- | :--- | :--- |
| **Core Boot** | System boot (Slot B) | **VERIFIED** | Boots cleanly into Android 16 (`BP4A`) with `zygote64_32` (64/32-bit compatibility). |
| **Display** | 120 Hz AMOLED refresh rate | **VERIFIED** | Unlocked via `config_defaultPeakRefreshRate=120` in `FrameworksResOverlayKJ7`; verified `1080x2436 @ 120.00 Hz` live. |
| **Display** | Auto Brightness | **VERIFIED** | Under-screen ALS calibration properties aligned with stock KJ7; verified working on device. |
| **Display** | Auto-Rotate | **VERIFIED** | Stock `android.hardware.sensors@2.0-service.multihal-mediatek` verified working. |
| **Display** | Always On Display (AOD) | **VERIFIED** | Fixed by setting `config_dozeComponent` to `com.android.systemui/com.android.systemui.doze.DozeService` plus AMOLED doze flags. |
| **Display / UI** | Settings page navigation smoothness | **BUG (LAGGY)** | Navigating between Settings pages still feels laggy on LineageOS 23.2; resolved on the `axion-23.2` branch. |
| **Connectivity** | Wi-Fi (2.4 GHz & 5 GHz) | **VERIFIED** | Fixed with `libwifi-hal-mtk` shim and removal of unsupported 802.11ax overrides for MT6631 Wi-Fi 5. |
| **Connectivity** | SIM / 4G LTE Cellular | **VERIFIED** | Dual-SIM DSDS RIL (`mtkfusionrild`) and mobile data verified working on device. |
| **Connectivity** | Wi-Fi Hotspot Tethering (with SIM) | **VERIFIED** | Tested sharing mobile internet from KJ7 to PC via Wi-Fi hotspot; requires Aetherium `5.10.269` (`CLOSE_RANGE_CLOEXEC`). |
| **Storage / USB** | Internal Storage (`/sdcard`) | **VERIFIED** | Fixed after removing broken legacy `android.hardware.media.omx@1.0` HAL that deadlocked `StorageManagerService`. |
| **Storage / USB** | USB MTP File Transfer | **VERIFIED** | Fixed with LineageOS AIDL `android.hardware.usb.gadget-service.mediatek`, `init.mt6789.usb.rc`, `vendor.usb.controller=musb-hdrc`, and OMX removal. |
| **Media** | Camera (rear & front) | **VERIFIED** | Working after resolving `cameraserver` hang caused by legacy OMX 1.0 VINTF entry. |
| **Media** | Audio (speaker & microphone) | **VERIFIED** | Fixed via `libalsautils-v31` + `libtinyxml2-v34` ELF patches and `/data/vendor/audiohal` init mkdir. |
| **Performance** | Power HAL (`pixel-libperfmgr`) + ADPF | **VERIFIED** | Rewritten `powerhint.json` for real MT6789 `sugov_ext` + `13000000.mali` + A16 `AdpfConfig`; live `HintManager Running: true` (`16 Nodes`, `2 AdpfConfigs`, `31 actions`). |
| **Performance** | Zero `BLASTBufferQueue` `errno=38` spam | **VERIFIED** | Dropped from 38,939 errors/sec on stock `5.10.237` to `0` under Aetherium `5.10.269` (native `epoll_pwait2`). |
| **SELinux** | Enforcing policy & cmdline | **PORTED (READY FOR BUILD)** | Full vendor SELinux policy ported from live `setenforce 1` Stage 1 verification on `axion-23.2`; `androidboot.selinux=permissive` removed from `BoardConfig.mk` and `ro.vendor.mtk_nn_baseline_support=1` enabled (pending next full VPS rebuild). |
| **Biometrics** | In-Display Optical Fingerprint (FOD) | **NOT WORKING** | Goodix/Silead HIDL 2.1 optical FOD not yet implemented (known KJ7 community limitation). |
| **Biometrics** | Face Unlock | **N/A** | Not included in upstream LineageOS (verified working on `axion-23.2`). |
| **NFC** | NFC (ST21NFC) | **NOT WORKING** | Known issue across KJ7 custom ROMs; 5 NFC permission XMLs and `android.hardware.nfc@1.2-service-st` are present. |
| **Recovery** | LineageOS Recovery USB ADB (`vendor_boot.img`) | **NOT YET TESTED** | `init.recovery.mt6789.rc` updated with unconditional `kernel_init_done 1` and `cmode 1`; pending manual user test. |

---

## 2. Summary of Key Engineering Fixes in `lineage-23.2`

1. **VNDK & Stock Blob Compatibility (`extract-files.py`, `prebuilts/`):**
   - Added `android.hardware.security.keymint-V1-ndk_platform-v32`, `libalsautils-v31` (32/64-bit), and `libwifi-hal-mtk` (64-bit).
   - Patched `audio.primary.mediatek`, `pq@2.15-impl`, `libpowerhal`, `librt_extamp_intf`, `dconfig`, and `wifi@1.0-service-lazy` to link against compat shims (`libalsautils-v31`, `libtinyxml2-v34`, `libwifi-hal-mtk`).
2. **Storage, MTP, and Camera Deadlock Fix (OMX 1.0 Removal):**
   - Removed broken stock `android.hardware.media.omx@1.0-service` (missing `libstagefright_omx.so` on Android 16) and its VINTF manifest entry. Codec2 (`android.hardware.media.c2@1.2-mediatek` + `swcodec`) handles media without blocking `StorageManagerService` (`emulated;0` mount) or `cameraserver`.
3. **USB Gadget & MTP Fix:**
   - Replaced stock `init.mt6789.usb.rc` with LineageOS AIDL `android.hardware.usb.gadget-service.mediatek`, `init.mt6789.usb.rc`, `vendor.usb.controller=musb-hdrc`, and `kernel_init_done 1` in `early-init`.
4. **Power HAL, ADPF, and Thermal Alignment:**
   - Rewrote `configs/power/powerhint.json` to match real MT6789 OPP tables (`2.0 GHz` little / `2.2 GHz` big), `sugov_ext`, `13000000.mali`, `/sys/kernel/ged/hal/custom_boost_gpu_freq`, and Android 16 `AdpfConfig` heuristic fields.
   - Added `setprop vendor.powerhal.init 1` on `sys.boot_completed=1` in `init.mt6789.rc`.
   - Mapped `configs/thermal/thermal_info_config.json` to real kernel thermal zones (`soc_max`, `gpu1`, `battery`, `ap_ntc`, `ltepa_ntc`, `soc1`).
5. **Display, AOD, Composer, and Service Cleanup:**
   - Switched from broken stock composer binaries to source-built `android.hardware.graphics.composer@2.3-service`.
   - Raised `config_defaultPeakRefreshRate` to `120` and enabled AMOLED AOD (`config_dozeComponent`).
   - Removed spamming HiOS `pnpmgr`, `paytrigger@1.0-service` rc/manifest, `chipinfo_init.rc`, and `aee_aedv64_v2.rc`.
