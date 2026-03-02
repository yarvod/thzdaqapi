from typing import Literal

from thzdaqapi import settings
from thzdaqapi.device_types import HMP2030Channel
from thzdaqapi.utils.classes import BaseInstrument

HMP2030_CHANNEL_TYPES = HMP2030Channel


class PowerSupplyHMP2030(BaseInstrument):
    model = "HMP 2030"
    """
    Default port 5025
    Default host 169.254.0.30
    """

    def __init__(
        self,
        host: str = "169.254.0.30",
        gpib: int = None,
        adapter: str = settings.SOCKET_SINGLE,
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

    def set_channel(self, channel: HMP2030_CHANNEL_TYPES) -> None:
        """
        Channel 1|2|3
        """
        self.write(f"INSTrument:NSELest {channel}")

    def get_channel(self) -> int:
        """Read current channel from the device."""
        return int(self.query("INSTrument:NSELect?"))

    def set_output_state(self, channel: HMP2030_CHANNEL_TYPES, value: bool) -> None:
        """
        Channel 1|2|3
        Output State 0 - off, 1 - on"""
        self.set_channel(channel)
        int_value = 1 if value else 0
        self.write(f"OUTPut:STATe {int_value}")

    def set_output_states(self, value: bool) -> None:
        """Set output states on the device.

        Args:
            value: Method argument.
        """
        for channel in range(1, 4):
            self.set_output_state(channel, value)

    def set_global_output_state(self, value: bool) -> None:
        """Set global output state on the device.

        Args:
            value: Method argument.
        """
        int_value = 1 if value else 0
        self.write(f"OUTPut:GENeral {int_value}")

    def select_channels(self, value: bool) -> None:
        """Execute `select_channels` operation for this device.

        Args:
            value: Method argument.
        """
        int_value = 1 if value else 0
        self.write(f"OUTPut:SELect {int_value}")

    def get_output_state(self, channel: HMP2030_CHANNEL_TYPES) -> bool:
        """
        Channel 1|2|3
        Output State 0 - off, 1 - on"""
        self.set_channel(channel)
        return self.query("OUTPut:STATe?") == "1"

    def get_voltage(self, channel: HMP2030_CHANNEL_TYPES) -> float:
        """Read current voltage from the device.

        Args:
            channel: Method argument.
        """
        self.set_channel(channel)
        return float(self.query("MEASure:SCALar:VOLTage?"))

    def get_current(self, channel: HMP2030_CHANNEL_TYPES) -> float:
        """Read current current from the device.

        Args:
            channel: Method argument.
        """
        self.set_channel(channel)
        return float(self.query("MEASure:SCALar:CURRent?"))

    def get_voltage_current(self, channel: HMP2030_CHANNEL_TYPES) -> tuple:
        """Read current voltage current from the device.

        Args:
            channel: Method argument.
        """
        self.set_channel(channel)
        voltage = float(self.query("MEASure:SCALar:VOLTage?"))
        current = float(self.query("MEASure:SCALar:CURRent?"))
        return voltage, current

    def get_source_voltage(self, channel: HMP2030_CHANNEL_TYPES) -> float:
        """Read current source voltage from the device.

        Args:
            channel: Method argument.
        """
        self.set_channel(channel)
        return float(self.query("SOURce:VOLTage:LEVel:AMPLitude?"))

    def get_source_current(self, channel: HMP2030_CHANNEL_TYPES) -> float:
        """Read current source current from the device.

        Args:
            channel: Method argument.
        """
        self.set_channel(channel)
        return float(self.query("SOURce:CURRent:LEVel:AMPLitude?"))

    def get_source_voltage_current(self, channel: HMP2030_CHANNEL_TYPES) -> tuple:
        """Read current source voltage current from the device.

        Args:
            channel: Method argument.
        """
        self.set_channel(channel)
        voltage = float(self.query("SOURce:VOLTage:LEVel:AMPLitude?"))
        current = float(self.query("SOURce:CURRent:LEVel:AMPLitude?"))
        return voltage, current

    def measure_all(self, channel: HMP2030_CHANNEL_TYPES) -> tuple:
        """Measure all and return the latest reading.

        Args:
            channel: Method argument.
        """
        voltage, current = self.get_voltage_current(channel)
        return voltage, current, voltage * current


if __name__ == "__main__":
    dev = PowerSupplyHMP2030(host="169.254.0.30", port=5025, delay=0.01)
    print(dev.idn())
    print(dev.get_source_voltage(1))
