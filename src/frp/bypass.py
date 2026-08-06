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

    def bypass(self, device_id: str, chipset: str, force: bool = False, dry_run: bool = True) -> dict:
            logger.info("FRP bypass requested: device=%s chipset=%s enabled=%s force=%s dry_run=%s",
                        device_id, chipset, self.enabled, force, dry_run)

        if not self.enabled and not force:
            logger.warning("FRP bypass blocked: feature disabled and no force flag provided")
            raise PermissionError("FRP bypass is disabled. Set XLR8_FRP_BYPASS_ENABLED=1 to enable (opt-in) or use force=True")

            # Delegate to chipset handler if available
            try:
                from .handlers import handlers
            except Exception:
                logger.error("FRP handlers package not available")
                raise NotImplementedError(f"FRP handlers not available for chipset {chipset}")

            key = chipset.lower()
            handler_mod = handlers.get(key)
            if handler_mod is None:
                logger.error("No handler for chipset %s", chipset)
                raise NotImplementedError(f"FRP bypass not implemented for chipset {chipset}")

            # Call the handler's bypass entrypoint; handler is responsible for raising NotImplementedError until implemented.
            # For safety, handlers should support dry_run=True to return the proposed commands without executing them.
            return handler_mod.bypass(device_id, dry_run=dry_run, force=force)

