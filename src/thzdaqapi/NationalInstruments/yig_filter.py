import json
from typing import Optional

import requests

from thzdaqapi.device_types import Frequency, YigSelector
from thzdaqapi.utils.functions import linear

DEFAULT_NI_PREFIX = "http://"
DEFAULT_NI_IP = "169.254.0.86"
CALIBRATION_DIGITAL_POINT_2_FREQ = [2.46705639e06, 2.97320263e09]
CALIBRATION_DIGITAL_FREQ_2_POINT = [4.05339694e-07, -1.20514861e03]


class NiYIGManager:
    def __init__(self, host: str = DEFAULT_NI_IP, prefix: str = DEFAULT_NI_PREFIX) -> None:
        """Initialize device instance and configure connection parameters.

        Args:
            host: NI controller host/IP.
            prefix: URL prefix for NI HTTP API.
        """
        self.url = f"{prefix}{host}"
        self.headers = {"Content-Type": "application/json"}

    def test(self) -> bool:
        """Run a lightweight communication check and return status."""
        response = requests.get(self.url, headers=self.headers)
        return response.status_code == 200

    def get_devices(self) -> object:
        """Read current devices from the device."""
        url = f"{self.url}/devices/"
        response = requests.get(url, headers=self.headers)
        return response.json()

    def start_task(self, device: str = "Dev1") -> object:
        """Execute `start_task` operation for this device.

        Args:
            device: Method argument.
        """
        url = f"{self.url}/devices/{device}/start"
        response = requests.post(url, headers=self.headers)
        return response.json()

    def stop_task(self, device: str = "Dev1") -> object:
        """Execute `stop_task` operation for this device.

        Args:
            device: Method argument.
        """
        url = f"{self.url}/devices/{device}/stop"
        response = requests.post(url, headers=self.headers)
        return response.json()

    def close_task(self, device: str = "Dev1") -> object:
        """Execute `close_task` operation for this device.

        Args:
            device: Method argument.
        """
        url = f"{self.url}/devices/{device}/close"
        response = requests.post(url, headers=self.headers)
        return response.json()

    def write_task(self, value: int, yig: YigSelector = "yig_1", device: str = "Dev1") -> object:
        """Write task to the device interface.

        Args:
            value: Method argument.
            yig: Method argument.
            device: Method argument.
        """
        value = int(value)
        url = f"{self.url}/devices/{device}/write/{yig}/"
        response = requests.post(
            url, data=json.dumps({"value": value}), headers=self.headers, timeout=5
        )
        return response.json()

    def device_reset(self, device: str = "Dev1") -> object:
        """Execute `device_reset` operation for this device.

        Args:
            device: Method argument.
        """
        url = f"{self.url}/devices/{device}/reset"
        response = requests.post(url, headers=self.headers)
        return response.json()

    def set_frequency(self, frequency: Frequency, yig: YigSelector = "yig_1") -> Optional[float]:
        """Set frequency Hz directly"""
        value = round(
            linear(
                frequency,
                *CALIBRATION_DIGITAL_FREQ_2_POINT,
            )
        )
        resp = self.write_task(value=value, yig=yig)
        resp_int = resp.get("result", None)
        if resp_int is None:
            return None
        else:
            return round(
                linear(resp_int, *CALIBRATION_DIGITAL_POINT_2_FREQ) * 1e-9,
                3,
            )


if __name__ == "__main__":
    ...
