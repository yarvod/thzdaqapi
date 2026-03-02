import time
from typing import Any

from thzdaqapi.adapters.socket_adapter import SocketAdapter
from thzdaqapi.utils.classes import PrologixMeta


class Prologix(SocketAdapter, metaclass=PrologixMeta):
    __metaclass__ = PrologixMeta

    def __init__(
        self,
        host: str,
        port: int = 1234,
        timeout: float = 2,
        delay: float = 0,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        super().__init__(host, port, timeout, delay, *args, **kwargs)
        self.setup()

    def setup(self) -> None:
        # set device to CONTROLLER mode
        self._send("++mode 1")

        # disable read after write
        self._send("++auto 0")

        # set GPIB timeout
        self._send(f"++read_tmo_ms {int(self.timeout * 1e3)}")

        # do not require CR or LF appended to GPIB data
        self._send("++eos 3")

        self._send("++savecfg 0")

    def select(self, eq_addr: int) -> None:
        self._send(f"++addr {int(eq_addr)}")

    def write(self, cmd: str, eq_addr: int | None = None) -> None:
        if eq_addr is not None:
            self.select(eq_addr)
        super().write(cmd)

    def read(self, eq_addr: int | None = None, num_bytes: int = 1024) -> str:
        if eq_addr is not None:
            self.select(eq_addr)
        self._send("++read eoi")
        return super().read(num_bytes)

    def query(
        self, cmd: str, eq_addr: int | None = None, buffer_size: int = 1024 * 1024, **kwargs: Any
    ) -> str:
        self.write(cmd, eq_addr)
        if self.delay:
            time.sleep(self.delay)
        return self.read(eq_addr, buffer_size)


if __name__ == "__main__":
    p = Prologix("169.254.156.103", port=1234)
    print(p.query("*IDN?", eq_addr=20))
