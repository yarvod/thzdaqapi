import logging
import time
from typing import Any, Literal, TypedDict

import numpy as np
from numpy.typing import NDArray

from thzdaqapi.settings import SOCKET
from thzdaqapi.utils.classes import BaseInstrument

logger = logging.getLogger(__name__)

VNA_DEFAULT_POINTS = 300
VNA_DEFAULT_CHANNEL_FORMAT = "COMP"
VNA_DEFAULT_POWER = -30


class VNATraceData(TypedDict):
    array: NDArray[np.complex128]
    real: list[float]
    imag: list[float]
    freq: list[float]
    parameter: str
    power: float


class VNABlock(BaseInstrument):
    """
    Default host 169.254.106.189
    Default port 5025
    """

    def __init__(
        self,
        host: str = "169.254.106.189",
        gpib: int = None,
        adapter: str = SOCKET,
        port: int = 5025,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        """Initialize device instance and configure connection parameters."""
        kwargs["port"] = port
        super().__init__(host, gpib, adapter, *args, **kwargs)

    def idn(self) -> str:
        """Return instrument identification string."""
        return self.query("*IDN?")

    def test(self) -> bool:
        """
        Methods for self testing Instrument.
        Error - 1
        Ok - 0
        """
        result = self.idn()
        return "Rohde&Schwarz,ZVA67-4Port" in result

    def set_sweep(self, points: int = VNA_DEFAULT_POINTS) -> None:
        """Set sweep on the device."""
        self.write(f"SWE:POIN {points}")

    def get_sweep(self) -> int:
        """Read current sweep from the device."""
        return int(self.query("SWE:POIN?", delay=0.05))

    def set_average_status(self, value: bool, channel: int = 1) -> None:
        """Set average status on the device."""
        status = "ON" if value else "OFF"
        self.write(f"SENSe{channel}:AVERage {status}")

    def set_average_count(self, value: int, channel: int = 1) -> None:
        """Set average count on the device."""
        self.write(f"SENSe{channel}:AVERage:COUNt {value}")

    def set_channel_format(
        self,
        form: Literal[
            "COMP", "MLOG", "MLIN", "PHAS", "UPH", "POL", "SMIT", "ISM", "REAL", "IMAG"
        ] = VNA_DEFAULT_CHANNEL_FORMAT,
    ) -> None:
        """Set displayed S-parameter format."""
        self.write(f"CALC:FORM {form}")

    def get_channel_format(self) -> str:
        """Read current channel format from the device."""
        return self.query("CALC:FORM?", delay=0.05)

    def set_power(self, power: float = VNA_DEFAULT_POWER) -> None:
        """Set power on the device."""
        self.write(f"SOUR:POW {power}")

    def get_power(self) -> float:
        """Read source power in dBm."""
        return float(self.query("SOUR:POW?", delay=0.05))

    def get_start_frequency(self) -> float:
        """Read current start frequency from the device."""
        return float(self.query("SENS:FREQ:STAR?", delay=0.05))

    def get_stop_frequency(self) -> float:
        """Read current stop frequency from the device."""
        return float(self.query("SENS:FREQ:STOP?", delay=0.05))

    def set_start_frequency(self, freq: float) -> None:
        """Set start frequency on the device."""
        self.write(f"SENS:FREQ:STAR {freq}")

    def set_stop_frequency(self, freq: float) -> None:
        """Set stop frequency on the device."""
        self.write(f"SENS:FREQ:STOP {freq}")

    def set_parameter(self, parameter: str = "S11", trace: str = "Trc1", channel: int = 1) -> None:
        """Set parameter on the device."""
        self.write(f"CALCulate{channel}:PARameter:DEFine {trace},{parameter}")

    def get_parameter_catalog(self, channel: int = 1) -> dict[str, str]:
        """Current catalog of parameters
        :returns
        Dict of Trace and Parameter map {"Trc1": "S11"}
        """
        response = self.query(f"CALCulate{channel}:PARameter:CATalog?", delay=0.05)
        response = response.replace("'", "")
        lst = response.split(",")
        lst_traces = [_ for _ in lst[::2]]
        lst_params = [_ for _ in lst[1::2]]
        return dict(zip(lst_traces, lst_params))

    def get_data(self) -> VNATraceData | None:
        """Return complex trace data for active parameter, or `None` on decode failure."""
        attempts = 5
        attempt = 0
        while attempt < attempts:
            time.sleep(0.05)
            attempt += 1
            response = self.query("CALC:DATA? FDAT").split(",")
            try:
                resp = [float(i) for i in response]
            except ValueError:
                logger.error(f"[{self.__class__.__name__}.get_data] Value error!")
                continue
            if np.sum(np.abs(resp)) > 0:
                real = resp[::2]
                imag = resp[1::2]
                freq = list(
                    np.linspace(
                        self.get_start_frequency(),
                        self.get_stop_frequency(),
                        self.get_sweep(),
                    )
                )
                s_param = self.get_parameter_catalog()["Trc1"]
                power = self.get_power()

                return {
                    "array": np.array([r + i * 1j for r, i in zip(real, imag)]),
                    "real": real,
                    "imag": imag,
                    "freq": freq,
                    "parameter": s_param,
                    "power": power,
                }
        return None


if __name__ == "__main__":
    vna = VNABlock(start=2e9, stop=16e9, points=1001, delay=0.4)
    print(vna.get_parameter_catalog())
    print(vna.get_data())
    # refl = vna.get_data()
    # freq = np.linspace(2e9, 16e9, 1001).tolist()
    # data = {"real": list(refl.real), "imag": list(refl.imag), "freq": freq}
    # with open("s12.json", "w", encoding="utf-8") as file:
    #     json.dump(data, file, ensure_ascii=False, indent=4)
    DEFAULT_POINTS = 300
    DEFAULT_CHANNEL_FORMAT = "COMP"
    DEFAULT_POWER = -30
