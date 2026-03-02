# Chopper (Serial/ETH Modbus)

Синхронное управление чоппером по Modbus RTU/Modbus TCP.

## Классы

- `thzdaqapi.Chopper.chopper_sync.Chopper` — serial RTU.
- `thzdaqapi.Chopper.chopper_ethernet.ChopperEthernet` — ethernet/TCP.
- `thzdaqapi.Chopper.ChopperManager` — менеджер и кэш адаптеров.

## `Chopper` (serial)

```python
__init__(
    self,
    host: str = None,
    port: str | int = "COM16",
    baudrate: int = 9600,
    slave_address: int = 1,
    *args: object,
    **kwargs: object,
) -> None
```

Ключевые методы:
- `connect() -> bool`
- `close() -> None`
- `set_frequency(frequency: float = 1) -> None`
- `path0(...)`, `path0_slow(...)`, `path1()`, `path2()`
- `set_origin()`, `align()`, `go_to_pos(pulse: int)`

## `ChopperEthernet` (TCP)

```python
__init__(
    self,
    host: str = "169.254.54.24",
    port: int = 1111,
    baudrate: int = 9600,
    slave_address: int = 1,
) -> None
```

Дополнительно к методам `Chopper`:
- `read_di23()`
- `align_to_hot()`
- `align_to_cold()`

## Что такое `ChopperManager`

`ChopperManager` нужен, чтобы:
- переключать транспорт (`WAVESHARE_ETHERNET` / `SERIAL_USB`) в одном месте,
- кэшировать созданные экземпляры адаптеров,
- отдавать уже подключённый объект через свойство `chopper`.

То есть менеджер снимает ручное управление “создал объект -> проверил connect -> переиспользовал”.

### Основные методы менеджера

```python
init_adapter(adapter: str = WAVESHARE_ETHERNET, *args, **kwargs) -> ChopperEthernet | Chopper
set_adapter(adapter: str) -> None
chopper -> ChopperEthernet | Chopper
```

### Как пользоваться менеджером

#### Вариант 1: ethernet

```python
from thzdaqapi.Chopper import chopper_manager
from thzdaqapi.settings import WAVESHARE_ETHERNET

chopper_manager.init_adapter(
    adapter=WAVESHARE_ETHERNET,
    host="169.254.54.24",
    port=1111,
    slave_address=1,
)

ch = chopper_manager.chopper  # уже подключится при необходимости
ch.align_to_hot()
ch.path0(90)
```

#### Вариант 2: serial

```python
from thzdaqapi.Chopper import chopper_manager
from thzdaqapi.settings import SERIAL_USB

chopper_manager.init_adapter(
    adapter=SERIAL_USB,
    port="COM16",
    baudrate=9600,
    slave_address=1,
)

ch = chopper_manager.chopper
ch.set_frequency(7.0)
ch.path1()
ch.path2()
ch.close()
```

#### Переключение между адаптерами

```python
from thzdaqapi.Chopper import chopper_manager
from thzdaqapi.settings import WAVESHARE_ETHERNET, SERIAL_USB

chopper_manager.set_adapter(WAVESHARE_ETHERNET)
eth = chopper_manager.chopper

chopper_manager.set_adapter(SERIAL_USB)
ser = chopper_manager.chopper
```

Менеджер хранит оба экземпляра в кэше и не пересоздаёт их без необходимости.

## Рекомендации по безопасной эксплуатации

- Перед `path1/path2` задавайте рабочую частоту `set_frequency`.
- После аварийной остановки выполняйте `align()` или `set_origin()`.
- Для ethernet датчиков состояния используйте `read_di23()` для валидации позиции.
