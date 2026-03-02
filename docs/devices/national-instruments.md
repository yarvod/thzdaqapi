# National Instruments YIG Manager

REST-клиент для управления цифровыми YIG задачами.

## Требования и подготовка

- Проверьте сетевую/serial доступность прибора до вызова методов.
- Для GPIB-приборов настройте Prologix и корректный `gpib` адрес.
- Для serial устройств убедитесь, что порт свободен и права доступа достаточны.
- Для методов с побочными эффектами сначала запускайте на безопасных значениях.

## Класс `NiYIGManager`

Импорт: `from thzdaqapi.NationalInstruments.yig_filter import NiYIGManager`

### Инициализация

```python
__init__(self, host: str = DEFAULT_NI_IP, prefix: str = DEFAULT_NI_PREFIX) -> None
```

Параметры `__init__`:

- `host` (`str`), default: `DEFAULT_NI_IP`. IP-адрес или hostname прибора.
- `prefix` (`str`), default: `DEFAULT_NI_PREFIX`. URL-префикс API (обычно `http://`).

### Методы

| Метод | Что делает |
|---|---|
| `test(self) -> bool` | Выполняет быстрый тест доступности/связи с прибором. |
| `get_devices(self) -> object` | Читает текущее значение параметра `devices` с прибора. |
| `start_task(self, device: str = 'Dev1') -> object` | Служебная операция класса устройства. |
| `stop_task(self, device: str = 'Dev1') -> object` | Служебная операция класса устройства. |
| `close_task(self, device: str = 'Dev1') -> object` | Служебная операция класса устройства. |
| `write_task(self, value: int, yig: YigSelector = 'yig_1', device: str = 'Dev1') -> object` | Записывает данные `task` через интерфейс прибора. |
| `device_reset(self, device: str = 'Dev1') -> object` | Служебная операция класса устройства. |
| `set_frequency(self, frequency: Frequency, yig: YigSelector = 'yig_1') -> Optional[float]` | Устанавливает значение параметра `frequency` на приборе. |

## Практический сценарий эксплуатации

1. Создайте экземпляр класса с корректными параметрами соединения.
2. Вызовите `test()`/`idn()` для валидации канала связи.
3. Выполняйте `set_*` команды от безопасных значений к рабочим.
4. Для длительных измерений добавляйте retry и логирование ответов.
5. После завершения освобождайте ресурс (`disconnect()`/`close()`).

## Примеры

```python
from thzdaqapi.NationalInstruments.yig_filter import NiYIGManager

ni = NiYIGManager(host="169.254.0.86")
ni.start_task("Dev1")
real_freq = ni.set_frequency(12.5, yig="yig_1")
print(real_freq)
ni.stop_task("Dev1")
ni.close_task("Dev1")
```

## Ошибки и диагностика

- Если прибор не отвечает: проверьте IP/порт, кабель, firewall и таймауты.
- Если команда возвращает неожиданный формат: проверьте модель/прошивку прибора.
- Для нестабильной сети используйте повторные попытки и журналирование сырых ответов.
