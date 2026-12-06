#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixup_remove,
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/tecno/kj7',
    'hardware/google/interfaces',
    'hardware/google/pixel',
    'hardware/mediatek',
    'hardware/mediatek/libmtkperf_client',
    'hardware/transsion',
]


lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    ('libc++_shared',): lib_fixup_remove,
}

blob_fixups: blob_fixups_user_type = {
    'vendor/bin/factory': blob_fixup()
        .replace_needed('android.hardware.light-V1-ndk_platform.so', 'android.hardware.light-V1-ndk.so'),
    'vendor/bin/hw/android.hardware.security.keymint-service.trustonic': blob_fixup()
        .replace_needed('android.hardware.security.keymint-V1-ndk_platform.so', 'android.hardware.security.keymint-V1-ndk_platform-v32.so')
        .replace_needed('android.hardware.security.sharedsecret-V1-ndk_platform.so', 'android.hardware.security.sharedsecret-V1-ndk.so')
        .replace_needed('android.hardware.security.secureclock-V1-ndk_platform.so', 'android.hardware.security.secureclock-V1-ndk.so'),
    (
        'vendor/bin/hw/android.hardware.gnss-service.mediatek',
        'vendor/lib64/hw/android.hardware.gnss-impl-mediatek.so',
    ): blob_fixup()
        .replace_needed('android.hardware.gnss-V1-ndk_platform.so', 'android.hardware.gnss-V1-ndk.so'),
    (
        'vendor/lib/hw/face.default.so',
        'vendor/lib64/hw/face.default.so',
    ): blob_fixup()
        .replace_needed('android.hardware.power-V1-ndk_platform.so', 'android.hardware.power-V1-ndk.so'),
    'vendor/lib64/mt6789/libeffect_hal.so': blob_fixup()
        .remove_needed('libc++_shared.so')
        .add_needed('libc++.so'),
    'vendor/bin/hw/mtkfusionrild': blob_fixup()
        .add_needed('libutils-v32.so'),
    'vendor/bin/hw/android.hardware.wifi@1.0-service-lazy': blob_fixup()
        .replace_needed('libwifi-hal.so', 'libwifi-hal-mtk.so'),
    (
        'vendor/bin/STFlashTool',
        'vendor/bin/hw/android.hardware.sensors@2.0-service.multihal-mediatek',
        'vendor/bin/hw/tranradionet',
        'vendor/bin/hw/vendor.mediatek.hardware.tranHwInfo@1.0-service',
        'vendor/bin/meta_tst',
        'vendor/bin/nfcstackp-vendor',
        'vendor/lib/libavservices_minijail_vendor.so',
        'vendor/lib64/libavservices_minijail_vendor.so',
        'vendor/lib/libnvram.so',
        'vendor/lib64/libnvram.so',
        'vendor/lib/libsysenv.so',
        'vendor/lib64/libsysenv.so',
    ): blob_fixup()
        .add_needed('libbase-v33.so'),
    (
        'vendor/lib64/mt6789/lib3a.ae.stat.so',
        'vendor/lib64/mt6789/lib3a.flash.so',
        'vendor/lib64/mt6789/lib3a.sensors.color.so',
        'vendor/lib64/mt6789/lib3a.sensors.flicker.so',
        'vendor/lib64/mt6789/libaaa_ltm.so',
    ): blob_fixup()
        .add_needed('liblog.so'),
    'vendor/lib64/mt6789/libmnl.so': blob_fixup()
        .add_needed('libcutils.so'),
    'vendor/lib64/mt6789/libmorpho_video_stabilizer.so': blob_fixup()
        .add_needed('libutils.so'),
    (
        'vendor/lib64/vendor.silead.hardware.fingerprintext@1.0-adapter-helper.so',
        'vendor/lib64/vendor.silead.hardware.fingerprintext@1.0.so',
    ): blob_fixup()
        .replace_needed('libhidlbase.so', 'libhidlbase-v32.so'),
    (
        'vendor/lib/libnir_neon_driver_ndk.mtk.vndk.so',
        'vendor/lib64/libnir_neon_driver_ndk.mtk.vndk.so',
        'vendor/lib/libspeech_enh_lib.so',
        'vendor/lib64/libspeech_enh_lib.so',
        'vendor/lib64/hw/gf_fingerprint.default.so',
        'vendor/lib64/hw/sensors.elliptic.so',
        'vendor/lib64/libnotifyaudiohal.so',
    ): blob_fixup()
        .fix_soname(),
    (
        'vendor/bin/mnld',
        'vendor/lib/librgbwlightsensor.so',
        'vendor/lib64/librgbwlightsensor.so',
        'vendor/lib/mt6789/libaalservice.so',
        'vendor/lib64/mt6789/libaalservice.so',
        'vendor/lib64/mt6789/libcam.utils.sensorprovider.so',
        'vendor/lib64/mt6789/libmtkcam_3rdparty.customer.so',
    ): blob_fixup()
        .replace_needed('libsensorndkbridge.so', 'android.hardware.sensors@1.0-convert-shared.so'),
    (
        'vendor/lib/hw/mt6789/vendor.mediatek.hardware.pq@2.15-impl.so',
        'vendor/lib64/hw/mt6789/vendor.mediatek.hardware.pq@2.15-impl.so',
    ): blob_fixup()
        .replace_needed('libutils.so', 'libutils-v32.so')
        .replace_needed('libtinyxml2.so', 'libtinyxml2-v34.so')
        .replace_needed('libsensorndkbridge.so', 'android.hardware.sensors@1.0-convert-shared.so'),
    (
        'vendor/lib64/mt6789/libmtkcam_stdutils.so',
        'vendor/lib64/hw/mt6789/android.hardware.camera.provider@2.6-impl-mediatek.so',
    ): blob_fixup()
        .replace_needed('libutils.so', 'libutils-v32.so'),
    (
        'vendor/lib/hw/audio.primary.mediatek.so',
        'vendor/lib64/hw/audio.primary.mediatek.so',
    ): blob_fixup()
        .replace_needed('libalsautils.so', 'libalsautils-v31.so')
        .replace_needed('libtinyxml2.so', 'libtinyxml2-v34.so'),
    (
        'vendor/bin/dconfig',
        'vendor/lib/libpowerhal.so',
        'vendor/lib64/libpowerhal.so',
        'vendor/lib/librt_extamp_intf.so',
        'vendor/lib64/librt_extamp_intf.so',
    ): blob_fixup()
        .replace_needed('libtinyxml2.so', 'libtinyxml2-v34.so'),
    (
        'vendor/lib64/hw/hwcomposer.mtk_common.so',
        'vendor/lib64/hw/hwcomposer.mtk_fold.so',
    ): blob_fixup()
        .add_needed('libprocessgroup_shim.so'),
    'vendor/etc/init/hw/init.mt6789.rc': blob_fixup()
        .regex_replace(r'(?m)^(\s*)(tran_factory_reset\b.*)$', r'\1# \2')
        .regex_replace(
            r'(?m)^(\s*write /proc/bootprof "INIT:early-init"\n)(?!\s*write /sys/module/musb_hdrc/parameters/kernel_init_done 1\n)',
            r'\1    write /sys/module/musb_hdrc/parameters/kernel_init_done 1\n',
        )
        .regex_replace(
            r'(?m)^(\s*write /proc/bootprof "INIT:post-fs-data"\n)(?!\s*mkdir /data/vendor/audiohal 0771 system audio\n)',
            r'\1    mkdir /data/vendor/audiohal 0771 system audio\n',
        )
        .regex_replace(
            r'(?m)^(\s*write /sys/devices/platform/boot_dramboost/dramboost/dramboost 0\n)(?!\s*setprop vendor\.powerhal\.init 1\n)',
            r'\1    setprop vendor.powerhal.init 1\n',
        ),
    (
        'vendor/etc/init/atcid.rc',
        'vendor/etc/init/dmc_core.rc',
        'vendor/etc/init/em_hidl_user.rc',
        'vendor/etc/init/loghidlvendorservice.rc',
        'vendor/etc/init/md_monitor.rc',
        'vendor/etc/init/vendor.mediatek.hardware.aee@1.1-service.rc',
    ): blob_fixup()
        .regex_replace(r'(?m)^(\s*)(interface\s+vendor\.mediatek\.hardware\..*)$', r'\1# \2'),
}  # fmt: skip

module = ExtractUtilsModule(
    'kj7',
    'tecno',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
    add_firmware_proprietary_file=False,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
