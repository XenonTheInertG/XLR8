FRP Integration Testing Guide

WARNING: FRP bypass operations may permanently alter device state and may be illegal if performed on devices without explicit ownership/consent. Only perform integration tests in a controlled device lab with operator authorization.

Prerequisites

- Device lab or physical devices for Snapdragon/Mediatek/Spreadtrum that you own or have explicit consent to test on.
- adb and fastboot installed and available on PATH on the test runner.
- A safe staging environment and backups for any device data.
- Operators must set environment variables before running integration tests:
  - ENABLE_FRP_INTEGRATION=1   # opt-in to run integration tests
  - ALLOW_FRP_EXECUTE=1        # (OPTIONAL) only if operator intentionally allows execution; otherwise execution remains disabled and tests will only validate dry-run plans.

How to run

1. Ensure the repo is checked out and Python + pytest are installed on the test runner.
2. Export operator environment variables as needed (see above).
3. Run pytest -q tests/integration/test_snapdragon_integration.py

What the tests do

- By default (ALLOW_FRP_EXECUTE not set), tests only validate dry-run command plans returned by handlers and do not execute device commands.
- If ALLOW_FRP_EXECUTE=1 is set in addition to ENABLE_FRP_INTEGRATION=1, tests still expect the repo to refuse actual execution (raise NotImplementedError) unless a maintainers' implementation replaces the NotImplementedError with a carefully reviewed execution path.

Safety checklist for implementers

- Ensure each handler's execution path is reviewed and tested on dedicated hardware before enabling in repo.
- Add operator confirmation prompts and audit logging for any execution.
- Document device models and exact command sequences in the handler implementation and FRP_SPEC.md.
- Implement a thorough device rollback and recovery plan before attempting writes.

Reporting

- Record results of integration runs in logs/frp_integration_results.md and include device model, firmware version, operator, and outcome.
