from thzdaqapi.adapters.socket_adapter import SocketAdapter
from thzdaqapi.utils.classes import SocketMeta


class SocketSingleAdapter(SocketAdapter, metaclass=SocketMeta):
    __metaclass__ = SocketMeta
