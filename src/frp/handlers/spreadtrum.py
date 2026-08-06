"""Spreadtrum/UniSOC FRP handler stub."""

def bypass(device_id: str, dry_run: bool = True, force: bool = False, **kwargs):
    """Spreadtrum/UniSOC FRP handler (safe design-only behavior)."""
    commands = [
        f"adb -s {device_id} devices",
        f"fastboot -s {device_id} reboot bootloader",
        f"# vendor-specific Spreadtrum FRP steps (placeholder)"
    ]

    if dry_run:
        return {"success": False, "details": "dry-run: command plan returned, not executed", "commands": commands}

    raise NotImplementedError("Spreadtrum FRP bypass execution not implemented; dry_run only")
