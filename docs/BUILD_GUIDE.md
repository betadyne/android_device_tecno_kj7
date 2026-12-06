# AxionOS 2.9 NOESIS Build Guide for TECNO Spark 20 Pro+ (KJ7)

This guide covers syncing **AxionOS 2.9 NOESIS (`lineage-23.2` branch)**, generating signing keys, choosing a GMS/Vanilla variant, and compiling for `kj7`.

---

## 1. Host Requirements

- **OS:** Ubuntu 22.04 LTS or 24.04 LTS (x86_64)
- **CPU:** 8+ cores recommended (16+ cores for fast builds)
- **RAM:** 32 GB minimum (64 GB+ recommended for Soong/Metalava/R8)
- **Storage:** 450 GB+ free NVMe/SSD space on ext4 (source checkout including `vendor/gms` + `out/` + optional `ccache`)

Install build dependencies:

```bash
sudo apt update && sudo apt install -y \
    bc bison build-essential ccache curl flex g++-multilib gcc-multilib git git-lfs \
    gnupg gperf imagemagick lib32readline-dev lib32z1-dev libelf-dev liblz4-tool \
    libncurses5-dev libsdl1.2-dev libssl-dev libxml2 libxml2-utils lzop pngcrush \
    rsync schedtool squashfs-tools xsltproc zip zlib1g-dev python3 python3-pip
```

---

## 2. Initialize AxionOS Source Tree

```bash
mkdir -p ~/axion-23.2
cd ~/axion-23.2

repo init -u https://github.com/AxionAOSP/android.git -b lineage-23.2 --git-lfs
```

Upstream links:
- Organization: https://github.com/AxionAOSP
- Devices: https://github.com/AxionAOSP-devices
- Manifest: https://github.com/AxionAOSP/android
- GMS package bundles: https://gitlab.com/AxionAOSP/android_vendor_gms/-/blob/lineage-23.2/propietary-pkgs-bundle.txt

---

## 3. Add Local Manifest (`.repo/local_manifests/kj7.xml`)

Create `.repo/local_manifests/kj7.xml`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<manifest>
  <!-- Device tree KJ7 (AxionOS 2.9 NOESIS) -->
  <project name="betadyne/android_device_tecno_kj7" path="device/tecno/kj7" remote="github" revision="axion-23.2" />

  <!-- Kernel prebuilt GKI 5.10.237-android12-9 from stock KJ7-H895MNOAk-U-OP-260112V2294 -->
  <project name="betadyne/android_kernel_tecno_kj7" path="kernel/tecno/kj7" remote="github" revision="lineage-23.2" />

  <!-- Vendor proprietary blobs from stock vendor 260112V2353 -->
  <project name="betadyne/proprietary_vendor_tecno_kj7" path="vendor/tecno/kj7" remote="github" revision="lineage-23.2" />

  <!-- MediaTek & Transsion hardware dependencies -->
  <project name="LineageOS/android_hardware_mediatek" path="hardware/mediatek" remote="github" revision="lineage-23.2" />
  <project name="LineageOS/android_device_mediatek_sepolicy_vndr" path="device/mediatek/sepolicy_vndr" remote="github" revision="lineage-23.2" />
  <project name="mt6789-transsion/hardware_transsion" path="hardware/transsion" remote="github" revision="lineage-23.0" />
</manifest>
```

Sync the full source tree:

```bash
repo sync -c -j$(nproc --all) --force-sync --no-clone-bundle --no-tags
```

---

## 4. Generate Private Signing Keys (First Build Only)

Run `gk -s` inside the sourced build environment (do **not** enable `set -e` before sourcing `build/envsetup.sh`):

```bash
source build/envsetup.sh
gk -s
```

This generates private signing keys in `vendor/lineage-priv/keys/` and creates `keys.mk` and `BUILD.bazel`.

---

## 5. Select Variant and Build

### Available AxionOS GMS / Vanilla Variants

| Variant Argument | Packages Included | Google Telecomm (`Dialer`/`Contacts`/`Messages`) | Google/Pixel Setup Wizard (`PartnerPkgs`) |
| :--- | :--- | :--- | :--- |
| `va` / `vanilla` | No GApps (AOSP / LineageOS / AxionOS only) | No | No |
| `pico` | Play Store (`Phonesky`), Play Services (`GmsCore`), `GSF`, `MarkupGoogle` | No (default `false`) | No (default `false`) |
| `core` | `pico` + Gboard + Android Auto Stub | Yes (default `true`) | No (default `false`) |
| `gms` / `full` | `core` + Google App (`Velvet`), Calendar, Calculator, Clock, Digital Wellbeing, TalkBack, MLKit/Vision | Yes (default `true`) | Yes (default `true`) |

Note: `lineage_kj7.mk` sets `TARGET_INCLUDE_PARTNER_SETUP := false` explicitly so `pico` builds stay free of Google/Pixel Setup Wizard (lightweight `LineageSetupWizard` handles first-boot provisioning).

### Verified Build Command (`pico`, `userdebug`)

```bash
export USE_CCACHE=1
export CCACHE_EXEC=/usr/bin/ccache

source build/envsetup.sh
axion kj7 userdebug pico
m bacon -j$(nproc --all)
```

For a release `user` build (or another GMS flavor):

```bash
axion kj7 user pico
m bacon -j$(nproc --all)
```

---

## 6. Build Outputs & Important Notes

Artifacts are produced in `out/target/product/kj7/`:

- `axion-2.9-NOESIS-<YYYYMMDD>-UNOFFICIAL-<VARIANT>-kj7.zip` (A/B OTA package)
- `boot.img`
- `vendor_boot.img` (contains Axion/Lineage Recovery and vendor ramdisk)
- `dtbo.img`
- `vbmeta.img`
- `GMS/kj7.json` (OTA metadata JSON)

### Key Configuration Notes

1. **No Low-Level Firmware in ROM Package:** `proprietary-firmware.txt` stays empty (`preloader` and `lk` are never bundled).
2. **Prebuilt GKI Kernel Compatibility:** `TARGET_SHIPS_AXION_KERNEL_MODULES := false` prevents building out-of-tree `ax_dragonite.ko` against the prebuilt kernel, while `TARGET_DISABLES_LIBPERF := false` keeps our MT6789 `pixel-libperfmgr` Power HAL + ADPF active.
3. **Window Blur Toggle:** Enabled via `ro.surface_flinger.supports_background_blur=1` and `ro.sf.blurs_are_expensive=1` in `configs/properties/system.prop`. Remove those two lines if you want blur compiled out completely, or disable at runtime in Settings.
