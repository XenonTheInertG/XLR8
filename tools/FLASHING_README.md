Safe flashing instructions and dry-run tool

Purpose

This folder contains a dry-run flashing helper (flash_dry_run.sh) that prints adb/fastboot commands to flash an Android device without executing them. Use this to prepare and review flashing steps safely.

Important safety notes

- Do not attempt to run flashing commands unless you own the device and have backups. Flashing can brick devices and may void warranties.
- This repository will not provide instructions to bypass FRP or other security protections. Bypassing FRP may be illegal and is refused.
- Integration and execution must be done in a controlled device lab by authorized personnel.

How to use

1. Make the script executable: chmod +x tools/flash_dry_run.sh
2. Run the script with device id and image paths, for example:

   ./tools/flash_dry_run.sh --device 0123456789 --boot boot.img --system system.img --wipe-data

The script will print the commands it would run. It does NOT execute them.

If you want an executable script to actually run commands, implement and review a separate script with operator confirmations, audit logging, and recovery steps. Do not enable automatic execution in CI.
