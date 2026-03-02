from __future__ import annotations

import logging
import socket
import time
from typing import Any

from thzdaqapi.utils.exceptions import DeviceConnectionError

logger = logging.getLogger(__name__)


class SocketAdapter:
    """TCP socket adapter for SCPI-like command exchange."""

    def __init__(
        self,
        host: str,
        port: int,
        timeout: float = 2,
        delay: float = 0.4,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.socket: socket.socket | None = None
        self.host = host
        self.port = int(port)
        self.timeout = timeout
        self.delay = delay
        self.init(timeout)

    def init(self, timeout: float = 2) -> None:
        """Recreate and connect socket."""
        self.close()
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM, socket.IPPROTO_TCP)
        self.connect(timeout)

    def connect(self, timeout: float = 2) -> None:
        """Connect to host:port."""
        if self.socket is None:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM, socket.IPPROTO_TCP)
        self.set_timeout(timeout)
        try:
            self.socket.connect((self.host, self.port))
            logger.info(
                "[%s.connect] Connected to %s:%s", self.__class__.__name__, self.host, self.port
            )
        except (OSError, TimeoutError) as exc:
            logger.error("[%s.connect] Error: %s", self.__class__.__name__, exc)
            raise DeviceConnectionError("Unable to connect socket") from exc

    def is_socket_closed(self) -> bool | None:
        """Try to detect socket state without consuming receive buffer."""
        if self.socket is None:
            return True
        try:
            data = self.socket.recv(16, socket.MSG_DONTWAIT | socket.MSG_PEEK)
            return len(data) == 0
        except BlockingIOError:
            return False
        except ConnectionResetError:
            return True
        except Exception as exc:  # pragma: no cover - diagnostic helper
            logger.error("[%s.is_socket_closed] %s", self.__class__.__name__, exc)
            return None

    def close(self) -> None:
        if self.socket is None:
            return
        try:
            self.socket.close()
        finally:
            self.socket = None

    def write(self, cmd: str, **kwargs: Any) -> None:
        self._send(cmd)

    def read(self, num_bytes: int = 1024, **kwargs: Any) -> str:
        return self._recv(num_bytes)

    def query(
        self,
        cmd: str,
        buffer_size: int = 1024 * 1024,
        delay: float = 0,
        **kwargs: Any,
    ) -> str:
        self.write(cmd, **kwargs)
        wait = delay if delay > 0 else self.delay
        if wait > 0:
            time.sleep(wait)
        return self.read(num_bytes=buffer_size)

    def set_timeout(self, timeout: float) -> None:
        if timeout <= 0:
            raise ValueError("Timeout must be positive")
        self.timeout = timeout
        if self.socket is None:
            raise RuntimeError("Socket is not initialized")
        self.socket.settimeout(self.timeout)

    def _send(self, value: str) -> None:
        if self.socket is None:
            raise RuntimeError("Socket is not initialized")
        self.socket.sendall(f"{value}\n".encode("ascii"))

    def _recv(self, byte_num: int) -> str:
        if self.socket is None:
            raise RuntimeError("Socket is not initialized")
        value = self.socket.recv(byte_num)
        return value.decode("ascii", errors="ignore").rstrip()

    def __del__(self) -> None:  # pragma: no cover - best-effort finalizer
        try:
            self.close()
        except Exception:
            pass
