from __future__ import annotations

import logging
import sys
from typing import Any, Protocol, TypeAlias, runtime_checkable

from serial.tools.list_ports import main as list_ports

from thzdaqapi.settings import ADAPTERS, HTTP, SERIAL
from thzdaqapi.utils.exceptions import DeviceConnectionError
from thzdaqapi.utils.functions import import_class

logger = logging.getLogger(__name__)


@runtime_checkable
class _GridHttpAdapter(Protocol):
    def post(self, url: str, data: dict[str, Any] | None = None) -> tuple[int, dict[str, Any]]: ...

    def close(self) -> None: ...


@runtime_checkable
class _GridSerialAdapter(Protocol):
    def write(self, cmd: str, **kwargs: Any) -> None: ...

    def query(self, cmd: str, **kwargs: Any) -> str: ...

    def close(self) -> None: ...


GridAdapter: TypeAlias = _GridHttpAdapter | _GridSerialAdapter


class GridDevice:
    """Control Arduino grid rotation over HTTP or serial transport."""

    DEFAULT_HOST = "169.254.0.52"

    def __init__(
        self,
        host: str = DEFAULT_HOST,
        adapter: str = HTTP,
        current_angle: float = 0.0,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.host = host
        self.adapter_name = adapter
        self.current_angle = float(current_angle)
        self.finish = False
        self.adapter: GridAdapter | None = None
        self._set_adapter(adapter, *args, **kwargs)

    def _set_adapter(self, adapter: str, *args: Any, **kwargs: Any) -> None:
        adapter_path = ADAPTERS.get(adapter)
        if adapter_path is None:
            raise ValueError(f"Unsupported adapter for GridDevice: {adapter}")

        adapter_class = import_class(adapter_path)
        if adapter == SERIAL:
            # For serial adapter `host` represents serial port path.
            instance = adapter_class(port=self.host, *args, **kwargs)
        else:
            instance = adapter_class(host=self.host, *args, **kwargs)

        if adapter == SERIAL and not isinstance(instance, _GridSerialAdapter):
            raise TypeError(
                f"Serial grid adapter `{instance.__class__.__name__}` has invalid interface"
            )
        if adapter == HTTP and not isinstance(instance, _GridHttpAdapter):
            raise TypeError(
                f"HTTP grid adapter `{instance.__class__.__name__}` has invalid interface"
            )
        self.adapter = instance

    def rotate(
        self, angle: float = 90, finish: bool = False, relative: bool = False
    ) -> float | None:
        """Rotate grid and update in-memory angle.

        Args:
            angle: Target angle (absolute by default).
            finish: Stop flag for long-running scripts.
            relative: Interpret `angle` as delta from current angle.
        """
        if self.finish:
            return None

        target_angle = self.current_angle + angle if relative else angle
        delta = target_angle - self.current_angle
        if abs(delta) < 1e-12:
            return self.current_angle

        if self.adapter_name == SERIAL:
            if self.adapter is None:
                raise RuntimeError("Grid adapter is not initialized")
            self.adapter.write(str(target_angle))
            self.current_angle = float(target_angle)
            return self.current_angle

        if self.adapter_name == HTTP:
            if self.adapter is None:
                raise RuntimeError("Grid adapter is not initialized")
            status, _ = self.adapter.post(url="/rotate", data={"angle": delta})
            if status == 200:
                self.current_angle = float(target_angle)
                return self.current_angle

        self.finish = finish
        return None

    def rotate_relative(self, delta_angle: float) -> float | None:
        """Rotate by a relative delta from current in-memory angle."""
        return self.rotate(angle=delta_angle, relative=True)

    def test(self) -> bool:
        """Check communication with the grid controller."""
        if self.adapter_name == SERIAL:
            try:
                if self.adapter is None:
                    raise RuntimeError("Grid adapter is not initialized")
                response = self.adapter.query("test", buffer_size=128).strip()
                return response.upper() == "OK"
            except Exception as exc:
                logger.error("[%s.test] %s", self.__class__.__name__, exc)
                raise DeviceConnectionError(str(exc)) from exc

        if self.adapter_name == HTTP:
            try:
                if self.adapter is None:
                    raise RuntimeError("Grid adapter is not initialized")
                status, _ = self.adapter.post(url="/test", data={})
                return status == 200
            except Exception as exc:
                logger.error("[%s.test] %s", self.__class__.__name__, exc)
                raise DeviceConnectionError(str(exc)) from exc

        raise ValueError(f"Unsupported adapter: {self.adapter_name}")

    @staticmethod
    def scan_ports() -> None:
        list_ports()

    def close(self) -> None:
        if self.adapter is not None and hasattr(self.adapter, "close"):
            self.adapter.close()

    def __del__(self) -> None:  # pragma: no cover - best effort
        try:
            self.close()
        except Exception:
            pass


if __name__ == "__main__":
    angle = float(sys.argv[1])
    ard = GridDevice()
    ard.rotate(angle, relative=True)
