#
# Copyright (C) 2024 The LineageOS Project
#
# SPDX-License-Identifier: Apache-2.0
#

# Inherit from those products. Most specific first.
$(call inherit-product, $(SRC_TARGET_DIR)/product/core_64_bit_only.mk)
$(call inherit-product, $(SRC_TARGET_DIR)/product/full_base_telephony.mk)

# Inherit some common LineageOS stuff.
$(call inherit-product, vendor/lineage/config/common_full_phone.mk)

# Inherit from X676C device
$(call inherit-product, device/infinix/x676c/device.mk)

BOARD_VENDOR := Infinix
PRODUCT_NAME := lineage_x676c
PRODUCT_DEVICE := x676c
PRODUCT_MANUFACTURER := INFINIX
PRODUCT_BRAND := Infinix
PRODUCT_MODEL := NOTE 12 2023

PRODUCT_GMS_CLIENTID_BASE := android-transsion
PRODUCT_SYSTEM_NAME := X676C-GL
PRODUCT_SYSTEM_DEVICE := X676C

TARGET_BOOT_ANIMATION_RES := 1080
