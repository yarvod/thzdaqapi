import logging
import time
from typing import Optional, Union

from thzdaqapi import settings
from thzdaqapi.utils.classes import BaseInstrument

logger = logging.getLogger(__name__)


class SisBlock(BaseInstrument):
    """
    Scontel SIS block operation interface.
    """

    DEFAULT_HOST = "169.254.190.83"
    DEFAULT_PORT = 9876
    DEFAULT_BIAS_DEV = "DEV4"
    DEFAULT_CTRL_DEV = "DEV3"

    def __init__(
        self,
        host: str = DEFAULT_HOST,
        port: int = DEFAULT_PORT,
        adapter: str = settings.SOCKET,
        bias_dev: str = DEFAULT_BIAS_DEV,
        ctrl_dev: str = DEFAULT_CTRL_DEV,
        offset_voltage: float = 0,
        offset_current: float = 0,
        **kwargs: object,
    ) -> None:
        """Initialize device instance and configure connection parameters.

        Args:
            host: Method argument.
            port: Method argument.
            adapter: Method argument.
            bias_dev: Method argument.
            ctrl_dev: Method argument.
            offset_voltage: Method argument.
            offset_current: Method argument.
        """
        super().__init__(host=host, gpib=0, adapter=adapter, port=port)
        self.bias_dev = bias_dev
        self.ctrl_dev = ctrl_dev
        self.offset_voltage = offset_voltage
        self.offset_current = offset_current

    def connect(self) -> None:
        """Open connection to the configured hardware endpoint."""
        return

    def disconnect(self) -> None:
        """Close connection to the device transport."""
        if self.adapter:
            self.adapter.close()

    def manipulate(self, cmd: str) -> str:
        """
        Base method to send command to block.
        Parameters:
            cmd (str): SCPI string command
        Returns:
            result (str): Block answer
        """
        max_attempts = 3
        for attempt in range(1, max_attempts + 1):
            try:
                self.adapter.write(cmd)
                time.sleep(0.05)
                result = self.adapter.read()
                logger.debug(f"[Block.manipulate] Received result: {result}; attempt {attempt}")
                if "ERROR" in result:
                    logger.error(
                        f"[Block.manipulate] Received Error result: {result}; attempt {attempt}"
                    )
                    continue
                return result
            except Exception as e:
                logger.error(f"[Block.manipulate] Exception: {e}; attempt {attempt}")
                continue
        return ""

    def get_ctrl_short_status(self) -> object:
        """
        Method to get Short status for CTRL.
        Shorted = 1
        Opened = 0
        """
        return self.manipulate(f"CTRL:{self.ctrl_dev}:SHOR?")

    def set_ctrl_short_status(self, status: str) -> object:
        """
        Method to set Short status for CTRL.
        Shorted = 1
        Opened = 0
        """
        return self.manipulate(f"CTRL:{self.ctrl_dev}:SHOR {status}")

    def get_bias_short_status(self) -> object:
        """
        Method to get Short status for BIAS.
        Shorted = 1
        Opened = 0
        """
        return self.manipulate(f"BIAS:{self.bias_dev}:SHOR?")

    def set_bias_short_status(self, status: str) -> object:
        """
        Method to set Short status for BIAS.
        Shorted = 1
        Opened = 0
        """
        return self.manipulate(f"BIAS:{self.bias_dev}:SHOR {status}")

    def get_bias_data(self) -> object:
        """
        Method to get all data for BIAS.
        """
        return self.manipulate(f"BIAS:{self.bias_dev}:DATA?")

    def get_ctrl_data(self) -> object:
        """
        Method to get all data for CTRL.
        """
        return self.manipulate(f"CTRL:{self.ctrl_dev}:DATA?")

    def test_bias(self) -> object:
        """
        Method to get status bias dev.
        """
        return self.manipulate(f"GEN:{self.bias_dev}:STAT?")

    def test_ctrl(self) -> object:
        """
        Method to get status ctrl dev.
        """
        return self.manipulate(f"GEN:{self.ctrl_dev}:STAT?")

    def test(self) -> bool:
        """
        Method to test full block.
        """
        bias = self.test_bias()
        logger.info(f"[Block.test] Bias test `{bias}`")
        ctrl = self.test_ctrl()
        logger.info(f"[Block.test] CTRL test `{ctrl}`")
        return bias == "OK" and ctrl == "OK"

    def set_ctrl_current(self, curr: float) -> object:
        """Set ctrl current on the device.

        Args:
            curr: Method argument.
        """
        return self.manipulate(f"CTRL:{self.ctrl_dev}:CURR {curr}")

    def get_ctrl_current(self) -> Union[float, None]:
        """Read current ctrl current from the device."""
        for attempt in range(1, 6):
            try:
                return float(self.manipulate(f"CTRL:{self.ctrl_dev}:CURR?"))
            except ValueError as e:
                logger.debug(f"Exception[get_ctrl_current] {e}; attempt {attempt}")
                continue
        return None

    def get_bias_current(self) -> Union[float, None]:
        """Read current bias current from the device."""
        for attempt in range(1, 6):
            try:
                return float(self.manipulate(f"BIAS:{self.bias_dev}:CURR?")) + self.offset_current
            except ValueError as e:
                logger.debug(f"[Block.get_bias_current][Exception] {e}, attempt {attempt}")
                continue
        return None

    def get_bias_voltage(self) -> Union[float, None]:
        """Read current bias voltage from the device."""
        for attempt in range(1, 6):
            try:
                return float(self.manipulate(f"BIAS:{self.bias_dev}:VOLT?")) + self.offset_voltage
            except ValueError as e:
                logger.debug(f"[Block.get_bias_voltage] Exception {e}; attempt {attempt}")
                continue
        return None

    def set_bias_voltage(self, volt: float) -> None:
        """Set bias voltage on the device.

        Args:
            volt: Method argument.
        """
        for attempt in range(1, 6):
            status = self.manipulate(f"BIAS:{self.bias_dev}:VOLT {volt - self.offset_voltage}")
            if status == "OK":
                logger.debug(
                    f"[Block.set_bias_voltage] Success set volt {volt}; status {status}; attempt {attempt}"
                )
                return
            logger.warning(
                f"[Block.set_bias_voltage] unable to set volt {volt}; received {status}; attempt {attempt}"
            )
            continue
        return

    def get_resistance(self) -> float:
        """
        Getting the equivalent resistance used for current measurement in a 5-point bias circuit [Ohm]
        :return:
        """
        return float(self.manipulate(f"BIAS:{self.bias_dev}:CMRE?"))

    def set_bias_voltage_iterative(
        self, desired_voltage: object, tolerance: object = 0.001, max_iterations: object = 500
    ) -> Optional[float]:
        """Set bias voltage iterative on the device.

        Args:
            desired_voltage: Method argument.
            tolerance: Method argument.
            max_iterations: Method argument.
        """
        voltage_to_set = desired_voltage
        iteration = 0

        real_voltage = self.get_bias_voltage()
        logger.info(f"Real voltage {real_voltage * 1e3:.3f}")

        if abs(real_voltage - desired_voltage) <= tolerance * abs(desired_voltage):
            logger.info(
                f"Желаемое напряжение {desired_voltage * 1e3:.3f} достигнуто с точностью {tolerance * 100:.2f}%. за {iteration} итераций"
            )
            return real_voltage

        while iteration < max_iterations:
            self.set_bias_voltage(voltage_to_set)
            time.sleep(1)
            real_voltage = self.get_bias_voltage()
            logger.info(f"Real voltage {real_voltage * 1e3:.3f}")

            if abs(real_voltage - desired_voltage) <= tolerance * abs(desired_voltage):
                logger.info(
                    f"Желаемое напряжение {desired_voltage * 1e3:.3f} достигнуто с точностью {tolerance * 100:.2f}%. за {iteration} итераций"
                )
                return real_voltage

            voltage_to_set += desired_voltage - real_voltage
            logger.info(f"Voltage to set {voltage_to_set * 1e3:.3f}")
            iteration += 1

        logger.error(
            f"Не удалось достичь желаемого напряжения {desired_voltage * 1e3:.3f} за {max_iterations} итераций."
        )
        return None

    def __del__(self) -> None:
        """Release underlying resources before object destruction."""
        self.disconnect()
        logger.info(f"[Block.__del__] Instance {self} deleted")


if __name__ == "__main__":
    block = SisBlock(SisBlock.DEFAULT_HOST, SisBlock.DEFAULT_PORT)
    block.connect()
    print(block.set_bias_short_status(0))
    print(block.get_bias_data())
    print(block.set_bias_short_status(1))

    print(block.set_ctrl_short_status(0))
    print(block.get_ctrl_data())
    print(block.set_ctrl_short_status(1))
    print(block.test_bias())
    block.disconnect()
