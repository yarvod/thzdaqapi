# Sumitomo (F70 REST + Compressor Serial)

REST и serial интерфейсы для управления холодильной системой Sumitomo.

## Требования и подготовка

- Проверьте сетевую/serial доступность прибора до вызова методов.
- Для GPIB-приборов настройте Prologix и корректный `gpib` адрес.
- Для serial устройств убедитесь, что порт свободен и права доступа достаточны.
- Для методов с побочными эффектами сначала запускайте на безопасных значениях.

## Класс `F70Rest`

Импорт: `from thzdaqapi.Sumitomo.f70_rest import F70Rest`

### Инициализация

```python
__init__(self, host: str = '192.168.129.106', port: int = 21024, adapter: str = settings.HTTP, adapter_instance: object = None, *args: object, **kwargs: object) -> None
```

Параметры `__init__`:

- `host` (`str`), default: `'192.168.129.106'`. IP-адрес или hostname прибора.
- `port` (`int`), default: `21024`. TCP порт прибора/адаптера или COM-порт (в зависимости от класса).
- `adapter` (`str`), default: `settings.HTTP`. Тип транспорта из `thzdaqapi.settings` (`SOCKET`, `SOCKET_SINGLE`, `PROLOGIX_ETHERNET`, `HTTP`, `SERIAL`).
- `adapter_instance` (`object`), default: `None`. Параметр инициализации устройства.

### Методы

| Метод | Что делает |
|---|---|
| `test(self) -> bool` | Выполняет быстрый тест доступности/связи с прибором. |
| `get_temperatures(self) -> Dict[str, List]` | Читает текущее значение параметра `temperatures` с прибора. |
| `get_pressures(self) -> Dict[str, List]` | Читает текущее значение параметра `pressures` с прибора. |
| `turn_on(self) -> Union[None, str]` | Переключает устройство в состояние `on`. |
| `turn_off(self) -> Union[None, str]` | Переключает устройство в состояние `off`. |

## Класс `Compressor`

Импорт: `from thzdaqapi.Sumitomo.Compressor import Compressor`

### Инициализация

```python
__init__(self) -> None
```

Параметры `__init__`:


### Методы

| Метод | Что делает |
|---|---|
| `read_all_temperatures(self) -> None` | Считывает данные `all_temperatures` через интерфейс прибора. |
| `read_all_pressures(self) -> None` | Считывает данные `all_pressures` через интерфейс прибора. |
| `read_status_bits(self) -> None` | Считывает данные `status_bits` через интерфейс прибора. |
| `turn_on(self) -> None` | Переключает устройство в состояние `on`. |
| `turn_off(self) -> None` | Переключает устройство в состояние `off`. |
| `reset(self) -> None` | Сбрасывает прибор в базовое состояние. |
| `cold_head_run(self) -> None` | Служебная операция класса устройства. |
| `cold_head_pause(self) -> None` | Служебная операция класса устройства. |
| `cold_head_pause_off(self) -> None` | Служебная операция класса устройства. |

## Практический сценарий эксплуатации

1. Создайте экземпляр класса с корректными параметрами соединения.
2. Вызовите `test()`/`idn()` для валидации канала связи.
3. Выполняйте `set_*` команды от безопасных значений к рабочим.
4. Для длительных измерений добавляйте retry и логирование ответов.
5. После завершения освобождайте ресурс (`disconnect()`/`close()`).

## Примеры

```python
from thzdaqapi.Sumitomo.f70_rest import F70Rest

f70 = F70Rest(host="192.168.129.106", port=21024)
print(f70.get_temperatures())
print(f70.get_pressures())
```

## Ошибки и диагностика

- Если прибор не отвечает: проверьте IP/порт, кабель, firewall и таймауты.
- Если команда возвращает неожиданный формат: проверьте модель/прошивку прибора.
- Для нестабильной сети используйте повторные попытки и журналирование сырых ответов.
