"""Mediatek FRP handler stub.

Real implementation must validate device, run vendor tools or fastboot commands, and return structured result.
"""

def bypass(device_id: str, dry_run: bool = True, force: bool = False, **kwargs):
    """Mediatek FRP handler (safe design-only behavior).

    Returns a command plan when dry_run=True. Execution must be implemented and tested on devices separately.
    """
    commands = [
        f"adb -s {device_id} devices",
        f"adb -s {device_id} reboot bootloader",
        f"# vendor-specific Mediatek FRP steps (placeholder)"
    ]

    if dry_run:
        return {"success": False, "details": "dry-run: command plan returned, not executed", "commands": commands}

    raise NotImplementedError("Mediatek FRP bypass execution not implemented; dry_run only")
