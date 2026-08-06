import os
import pytest

from frp import FRPBypass


def test_bypass_disabled_raises_permissionerror(monkeypatch):
    monkeypatch.delenv('XLR8_FRP_BYPASS_ENABLED', raising=False)
    b = FRPBypass()
    with pytest.raises(PermissionError):
        b.bypass('device-123', 'snapdragon')


def test_bypass_enabled_raises_notimplemented(monkeypatch):
    monkeypatch.setenv('XLR8_FRP_BYPASS_ENABLED', '1')
    b = FRPBypass()
    with pytest.raises(NotImplementedError):
        b.bypass('device-123', 'snapdragon')
