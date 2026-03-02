# Scontel SIS Block

Управление bias/control каналами SIS блока и служебными short-состояниями.

## Требования и подготовка

- Проверьте сетевую/serial доступность прибора до вызова методов.
- Для GPIB-приборов настройте Prologix и корректный `gpib` адрес.
- Для serial устройств убедитесь, что порт свободен и права доступа достаточны.
- Для методов с побочными эффектами сначала запускайте на безопасных значениях.

## Класс `SisBlock`

Импорт: `from thzdaqapi.Scontel.sis_block import SisBlock`

### Инициализация

```python
__init__(self, host: str = DEFAULT_HOST, port: int = DEFAULT_PORT, adapter: str = settings.SOCKET, bias_dev: str = DEFAULT_BIAS_DEV, ctrl_dev: str = DEFAULT_CTRL_DEV, offset_voltage: float = 0, offset_current: float = 0, **kwargs: object) -> None
```

Параметры `__init__`:

- `host` (`str`), default: `DEFAULT_HOST`. IP-адрес или hostname прибора.
- `port` (`int`), default: `DEFAULT_PORT`. TCP порт прибора/адаптера или COM-порт (в зависимости от класса).
- `adapter` (`str`), default: `settings.SOCKET`. Тип транспорта из `thzdaqapi.settings` (`SOCKET`, `SOCKET_SINGLE`, `PROLOGIX_ETHERNET`, `HTTP`, `SERIAL`).
- `bias_dev` (`str`), default: `DEFAULT_BIAS_DEV`. Параметр инициализации устройства.
- `ctrl_dev` (`str`), default: `DEFAULT_CTRL_DEV`. Параметр инициализации устройства.
- `offset_voltage` (`float`), default: `0`. Параметр инициализации устройства.
- `offset_current` (`float`), default: `0`. Параметр инициализации устройства.

### Методы

| Метод | Что делает |
|---|---|
| `connect(self) -> None` | Управляет жизненным циклом соединения с прибором. |
| `disconnect(self) -> None` | Управляет жизненным циклом соединения с прибором. |
| `manipulate(self, cmd: str) -> str` | Отправляет сырую команду и возвращает ответ устройства. |
| `get_ctrl_short_status(self) -> object` | Читает текущее значение параметра `ctrl_short_status` с прибора. |
| `set_ctrl_short_status(self, status: str) -> object` | Устанавливает значение параметра `ctrl_short_status` на приборе. |
| `get_bias_short_status(self) -> object` | Читает текущее значение параметра `bias_short_status` с прибора. |
| `set_bias_short_status(self, status: str) -> object` | Устанавливает значение параметра `bias_short_status` на приборе. |
| `get_bias_data(self) -> object` | Читает текущее значение параметра `bias_data` с прибора. |
| `get_ctrl_data(self) -> object` | Читает текущее значение параметра `ctrl_data` с прибора. |
| `test_bias(self) -> object` | Служебная операция класса устройства. |
| `test_ctrl(self) -> object` | Служебная операция класса устройства. |
| `test(self) -> bool` | Выполняет быстрый тест доступности/связи с прибором. |
| `set_ctrl_current(self, curr: float) -> object` | Устанавливает значение параметра `ctrl_current` на приборе. |
| `get_ctrl_current(self) -> Union[float, None]` | Читает текущее значение параметра `ctrl_current` с прибора. |
| `get_bias_current(self) -> Union[float, None]` | Читает текущее значение параметра `bias_current` с прибора. |
| `get_bias_voltage(self) -> Union[float, None]` | Читает текущее значение параметра `bias_voltage` с прибора. |
| `set_bias_voltage(self, volt: float) -> None` | Устанавливает значение параметра `bias_voltage` на приборе. |
| `get_resistance(self) -> float` | Читает текущее значение параметра `resistance` с прибора. |
| `set_bias_voltage_iterative(self, desired_voltage: object, tolerance: object = 0.001, max_iterations: object = 500) -> Optional[float]` | Устанавливает значение параметра `bias_voltage_iterative` на приборе. |

## Функция `run_stream`

Импорт: `from thzdaqapi.Scontel.sis_block_stream import run_stream`

```python
run_stream(hostname: str = host, host_port: int = port, iterations: int = 1000) -> int
```

Параметры:

- `hostname` (`str`), default: `host`. Hostname/IP поточного сокет-сервера.
- `host_port` (`int`), default: `port`. Порт поточного сокет-сервера.
- `iterations` (`int`), default: `1000`. Количество циклов опроса.

Возвращает:

- `int`. Количество ошибок/результат выполнения поточного опроса.

## Практический сценарий эксплуатации

1. Создайте экземпляр класса с корректными параметрами соединения.
2. Вызовите `test()`/`idn()` для валидации канала связи.
3. Выполняйте `set_*` команды от безопасных значений к рабочим.
4. Для длительных измерений добавляйте retry и логирование ответов.
5. После завершения освобождайте ресурс (`disconnect()`/`close()`).

## Примеры

```python
from thzdaqapi.Scontel.sis_block import SisBlock

block = SisBlock(host="169.254.190.83", port=9876)
if block.test():
    block.set_bias_voltage(0.004)
    print(block.get_bias_voltage(), block.get_bias_current())
    block.set_ctrl_current(5.0)
    print(block.get_ctrl_current())
block.disconnect()
```

## Ошибки и диагностика

- Если прибор не отвечает: проверьте IP/порт, кабель, firewall и таймауты.
- Если команда возвращает неожиданный формат: проверьте модель/прошивку прибора.
- Для нестабильной сети используйте повторные попытки и журналирование сырых ответов.
