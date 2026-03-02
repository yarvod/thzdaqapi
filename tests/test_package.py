import importlib

import thzdaqapi
from thzdaqapi.settings import ADAPTERS
from thzdaqapi.store.state import state
from thzdaqapi.utils.functions import import_class


def test_package_import_has_version() -> None:
    assert hasattr(thzdaqapi, "__version__")


def test_adapter_mapping_points_to_package() -> None:
    assert ADAPTERS
    assert all(path.startswith("thzdaqapi.") for path in ADAPTERS.values())


def test_import_class_from_settings_mapping() -> None:
    klass = import_class(ADAPTERS["SOCKET"])
    module = importlib.import_module("thzdaqapi.adapters.socket_adapter")
    assert klass is module.SocketAdapter


def test_state_defaults_exist() -> None:
    assert isinstance(state.VNA_POINTS, int)
    assert isinstance(state.NI_PREFIX, str)
