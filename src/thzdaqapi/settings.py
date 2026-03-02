import os

from dotenv import load_dotenv

load_dotenv()

SOCKET = "SOCKET"
SOCKET_SINGLE = "SOCKET SINGLE"
PROLOGIX_ETHERNET = "PROLOGIX ETHERNET"
PROLOGIX_USB = "PROLOGIX USB"
HTTP = "HTTP"
SERIAL = "SERIAL"

ADAPTERS = {
    SOCKET: "thzdaqapi.adapters.socket_adapter.SocketAdapter",
    SOCKET_SINGLE: "thzdaqapi.adapters.socket_single_adapter.SocketSingleAdapter",
    PROLOGIX_ETHERNET: "thzdaqapi.adapters.prologix.Prologix",
    PROLOGIX_USB: "thzdaqapi.adapters.prologix_usb.PrologixUsb",
    HTTP: "thzdaqapi.adapters.http_adapter.HttpAdapter",
    SERIAL: "thzdaqapi.adapters.serial_adapter.SerialAdapter",
}


WAVESHARE_ETHERNET = "WaveShare Ethernet"
SERIAL_USB = "Serial Usb"


TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHANNEL_ID = os.getenv("TELEGRAM_CHANNEL_ID")


class GridPlotTypes:
    IV_CURVE = 0
    PV_CURVE = 1

    CHOICES = [
        "I-V curve",
        "P-V curve",
    ]


NOT_INITIALIZED = "Doesn't initialized yet!"
