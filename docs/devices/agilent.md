# Agilent Signal Generator (E8247C)

Документация по управлению генератором Agilent E8247C через GPIB/Prologix.

## Требования и подготовка

- Проверьте сетевую/serial доступность прибора до вызова методов.
- Для GPIB-приборов настройте Prologix и корректный `gpib` адрес.
- Для serial устройств убедитесь, что порт свободен и права доступа достаточны.
- Для методов с побочными эффектами сначала запускайте на безопасных значениях.

## Класс `SignalGenerator`

Импорт: `from thzdaqapi.Agilent.signal_generator import SignalGenerator`

### Инициализация

```python
__init__(self, host: str = '169.254.156.103', gpib: int = 19, adapter: str = settings.PROLOGIX_ETHERNET, port: int = 1234, *args: object, **kwargs: object) -> None
```

Параметры `__init__`:

- `host` (`str`), default: `'169.254.156.103'`. IP-адрес или hostname прибора.
- `gpib` (`int`), default: `19`. GPIB адрес прибора (если используется Prologix/GPIB).
- `adapter` (`str`), default: `settings.PROLOGIX_ETHERNET`. Тип транспорта из `thzdaqapi.settings` (`SOCKET`, `SOCKET_SINGLE`, `PROLOGIX_ETHERNET`, `HTTP`, `SERIAL`).
- `port` (`int`), default: `1234`. TCP порт прибора/адаптера или COM-порт (в зависимости от класса).

### Методы

| Метод | Что делает |
|---|---|
| `idn(self) -> str` | Запрашивает идентификационную строку прибора (`*IDN?`). |
| `test(self) -> bool` | Выполняет быстрый тест доступности/связи с прибором. |
| `reset(self) -> str` | Сбрасывает прибор в базовое состояние. |
| `get_rf_output_state(self) -> bool` | Читает текущее значение параметра `rf_output_state` с прибора. |
| `set_rf_output_state(self, value: bool) -> None` | Устанавливает значение параметра `rf_output_state` на приборе. |
| `get_frequency(self) -> float` | Читает текущее значение параметра `frequency` с прибора. |
| `set_frequency(self, value: float) -> None` | Устанавливает значение параметра `frequency` на приборе. |
| `get_attenuation_level(self) -> float` | Читает текущее значение параметра `attenuation_level` с прибора. |
| `set_attenuation_level(self, value: float) -> None` | Устанавливает значение параметра `attenuation_level` на приборе. |
| `get_alc_level(self) -> float` | Читает текущее значение параметра `alc_level` с прибора. |
| `set_alc_level(self, value: float) -> None` | Устанавливает значение параметра `alc_level` на приборе. |
| `get_amplitude(self) -> float` | Читает текущее значение параметра `amplitude` с прибора. |
| `set_amplitude(self, value: float) -> None` | Устанавливает значение параметра `amplitude` на приборе. |
| `set_power(self, value: float) -> None` | Устанавливает значение параметра `power` на приборе. |
| `get_power(self) -> float` | Читает текущее значение параметра `power` с прибора. |
| `get_oem_status(self) -> str` | Читает текущее значение параметра `oem_status` с прибора. |
| `set_oem_status(self, value: str) -> None` | Устанавливает значение параметра `oem_status` на приборе. |
| `get_oem_frequency_start(self) -> float` | Читает текущее значение параметра `oem_frequency_start` с прибора. |
| `set_oem_frequency_start(self, value: float) -> None` | Устанавливает значение параметра `oem_frequency_start` на приборе. |
| `get_oem_frequency_stop(self) -> float` | Читает текущее значение параметра `oem_frequency_stop` с прибора. |
| `set_oem_frequency_stop(self, value: float) -> None` | Устанавливает значение параметра `oem_frequency_stop` на приборе. |
| `get_oem_multiplier(self) -> float` | Читает текущее значение параметра `oem_multiplier` с прибора. |
| `set_oem_multiplier(self, value: float) -> None` | Устанавливает значение параметра `oem_multiplier` на приборе. |

## Практический сценарий эксплуатации

1. Создайте экземпляр класса с корректными параметрами соединения.
2. Вызовите `test()`/`idn()` для валидации канала связи.
3. Выполняйте `set_*` команды от безопасных значений к рабочим.
4. Для длительных измерений добавляйте retry и логирование ответов.
5. После завершения освобождайте ресурс (`disconnect()`/`close()`).

## Примеры

```python
from thzdaqapi.Agilent.signal_generator import SignalGenerator

gen = SignalGenerator(host="169.254.156.103", gpib=19)
print(gen.idn())
gen.set_frequency(14e9)
gen.set_power(-20)
gen.set_rf_output_state(True)
```

## Ошибки и диагностика

- Если прибор не отвечает: проверьте IP/порт, кабель, firewall и таймауты.
- Если команда возвращает неожиданный формат: проверьте модель/прошивку прибора.
- Для нестабильной сети используйте повторные попытки и журналирование сырых ответов.
