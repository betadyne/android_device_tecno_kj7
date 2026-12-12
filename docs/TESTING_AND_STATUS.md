# AxionOS 2.9 NOESIS Verified Test Results & Bring-Up Status (KJ7)

This document records direct physical-device test results on **TECNO Spark 20 Pro+ (`KJ7`, Slot B)** running **AxionOS 2.9 NOESIS (`axion-2.9-NOESIS-20261206-UNOFFICIAL-PICO-kj7`, `userdebug`)** paired with **Aetherium 4.5C (`5.10.269`, ReSukiSU + SuSFS)** on top of stock baseline `KJ7-H895MNOAk-U-OP-260112V2294` (vendor `260112V2353`).

---

## 1. Hardware & Feature Test Matrix (Direct Device Testing)

| Category | Feature / Subsystem | Status | Direct Test Evidence & Technical Notes |
| :--- | :--- | :--- | :--- |
| **Core Boot** | Clean boot (Slot B, `pico` GMS) | **VERIFIED** | Boots cleanly into Android 16 (`BP4A.251205.006`) signed with private `releasekey`; `zygote64_32` active. |
| **UI / Performance** | Settings page navigation | **VERIFIED (SMOOTH)** | Settings subpage navigation is smooth on AxionOS 2.9 NOESIS (resolves the Settings lag observed on LineageOS 23.2). |
| **UI / Performance** | Material 3 Expressive UI | **VERIFIED** | Enabled via `is_expressive_design_enabled=true` in `vendor.prop`. |
| **UI / Performance** | Window Blur | **VERIFIED (MINOR QS DIP)** | Functional via `ro.surface_flinger.supports_background_blur=1` and `ro.sf.blurs_are_expensive=1`. Mild perceived refresh rate dip when opening Quick Settings while indicator shows 120 Hz; tolerable and toggleable in Settings. |
| **Display** | 120 Hz AMOLED refresh rate | **VERIFIED** | Active 120 Hz on `1080x2436` AMOLED panel (`config_defaultPeakRefreshRate=120`). |
| **Display** | Always On Display (AOD) | **VERIFIED** | Works on AMOLED with `config_dozeComponent` and `TARGET_DOZE_DOUBLE_TAP_PULSE_SUPPORTED := true`. |
| **Display** | Auto Brightness & Auto-Rotate | **VERIFIED** | Stock MTK SensorTek ALS calibration and `sensors@2.0-service.multihal-mediatek` verified working. |
| **AxionOS Features** | Face Unlock | **VERIFIED** | Built-in `packages/apps/FaceUnlock` (`ro.face.sense_service=true`, `android.hardware.biometrics.face.xml`) works with front 32 MP camera. |
| **AxionOS Features** | AxionFx | **VERIFIED** | `TARGET_INCLUDE_AXFX := true`; `AxionFx.apk` installed and working. |
| **AxionOS Features** | Ax Kernel Manager (MT6789) | **VERIFIED** | Configured with real MT6789 sysfs paths: CPU `policy0` (`500-2000 MHz`), CPU `policy6` (`725-2200 MHz`), Mali-G57 MC2 devfreq (`13000000.mali`, `390-1100 MHz`), and `/sys/module/ged/parameters/gpu_loading`. |
| **GMS (`pico`)** | Google Play Store & Play Services | **VERIFIED** | `Phonesky` and `PrebuiltGmsCoreVic` included without Google/Pixel Setup Wizard (`TARGET_INCLUDE_PARTNER_SETUP := false`). |
| **Connectivity** | Wi-Fi (2.4 GHz & 5 GHz) | **VERIFIED** | MT6631 Wi-Fi 5 working with `libwifi-hal-mtk` shim. |
| **Connectivity** | SIM / 4G LTE Cellular | **VERIFIED** | Dual-SIM DSDS RIL (`mtkfusionrild`) and cellular data working. |
| **Connectivity** | Wi-Fi Hotspot Tethering (with SIM) | **VERIFIED** | Sharing SIM internet over Wi-Fi hotspot works under Aetherium `5.10.269` (`CLOSE_RANGE_CLOEXEC`). |
| **Storage / USB** | Internal Storage (`/sdcard`) | **VERIFIED** | Cleanly mounted on boot (legacy `media.omx@1.0` removed, `TARGET_SUPPORTS_OMX_SERVICE := false`). |
| **Storage / USB** | USB MTP File Transfer | **VERIFIED** | LineageOS AIDL `usb.gadget-service.mediatek` + `musb-hdrc` works cleanly with PC. |
| **Media** | Camera (rear & front) | **VERIFIED** | Working cleanly with zero `cameraserver` hang. |
| **Media** | Audio (speaker & microphone) | **VERIFIED** | Working cleanly (`libalsautils-v31` + `libtinyxml2-v34` + `/data/vendor/audiohal`). |
| **Performance** | Power HAL (`pixel-libperfmgr`) + ADPF | **VERIFIED** | Active (`persist.sys.ax_disable_pwrhal=false`, `PERF_DEFAULT_GOV := sugov_ext`); GPU boost verified with 0 AVC in live Enforcing. |
| **SELinux** | Enforcing Stage 1 (live `setenforce 1`) | **VERIFIED (STAGE 1)** | 0 vendor processes in `u:r:init:s0`; live `Enforcing` verified on hardware brightness (`29 -> 79 -> 239 -> 29`), Vibrator, Shopee camera, Power HAL, Thermal, Sensors, Audio, Storage, Hotspot, Display PQ, and NFC. Stage 2 removes `androidboot.selinux=permissive` in `BoardConfig.mk` (ready for next VPS build). |
| **Biometrics** | In-Display Optical Fingerprint (FOD) | **NOT WORKING** | Goodix/Silead HIDL 2.1 optical FOD not yet implemented (known KJ7 community limitation). |
| **NFC** | NFC (ST21NFC) | **NOT WORKING** | Known issue across KJ7 custom ROMs; `android.hardware.nfc@1.2-service-st` and permission XMLs are present. |

---

## 2. Verified Build Artifact Audit (`20261206` Build)

Verified directly in `out/target/product/kj7/` prior to flashing:
- `ro.axion.version=2.9-NOESIS-20261206-UNOFFICIAL-PICO-kj7`
- `persist.sys.axion_maintainer=Shichiechou`
- `persist.sys.axion_cpu_info=MediaTek_Helio_G99_Ultimate`
- `persist.sys.device_camera_info_rear=108,2` / `persist.sys.device_camera_info_front=32`
- `persist.sys.ax_disable_pwrhal=false`
- `is_expressive_design_enabled=true`
- `ro.surface_flinger.supports_background_blur=1` / `ro.sf.blurs_are_expensive=1`
- Present: `/system_ext/etc/ax_kernel_manager.xml`, `/system_ext/etc/ax_perf_thermal.xml`, `/vendor/etc/init/ax_init_*.rc`, `FaceUnlock.apk`, `AxionFx.apk`, `Phonesky.apk`, `PrebuiltGmsCoreVic.apk`.
- Absent (clean): `init.axion.modules.rc`, `SetupWizardPixelPrebuilt`, `PartnerSetupPrebuilt`, `android.hardware.media.omx@1.0-service` (binary & VINTF), `preloader`, and `lk`.
