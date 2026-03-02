from __future__ import annotations

import time
from typing import Any

import serial


class SerialAdapter:
    """Simple ASCII line-based serial adapter."""

    def __init__(
        self,
        port: str,
        timeout: float = 2,
        delay: float = 0,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.timeout = timeout
        self.delay = delay
        self.serial = serial.Serial(port=port, timeout=timeout)

    def _send(self, value: str) -> None:
        self.serial.write(f"{value}\n".encode("ascii"))

    def _recv(self, byte_num: int) -> str:
        value = self.serial.read(byte_num)
        return value.decode("ascii", errors="ignore").rstrip("\n\x00")

    def read(self, num_bytes: int = 1024, **kwargs: Any) -> str:
        return self._recv(num_bytes)

    def readline(self) -> str:
        return self.serial.readline().decode("ascii", errors="ignore").rstrip("\n\x00")

    def write(self, cmd: str) -> None:
        self._send(cmd)

    def query(self, cmd: str, buffer_size: int = 1024 * 1024, **kwargs: Any) -> str:
        self.write(cmd)
        if self.delay:
            time.sleep(self.delay)
        return self.read(num_bytes=buffer_size)

    def close(self) -> None:
        if self.serial.is_open:
            self.serial.close()
