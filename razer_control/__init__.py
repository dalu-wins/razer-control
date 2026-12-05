"""Top‑level package for **razer‑control**.

The original project relied on Python's *implicit namespace package* feature, so the
directory did not contain an ``__init__`` file.  While this works for the
interpreter, it breaks tools that expect an explicit module object – e.g.
``pip install .`` or static analysis tools such as ``mypy``.

The file intentionally contains only a small amount of metadata.  It also
exposes ``__all__`` to make the public API clear.
"""

from importlib.metadata import version

__all__ = ["__version__"]

try:  # pragma: no cover - trivial
    __version__ = version("razer-control")
except Exception:  # pragma: no cover - fallback for editable installs
    __version__ = "0.1.0"
