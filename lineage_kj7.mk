#
# Copyright (C) 2024 The LineageOS Project
#
# SPDX-License-Identifier: Apache-2.0
#

DEVICE_PATH := device/tecno/kj7

# Inherit from those products. Most specific first.
$(call inherit-product, $(SRC_TARGET_DIR)/product/core_64_bit.mk)
TARGET_SUPPORTS_OMX_SERVICE := false
$(call inherit-product, $(SRC_TARGET_DIR)/product/full_base_telephony.mk)

# Inherit from device makefile.
$(call inherit-product, $(DEVICE_PATH)/device.mk)

# AxionOS 2.9 NOESIS flags (must precede common_full_phone.mk for ifeq checks)
AXION_SOC := mt6789
TARGET_DISABLE_EPPE := true
TARGET_SHIPS_AXION_KERNEL_MODULES := false
TARGET_DISABLES_LIBPERF := false
TARGET_SUPPORTS_KERNEL_MANAGER := true
PERF_DEFAULT_GOV := sugov_ext

TARGET_INCLUDE_AXFX := true
TARGET_FACE_UNLOCK_SUPPORTED := true
TARGET_INCLUDE_PARTNER_SETUP := false

TARGET_BOOT_ANIMATION_RES := 1080
TARGET_DOZE_DOUBLE_TAP_PULSE_SUPPORTED := true

AXION_MAINTAINER := Shichiechou
AXION_PROCESSOR := MediaTek_Helio_G99_Ultimate
AXION_CAMERA_REAR_INFO := 108,2
AXION_CAMERA_FRONT_INFO := 32

$(call inherit-product, vendor/lineage/config/common_full_phone.mk)

PRODUCT_NAME := lineage_kj7
PRODUCT_DEVICE := kj7
PRODUCT_MANUFACTURER := TECNO
PRODUCT_BRAND := TECNO
BOARD_VENDOR := TECNO
PRODUCT_MODEL := TECNO Spark 20 Pro+

PRODUCT_GMS_CLIENTID_BASE := android-tecno

PRODUCT_BUILD_PROP_OVERRIDES += \
    DeviceName=KJ7 \
    BuildFingerprint=TECNO/KJ7-OP/TECNO-KJ7:12/SP1A.210812.016/260112V2353:user/release-keys
