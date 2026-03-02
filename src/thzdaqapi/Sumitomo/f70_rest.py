import logging
from typing import Any, Protocol, runtime_checkable

from thzdaqapi import settings
from thzdaqapi.utils.functions import import_class

logger = logging.getLogger(__name__)


@runtime_checkable
class HttpAdapterLike(Protocol):
    def get(self, url: str, params: dict[str, Any] | None = None) -> tuple[int, dict[str, Any]]: ...

    def post(self, url: str, data: dict[str, Any] | None = None) -> tuple[int, dict[str, Any]]: ...

    def close(self) -> None: ...


class F70Rest:
    def __init__(
        self,
        host: str = "192.168.129.106",
        port: int = 21024,
        adapter: str = settings.HTTP,
        adapter_instance: HttpAdapterLike | None = None,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        """Initialize device instance and configure connection parameters."""
        self.host = host
        self.port = port
        self.adapter_name = adapter
        self.adapter: HttpAdapterLike | None = adapter_instance

        if self.adapter is None:
            self._set_adapter(adapter, *args, **kwargs)

    def _set_adapter(self, adapter: str, *args: Any, **kwargs: Any) -> None:
        """Resolve and initialize HTTP adapter class."""
        adapter_path = settings.ADAPTERS.get(adapter)
        if adapter_path is None:
            raise ValueError(f"Unknown adapter `{adapter}`")
        try:
            adapter_class = import_class(adapter_path)
            instance = adapter_class(host=self.host, port=self.port, *args, **kwargs)
            if not isinstance(instance, HttpAdapterLike):
                raise TypeError(f"Adapter `{adapter}` has invalid interface")
            self.adapter = instance
        except (ImportError, ImportWarning, TypeError) as exc:
            logger.error("[%s._set_adapter] %s", self.__class__.__name__, exc)
            raise

    def test(self) -> bool:
        """Run a lightweight communication check and return status."""
        return bool(self.get_temperatures())

    def get_temperatures(self) -> dict[str, list[Any]]:
        """Read current temperatures from the device."""
        if self.adapter is None:
            raise RuntimeError("Adapter is not initialized")
        status, data = self.adapter.get(url="/api/v1/temperatures/")
        if status >= 400:
            logger.error("[%s.get_temperatures] HTTP status %s", self.__class__.__name__, status)
        return data

    def get_pressures(self) -> dict[str, list[Any]]:
        """Read current pressures from the device."""
        if self.adapter is None:
            raise RuntimeError("Adapter is not initialized")
        status, data = self.adapter.get(url="/api/v1/pressures/")
        if status >= 400:
            logger.error("[%s.get_pressures] HTTP status %s", self.__class__.__name__, status)
        return data

    def turn_on(self) -> dict[str, Any]:
        """Switch device to on state."""
        if self.adapter is None:
            raise RuntimeError("Adapter is not initialized")
        status, data = self.adapter.post(url="/api/v1/turn-on/")
        if status >= 400:
            logger.error("[%s.turn_on] HTTP status %s", self.__class__.__name__, status)
        return data

    def turn_off(self) -> dict[str, Any]:
        """Switch device to off state."""
        if self.adapter is None:
            raise RuntimeError("Adapter is not initialized")
        status, data = self.adapter.post(url="/api/v1/turn-off/")
        if status >= 400:
            logger.error("[%s.turn_off] HTTP status %s", self.__class__.__name__, status)
        return data


if __name__ == "__main__":
    c = F70Rest()
    print(c.get_temperatures())
    print(c.get_pressures())
