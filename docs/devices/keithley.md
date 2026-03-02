# Keithley (Power Supply + Multimeter)

Управление Keithley источником и мультиметром по GPIB/Prologix.

## Требования и подготовка

- Проверьте сетевую/serial доступность прибора до вызова методов.
- Для GPIB-приборов настройте Prologix и корректный `gpib` адрес.
- Для serial устройств убедитесь, что порт свободен и права доступа достаточны.
- Для методов с побочными эффектами сначала запускайте на безопасных значениях.

## Класс `PowerSupply`

Импорт: `from thzdaqapi.Keithley.power_supply import PowerSupply`

### Инициализация

```python
__init__(self, host: str = '169.254.156.103', gpib: int = 22, adapter: str = settings.PROLOGIX_ETHERNET, *args: object, **kwargs: object) -> None
```

Параметры `__init__`:

- `host` (`str`), default: `'169.254.156.103'`. IP-адрес или hostname прибора.
- `gpib` (`int`), default: `22`. GPIB адрес прибора (если используется Prologix/GPIB).
- `adapter` (`str`), default: `settings.PROLOGIX_ETHERNET`. Тип транспорта из `thzdaqapi.settings` (`SOCKET`, `SOCKET_SINGLE`, `PROLOGIX_ETHERNET`, `HTTP`, `SERIAL`).

### Методы

| Метод | Что делает |
|---|---|
| `idn(self) -> object` | Запрашивает идентификационную строку прибора (`*IDN?`). |
| `reset(self) -> None` | Сбрасывает прибор в базовое состояние. |
| `test(self) -> bool` | Выполняет быстрый тест доступности/связи с прибором. |
| `set_output_state(self, value: int) -> None` | Устанавливает значение параметра `output_state` на приборе. |
| `get_output_state(self) -> object` | Читает текущее значение параметра `output_state` с прибора. |
| `get_current(self) -> float` | Читает текущее значение параметра `current` с прибора. |
| `get_sour_current(self) -> float` | Читает текущее значение параметра `sour_current` с прибора. |
| `get_voltage(self) -> float` | Читает текущее значение параметра `voltage` с прибора. |
| `get_sour_voltage(self) -> float` | Читает текущее значение параметра `sour_voltage` с прибора. |
| `set_current(self, current: float) -> None` | Устанавливает значение параметра `current` на приборе. |
| `set_voltage(self, voltage: float) -> None` | Устанавливает значение параметра `voltage` на приборе. |

## Класс `Multimeter`

Импорт: `from thzdaqapi.Keithley.multimeter import Multimeter`

### Инициализация

```python
__init__(self, host: str = '169.254.156.103', gpib: int = 26, adapter: str = settings.PROLOGIX_ETHERNET, *args: object, **kwargs: object) -> None
```

Параметры `__init__`:

- `host` (`str`), default: `'169.254.156.103'`. IP-адрес или hostname прибора.
- `gpib` (`int`), default: `26`. GPIB адрес прибора (если используется Prologix/GPIB).
- `adapter` (`str`), default: `settings.PROLOGIX_ETHERNET`. Тип транспорта из `thzdaqapi.settings` (`SOCKET`, `SOCKET_SINGLE`, `PROLOGIX_ETHERNET`, `HTTP`, `SERIAL`).

### Методы

| Метод | Что делает |
|---|---|
| `idn(self) -> object` | Запрашивает идентификационную строку прибора (`*IDN?`). |
| `tst(self) -> object` | Выполняет быстрый тест доступности/связи с прибором. |
| `test(self) -> bool` | Выполняет быстрый тест доступности/связи с прибором. |
| `set_range(self, value: Literal['R0', 'R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7']) -> None` | Устанавливает значение параметра `range` на приборе. |
| `set_function(self, value: Literal['F0', 'F1', 'F2', 'F3', 'F4', 'F5', 'F6']) -> None` | Устанавливает значение параметра `function` на приборе. |
| `get_voltage(self) -> float` | Читает текущее значение параметра `voltage` с прибора. |

## Практический сценарий эксплуатации

1. Создайте экземпляр класса с корректными параметрами соединения.
2. Вызовите `test()`/`idn()` для валидации канала связи.
3. Выполняйте `set_*` команды от безопасных значений к рабочим.
4. Для длительных измерений добавляйте retry и логирование ответов.
5. После завершения освобождайте ресурс (`disconnect()`/`close()`).

## Примеры

```python
from thzdaqapi.Keithley.power_supply import PowerSupply

ps = PowerSupply(host="169.254.156.103", gpib=24)
ps.set_voltage(1.5)
ps.set_current(0.01)
ps.set_output_state(1)
print(ps.get_voltage(), ps.get_current())
```

## Ошибки и диагностика

- Если прибор не отвечает: проверьте IP/порт, кабель, firewall и таймауты.
- Если команда возвращает неожиданный формат: проверьте модель/прошивку прибора.
- Для нестабильной сети используйте повторные попытки и журналирование сырых ответов.
