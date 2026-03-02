import logging
import sys

from serial.tools.list_ports import main as list_ports

from thzdaqapi.adapters.http_adapter import HttpAdapter
from thzdaqapi.settings import ADAPTERS, HTTP, SERIAL
from thzdaqapi.utils.exceptions import DeviceConnectionError
from thzdaqapi.utils.functions import import_class

logger = logging.getLogger(__name__)


class GridDevice:
    DEFAULT_HOST = "169.254.0.52"

    def __init__(
        self,
        host: str = DEFAULT_HOST,
        adapter: str = HTTP,
        current_angle: float = 0.0,
        *args: object,
        **kwargs: object,
    ) -> None:
        """Initialize grid device and current in-memory angle.

        Args:
            host: IP/hostname of the grid controller.
            adapter: Transport type (`HTTP` or `SERIAL`).
            current_angle: Initial angle used as in-memory reference point.
        """
        self.host = host
        self.adapter_name = adapter
        self.current_angle = float(current_angle)
        self.adapter = HttpAdapter(host=host)
        if self.adapter is None:
            self._set_adapter(adapter, *args, **kwargs)
        self.finish = False

    def _set_adapter(self, adapter: str, *args, **kwargs) -> None:
        """Execute `_set_adapter` operation for this device.

        Args:
            adapter: Method argument.
        """
        adapter_path = ADAPTERS.get(adapter)
        try:
            adapter_class = import_class(adapter_path)
            self.adapter = adapter_class(host=self.host, *args, **kwargs)
        except (ImportError, ImportWarning) as e:
            logger.error(f"[{self.__class__.__name__}._set_adapter] {e}")

    def rotate(
        self, angle: float = 90, finish: bool = False, relative: bool = False
    ) -> None | float:
        """Rotate grid and update in-memory angle.

        Args:
            angle: Target angle in degrees (absolute by default).
            finish: Stop flag for long-running scenarios.
            relative: If `True`, `angle` is treated as delta from current position.
        """
        if self.finish:
            return

        target_angle = self.current_angle + angle if relative else angle
        angle_to_rotate = target_angle - self.current_angle
        if abs(angle_to_rotate) < 1e-12:
            return self.current_angle

        if self.adapter_name == SERIAL:
            # Serial firmware expects absolute angle command.
            self.adapter.write(f"{target_angle}\n".encode())
            self.current_angle = float(target_angle)
            return self.current_angle
        elif self.adapter_name == HTTP:
            status, _ = self.adapter.post(url="/rotate", data={"angle": angle_to_rotate})
            if status == 200:
                self.current_angle = float(target_angle)
                return self.current_angle
        self.finish = finish

    def rotate_relative(self, delta_angle: float) -> None | float:
        """Rotate by relative delta from the in-memory current angle."""
        return self.rotate(angle=delta_angle, relative=True)

    def test(self) -> bool:
        """Simple test func"""
        if self.adapter_name == SERIAL:
            try:
                self.adapter.write("test\n".encode())
                response = self.adapter.readline().decode(encoding="utf-8").rstrip()
                return response == "OK"
            except Exception as e:
                logger.error(f"[{self.__class__.__name__}.test] {e}")
                raise DeviceConnectionError(str(e))
        if self.adapter_name == HTTP:
            try:
                status, response = self.adapter.post(url="/test", data={})
                return status == 200
            except Exception as e:
                logger.error(f"[{self.__class__.__name__}.test] {e.__str__()}")
                raise DeviceConnectionError(str(e))

    @staticmethod
    def scan_ports() -> None:
        """Execute `scan_ports` operation for this device."""
        list_ports()

    def __del__(self) -> None:
        """Release underlying resources before object destruction."""
        self.adapter.close()


if __name__ == "__main__":
    angle = float(sys.argv[1])
    ard = GridDevice()
    ard.rotate(10, angle)
