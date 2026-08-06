import os
import logging

logger = logging.getLogger("xlr8.frp")

class FRPBypass:
    """FRP bypass controller (safe scaffold).

    Behavior:
    - Disabled by default. Enable via XLR8_FRP_BYPASS_ENABLED=1 or pass enabled=True.
    - If disabled and force is False, raises PermissionError.
    - Currently unimplemented for actual device commands; raises NotImplementedError when enabled.
    """

    def __init__(self, enabled: bool = None):
        if enabled is None:
            self.enabled = os.getenv("XLR8_FRP_BYPASS_ENABLED", "0") == "1"
        else:
            self.enabled = bool(enabled)

    def is_enabled(self) -> bool:
        return self.enabled

    def bypass(self, device_id: str, chipset: str, force: bool = False) -> dict:
        logger.info("FRP bypass requested: device=%s chipset=%s enabled=%s force=%s",
                    device_id, chipset, self.enabled, force)

        if not self.enabled and not force:
            logger.warning("FRP bypass blocked: feature disabled and no force flag provided")
            raise PermissionError("FRP bypass is disabled. Set XLR8_FRP_BYPASS_ENABLED=1 to enable (opt-in) or use force=True")

        # Placeholder: actual device-specific implementation must be added in handlers per chipset
        logger.error("FRP bypass not implemented for chipset %s", chipset)
        raise NotImplementedError(f"FRP bypass not implemented for chipset {chipset}")
