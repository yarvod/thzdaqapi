"""Shared type aliases for device-facing API methods."""

from typing import Literal, TypeAlias

DeviceHost: TypeAlias = str
DevicePort: TypeAlias = int
GPIBAddress: TypeAlias = int | None
AdapterName: TypeAlias = str

Voltage: TypeAlias = float
Current: TypeAlias = float
Power: TypeAlias = float
Frequency: TypeAlias = float
Temperature: TypeAlias = float

HMP2030Channel: TypeAlias = Literal[1, 2, 3]
YigSelector: TypeAlias = Literal["yig_1", "yig_2"]
