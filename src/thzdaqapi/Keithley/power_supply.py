from typing import Any

from thzdaqapi import settings
from thzdaqapi.utils.classes import BaseInstrument


class PowerSupply(BaseInstrument):
    model = "2200-30-5"

    def __init__(
        self,
        host: str = "169.254.156.103",
        gpib: int = 22,
        adapter: str = settings.PROLOGIX_ETHERNET,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        """Initialize Keithley 2200 transport settings."""
        super().__init__(host, gpib, adapter, *args, **kwargs)

    def idn(self) -> str:
        """Return instrument identification string."""
        return self.query("*IDN?")

    def reset(self) -> None:
        """Reset the device to a known default state."""
        self.write("*RST")

    def test(self) -> bool:
        """Test function: 0 - Good, 1 - Bad"""
        resp = self.query("*TST?").strip()
        return resp == "0"

    def set_output_state(self, value: int) -> None:
        """Output State 0 - off, 1 - on"""
        self.write(f"OUTPUT {value}")

    def get_output_state(self) -> bool:
        """Return output state (`True` for ON)."""
        return self.query("OUTPUT?").strip() == "1"

    def get_current(self) -> float | None:
        """Read measured output current in amperes."""
        response = self.query("MEAS:CURR?")
        try:
            return float(response)
        except ValueError:
            return None

    def get_sour_current(self) -> float | None:
        """Read configured source current limit in amperes."""
        response = self.query("SOUR:CURR?")
        try:
            return float(response)
        except ValueError:
            return None

    def get_voltage(self) -> float | None:
        """Read measured output voltage in volts."""
        response = self.query("MEAS:VOLT?")
        try:
            return float(response)
        except ValueError:
            return None

    def get_sour_voltage(self) -> float | None:
        """Read configured source voltage in volts."""
        response = self.query("SOUR:VOLT?")
        try:
            return float(response)
        except ValueError:
            return None

    def set_current(self, current: float) -> None:
        """Set current on the device."""
        self.write(f"SOUR:CURR {current}A")

    def set_voltage(self, voltage: float) -> None:
        """Set voltage on the device."""
        self.write(f"SOUR:VOLT {voltage}V")


if __name__ == "__main__":
    block = PowerSupply()
    print(block.test())
    print(block.get_sour_voltage())
