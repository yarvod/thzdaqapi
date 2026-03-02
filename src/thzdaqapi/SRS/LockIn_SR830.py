from typing import Any

from thzdaqapi import settings
from thzdaqapi.utils.classes import BaseInstrument


class LockIn(BaseInstrument):
    def __init__(
        self,
        host: str = "",
        gpib: int = 8,
        adapter: str = settings.PROLOGIX_ETHERNET,
        port: int = None,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        """Initialize SR830 lock-in transport settings."""
        kwargs["port"] = port
        super().__init__(host, gpib, adapter, *args, **kwargs)

    def idn(self) -> str:
        """Return instrument identification string."""
        return self.query("*IDN?")

    def get_out3(self) -> float:
        """Read current out3 from the device."""
        return float(self.query("OUTP? 3"))


if __name__ == "__main__":
    lockin = LockIn()
    print(lockin.idn())
    print(lockin.get_out3())
