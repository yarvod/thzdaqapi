from typing import List

from thzdaqapi import settings
from thzdaqapi.utils.classes import BaseInstrument


class PowerSupplyDP832A(BaseInstrument):
    model = "DP832A"
    """
    Default port 5555
    Default host 169.254.0.14
    """

    def __init__(
        self,
        host: str = "169.254.0.14",
        gpib: int = None,
        adapter: str = settings.SOCKET,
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

    def test(self) -> bool:
        """Run a lightweight communication check and return status."""
        result = self.query("*TST?")
        return "TopBoard:PASS,BottomBoard:PASS,Fan:PASS" in result

    def set_current(self, channel: int, current: float) -> None:
        """Set current on the device.

        Args:
            channel: Method argument.
            current: Method argument.
        """
        self.write(f":SOURce{channel}:CURRent {current}")

    def get_current(self, channel: int) -> float:
        """Read current current from the device.

        Args:
            channel: Method argument.
        """
        return float(self.query(f":SOURce{channel}:CURRent?"))

    def set_voltage(self, channel: int, voltage: float) -> None:
        """Set voltage on the device.

        Args:
            channel: Method argument.
            voltage: Method argument.
        """
        self.write(f":SOURce{channel}:VOLTage {voltage}")

    def get_voltage(self, channel: int) -> float:
        """Read current voltage from the device.

        Args:
            channel: Method argument.
        """
        return float(self.query(f":SOURce{channel}:VOLTage?"))

    def measure_all(self, channel: int) -> List[float]:
        """
        :param channel: channel id
        :return: List of voltage, current, power values
        """
        response = self.query(f":MEAS:ALL? CH{channel}")
        return [float(i) for i in response.split(",")]

    def measure_current(self, channel: int) -> float:
        """Measure current and return the latest reading.

        Args:
            channel: Method argument.
        """
        return float(self.query(f":MEAS:CURR? CH{channel}"))

    def measure_voltage(self, channel: int) -> float:
        """Measure voltage and return the latest reading.

        Args:
            channel: Method argument.
        """
        return float(self.query(f":MEAS:VOLTage? CH{channel}"))

    def measure_power(self, channel: int) -> float:
        """Measure power and return the latest reading.

        Args:
            channel: Method argument.
        """
        return float(self.query(f":MEAS:POWEr? CH{channel}"))

    def get_output(self, channel: int) -> str:
        """
        :param channel: channel number
        :return: OFF or ON
        """
        return self.query(f":OUTP? CH{channel}")

    def set_output(self, channel: int, value: bool) -> None:
        """
        :param channel: channel number
        :param value: True = On, False = Off
        """
        _value = "ON" if value else "OFF"
        self.write(f":OUTP CH{channel},{_value}")


if __name__ == "__main__":
    d = PowerSupplyDP832A(host="169.254.0.14", port=5555)
    print(d.get_output(1))
    d.set_output(1, True)
    print(d.get_output(1))
