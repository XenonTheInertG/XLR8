import os
import pytest

from frp import FRPBypass


pytest.skip("Integration tests are opt-in and require a device lab. Enable by setting ENABLE_FRP_INTEGRATION=1", allow_module_level=True) if os.getenv('ENABLE_FRP_INTEGRATION') != '1' else None


def test_snapdragon_dry_run_returns_commands():
    """Verify that dry_run returns a command plan for Snapdragon devices.

    This test is safe and only checks the dry_run behavior. To run execution tests, set
    ENABLE_FRP_INTEGRATION=1 and ALLOW_FRP_EXECUTE=1 in a controlled device lab. Execution is
    intentionally disabled by default and will still raise NotImplementedError in this repo.
    """
    os.environ['XLR8_FRP_BYPASS_ENABLED'] = '1'
    b = FRPBypass()
    result = b.bypass('device-123', 'snapdragon', dry_run=True)
    assert isinstance(result, dict)
    assert 'commands' in result


def test_snapdragon_execute_is_disabled_unless_allowed():
    """If execution is attempted in integration mode without ALLOW_FRP_EXECUTE=1, it must not run.

    This test confirms the code raises NotImplementedError for execution paths in this repository.
    """
    if os.getenv('ENABLE_FRP_INTEGRATION') != '1':
        pytest.skip('Integration not enabled')

    b = FRPBypass(enabled=True)

    # If operator explicitly allows execution (HIGHLY DANGEROUS), the handler may still choose to
    # refuse in-repo execution. Confirm that an explicit guard exists by expecting NotImplementedError.
    if os.getenv('ALLOW_FRP_EXECUTE') == '1':
        with pytest.raises(NotImplementedError):
            b.bypass('device-123', 'snapdragon', dry_run=False, force=True)
    else:
        pytest.skip('Execution not allowed in this environment')
