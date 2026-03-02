# Rohde & Schwarz (VNA / Spectrum / HMP2030 / NRX)

Набор драйверов для VNA, анализатора спектра, БП и измерителя мощности R&S.

## Требования и подготовка

- Проверьте сетевую/serial доступность прибора до вызова методов.
- Для GPIB-приборов настройте Prologix и корректный `gpib` адрес.
- Для serial устройств убедитесь, что порт свободен и права доступа достаточны.
- Для методов с побочными эффектами сначала запускайте на безопасных значениях.

## Класс `VNABlock`

Импорт: `from thzdaqapi.RohdeSchwarz.vna import VNABlock`

### Инициализация

```python
__init__(self, host: str = '169.254.106.189', gpib: int = None, adapter: str = SOCKET, port: int = 5025, *args: object, **kwargs: object) -> None
```

Параметры `__init__`:

- `host` (`str`), default: `'169.254.106.189'`. IP-адрес или hostname прибора.
- `gpib` (`int`), default: `None`. GPIB адрес прибора (если используется Prologix/GPIB).
- `adapter` (`str`), default: `SOCKET`. Тип транспорта из `thzdaqapi.settings` (`SOCKET`, `SOCKET_SINGLE`, `PROLOGIX_ETHERNET`, `HTTP`, `SERIAL`).
- `port` (`int`), default: `5025`. TCP порт прибора/адаптера или COM-порт (в зависимости от класса).

### Методы

| Метод | Что делает |
|---|---|
| `idn(self) -> str` | Запрашивает идентификационную строку прибора (`*IDN?`). |
| `test(self) -> bool` | Выполняет быстрый тест доступности/связи с прибором. |
| `set_sweep(self, points: int = VNA_DEFAULT_POINTS) -> None` | Устанавливает значение параметра `sweep` на приборе. |
| `get_sweep(self) -> int` | Читает текущее значение параметра `sweep` с прибора. |
| `set_average_status(self, value: bool, channel: int = 1) -> None` | Устанавливает значение параметра `average_status` на приборе. |
| `set_average_count(self, value: int, channel: int = 1) -> None` | Устанавливает значение параметра `average_count` на приборе. |
| `set_channel_format(self, form: str = VNA_DEFAULT_CHANNEL_FORMAT) -> None` | Устанавливает значение параметра `channel_format` на приборе. |
| `get_channel_format(self) -> object` | Читает текущее значение параметра `channel_format` с прибора. |
| `set_power(self, power: float = VNA_DEFAULT_POWER) -> None` | Устанавливает значение параметра `power` на приборе. |
| `get_power(self) -> object` | Читает текущее значение параметра `power` с прибора. |
| `get_start_frequency(self) -> float` | Читает текущее значение параметра `start_frequency` с прибора. |
| `get_stop_frequency(self) -> float` | Читает текущее значение параметра `stop_frequency` с прибора. |
| `set_start_frequency(self, freq: float) -> None` | Устанавливает значение параметра `start_frequency` на приборе. |
| `set_stop_frequency(self, freq: float) -> None` | Устанавливает значение параметра `stop_frequency` на приборе. |
| `set_parameter(self, parameter: str = 'S11', trace: str = 'Trc1', channel: int = 1) -> None` | Устанавливает значение параметра `parameter` на приборе. |
| `get_parameter_catalog(self, channel: int = 1) -> Dict[str, str]` | Читает текущее значение параметра `parameter_catalog` с прибора. |
| `get_data(self) -> Dict` | Читает текущее значение параметра `data` с прибора. |

## Класс `SpectrumBlock`

Импорт: `from thzdaqapi.RohdeSchwarz.spectrum_fsek30 import SpectrumBlock`

### Инициализация

```python
__init__(self, host: str, gpib: int = None, adapter: str = settings.PROLOGIX_ETHERNET, *args: object, **kwargs: object) -> None
```

Параметры `__init__`:

- `host` (`str`), default: `обязательный`. IP-адрес или hostname прибора.
- `gpib` (`int`), default: `None`. GPIB адрес прибора (если используется Prologix/GPIB).
- `adapter` (`str`), default: `settings.PROLOGIX_ETHERNET`. Тип транспорта из `thzdaqapi.settings` (`SOCKET`, `SOCKET_SINGLE`, `PROLOGIX_ETHERNET`, `HTTP`, `SERIAL`).

### Методы

| Метод | Что делает |
|---|---|
| `idn(self) -> str` | Запрашивает идентификационную строку прибора (`*IDN?`). |
| `reset(self) -> None` | Сбрасывает прибор в базовое состояние. |
| `test(self) -> bool` | Выполняет быстрый тест доступности/связи с прибором. |
| `tst(self) -> object` | Выполняет быстрый тест доступности/связи с прибором. |
| `peak_search(self) -> None` | Служебная операция класса устройства. |
| `get_peak_freq(self) -> float` | Читает текущее значение параметра `peak_freq` с прибора. |
| `get_peak_power(self) -> float` | Читает текущее значение параметра `peak_power` с прибора. |
| `get_data(self, trace: str = 'TRACE1') -> object` | Читает текущее значение параметра `data` с прибора. |
| `get_trace_data(self, trace: str = 'TRACE1', start: float = None, stop: float = None) -> Tuple[List[float], List[float]]` | Читает текущее значение параметра `trace_data` с прибора. |
| `set_video_bw(self, value: float) -> None` | Устанавливает значение параметра `video_bw` на приборе. |
| `set_resolution_bw(self, value: float) -> None` | Устанавливает значение параметра `resolution_bw` на приборе. |
| `set_video_bw_auto(self, value: bool) -> object` | Устанавливает значение параметра `video_bw_auto` на приборе. |
| `set_start_frequency(self, value: float) -> None` | Устанавливает значение параметра `start_frequency` на приборе. |
| `get_start_frequency(self) -> float` | Читает текущее значение параметра `start_frequency` с прибора. |
| `set_stop_frequency(self, value: float) -> None` | Устанавливает значение параметра `stop_frequency` на приборе. |
| `get_stop_frequency(self) -> float` | Читает текущее значение параметра `stop_frequency` с прибора. |
| `set_center_frequency(self, value: float) -> None` | Устанавливает значение параметра `center_frequency` на приборе. |
| `get_center_frequency(self) -> float` | Читает текущее значение параметра `center_frequency` с прибора. |
| `set_span_frequency(self, value: float) -> None` | Устанавливает значение параметра `span_frequency` на приборе. |
| `get_span_frequency(self) -> float` | Читает текущее значение параметра `span_frequency` с прибора. |
| `get_average_mode(self) -> object` | Читает текущее значение параметра `average_mode` с прибора. |
| `set_average_mode(self, value: Literal['LIN', 'LOG', 'POW']) -> None` | Устанавливает значение параметра `average_mode` на приборе. |
| `set_single_sweep_mode(self) -> None` | Устанавливает значение параметра `single_sweep_mode` на приборе. |
| `set_continuous_sweep_mode(self) -> None` | Устанавливает значение параметра `continuous_sweep_mode` на приборе. |
| `get_sweep_mode(self) -> str` | Читает текущее значение параметра `sweep_mode` с прибора. |
| `trigger(self) -> None` | Служебная операция класса устройства. |

## Класс `PowerSupplyHMP2030`

Импорт: `from thzdaqapi.RohdeSchwarz.power_supply import PowerSupplyHMP2030`

### Инициализация

```python
__init__(self, host: str = '169.254.0.30', gpib: int = None, adapter: str = settings.SOCKET_SINGLE, *args: object, **kwargs: object) -> None
```

Параметры `__init__`:

- `host` (`str`), default: `'169.254.0.30'`. IP-адрес или hostname прибора.
- `gpib` (`int`), default: `None`. GPIB адрес прибора (если используется Prologix/GPIB).
- `adapter` (`str`), default: `settings.SOCKET_SINGLE`. Тип транспорта из `thzdaqapi.settings` (`SOCKET`, `SOCKET_SINGLE`, `PROLOGIX_ETHERNET`, `HTTP`, `SERIAL`).

### Методы

| Метод | Что делает |
|---|---|
| `idn(self) -> object` | Запрашивает идентификационную строку прибора (`*IDN?`). |
| `reset(self) -> None` | Сбрасывает прибор в базовое состояние. |
| `test(self) -> bool` | Выполняет быстрый тест доступности/связи с прибором. |
| `set_channel(self, channel: HMP2030_CHANNEL_TYPES) -> None` | Устанавливает значение параметра `channel` на приборе. |
| `get_channel(self) -> int` | Читает текущее значение параметра `channel` с прибора. |
| `set_output_state(self, channel: HMP2030_CHANNEL_TYPES, value: bool) -> None` | Устанавливает значение параметра `output_state` на приборе. |
| `set_output_states(self, value: bool) -> None` | Устанавливает значение параметра `output_states` на приборе. |
| `set_global_output_state(self, value: bool) -> None` | Устанавливает значение параметра `global_output_state` на приборе. |
| `select_channels(self, value: bool) -> None` | Служебная операция класса устройства. |
| `get_output_state(self, channel: HMP2030_CHANNEL_TYPES) -> bool` | Читает текущее значение параметра `output_state` с прибора. |
| `get_voltage(self, channel: HMP2030_CHANNEL_TYPES) -> float` | Читает текущее значение параметра `voltage` с прибора. |
| `get_current(self, channel: HMP2030_CHANNEL_TYPES) -> float` | Читает текущее значение параметра `current` с прибора. |
| `get_voltage_current(self, channel: HMP2030_CHANNEL_TYPES) -> tuple` | Читает текущее значение параметра `voltage_current` с прибора. |
| `get_source_voltage(self, channel: HMP2030_CHANNEL_TYPES) -> float` | Читает текущее значение параметра `source_voltage` с прибора. |
| `get_source_current(self, channel: HMP2030_CHANNEL_TYPES) -> float` | Читает текущее значение параметра `source_current` с прибора. |
| `get_source_voltage_current(self, channel: HMP2030_CHANNEL_TYPES) -> tuple` | Читает текущее значение параметра `source_voltage_current` с прибора. |
| `measure_all(self, channel: HMP2030_CHANNEL_TYPES) -> tuple` | Выполняет измерение `all` и возвращает результат. |

## Класс `NRXPowerMeter`

Импорт: `from thzdaqapi.RohdeSchwarz.power_meter_nrx import NRXPowerMeter`

### Инициализация

```python
__init__(self, host: str = '169.254.2.20', gpib: int = None, adapter: str = SOCKET, port: int = 5025, aperture_time: float = 50, *args: object, **kwargs: object) -> None
```

Параметры `__init__`:

- `host` (`str`), default: `'169.254.2.20'`. IP-адрес или hostname прибора.
- `gpib` (`int`), default: `None`. GPIB адрес прибора (если используется Prologix/GPIB).
- `adapter` (`str`), default: `SOCKET`. Тип транспорта из `thzdaqapi.settings` (`SOCKET`, `SOCKET_SINGLE`, `PROLOGIX_ETHERNET`, `HTTP`, `SERIAL`).
- `port` (`int`), default: `5025`. TCP порт прибора/адаптера или COM-порт (в зависимости от класса).
- `aperture_time` (`float`), default: `50`. Параметр инициализации устройства.

### Методы

| Метод | Что делает |
|---|---|
| `reset(self) -> None` | Сбрасывает прибор в базовое состояние. |
| `configure(self) -> None` | Применяет стартовую конфигурацию прибора. |
| `idn(self) -> object` | Запрашивает идентификационную строку прибора (`*IDN?`). |
| `test(self) -> object` | Выполняет быстрый тест доступности/связи с прибором. |
| `get_power(self) -> float` | Читает текущее значение параметра `power` с прибора. |
| `get_conf(self) -> object` | Читает текущее значение параметра `conf` с прибора. |
| `fetch(self) -> float` | Запрашивает последнее измерение из прибора. |
| `set_lower_limit(self, limit: float) -> None` | Устанавливает значение параметра `lower_limit` на приборе. |
| `set_upper_limit(self, limit: float) -> None` | Устанавливает значение параметра `upper_limit` на приборе. |
| `set_filter_state(self, value: int = 0) -> None` | Устанавливает значение параметра `filter_state` на приборе. |
| `set_filter_time(self, time: float = 0.05) -> None` | Устанавливает значение параметра `filter_time` на приборе. |
| `set_aperture_time(self, time: float = 50) -> None` | Устанавливает значение параметра `aperture_time` на приборе. |
| `set_power_units(self, value: object = Literal['DBM', 'DBUV', 'W']) -> None` | Устанавливает значение параметра `power_units` на приборе. |
| `get_power_units(self) -> object` | Читает текущее значение параметра `power_units` с прибора. |

## Практический сценарий эксплуатации

1. Создайте экземпляр класса с корректными параметрами соединения.
2. Вызовите `test()`/`idn()` для валидации канала связи.
3. Выполняйте `set_*` команды от безопасных значений к рабочим.
4. Для длительных измерений добавляйте retry и логирование ответов.
5. После завершения освобождайте ресурс (`disconnect()`/`close()`).

## Примеры

```python
from thzdaqapi.RohdeSchwarz.vna import VNABlock

vna = VNABlock(host="169.254.106.189", port=5025)
vna.set_sweep(801)
vna.set_start_frequency(2e9)
vna.set_stop_frequency(12e9)
data = vna.get_data()
print(data.keys())
```

## Ошибки и диагностика

- Если прибор не отвечает: проверьте IP/порт, кабель, firewall и таймауты.
- Если команда возвращает неожиданный формат: проверьте модель/прошивку прибора.
- Для нестабильной сети используйте повторные попытки и журналирование сырых ответов.
