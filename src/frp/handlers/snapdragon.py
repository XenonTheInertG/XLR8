"""Snapdragon (Qualcomm) FRP handler stub.

Real implementation must validate device, run fastboot/adb commands, and return structured result.
"""

def bypass(device_id: str, dry_run: bool = True, force: bool = False, **kwargs):
    """Snapdragon FRP handler (safe design-only behavior).

    Returns a dict with keys:
      - success: bool
      - details: human-friendly message
      - commands: list of command strings (recommended sequence)

    Behavior:
      - dry_run=True: returns the command plan without executing anything.
      - dry_run=False: still raises NotImplementedError to avoid unsafe execution in this repo.

    The command sequence below is illustrative and must be validated on actual devices before use.
    """
    # Example planned commands (illustrative only)
    commands = [
        # validate device and bootloader state (device_id param used by operator tools)
        f"fastboot -s {device_id} devices",
        f"fastboot -s {device_id} oem device-info",
        # common pattern: boot to bootloader and run vendor-specific command
        f"fastboot -s {device_id} reboot bootloader",
        # placeholder for vendor/frp-specific steps (must be implemented per-chipset)
        f"# vendor-specific FRP commands for Snapdragon (placeholder)"
    ]

    if dry_run:
        return {"success": False, "details": "dry-run: command plan returned, not executed", "commands": commands}

    # For safety, do not execute device commands from this repo. Require explicit implementation.
    raise NotImplementedError("Snapdragon FRP bypass execution not implemented; dry_run only")
