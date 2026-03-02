# Pfeiffer Vacuum (HiCube + TC110)

Низкоуровневое управление вакуумными устройствами Pfeiffer.

## Требования и подготовка

- Проверьте сетевую/serial доступность прибора до вызова методов.
- Для GPIB-приборов настройте Prologix и корректный `gpib` адрес.
- Для serial устройств убедитесь, что порт свободен и права доступа достаточны.
- Для методов с побочными эффектами сначала запускайте на безопасных значениях.

## Класс `HiCube`

Импорт: `from thzdaqapi.Pfeiffer.hicube80 import HiCube`

### Инициализация

```python
__init__(self, port: str = 'COM20', baudrate: int = 9600, *args: object, **kwargs: object) -> None
```

Параметры `__init__`:

- `port` (`str`), default: `'COM20'`. TCP порт прибора/адаптера или COM-порт (в зависимости от класса).
- `baudrate` (`int`), default: `9600`. Скорость последовательного порта (бит/с).

### Методы

| Метод | Что делает |
|---|---|
| `init_client(self) -> None` | Служебная операция класса устройства. |
| `connect(self) -> bool` | Управляет жизненным циклом соединения с прибором. |
| `close(self) -> None` | Управляет жизненным циклом соединения с прибором. |
| `parse_data(self, msg: str) -> Union[None, Dict]` | Служебная операция класса устройства. |
| `read_data(self) -> Union[Dict, None]` | Считывает данные `data` через интерфейс прибора. |
| `get_query_telegram(self, reg: int, slv: int) -> str` | Читает текущее значение параметра `query_telegram` с прибора. |
| `get_parameter(self, param: Union[str, int]) -> Dict` | Читает текущее значение параметра `parameter` с прибора. |
| `get_control_telegram(self, reg: str, data: Any, slv: str) -> Union[str, None]` | Читает текущее значение параметра `control_telegram` с прибора. |
| `get_data(self, reg: int, slv: int) -> object` | Читает текущее значение параметра `data` с прибора. |

## Класс `TC110`

Импорт: `from thzdaqapi.Pfeiffer.tc110 import TC110`

### Инициализация

```python
__init__(self, device_id: object = 1, port: object = None, autoconnect: object = True) -> None
```

Параметры `__init__`:

- `device_id` (`object`), default: `1`. Параметр инициализации устройства.
- `port` (`object`), default: `None`. TCP порт прибора/адаптера или COM-порт (в зависимости от класса).
- `autoconnect` (`object`), default: `True`. Параметр инициализации устройства.

### Методы

| Метод | Что делает |
|---|---|
| `connect(self, device_id: object = 1, port: object = None) -> None` | Управляет жизненным циклом соединения с прибором. |
| `receive_message(self) -> object` | Служебная операция класса устройства. |
| `send_message(self, command: object, device_id: object = None, query_only: object = True, payload: object = '=?') -> object` | Служебная операция класса устройства. |
| `cast(payload: object, command: object) -> object` | Служебная операция класса устройства. |
| `get_fromkey(self, command_key: object, device_id: object = None) -> object` | Читает текущее значение параметра `fromkey` с прибора. |
| `get_pressure(self, device_id: object = None) -> object` | Читает текущее значение параметра `pressure` с прибора. |
| `get_speed(self, device_id: object = None) -> object` | Читает текущее значение параметра `speed` с прибора. |
| `get_power(self, device_id: object = None) -> object` | Читает текущее значение параметра `power` с прибора. |
| `get_current(self, device_id: object = None) -> object` | Читает текущее значение параметра `current` с прибора. |
| `start(self, device_id: object = None) -> object` | Служебная операция класса устройства. |
| `stop(self, device_id: object = None) -> object` | Служебная операция класса устройства. |
| `toggle(self, device_id: object = None) -> object` | Служебная операция класса устройства. |
| `get_running(self, device_id: object = None) -> object` | Читает текущее значение параметра `running` с прибора. |
| `get_status(self, device_id: object = None) -> object` | Читает текущее значение параметра `status` с прибора. |
| `run_timed(self, seconds: object) -> None` | Служебная операция класса устройства. |
| `close(self) -> None` | Управляет жизненным циклом соединения с прибором. |

## Практический сценарий эксплуатации

1. Создайте экземпляр класса с корректными параметрами соединения.
2. Вызовите `test()`/`idn()` для валидации канала связи.
3. Выполняйте `set_*` команды от безопасных значений к рабочим.
4. Для длительных измерений добавляйте retry и логирование ответов.
5. После завершения освобождайте ресурс (`disconnect()`/`close()`).

## Примеры

```python
from thzdaqapi.Pfeiffer.tc110 import TC110

pump = TC110(port="COM20", autoconnect=True)
print(pump.get_pressure())
print(pump.get_speed())
```

```python
from thzdaqapi.Pfeiffer.hicube80 import HiCube

hicube = HiCube(port="COM20")
if hicube.connect():
    print(hicube.get_data(reg=346, slv=1))
```

## Ошибки и диагностика

- Если прибор не отвечает: проверьте IP/порт, кабель, firewall и таймауты.
- Если команда возвращает неожиданный формат: проверьте модель/прошивку прибора.
- Для нестабильной сети используйте повторные попытки и журналирование сырых ответов.
