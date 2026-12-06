# LineageOS 23.2 Build Guide for TECNO Spark 20 Pro+ (KJ7)

This guide covers setting up the build environment, syncing sources, and compiling **LineageOS 23.2 (Android 16 `BP4A`)** for `kj7`.

---

## 1. Host Requirements

- **OS:** Ubuntu 22.04 LTS or 24.04 LTS (x86_64)
- **CPU:** 8+ cores recommended (16+ cores for fast builds)
- **RAM:** 32 GB minimum (64 GB+ recommended for Soong/Metalava/R8)
- **Storage:** 400 GB+ free NVMe/SSD space on ext4 (source checkout + `out/` + optional `ccache`)

Install build dependencies:

```bash
sudo apt update && sudo apt install -y \
    bc bison build-essential ccache curl flex g++-multilib gcc-multilib git git-lfs \
    gnupg gperf imagemagick lib32readline-dev lib32z1-dev libelf-dev liblz4-tool \
    libncurses5-dev libsdl1.2-dev libssl-dev libxml2 libxml2-utils lzop pngcrush \
    rsync schedtool squashfs-tools xsltproc zip zlib1g-dev python3 python3-pip
```

---

## 2. Initialize LineageOS 23.2 Source Tree

```bash
mkdir -p ~/lineage-23.2
cd ~/lineage-23.2

repo init -u https://github.com/LineageOS/android.git -b lineage-23.2 --git-lfs
```

---

## 3. Add Local Manifest (`.repo/local_manifests/kj7.xml`)

Create `.repo/local_manifests/kj7.xml`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<manifest>
  <!-- Device tree KJ7 -->
  <project name="betadyne/android_device_tecno_kj7" path="device/tecno/kj7" remote="github" revision="lineage-23.2" />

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

## 4. Build the ROM

Configure optional `ccache` and start compilation:

```bash
export USE_CCACHE=1
export CCACHE_EXEC=/usr/bin/ccache

source build/envsetup.sh
lunch lineage_kj7-bp4a-userdebug
m bacon -j$(nproc --all)
```

For a release-style build, replace `userdebug` with `user`:

```bash
lunch lineage_kj7-bp4a-user
m bacon -j$(nproc --all)
```

---

## 5. Build Outputs & Verification

Successful compilation produces artifacts in `out/target/product/kj7/`:

- `lineage-23.2-<YYYYMMDD>-UNOFFICIAL-kj7.zip` (A/B OTA package)
- `boot.img`
- `vendor_boot.img` (contains LineageOS Recovery and vendor ramdisk)
- `dtbo.img`
- `vbmeta.img`
- `vendor.img`

### Important Build & Safety Notes

1. **No Low-Level Firmware in ROM Package:** `proprietary-firmware.txt` is intentionally empty. The ROM never bundles or flashes `preloader` or `lk` to prevent hard-bricking MT6789 devices.
2. **Pure Upstream Platform Sources:** `bionic` and `frameworks/native` are kept 100% unmodified upstream LineageOS 23.2. Instead of patching userspace for missing Linux 5.11+ syscalls on stock 5.10.237, flash a GKI 5.10 kernel with `CLOSE_RANGE_CLOEXEC` and `epoll_pwait2` backports (see [Known Bugs](KNOWN_BUGS.md)).
3. **Prebuilt Compat Shims:** `prebuilts/` ships `android.hardware.security.keymint-V1-ndk_platform-v32.so`, `libalsautils-v31.so` (32/64-bit), and `libwifi-hal-mtk.so` (64-bit) required by stock Android 12 vendor blobs on Android 16.
