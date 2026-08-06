FRP Bypass Design Specification

Overview

This document specifies a safe, auditable, opt-in FRP (Factory Reset Protection) bypass design for XLR8. FRP bypass is a sensitive, device-specific operation and must be implemented carefully with clear opt-in controls, logging, and testing.

Goals

- Provide an opt-in mechanism to attempt FRP bypass for supported devices.
- Fail safe by default: bypass is disabled unless explicitly enabled by the administrator/operator.
- Provide clear logging and telemetry when bypass is attempted or used.
- Keep hardware-specific implementations modular and testable.

Supported platforms (initial scope)

- Snapdragon (Qualcomm) — majority of common Android devices
- Mediatek — many low/mid-range devices
- Spreadtrum / UniSOC
- Exynos (Samsung)

Each platform requires a specific command sequence (fastboot, adb, vendor tools) and may have multiple chipset generations; the spec defines extension points for per-chipset handlers.

Configuration & opt-in

- Primary opt-in mechanism: environment variable XLR8_FRP_BYPASS_ENABLED=1 (explicit opt-in). Alternative: config file under XLR8 config with `frp.bypass.enabled=true`.
- Additional safety: require `--confirm-bypass` CLI flag for interactive use, or require an explicit `force` parameter in API calls.
- Default: disabled (XLR8_FRP_BYPASS_ENABLED unset or 0).

API surface

- frp.FRPBypass(enabled: bool = None)
  - .is_enabled() -> bool
  - .bypass(device_id: str, chipset: str, force: bool = False) -> dict
    - Returns a structured result when implemented: {success: bool, details: str, commands: [ ... ]}
    - Raises PermissionError when bypass not enabled and force not provided.
    - Raises NotImplementedError for unsupported chipsets.

Safety checks

- Validate connected device model and confirm vendor compatibility before attempting commands.
- Require operator confirmation when running interactively.
- Log all attempts (timestamp, device id, operator, outcome) to a local audit log file and optionally to telemetry (if configured).

Logging & telemetry

- Use Python logging with a dedicated logger "xlr8.frp" at INFO level for attempts and WARN/ERROR for failures.
- Audit log file: logs/frp_audit.log with JSON lines: {timestamp, device_id, chipset, operator, action, result}

Testing strategy

- Unit tests: verify opt-in behavior, API surface, and error paths (PermissionError, NotImplementedError).
- Integration tests (manual/device lab): for each chipset, define a test plan that runs on a physical or emulated device and verifies the expected command sequence and device state after operations.

Implementation plan (phases)

1. Spec + scaffolding (this change): add FRP_SPEC.md, add frp package with FRPBypass stub honoring opt-in env var, add unit tests asserting safe behavior.
2. Platform handlers: add per-chipset modules implementing the command sequences behind feature flags.
3. Integration & device testing: run on device farm or sample devices, iterate on commands, add platform-specific telemetry.
4. Release: document security implications and usage in README.

Security & ethics

- Document that bypassing FRP may be illegal or unethical if used on devices without rightful ownership. Provide a clear warning in docs and require explicit operator consent before attempting bypass.

Notes

- This spec intentionally avoids embedding any exploit code or device-specific commands until a dedicated platform implementation and testing process is established.
