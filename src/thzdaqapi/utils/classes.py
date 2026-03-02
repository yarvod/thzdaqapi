from __future__ import annotations

import logging
from typing import Any, Protocol, runtime_checkable

from thzdaqapi.settings import ADAPTERS
from thzdaqapi.utils.functions import import_class

logger = logging.getLogger(__name__)


class Singleton(type):
    """Create one instance per class."""

    _instances: dict[type, Any] = {}

    def __call__(cls, *args: Any, **kwargs: Any) -> Any:
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class SocketMeta(type):
    """Create one socket adapter instance per host."""

    _instances: dict[str, Any] = {}

    def __call__(cls, *args: Any, **kwargs: Any) -> Any:
        host = kwargs.get("host") or str(args[0])
        if host not in cls._instances:
            cls._instances[host] = super().__call__(*args, **kwargs)
        return cls._instances[host]


class PrologixMeta(type):
    """Create one Prologix Ethernet instance per host."""

    _instances: dict[str, Any] = {}

    def __call__(cls, *args: Any, **kwargs: Any) -> Any:
        host = kwargs.get("host") or str(args[0])
        if host not in cls._instances:
            cls._instances[host] = super().__call__(*args, **kwargs)
        return cls._instances[host]


class PrologixUsbMeta(type):
    """Create one Prologix USB instance per serial port."""

    _instances: dict[str, Any] = {}

    def __call__(cls, *args: Any, **kwargs: Any) -> Any:
        port = kwargs.get("port") or str(args[0])
        if port not in cls._instances:
            cls._instances[port] = super().__call__(*args, **kwargs)
        return cls._instances[port]


@runtime_checkable
class InstrumentAdapterInterface(Protocol):
    """Minimal adapter contract used by device drivers."""

    def read(self, num_bytes: int = 1024, **kwargs: Any) -> str: ...

    def query(self, cmd: str, **kwargs: Any) -> str: ...

    def write(self, cmd: str, **kwargs: Any) -> None: ...

    def close(self) -> None: ...


class BaseInstrument:
    """Base class for SCPI-like instruments with pluggable transport adapters."""

    def __init__(
        self,
        host: str,
        gpib: int | None,
        adapter: str,
        adapter_instance: InstrumentAdapterInterface | None = None,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.host = host
        self.gpib = gpib
        self.adapter_name = adapter
        self.adapter: InstrumentAdapterInterface | None = adapter_instance

        if self.adapter is None:
            self._set_adapter(adapter, *args, **kwargs)

    def _set_adapter(self, adapter: str, *args: Any, **kwargs: Any) -> None:
        """Resolve adapter class from settings and instantiate it."""
        adapter_path = ADAPTERS.get(adapter)
        if adapter_path is None:
            raise ValueError(f"Unknown adapter `{adapter}`")

        try:
            adapter_class = import_class(adapter_path)
            instance = adapter_class(host=self.host, *args, **kwargs)
            if not isinstance(instance, InstrumentAdapterInterface):
                raise TypeError(
                    f"Adapter `{adapter}` does not implement InstrumentAdapterInterface: "
                    f"{instance.__class__.__name__}"
                )
            self.adapter = instance
        except (ImportError, ImportWarning, TypeError) as exc:
            logger.error("[%s._set_adapter] %s", self.__class__.__name__, exc)
            raise

    def query(self, cmd: str, **kwargs: Any) -> str:
        """Send command and read response."""
        if self.adapter is None:
            raise RuntimeError("Adapter is not initialized")
        if self.gpib is not None:
            return self.adapter.query(cmd, eq_addr=self.gpib, **kwargs)
        return self.adapter.query(cmd, **kwargs)

    def write(self, cmd: str) -> None:
        """Send command without reading response."""
        if self.adapter is None:
            raise RuntimeError("Adapter is not initialized")
        if self.gpib is not None:
            self.adapter.write(cmd, eq_addr=self.gpib)
            return
        self.adapter.write(cmd)


class BaseInstrumentInterface:
    """Base instrument API interface."""

    def connect(self) -> None:
        raise NotImplementedError

    def disconnect(self) -> None:
        raise NotImplementedError

    def __del__(self) -> None:
        raise NotImplementedError
