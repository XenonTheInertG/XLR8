import os
import sys

from frp import FRPBypass


def test_bypass_disabled_raises_permissionerror():
    os.environ.pop('XLR8_FRP_BYPASS_ENABLED', None)
    b = FRPBypass()
    try:
        b.bypass('device-123', 'snapdragon')
    except PermissionError:
        pass
    else:
        print('test_bypass_disabled_raises_permissionerror: FAILED')
        sys.exit(1)


def test_bypass_enabled_returns_dry_run_plan():
    os.environ['XLR8_FRP_BYPASS_ENABLED'] = '1'
    b = FRPBypass()
    try:
        result = b.bypass('device-123', 'snapdragon', dry_run=True)
        if not isinstance(result, dict) or 'commands' not in result:
            print('test_bypass_enabled_returns_dry_run_plan: FAILED - missing commands')
            sys.exit(1)
    except Exception as e:
        print('test_bypass_enabled_returns_dry_run_plan: FAILED -', e)
        sys.exit(1)


if __name__ == '__main__':
    test_bypass_disabled_raises_permissionerror()
    test_bypass_enabled_raises_notimplemented()
    print('All tests passed')
    sys.exit(0)
