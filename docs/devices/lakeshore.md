# LakeShore Temperature Controller

Работа с температурным контроллером LakeShore по SCPI.

## Требования и подготовка

- Проверьте сетевую/serial доступность прибора до вызова методов.
- Для GPIB-приборов настройте Prologix и корректный `gpib` адрес.
- Для serial устройств убедитесь, что порт свободен и права доступа достаточны.
- Для методов с побочными эффектами сначала запускайте на безопасных значениях.

## Класс `TemperatureController`

Импорт: `from thzdaqapi.LakeShore.temperature_controller import TemperatureController`

### Инициализация

```python
__init__(self, host: str = '169.254.0.56', gpib: int = None, adapter: str = SOCKET, delay: object = 0, *args: object, **kwargs: object) -> None
```

Параметры `__init__`:

- `host` (`str`), default: `'169.254.0.56'`. IP-адрес или hostname прибора.
- `gpib` (`int`), default: `None`. GPIB адрес прибора (если используется Prologix/GPIB).
- `adapter` (`str`), default: `SOCKET`. Тип транспорта из `thzdaqapi.settings` (`SOCKET`, `SOCKET_SINGLE`, `PROLOGIX_ETHERNET`, `HTTP`, `SERIAL`).
- `delay` (`object`), default: `0`. Пауза между командами чтения/записи.

### Методы

| Метод | Что делает |
|---|---|
| `idn(self) -> str` | Запрашивает идентификационную строку прибора (`*IDN?`). |
| `test(self) -> bool` | Выполняет быстрый тест доступности/связи с прибором. |
| `get_mode(self) -> str` | Читает текущее значение параметра `mode` с прибора. |
| `set_mode(self, value: int) -> None` | Устанавливает значение параметра `mode` на приборе. |
| `get_temperature_a(self) -> float` | Читает текущее значение параметра `temperature_a` с прибора. |
| `get_temperature_c(self) -> float` | Читает текущее значение параметра `temperature_c` с прибора. |
| `get_temperature_b(self) -> float` | Читает текущее значение параметра `temperature_b` с прибора. |
| `get_heater_output(self, output: int = 1) -> object` | Читает текущее значение параметра `heater_output` с прибора. |
| `get_heater_setup(self, output: int = 1) -> Dict` | Читает текущее значение параметра `heater_setup` с прибора. |
| `heater_setup(self, output: int = 1, resistance: int = 1, max_current: int = 1, max_user_current: float = 0, current_power: int = 1) -> None` | Служебная операция класса устройства. |
| `get_heater_status(self, output: int = 1) -> int` | Читает текущее значение параметра `heater_status` с прибора. |
| `get_heater_range(self, output: int = 1) -> int` | Читает текущее значение параметра `heater_range` с прибора. |
| `set_heater_range(self, output: int = 1, value: int = 1) -> None` | Устанавливает значение параметра `heater_range` на приборе. |
| `get_control_point(self, output: int = 1) -> float` | Читает текущее значение параметра `control_point` с прибора. |
| `set_control_point(self, value: float, output: int = 1) -> None` | Устанавливает значение параметра `control_point` на приборе. |
| `get_manual_output(self, output: int = 1) -> float` | Читает текущее значение параметра `manual_output` с прибора. |
| `set_manual_output(self, value: float, output: int = 1) -> None` | Устанавливает значение параметра `manual_output` на приборе. |
| `get_out_mode(self, output: Literal[1, 2, 3, 4] = 1) -> dict` | Читает текущее значение параметра `out_mode` с прибора. |
| `set_out_mode(self, output: Literal[1, 2, 3, 4] = 1, mode: Literal[0, 1, 2, 3, 4, 5] = 1, input_: Literal[0, 1, 2, 3, 4, 5, 6, 7, 8] = 1, powerup_enable: Literal[0, 1] = 1) -> None` | Устанавливает значение параметра `out_mode` на приборе. |

## Практический сценарий эксплуатации

1. Создайте экземпляр класса с корректными параметрами соединения.
2. Вызовите `test()`/`idn()` для валидации канала связи.
3. Выполняйте `set_*` команды от безопасных значений к рабочим.
4. Для длительных измерений добавляйте retry и логирование ответов.
5. После завершения освобождайте ресурс (`disconnect()`/`close()`).

## Примеры

```python
from thzdaqapi.LakeShore.temperature_controller import TemperatureController

tc = TemperatureController(host="169.254.0.30", gpib=12)
print(tc.idn())
print(tc.get_temperature_a())
tc.set_control_point(4.2, output=1)
```

## Ошибки и диагностика

- Если прибор не отвечает: проверьте IP/порт, кабель, firewall и таймауты.
- Если команда возвращает неожиданный формат: проверьте модель/прошивку прибора.
- Для нестабильной сети используйте повторные попытки и журналирование сырых ответов.
