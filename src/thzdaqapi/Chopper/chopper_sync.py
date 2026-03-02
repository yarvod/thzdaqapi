import logging
import time
from typing import Optional, Union

from pymodbus.client import ModbusSerialClient as ModbusClient

logger = logging.getLogger(__name__)


class Chopper:
    DEFAULT_SERIAL_PORT = "COM16"

    def __init__(
        self,
        host: str = None,
        port: Union[str, int] = DEFAULT_SERIAL_PORT,
        baudrate: int = 9600,
        slave_address: int = 1,
        *args: object,
        **kwargs: object,
    ) -> None:
        """Initialize device instance and configure connection parameters.

        Args:
            host: Method argument.
            port: Method argument.
            baudrate: Method argument.
            slave_address: Method argument.
        """
        self.host = host
        self.port = port
        self.baudrate = baudrate
        self.slave_address = slave_address
        self.client: Optional[ModbusClient] = None
        self.init_client()

        self.frequency = 1

    def init_client(self) -> None:
        """Execute `init_client` operation for this device."""
        if self.client is not None:
            if self.client.connected:
                self.client.close()
        self.client = ModbusClient(
            port=self.port,
            baudrate=self.baudrate,
            stopbits=1,
            bytesize=8,
            parity="N",
        )

    def connect(self) -> bool:
        """Open connection to the device transport."""
        if not self.client.connected:
            self.client.connect()
        logger.debug(f"[{[self.__class__.__name__]}.connect] Connected {self.client.connected}")
        return self.client.connected

    def close(self) -> None:
        """Close connection to the device transport."""
        self.client.close()
        logger.debug(f"[{[self.__class__.__name__]}.close] Client closed")

    def __del__(self) -> None:
        """Release underlying resources before object destruction."""
        logger.debug(f"[{[self.__class__.__name__]}.__del__] Instance deleted")

    def save_parameters_to_eeprom(self) -> None:
        """Execute `save_parameters_to_eeprom` operation for this device."""
        self.client.write_register(address=int(0x1801), value=int(0x2211), slave=self.slave_address)

    def motor_direction(self, param: object) -> None:
        """Execute `motor_direction` operation for this device.

        Args:
            param: Method argument.
        """
        self.client.write_register(address=int(0x007), value=int(param), slave=self.slave_address)

    def jog_speed(self, param: object) -> None:
        """Execute `jog_speed` operation for this device.

        Args:
            param: Method argument.
        """
        self.client.write_register(address=int(0x01E1), value=int(param), slave=self.slave_address)

    def jog_acc_dec_time(self, param: object) -> None:
        """Execute `jog_acc_dec_time` operation for this device.

        Args:
            param: Method argument.
        """
        self.client.write_register(address=int(0x01E7), value=int(param), slave=self.slave_address)

    def jogCW(self) -> None:
        """Execute `jogCW` operation for this device."""
        self.client.write_register(address=int(0x1801), value=int(0x4001), slave=self.slave_address)
        logger.debug("jogCW")

    def jogCCW(self) -> None:
        """Execute `jogCCW` operation for this device."""
        self.client.write_register(address=int(0x1801), value=int(0x4002), slave=self.slave_address)
        logger.debug("jogCCW")

    def emergency_stop(self) -> None:
        """Execute `emergency_stop` operation for this device."""
        self.client.write_register(address=int(0x6002), value=int(0x040), slave=self.slave_address)
        logger.debug("Emergency stop")

    def set_origin(self) -> None:
        """Set current position as 'Zero'"""
        self.client.write_register(address=int(0x6002), value=int(0x021), slave=self.slave_address)
        pos = self.get_actual_pos()
        logger.debug(f"Origin set, actual position (in pulses): {pos}")

    def get_actual_pos(self) -> int:
        """Read current actual pos from the device."""
        start_address = int(0x602C)
        count = 2
        result = self.client.read_holding_registers(address=start_address, count=count, slave=1)
        actual_pos = self.client.convert_from_registers(
            registers=result.registers, data_type=self.client.DATATYPE.INT32
        )
        return actual_pos

    def get_actual_speed(self) -> float:
        """Read current actual speed from the device."""
        t1 = time.time()
        x1 = self.get_actual_pos()
        time.sleep(0.1)
        t2 = time.time()
        x2 = self.get_actual_pos()
        speed = (x2 - x1) / (10000 * (t2 - t1))
        return speed

    # CW by 90 deg
    def path0(self, angle: float = 90, align: bool = True) -> None:
        """Step rotation method.
        :param
        - angle (float): Angle in degrees
        """
        steps = int(angle / 360 * 10000)
        self.client.write_register(
            address=int(0x6200), value=int(0b01000001), slave=self.slave_address
        )  # relative position mode
        # position high bits
        self.client.write_register(address=int(0x6201), value=int(0), slave=self.slave_address)
        # position low bits
        self.client.write_register(
            address=int(0x6202), value=steps, slave=self.slave_address
        )  # 10000 ppr, equals to 90 deg rotation
        # turn speed
        self.client.write_register(address=int(0x6203), value=int(25), slave=self.slave_address)
        # acc/decc time
        self.client.write_register(address=int(0x6204), value=int(5000), slave=self.slave_address)
        self.client.write_register(address=int(0x6205), value=int(10000), slave=self.slave_address)
        # trigger PR0 motion
        if align and abs(self.get_actual_pos() - (int(self.get_actual_pos() / 2500) * 2500)) > 50:
            logger.debug("[path0] Aligning before rotation")
            self.align()
            time.sleep(0.3)
        self.client.write_register(address=int(0x6002), value=int(0x010), slave=self.slave_address)
        time.sleep(0.3)

    def path0_slow(self, angle: float = 90) -> None:
        """Step rotation method.
        :param
        - angle (float): Angle in degrees
        """
        steps = int(angle / 360 * 10000)
        self.client.write_register(
            address=int(0x6200), value=int(0b01000001), slave=self.slave_address
        )  # relative position mode
        # position high bits
        self.client.write_register(address=int(0x6201), value=int(0), slave=self.slave_address)
        # position low bits
        self.client.write_register(
            address=int(0x6202), value=steps, slave=self.slave_address
        )  # 10000 ppr, equals to 90 deg rotation
        # turn speed
        self.client.write_register(address=int(0x6203), value=int(25), slave=self.slave_address)
        # acc/decc time
        self.client.write_register(address=int(0x6204), value=int(10000), slave=self.slave_address)
        self.client.write_register(address=int(0x6205), value=int(10000), slave=self.slave_address)

        self.client.write_register(address=int(0x6002), value=int(0x010), slave=self.slave_address)
        time.sleep(0.3)

    # Constant speed
    def set_frequency(self, frequency: float = 1) -> None:
        """Set frequency on the device.

        Args:
            frequency: Method argument.
        """
        self.frequency = frequency  # Hz
        omega = frequency * 60
        self.client.write_register(address=int(0x620B), value=int(omega), slave=self.slave_address)

    def path1(self) -> None:
        """Execute motion profile `path1`."""
        self.client.write_register(
            address=int(0x6208), value=int(0b0010), slave=self.slave_address
        )  # velocity mode
        # Angular speed (rpm)
        # freq = 12  # Hz
        # omega = freq * 60
        # self.client.write_register(int(0x620B), int(omega), slave=self.slave_address)
        self.set_frequency(self.frequency)
        # self.client.write_register(int(0x0191), 24, slave=self.slave_address)  # set max current 2.4 A
        # acc/dec (ms/1000 rpm)
        self.client.write_register(address=int(0x620C), value=int(10000), slave=self.slave_address)
        self.client.write_register(address=int(0x620D), value=int(5000), slave=self.slave_address)
        # trigger PR1 motion
        self.client.write_register(address=int(0x6002), value=int(0x011), slave=self.slave_address)
        # logger.debug("Constant speed:", freq, "Hz")

    # slow down
    def path2(self) -> None:
        """Execute motion profile `path2`."""
        logger.debug("[path2]!Axis in rotation!")
        logger.debug("[path2] Slowing down, wait for complete stop ...")
        while True:
            self.client.write_register(
                address=int(0x6210), value=int(0b01000001), slave=self.slave_address
            )  # relative position mode
            # position high bits
            self.client.write_register(address=int(0x6211), value=int(0), slave=self.slave_address)
            # position low bits
            self.client.write_register(address=int(0x6212), value=int(0), slave=self.slave_address)
            # turn speed
            self.client.write_register(address=int(0x6213), value=int(4), slave=self.slave_address)
            # acc/decc time
            self.client.write_register(
                address=int(0x6214), value=int(12000), slave=self.slave_address
            )
            self.client.write_register(
                address=int(0x6215), value=int(12000), slave=self.slave_address
            )
            # trigger PR0 motion
            self.client.write_register(
                address=int(0x6002), value=int(0x012), slave=self.slave_address
            )
            if self.get_actual_speed() < 0.1:
                self.emergency_stop()
                logger.debug("[path2] Stopped")
                self.align()
                logger.debug("[path2] Aligned")
                break
            time.sleep(0.1)

    def go_to_pos(self, pulse: int) -> None:
        """Execute `go_to_pos` operation for this device.

        Args:
            pulse: Method argument.
        """
        starting_address = int(0x6219)
        registers = self.client.convert_to_registers(
            value=pulse, data_type=self.client.DATATYPE.INT32
        )
        self.client.write_registers(
            address=starting_address, values=registers, slave=self.slave_address
        )
        # logger.debug("Moving to position: p = ", pulse, "...")

        self.client.write_register(
            address=int(0x6218), value=int(0b00000001), slave=self.slave_address
        )  # absolute position mode
        # Angular speed (rpm)
        self.client.write_register(address=int(0x621B), value=int(25), slave=self.slave_address)
        # acc/dec (ms/100 rpm)
        self.client.write_register(address=int(0x621C), value=int(3000), slave=self.slave_address)
        self.client.write_register(address=int(0x621D), value=int(3000), slave=self.slave_address)
        # trigger PR2 motion
        self.client.write_register(address=int(0x6002), value=int(0x013), slave=self.slave_address)
        time.sleep(0.3)

    def align(self) -> None:
        """Run alignment routine for the current mechanism position."""
        actual_pos = self.get_actual_pos()
        logger.debug(f"[align] Actual position: {actual_pos}")
        target = int(round(actual_pos / 2500) * 2500)
        self.go_to_pos(target)
        logger.debug("[align] Chopper aligned")


if __name__ == "__main__":

    def main():
        chopper = Chopper()
        chopper.connect()
        chopper.path0()

    main()
