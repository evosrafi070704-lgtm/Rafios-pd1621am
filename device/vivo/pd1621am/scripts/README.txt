RafiOS Bootanimation Generator
==============================

Script: generate_bootanimation.py
Output: ../prebuilt/bootanimation.zip

Generates a 720x1280 bootanimation for Vivo Y66 (PD1621AM):
- Black background
- Apple logo in the center (stylized vector)
- "RafiOS" text below the logo

Run:
    python3 generate_bootanimation.py

No external dependencies (stdlib only). The generated bootanimation.zip
is installed to /system/media/bootanimation.zip via PRODUCT_COPY_FILES
in device.mk.
