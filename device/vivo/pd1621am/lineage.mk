#
# Copyright (C) 2017-2026 The LineageOS Project
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#

# Inherit some common LineageOS stuff.
$(call inherit-product, vendor/cm/config/common_full_phone.mk)

# Inherit device configuration
$(call inherit-product, device/vivo/pd1621am/full_pd1621am.mk)

PRODUCT_NAME := lineage_pd1621am
PRODUCT_DEVICE := pd1621am
PRODUCT_BRAND := vivo
PRODUCT_MODEL := Vivo Y66
PRODUCT_MANUFACTURER := vivo

PRODUCT_GMS_CLIENTID_BASE := android-vivo

PRODUCT_BUILD_PROP_OVERRIDES += \
    BUILD_FINGERPRINT=vivo/PD1621/PD1621:6.0.1/MMB29M/compiler06261557:user/release-keys \
    PRIVATE_BUILD_DESC="msm8937_32-user 6.0.1 MMB29M eng.compiler.20180626.155527 release-keys" \
    TARGET_DEVICE="PD1621" \
    PRODUCT_NAME="PD1621"

# Release name
PRODUCT_RELEASE_NAME := pd1621am
