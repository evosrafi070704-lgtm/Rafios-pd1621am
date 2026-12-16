# Device Tree for Vivo Y66 (PD1621AM) - RafiOS

Device configuration for **Vivo Y66** (codename: `pd1621am`), based on Qualcomm **MSM8937 / Snapdragon 430**.

## Device specifications

| Feature                 | Specification                                  |
|-------------------------|------------------------------------------------|
| SoC                     | Qualcomm MSM8937 Snapdragon 430 (octa-core A53)|
| GPU                     | Adreno 505                                     |
| Memory                  | 3 GB RAM                                       |
| Shipped Android Version | 6.0.1 (Marshmallow), Funtouch OS 3.0           |
| Storage                 | 32 GB eMMC                                     |
| MicroSD                 | Up to 256 GB                                   |
| Battery                 | 3000 mAh (non-removable)                       |
| Display                 | 5.5" 720 x 1280 (HD), IPS                      |
| Rear Camera             | 13 MP                                          |
| Front Camera            | 16 MP                                          |

## Build (LineageOS 14.1)

```bash
. build/envsetup.sh
lunch lineage_pd1621am-userdebug
mka bacon
```

## RafiOS custom bootanimation

This tree includes a RafiOS-branded bootanimation (720x1280, black background, Apple logo in center, "RafiOS" text below).

To regenerate:

```bash
python3 device/vivo/pd1621am/scripts/generate_bootanimation.py
```

The output `prebuilt/bootanimation.zip` is installed to `system/media/bootanimation.zip` via `PRODUCT_COPY_FILES` in `device.mk`.

## Extracting proprietary blobs

From a stock firmware dump:

```bash
./device/vivo/pd1621am/extract-files.sh /path/to/stock_dump
```

Or from a connected device (ADB root):

```bash
./device/vivo/pd1621am/extract-files.sh
```

Then review `proprietary-files.txt` against your actual stock image and adjust as needed.

## Recovery / TWRP

- `rootdir/etc/fstab.qcom` - main fstab
- `recovery/root/etc/recovery.fstab` - recovery fstab
- `recovery/root/etc/twrp.fstab` - TWRP-specific fstab (eMMC MSM8937 layout)

## Notes

- `BoardConfig.mk` includes TWRP flags (portrait_hdpi, 720x1280, FBE/crypto-ready).
- Kernel source path is expected at `kernel/vivo/msm8937` with defconfig `pd1621am_defconfig`. If you use a prebuilt kernel, set `TARGET_PREBUILT_KERNEL` in `BoardConfig.mk`.
- SELinux is set permissive on the kernel cmdline for bring-up (`androidboot.selinux=permissive`); tighten for release.
- Some audio/camera/media config files are minimal placeholders; replace with files extracted from your stock ROM for full hardware support.

## Stock firmware extraction (PD1621AM)

The proprietary blobs in `vendor/vivo/pd1621am/` were extracted from the stock
Vivo Y66 PD1621AM firmware (Android 6.0.1, `msm8937_32`, **32-bit only**):

- `proprietary/vendor/` - complete `/vendor` tree (1,400+ files: libs, HALs, apps, etc.)
- `proprietary/system/` - stock system-side proprietary blobs (`bin/`, `lib/`, `lib/hw/`, `etc/`, `framework/`, apps)
- `prebuilt/boot.img` - stock boot image
- `prebuilt/kernel-dtb` - stock kernel extracted from `boot.img` (ARM 32-bit zImage + DTB)
- `proprietary-files.txt` - auto-generated list matching the extracted blobs

> Note: The stock OTA package contains **no `recovery.img`**; only `boot.img` is shipped.
> Boot/arch config was corrected to 32-bit (`armeabi-v7a`) to match the stock userspace.

Stock configuration files (audio policy, mixer paths, media codecs/profiles, gps.conf,
wifi overlays, hostapd) were also copied into the device tree to replace placeholders.

### SAFETY: refurbished PD1621AM units

This tree never builds, packages, flashes or formats the **modem / NON-HLOS,
modemst1, modemst2, fsg, or persist** partitions:

- `BoardConfig.mk` defines no modem/NON-HLOS partition image.
- `fstab.qcom` and `recovery.fstab`/`twrp.fstab` mark these partitions read-only or
  backup-only; none carry `formattable` or `flashimg`.
- Do **not** restore/flash EFS/FSG/modem backups on a refurbished unit; keep them
  backup-only. Modem firmware is intentionally absent from the vendor tree.
