# Package for FRP chipset handlers. Each handler must implement a `bypass(device_id, **kwargs)` function
# that performs the device-specific command sequence or raises NotImplementedError until implemented.
from . import snapdragon, mediatek, spreadtrum

handlers = {
    'snapdragon': snapdragon,
    'mediatek': mediatek,
    'spreadtrum': spreadtrum,
}

__all__ = ['handlers']
