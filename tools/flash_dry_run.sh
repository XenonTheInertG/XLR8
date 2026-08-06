#!/usr/bin/env bash
# flash_dry_run.sh - Safe dry-run flasher (prints commands, does not execute)
# Usage: flash_dry_run.sh --device DEVICE_ID [--boot boot.img] [--system system.img] [--recovery recovery.img] [--vendor vendor.img] [--wipe-data]

set -euo pipefail

device_id=""
boot_img=""
system_img=""
recovery_img=""
vendor_img=""
wipe_data=0

print_usage() {
  cat <<EOF
Usage: $0 --device DEVICE_ID [--boot boot.img] [--system system.img] [--recovery recovery.img] [--vendor vendor.img] [--wipe-data]

This script prints the adb/fastboot commands that would be run to flash an Android device.
It DOES NOT execute any commands. Ensure you own the device and have backups before flashing.

Examples:
  $0 --device 0123456789 --boot boot.img --system system.img --wipe-data
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --device) device_id="$2"; shift 2;;
    --boot) boot_img="$2"; shift 2;;
    --system) system_img="$2"; shift 2;;
    --recovery) recovery_img="$2"; shift 2;;
    --vendor) vendor_img="$2"; shift 2;;
    --wipe-data) wipe_data=1; shift 1;;
    -h|--help) print_usage; exit 0;;
    *) echo "Unknown arg: $1"; print_usage; exit 2;;
  esac
done

if [[ -z "$device_id" ]]; then
  echo "Error: --device is required" >&2
  print_usage
  exit 2
fi

# Helper to check file existence and print placeholder if missing
maybe_file_cmd() {
  local label="$1"; local path="$2"; local cmd="$3"
  if [[ -n "$path" ]]; then
    if [[ ! -f "$path" ]]; then
      echo "WARNING: $label file not found at: $path" >&2
    fi
    echo "$cmd"
  fi
}

# Print planned command sequence
echo "DRY-RUN: Flash plan for device: $device_id"
echo "# Verify device is connected over adb/fastboot"
echo "adb -s $device_id devices"
echo "adb -s $device_id reboot bootloader"
echo "sleep 2"

maybe_file_cmd "boot image" "$boot_img" "fastboot -s $device_id flash boot $boot_img"
maybe_file_cmd "recovery image" "$recovery_img" "fastboot -s $device_id flash recovery $recovery_img"
maybe_file_cmd "system image" "$system_img" "fastboot -s $device_id flash system $system_img"
maybe_file_cmd "vendor image" "$vendor_img" "fastboot -s $device_id flash vendor $vendor_img"

echo "# Optional: wipe data/factory reset"
if [[ $wipe_data -eq 1 ]]; then
  echo "fastboot -s $device_id erase userdata"
fi

echo "# Finalize"
echo "fastboot -s $device_id reboot"

echo "# End of dry-run plan. No commands were executed."
