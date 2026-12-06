"""Simplified Razer FX interface.

The original :mod:`fx` module shipped a large collection of helper
methods and a complex ``Frame`` implementation for matrix lighting.  For
the purposes of the unit tests and the UI this project only needs a very
small subset of the functionality:

* Query capabilities via :meth:`has`.
* Read the current effect and colours via :pyattr:`effect` and
  :pyattr:`colors`.
* Control a handful of effects used by the :class:`~razer_control.core.razer_manager.RazerManager`:
  ``none``, ``static``, ``wave``, ``reactive``, ``breath_single``,
  ``breath_random`` and ``spectrum``.

The implementation below intentionally keeps the public API tiny and
avoids any heavyweight dependencies.  It mirrors the original API
surface that other modules rely on but drops every unused method,
constants, and the heavy :class:`Frame` implementation.  The goal is to
make the module easier to read, maintain and test.
"""

from __future__ import annotations

import dbus as _dbus
from openrazer.client import constants as c
from typing import Any


def clamp_ubyte(value: int) -> int:
    """Clamp an integer to the range 0‑255.

    The function is used before sending RGB values to the device to
    guard against accidental out‑of‑range values.
    """

    return max(0, min(255, int(value)))


class BaseRazerFX:
    """Base class providing common helpers.

    Parameters
    ----------
    serial:
        Device serial number.
    capabilities:
        Mapping of capability names to booleans.
    daemon_dbus:
        Optional DBus proxy.  If omitted a session bus connection is
        established.
    """

    def __init__(self, serial: str, capabilities: dict[str, bool], daemon_dbus: _dbus.proxies.ProxyObject | None = None):
        self._serial = serial
        self._capabilities = capabilities
        if daemon_dbus is None:
            bus = _dbus.SessionBus()
            daemon_dbus = bus.get_object("org.razer", f"/org/razer/device/{serial}")
        self._dbus = daemon_dbus

    # ------------------------------------------------------------------
    # Capability helpers
    # ------------------------------------------------------------------
    def has(self, capability: str) -> bool:
        """Return ``True`` if the device supports *capability*.

        The original implementation automatically prefixed the
        ``lighting_`` namespace.  The caller passes the capability name
        without the prefix.
        """

        return self._capabilities.get(f"lighting_{capability}", False)

    # ------------------------------------------------------------------
    # Convenience wrappers around the DBus interface.  These are kept
    # minimal but expose the same names that the rest of the codebase
    # expects.
    # ------------------------------------------------------------------
    def _interface(self, interface: str) -> _dbus.Interface:
        return _dbus.Interface(self._dbus, interface)

    # ------------------------------------------------------------------
    # Public API used by the rest of the project
    # ------------------------------------------------------------------
    @property
    def effect(self) -> str:
        return self._interface("razer.device.lighting.chroma").getEffect()

    @property
    def colors(self) -> bytes:
        return bytes(self._interface("razer.device.lighting.chroma").getEffectColors())

    # Individual effects -------------------------------------------------
    def none(self) -> bool:
        if not self.has("none"):
            return False
        self._interface("razer.device.lighting.chroma").setNone()
        return True

    def static(self, r: int, g: int, b: int) -> bool:
        if not self.has("static"):
            return False
        r, g, b = clamp_ubyte(r), clamp_ubyte(g), clamp_ubyte(b)
        self._interface("razer.device.lighting.chroma").setStatic(r, g, b)
        return True

    def wave(self, direction: int) -> bool:
        if direction not in (c.WAVE_LEFT, c.WAVE_RIGHT):
            raise ValueError("Direction must be WAVE_RIGHT (0x01) or WAVE_LEFT (0x02)")
        if not self.has("wave"):
            return False
        self._interface("razer.device.lighting.chroma").setWave(direction)
        return True

    def reactive(self, r: int, g: int, b: int, time: int) -> bool:
        if time not in (c.REACTIVE_500MS, c.REACTIVE_1000MS, c.REACTIVE_1500MS, c.REACTIVE_2000MS):
            raise ValueError("Invalid reactive time value")
        if not self.has("reactive"):
            return False
        r, g, b = clamp_ubyte(r), clamp_ubyte(g), clamp_ubyte(b)
        self._interface("razer.device.lighting.chroma").setReactive(r, g, b, time)
        return True

    def breath_single(self, r: int, g: int, b: int) -> bool:
        if not self.has("breath_single"):
            return False
        r, g, b = clamp_ubyte(r), clamp_ubyte(g), clamp_ubyte(b)
        self._interface("razer.device.lighting.chroma").setBreathSingle(r, g, b)
        return True

    def breath_random(self) -> bool:
        if not self.has("breath_random"):
            return False
        self._interface("razer.device.lighting.chroma").setBreathRandom()
        return True

    def spectrum(self) -> bool:
        if not self.has("spectrum"):
            return False
        self._interface("razer.device.lighting.chroma").setSpectrum()
        return True


class RazerFX(BaseRazerFX):
    """Thin wrapper retained for backward compatibility.

    The original code exposed a ``RazerFX`` subclass that added an
    ``advanced`` attribute for matrix support and a ``misc`` attribute
    for per‑LED controls.  The tests only require the base behaviour, so
    this subclass simply inherits all functionality from
    :class:`BaseRazerFX`.
    """

    pass
