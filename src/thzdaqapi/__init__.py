"""THzDAQ hardware control API."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("thzdaqapi")
except PackageNotFoundError:
    __version__ = "0.0.0"
