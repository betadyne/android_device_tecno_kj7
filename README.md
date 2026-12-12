# LineageOS 23.2 (Android 16) Device Tree for TECNO Spark 20 Pro+ (KJ7)

Device tree for building **LineageOS 23.2 (Android 16, `BP4A`)** on the **TECNO Spark 20 Pro+** (codename `kj7` / `TECNO-KJ7` / `KJ7-OP`, MediaTek Helio G99 Ultimate `mt6789`).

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
| **Target ROM** | LineageOS 23.2 (Android 16 `BP4A`, branch `lineage-23.2`) |
| **Stock Firmware Baseline** | Android 14 `KJ7-H895MNOAk-U-OP-260112V2294` (Vendor BSP `260112V2353`, API 31) |
| **Shipped Prebuilt Kernel** | Stock GKI `5.10.237-android12-9` (boot header v4) |
| **Recommended Runtime Kernel** | Custom GKI 5.10 with `CLOSE_RANGE_CLOEXEC` and `epoll_pwait2` backports (verified with Aetherium 4.5C `5.10.269`) |
| **Partition Scheme** | A/B dynamic partitions (`super` 8,870,707,200 bytes, `erofs` RO images, `f2fs` `/data`) |
| **Status** | **Booting and hardware-verified on physical KJ7** |

---

## 2. Related Repositories

| Repository | Path in Source Tree | Branch |
| :--- | :--- | :--- |
| [betadyne/android_device_tecno_kj7](https://github.com/betadyne/android_device_tecno_kj7) | `device/tecno/kj7` | `lineage-23.2` |
| [betadyne/proprietary_vendor_tecno_kj7](https://github.com/betadyne/proprietary_vendor_tecno_kj7) | `vendor/tecno/kj7` | `lineage-23.2` |
| [betadyne/android_kernel_tecno_kj7](https://github.com/betadyne/android_kernel_tecno_kj7) | `kernel/tecno/kj7` | `lineage-23.2` |
| [LineageOS/android_hardware_mediatek](https://github.com/LineageOS/android_hardware_mediatek) | `hardware/mediatek` | `lineage-23.2` |
| [LineageOS/android_device_mediatek_sepolicy_vndr](https://github.com/LineageOS/android_device_mediatek_sepolicy_vndr) | `device/mediatek/sepolicy_vndr` | `lineage-23.2` |
| [mt6789-transsion/hardware_transsion](https://github.com/mt6789-transsion/hardware_transsion) | `hardware/transsion` | `lineage-23.0` |

> Looking for **AxionOS 2.9 NOESIS**? See the [`axion-23.2`](https://github.com/betadyne/android_device_tecno_kj7/tree/axion-23.2) branch of this repository.

---

## 3. Quick Status Summary (Tested on Physical KJ7)

### Working (Hardware Verified)
- Boot on A/B Slot B with LineageOS 23.2 + Aetherium 4.5C (`5.10.269`)
- 120 Hz AMOLED display (`1080x2436 @ 120.00 Hz`)
- Always On Display (AOD)
- Auto brightness and auto-rotate
- Wi-Fi (2.4 GHz and 5 GHz, MT6631 Wi-Fi 5)
- Cellular SIM and 4G LTE data
- Wi-Fi Hotspot Tethering with active SIM internet sharing to PC (requires Aetherium `5.10.269` or equivalent kernel with `CLOSE_RANGE_CLOEXEC`)
- Camera (rear and front)
- Audio (speaker and microphone)
- Internal storage (`/sdcard`) and USB MTP file transfer to PC
- Power HAL (`pixel-libperfmgr`) + Android 16 ADPF

### Known Bugs / Limitations
- **Settings page navigation lag** (stutter when switching Settings subpages on LineageOS 23.2; resolved on the `axion-23.2` branch)
- **NFC (ST21NFC)** not working (known issue across KJ7 custom ROMs)
- **In-display optical Fingerprint (FOD / UDFPS)** not yet supported
- **Face Unlock** not included in upstream LineageOS
- **Stock `5.10.237` GKI kernel limitation**: requires custom GKI kernel with `CLOSE_RANGE_CLOEXEC` and `epoll_pwait2` for SIM hotspot and zero `BLASTBufferQueue` spam
- **Third-party Zygisk modules in Enforcing mode**: modules that open `/data/adb/modules/*` directly from `zygote` (such as `hma_oss_zygisk`) need their own module `sepolicy.rule` under SELinux Enforcing

---

## 4. Documentation Index

- [Build & Compilation Guide](docs/BUILD_GUIDE.md)
- [Verified Hardware Tests & Bring-Up Status](docs/TESTING_AND_STATUS.md)
- [Known Bugs & Workarounds](docs/KNOWN_BUGS.md)
- [Flashing & Emergency Recovery Guide](docs/FLASHING_AND_RECOVERY.md)

---

## 5. License

```
Copyright (C) 2024-2026 The LineageOS Project
SPDX-License-Identifier: Apache-2.0
```
