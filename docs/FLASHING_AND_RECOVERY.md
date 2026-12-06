# Flashing & Emergency Recovery Guide (AxionOS 2.9 NOESIS on KJ7)

---

## 1. Critical Safety Rules

> [!CAUTION]
> - **NEVER flash `preloader` or `lk` from unverified sources or ROM zips.** `proprietary-firmware.txt` is intentionally empty for safety.
> - **Always create a full stock backup** (`preloader`, `lk`, `boot`, `vendor_boot`, `dtbo`, `vbmeta`, `vbmeta_system`, `vbmeta_vendor`, `nvram`/`nvdata`) before flashing.
> - Ensure your stock firmware baseline is **`KJ7-H895MNOAk-U-OP-260112V2294`** (vendor `260112V2353`) with an unlocked bootloader.

---

## 2. Clean Installation Procedure

Clean format of `/data` is **mandatory** when switching from Stock HiOS, LineageOS, or another ROM (different private signing keys and `pico` GMS package state).

1. **Boot into Fastboot mode** (power off, hold **Volume Down + Power**, or run `adb reboot bootloader`).
2. **Flash Axion/Lineage Recovery & disable AVB verification** (on your active slot, e.g., slot `b`):
   ```bash
   fastboot flash vendor_boot vendor_boot.img
   fastboot flash dtbo dtbo.img
   fastboot --disable-verity --disable-verification flash vbmeta vbmeta.img
   ```
3. **Reboot into Recovery** (`fastboot reboot recovery`).
4. **Format Data cleanly:**
   - Select **Factory reset -> Format data/factory reset** in Axion/Lineage Recovery.
   - Avoid OrangeFox V2098 for Android 16 `/data` formatting (see [Known Bugs](KNOWN_BUGS.md)).
5. **Sideload the AxionOS 2.9 NOESIS ROM zip:**
   - Select **Apply update -> Apply from ADB**.
   - On PC:
     ```bash
     adb sideload axion-2.9-NOESIS-YYYYMMDD-UNOFFICIAL-PICO-kj7.zip
     ```
6. **Flash Custom GKI 5.10 Kernel (Recommended for SIM Hotspot & Zero UI Stall):**
   - Reboot to recovery so the updated A/B slot becomes active (or flash via AnyKernel3-capable recovery).
   - Flash **Aetherium 4.5C (`5.10.269`)** AnyKernel3 zip so `CLOSE_RANGE_CLOEXEC` and `epoll_pwait2` are supported natively.
7. **Reboot to System.**

---

## 3. Fastboot Rollback to Stock Firmware

If the device enters a bootloop or you want to restore stock Android 14:

1. Enter Fastboot mode (**Volume Down + Power**).
2. Check and select your stock slot (for example, `b`):
   ```bash
   fastboot getvar current-slot
   fastboot --set-active=b
   ```
3. Flash your verified stock backup images:
   ```bash
   fastboot flash boot_b boot.img
   fastboot flash vendor_boot_b vendor_boot.img
   fastboot flash dtbo_b dtbo.img
   fastboot flash vbmeta_b vbmeta.img
   fastboot flash vbmeta_system_b vbmeta_system.img
   fastboot flash vbmeta_vendor_b vbmeta_vendor.img
   fastboot reboot
   ```

---

## 4. Emergency BROM Recovery (MediaTek MT6789)

If fastboot is unreachable:

1. Power off the phone completely.
2. Hold **Volume Up + Volume Down** while connecting USB to PC to enter MediaTek BROM / Preloader mode.
3. Restore your full stock backup using **MTKClient** or **SP Flash Tool** (never erase `nvram`, `nvdata`, `nvcfg`, or `protect1`/`protect2` so IMEI and calibration data stay intact).
