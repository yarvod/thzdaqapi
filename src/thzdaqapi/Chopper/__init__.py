import logging
from typing import Union

from thzdaqapi.Chopper.chopper_ethernet import ChopperEthernet
from thzdaqapi.Chopper.chopper_sync import Chopper
from thzdaqapi.settings import SERIAL_USB, WAVESHARE_ETHERNET

logger = logging.getLogger(__name__)

ChopperAdapter = Union[ChopperEthernet, Chopper]


class ChopperManager:
    """Factory/cache for switching between serial and ethernet chopper adapters."""

    adapters_classes = {
        WAVESHARE_ETHERNET: ChopperEthernet,
        SERIAL_USB: Chopper,
    }
    adapters: dict[str, ChopperAdapter] = {}
    adapter = WAVESHARE_ETHERNET

    def init_adapter(
        self, adapter: str = WAVESHARE_ETHERNET, *args: object, **kwargs: object
    ) -> ChopperAdapter:
        """Create and cache adapter instance.

        Args:
            adapter: Adapter key (`WAVESHARE_ETHERNET` or `SERIAL_USB`).
            *args: Positional args passed to selected adapter class.
            **kwargs: Keyword args passed to selected adapter class.
        """
        self.set_adapter(adapter)
        adapter_class = self.adapters_classes[self.adapter]
        instance = adapter_class(*args, **kwargs)
        self.adapters[self.adapter] = instance
        return instance

    def set_adapter(self, adapter: str) -> None:
        """Select active adapter for `chopper` property calls."""
        if adapter not in self.adapters_classes:
            raise ValueError(f"Unsupported chopper adapter: {adapter}")
        self.adapter = adapter

    @property
    def chopper(self) -> ChopperAdapter:
        """Return connected instance of the active adapter."""
        if not self.adapters.get(self.adapter):
            logger.warning(
                f"[{self.__class__.__name__}.chopper] adapter instance not found, creating default..."
            )
            self.init_adapter(adapter=self.adapter)

        active_adapter = self.adapters[self.adapter]
        if not active_adapter.client.connected:
            active_adapter.connect()
        return active_adapter


chopper_manager = ChopperManager()
