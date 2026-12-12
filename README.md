# AxionOS 2.9 NOESIS (Android 16) Device Tree for TECNO Spark 20 Pro+ (KJ7)

Device tree for building **AxionOS 2.9 NOESIS (Android 16, `BP4A`, `lineage-23.2` base)** on the **TECNO Spark 20 Pro+** (codename `kj7` / `TECNO-KJ7` / `KJ7-OP`, MediaTek Helio G99 Ultimate `mt6789`).

![TECNO Spark 20 Pro+](https://fdn2.gsmarena.com/vv/pics/tecno/tecno-spark-20-pro-plus-1.jpg)

---

## 1. Project Summary

| Attribute | Specification |
| :--- | :--- |
| **Target Device** | TECNO Spark 20 Pro+ (`kj7` / `TECNO-KJ7` / `KJ7-OP`) |
| **Chipset** | MediaTek Helio G99 Ultimate (`mt6789`, 6 nm) |
| **CPU** | Octa-core (2x 2.2 GHz Cortex-A76 + 6x 2.0 GHz Cortex-A55) |
| **GPU** | ARM Mali-G57 MC2 (`13000000.mali`, 390 - 1100 MHz) |
| **Display** | 6.78-inch AMOLED, 1080 x 2436, 60 / 120 Hz |
| **Memory / Storage** | 8 GB RAM / 256 GB UFS |
| **Camera** | Rear 108 MP + 2 MP / Front 32 MP |
| **Battery** | 5000 mAh Li-Po, 33W charging |
| **Target ROM** | AxionOS 2.9 NOESIS (`AxionAOSP/android`, branch `lineage-23.2`) |
| **Maintainer** | `Shichiechou` |
| **Verified Build Flavor** | `axion-2.9-NOESIS-20261206-UNOFFICIAL-PICO-kj7` (`userdebug`, `pico` without Google Setup Wizard) |
| **Stock Firmware Baseline** | Android 14 `KJ7-H895MNOAk-U-OP-260112V2294` (Vendor BSP `260112V2353`, API 31) |
| **Shipped Prebuilt Kernel** | Stock GKI `5.10.237-android12-9` (boot header v4) |
| **Recommended Runtime Kernel** | Custom GKI 5.10 with `CLOSE_RANGE_CLOEXEC` and `epoll_pwait2` backports (verified with Aetherium 4.5C `5.10.269`) |
| **Partition Scheme** | A/B dynamic partitions (`super` 8,870,707,200 bytes, `erofs` RO images, `f2fs` `/data`) |
| **Status** | **Booting and verified on physical KJ7 (daily-usable, Settings smooth, Face Unlock working)** |

---

## 2. Related Repositories

| Repository | Path in Source Tree | Branch |
| :--- | :--- | :--- |
| [AxionAOSP/android](https://github.com/AxionAOSP/android) | ROM manifest | `lineage-23.2` |
| [betadyne/android_device_tecno_kj7](https://github.com/betadyne/android_device_tecno_kj7) | `device/tecno/kj7` | `axion-23.2` |
| [betadyne/proprietary_vendor_tecno_kj7](https://github.com/betadyne/proprietary_vendor_tecno_kj7) | `vendor/tecno/kj7` | `lineage-23.2` |
| [betadyne/android_kernel_tecno_kj7](https://github.com/betadyne/android_kernel_tecno_kj7) | `kernel/tecno/kj7` | `lineage-23.2` |
| [LineageOS/android_hardware_mediatek](https://github.com/LineageOS/android_hardware_mediatek) | `hardware/mediatek` | `lineage-23.2` |
| [LineageOS/android_device_mediatek_sepolicy_vndr](https://github.com/LineageOS/android_device_mediatek_sepolicy_vndr) | `device/mediatek/sepolicy_vndr` | `lineage-23.2` |
| [mt6789-transsion/hardware_transsion](https://github.com/mt6789-transsion/hardware_transsion) | `hardware/transsion` | `lineage-23.0` |

> Looking for pure **LineageOS 23.2**? See the [`lineage-23.2`](https://github.com/betadyne/android_device_tecno_kj7/tree/lineage-23.2) branch of this repository.

---

## 3. AxionOS-Specific Additions on `axion-23.2`

- **Product & Board Setup (`lineage_kj7.mk`, `BoardConfig.mk`):**
  - `AXION_SOC := mt6789`, `PERF_DEFAULT_GOV := sugov_ext`, `TARGET_SHIPS_AXION_KERNEL_MODULES := false`
  - `TARGET_DISABLE_EPPE := true`, `TARGET_SUPPORTS_OMX_SERVICE := false`, `TARGET_DISABLES_LIBPERF := false`
  - `TARGET_INCLUDE_AXFX := true`, `TARGET_FACE_UNLOCK_SUPPORTED := true`, `TARGET_INCLUDE_PARTNER_SETUP := false`
  - `TARGET_BOOT_ANIMATION_RES := 1080`, `TARGET_DOZE_DOUBLE_TAP_PULSE_SUPPORTED := true`
  - About Phone metadata: `AXION_MAINTAINER := Shichiechou`, `AXION_PROCESSOR := MediaTek_Helio_G99_Ultimate`, `AXION_CAMERA_REAR_INFO := 108,2`, `AXION_CAMERA_FRONT_INFO := 32`
- **MT6789 Ax Kernel Manager & Thermal Config:**
  - `ax_kernel_manager.xml` (Little CPU `policy0` 500-2000 MHz, Big CPU `policy6` 725-2200 MHz, Mali-G57 MC2 `13000000.mali` devfreq 390-1100 MHz + `/sys/module/ged/parameters/gpu_loading`)
  - `ax_perf_thermal.xml` (MT6789 16-level CPU frequency ladder)
  - `ax_init_kj7.rc` (`post-fs-data` `chown`/`chmod` for CPU/GPU sysfs nodes)
- **UI & Material 3 Expressive:**
  - `is_expressive_design_enabled=true`, `ro.surface_flinger.max_acquired_buffers=3`, `ro.surface_flinger.supports_background_blur=1`, and `ro.sf.blurs_are_expensive=1` in `configs/properties/system.prop`
- **SELinux Enforcing & NNAPI:**
  - Full SELinux Enforcing (`androidboot.selinux=permissive` removed from `BoardConfig.mk`), with complete domain transitions for all Transsion HALs (`hal_light_default`, `hal_trancam_default`, `hal_fingerprint_default`, `vendor_transsion_daemon`), MT6789 Mali-G57 GPU/GED rules for Power HAL and Ax Kernel Manager, Camera/Audio/Sensors/PQ/fsck `tranfs` rules, and `vendor_public_prop` camera property access
  - `ro.vendor.mtk_nn_baseline_support=1` in `configs/properties/vendor.prop` to enable `neuralnetworks_hal_service_shim_mtk`

---

## 4. Quick Status Summary (Tested on Physical KJ7)

### Working (Hardware Verified)
- Clean boot on Slot B with AxionOS 2.9 NOESIS (`pico`) + Aetherium 4.5C (`5.10.269`)
- **Smooth Settings navigation** (Settings lag seen on LineageOS 23.2 is resolved)
- 120 Hz AMOLED display, Always On Display (AOD), auto brightness, auto-rotate
- Material 3 Expressive UI & Window Blur (minor refresh rate dip on Quick Settings pull-down, toggleable in Settings)
- **Face Unlock** (`packages/apps/FaceUnlock`)
- **AxionFx** audio effects
- **Ax Kernel Manager** (CPU clusters + Mali-G57 GPU)
- Play Store & Play Services (`pico` GMS without Google Setup Wizard)
- Wi-Fi (2.4 GHz & 5 GHz), SIM / 4G LTE, Wi-Fi Hotspot Tethering with SIM (under Aetherium `5.10.269`)
- Camera (rear & front), Audio (speaker & mic), Internal Storage (`/sdcard`), USB MTP File Transfer

### Known Bugs / Limitations
- **NFC (ST21NFC)** not working
- **In-display optical Fingerprint (FOD / UDFPS)** not yet implemented
- **Quick Settings Window Blur** shows a mild perceived refresh rate drop when expanded (tolerable; can be disabled in Accessibility or Developer Options)
- **Stock `5.10.237` GKI kernel limitation**: flash Aetherium 4.5C (`5.10.269`) or equivalent GKI kernel with `CLOSE_RANGE_CLOEXEC` and `epoll_pwait2`
- **Third-party Zygisk modules in Enforcing mode**: modules that open `/data/adb/modules/*` directly from `zygote` (such as `hma_oss_zygisk`) require their own module `sepolicy.rule` under Enforcing mode

---

## 5. Documentation Index

- [AxionOS 2.9 NOESIS Build Guide](docs/BUILD_GUIDE.md)
- [Verified Hardware Tests & Bring-Up Status](docs/TESTING_AND_STATUS.md)
- [Known Bugs & Workarounds](docs/KNOWN_BUGS.md)
- [Flashing & Emergency Recovery Guide](docs/FLASHING_AND_RECOVERY.md)

---

## 6. License

```
Copyright (C) 2024-2026 The LineageOS Project / AxionOS
SPDX-License-Identifier: Apache-2.0
```
