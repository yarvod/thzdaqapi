import logging
from threading import Event, Thread
from time import sleep
from typing import Any, TypeAlias, TypedDict

import serial

from thzdaqapi.Pfeiffer.data_types import PFEIFFER_DATA_TYPES
from thzdaqapi.Pfeiffer.parameters import PFEIFFER_PARAMETERS

logger = logging.getLogger(__name__)

PfeifferValue: TypeAlias = bool | int | float | str


class Tc110Message(TypedDict):
    device_id: str
    action: str
    param_number: str
    payload_length: int
    payload: str


class TC110:
    """Driver for Pfeiffer TC110-compatible turbo pump controller."""

    def __init__(
        self,
        device_id: int | str = 1,
        port: str | None = None,
        autoconnect: bool = True,
    ) -> None:
        self.device_id = self._format_id(device_id)
        self.communication: dict[str, int | str] = {
            "BAUDRATE": 9600,
            "DATA_BITS": serial.EIGHTBITS,
            "PARITY": serial.PARITY_NONE,
            "STOP_BITS": serial.STOPBITS_ONE,
        }
        self.port = port
        self.data_types = PFEIFFER_DATA_TYPES
        self.commands: dict[str, dict[str, Any]] = PFEIFFER_PARAMETERS
        self.inst: serial.Serial | None = None
        if autoconnect:
            self.connect(self.device_id, self.port)

    def connect(self, device_id: int | str = 1, port: str | None = None) -> None:
        """Open serial connection to the controller."""
        if port is not None:
            self.port = port
        self.device_id = self._format_id(device_id)
        if self.port is None:
            raise ValueError("Serial port is required for TC110 connection")
        self.inst = serial.Serial(
            port=self.port,
            baudrate=int(self.communication["BAUDRATE"]),
            parity=str(self.communication["PARITY"]),
            stopbits=int(self.communication["STOP_BITS"]),
        )

    @classmethod
    def _pad_payload(cls, payload: str | int, length: int) -> str:
        """Left-pad payload with zeros up to target length."""
        payload_str = str(payload)
        return payload_str.zfill(length)

    @classmethod
    def _format_id(cls, id_: int | str) -> str:
        """Convert numeric device id to 3-digit protocol format."""
        try:
            numeric_id = int(id_)
        except (TypeError, ValueError) as exc:
            raise TypeError(f"ID should be integer between 1 and 255, got {id_!r}") from exc
        if numeric_id > 255 or numeric_id < 1:
            raise ValueError(f"ID should be integer between 1 and 255, got {numeric_id}")
        return cls._pad_payload(numeric_id, 3)

    @classmethod
    def _calculate_checksum(cls, message_string: str) -> str:
        """Calculate 3-digit ASCII checksum for message body."""
        checksum = sum(message_string.encode("ascii")) % 256
        return cls._pad_payload(checksum, 3)

    @classmethod
    def _received_ok(cls, received_string: str) -> bool:
        """Validate checksum of raw message string."""
        return cls._calculate_checksum(received_string[:-3]) == received_string[-3:]

    def receive_message(self) -> Tc110Message | None:
        """Read and parse a response telegram from the controller."""
        if self.inst is None:
            raise RuntimeError("TC110 is not connected")

        full_response = self.inst.read(1024).decode("ascii")
        logger.debug("Received: %s", full_response)

        if not full_response or not self._received_ok(full_response):
            logger.warning("Checksum error.")
            return None

        payload_length = int(full_response[8:10])
        payload = full_response[10:-3]
        if payload_length != len(payload):
            logger.warning("Payload length error.")
            return None

        return {
            "device_id": full_response[:3],
            "action": full_response[4],
            "param_number": full_response[5:8],
            "payload_length": payload_length,
            "payload": payload,
        }

    def send_message(
        self,
        command: dict[str, Any],
        device_id: int | str | None = None,
        query_only: bool = True,
        payload: str = "=?",
    ) -> str:
        """Build and send protocol telegram for given command."""
        if self.inst is None:
            raise RuntimeError("TC110 is not connected")

        formatted_device_id = self.device_id if device_id is None else self._format_id(device_id)
        param_number = str(command["number"])
        action = "00" if query_only else "10"
        payload_length = (
            "02"
            if query_only
            else self._pad_payload(self.data_types[command["data type"]].length, 2)
        )
        message_string = f"{formatted_device_id}{action}{param_number}{payload_length}{payload}"
        checksum = self._calculate_checksum(message_string)
        full_message = message_string + checksum

        logger.debug("Sending: %s", full_message)
        self.inst.write(full_message.encode("ascii"))
        return full_message

    @staticmethod
    def cast(payload: str, command: dict[str, Any]) -> PfeifferValue:
        """Cast raw payload according to command data type metadata."""
        data_type = command["data type"]
        if data_type == 0:
            return bool(int(payload))
        if data_type in {1, 7}:
            return int(payload)
        if data_type == 2:
            return float(payload)
        if data_type in {4, 11}:
            return str(payload)
        raise ValueError(f"Unknown data type: {data_type}")

    def get_fromkey(
        self, command_key: str, device_id: int | str | None = None
    ) -> PfeifferValue | None:
        """Read value by Pfeiffer command dictionary key."""
        self.send_message(command=self.commands[command_key], device_id=device_id)
        message = self.receive_message()
        if message is None:
            logger.warning("%s not received successfully.", command_key)
            return None
        return self.cast(message["payload"], self.commands[command_key])

    def get_pressure(self, device_id: int | str | None = None) -> PfeifferValue | None:
        """Read current pressure."""
        return self.get_fromkey("Pressure", device_id=device_id)

    def get_speed(self, device_id: int | str | None = None) -> PfeifferValue | None:
        """Read current rotational speed."""
        return self.get_fromkey("ActualSpd", device_id=device_id)

    def get_power(self, device_id: int | str | None = None) -> PfeifferValue | None:
        """Read current drive power."""
        return self.get_fromkey("DrvPower", device_id=device_id)

    def get_current(self, device_id: int | str | None = None) -> PfeifferValue | None:
        """Read current drive current."""
        return self.get_fromkey("DrvCurrent", device_id=device_id)

    def start(self, device_id: int | str | None = None) -> PfeifferValue | None:
        """Start pumping station."""
        self.send_message(
            command=self.commands["PumpgStatn"],
            device_id=device_id,
            query_only=False,
            payload="111111",
        )
        message = self.receive_message()
        if message is None:
            logger.warning("Start reply not received successfully.")
            return None
        return self.cast(message["payload"], self.commands["PumpgStatn"])

    def stop(self, device_id: int | str | None = None) -> PfeifferValue | None:
        """Stop pumping station."""
        self.send_message(
            command=self.commands["PumpgStatn"],
            device_id=device_id,
            query_only=False,
            payload="000000",
        )
        message = self.receive_message()
        if message is None:
            logger.warning("Stop reply not received successfully.")
            return None
        return self.cast(message["payload"], self.commands["PumpgStatn"])

    def toggle(self, device_id: int | str | None = None) -> PfeifferValue | None:
        """Toggle pumping state based on current status payload."""
        self.send_message(
            command=self.commands["PumpgStatn"],
            device_id=device_id,
            query_only=True,
            payload="=?",
        )
        message = self.receive_message()
        if message is None:
            logger.warning("Unable to read current pump status.")
            return None

        payload = message["payload"]
        if payload not in {"000000", "111111"}:
            logger.warning("Invalid pump status payload: %s", payload)
            return None

        new_payload = "000000" if payload == "111111" else "111111"
        self.send_message(
            command=self.commands["PumpgStatn"],
            device_id=device_id,
            query_only=False,
            payload=new_payload,
        )
        updated_message = self.receive_message()
        if updated_message is None:
            logger.warning("Toggle reply not received successfully.")
            return None
        return self.cast(updated_message["payload"], self.commands["PumpgStatn"])

    def get_running(self, device_id: int | str | None = None) -> PfeifferValue | None:
        """Read pump running status bit."""
        return self.get_fromkey("PumpgStatn", device_id=device_id)

    def get_status(self, device_id: int | str | None = None) -> dict[str, PfeifferValue | None]:
        """Return summary status dictionary with running/speed/pressure."""
        running = self.get_running(device_id=device_id)
        speed = self.get_speed(device_id=device_id)
        pressure = self.get_pressure(device_id=device_id)
        return {"Running": running, "Speed": speed, "Pressure": pressure}

    def run_timed(self, seconds: float) -> None:
        """Run pump for a fixed interval and stop it afterwards."""
        try:
            self.timer = BoolTimer(seconds)
            self.timer.start()
            self.start()
            while self.timer.state:
                sleep(0.3)
                status = self.get_status()
                print(f"Frequency: {status['Speed']} Hz")
                if not self.timer.state:
                    break
                sleep(0.05)
        finally:
            self.stop()

    def close(self) -> None:
        """Close serial connection."""
        if self.inst is not None and self.inst.is_open:
            self.inst.close()


class BoolTimer(Thread):
    """A boolean flag that flips after a specified time interval."""

    def __init__(self, interval: float, initial_state: bool = True) -> None:
        super().__init__()
        self.interval = interval
        self.state = initial_state
        self.finished = Event()

    def __nonzero__(self) -> bool:
        return bool(self.state)

    def cancel(self) -> None:
        """Stop BoolTimer before timeout if needed."""
        self.finished.set()

    def run(self) -> None:
        self.finished.wait(self.interval)
        if not self.finished.is_set():
            self.state = not self.state
        self.finished.set()


if __name__ == "__main__":
    pump = TC110(port="COM20")
    pump.get_status(1)
