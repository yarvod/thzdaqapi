from thzdaqapi import settings
from thzdaqapi.utils.classes import BaseInstrument


class PowerSupply(BaseInstrument):
    model = "2200-30-5"

    def __init__(
        self,
        host: str = "169.254.156.103",
        gpib: int = 22,
        adapter: str = settings.PROLOGIX_ETHERNET,
        *args: object,
        **kwargs: object,
    ) -> None:
        """Initialize device instance and configure connection parameters.

        Args:
            host: Method argument.
            gpib: Method argument.
            adapter: Method argument.
        """
        super().__init__(host, gpib, adapter, *args, **kwargs)

    def idn(self) -> object:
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

    def get_output_state(self) -> object:
        """Output State 0 - off, 1 - on"""
        return self.query("OUTPUT?").strip()

    def get_current(self) -> float:
        """Read current current from the device."""
        response = self.query("MEAS:CURR?")
        try:
            return float(response)
        except ValueError:
            return None

    def get_sour_current(self) -> float:
        """Read current sour current from the device."""
        response = self.query("SOUR:CURR?")
        try:
            return float(response)
        except ValueError:
            return None

    def get_voltage(self) -> float:
        """Read current voltage from the device."""
        response = self.query("MEAS:VOLT?")
        try:
            return float(response)
        except ValueError:
            return None

    def get_sour_voltage(self) -> float:
        """Read current sour voltage from the device."""
        response = self.query("SOUR:VOLT?")
        try:
            return float(response)
        except ValueError:
            return None

    def set_current(self, current: float) -> None:
        """Set current on the device.

        Args:
            current: Method argument.
        """
        self.write(f"SOUR:CURR {current}A")

    def set_voltage(self, voltage: float) -> None:
        """Set voltage on the device.

        Args:
            voltage: Method argument.
        """
        self.write(f"SOUR:VOLT {voltage}V")


if __name__ == "__main__":
    block = PowerSupply()
    print(block.test())
    print(block.get_sour_voltage())
