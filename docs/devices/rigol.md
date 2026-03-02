# Rigol DP832A

Управление каналами источника питания Rigol DP832A.

## Требования и подготовка

- Проверьте сетевую/serial доступность прибора до вызова методов.
- Для GPIB-приборов настройте Prologix и корректный `gpib` адрес.
- Для serial устройств убедитесь, что порт свободен и права доступа достаточны.
- Для методов с побочными эффектами сначала запускайте на безопасных значениях.

## Класс `PowerSupplyDP832A`

Импорт: `from thzdaqapi.Rigol.DP832A import PowerSupplyDP832A`

### Инициализация

```python
__init__(self, host: str = '169.254.0.14', gpib: int = None, adapter: str = settings.SOCKET, *args: object, **kwargs: object) -> None
```

Параметры `__init__`:

- `host` (`str`), default: `'169.254.0.14'`. IP-адрес или hostname прибора.
- `gpib` (`int`), default: `None`. GPIB адрес прибора (если используется Prologix/GPIB).
- `adapter` (`str`), default: `settings.SOCKET`. Тип транспорта из `thzdaqapi.settings` (`SOCKET`, `SOCKET_SINGLE`, `PROLOGIX_ETHERNET`, `HTTP`, `SERIAL`).

### Методы

| Метод | Что делает |
|---|---|
| `idn(self) -> object` | Запрашивает идентификационную строку прибора (`*IDN?`). |
| `test(self) -> bool` | Выполняет быстрый тест доступности/связи с прибором. |
| `set_current(self, channel: int, current: float) -> None` | Устанавливает значение параметра `current` на приборе. |
| `get_current(self, channel: int) -> float` | Читает текущее значение параметра `current` с прибора. |
| `set_voltage(self, channel: int, voltage: float) -> None` | Устанавливает значение параметра `voltage` на приборе. |
| `get_voltage(self, channel: int) -> float` | Читает текущее значение параметра `voltage` с прибора. |
| `measure_all(self, channel: int) -> List[float]` | Выполняет измерение `all` и возвращает результат. |
| `measure_current(self, channel: int) -> float` | Выполняет измерение `current` и возвращает результат. |
| `measure_voltage(self, channel: int) -> float` | Выполняет измерение `voltage` и возвращает результат. |
| `measure_power(self, channel: int) -> float` | Выполняет измерение `power` и возвращает результат. |
| `get_output(self, channel: int) -> str` | Читает текущее значение параметра `output` с прибора. |
| `set_output(self, channel: int, value: bool) -> None` | Устанавливает значение параметра `output` на приборе. |

## Практический сценарий эксплуатации

1. Создайте экземпляр класса с корректными параметрами соединения.
2. Вызовите `test()`/`idn()` для валидации канала связи.
3. Выполняйте `set_*` команды от безопасных значений к рабочим.
4. Для длительных измерений добавляйте retry и логирование ответов.
5. После завершения освобождайте ресурс (`disconnect()`/`close()`).

## Примеры

```python
from thzdaqapi.Rigol.DP832A import PowerSupplyDP832A

ps = PowerSupplyDP832A(host="169.254.0.40", port=5555)
ps.set_voltage(channel=1, voltage=5.0)
ps.set_current(channel=1, current=0.2)
ps.set_output(channel=1, value=True)
print(ps.measure_all(channel=1))
```

## Ошибки и диагностика

- Если прибор не отвечает: проверьте IP/порт, кабель, firewall и таймауты.
- Если команда возвращает неожиданный формат: проверьте модель/прошивку прибора.
- Для нестабильной сети используйте повторные попытки и журналирование сырых ответов.
