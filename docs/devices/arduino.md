# Arduino Grid Device

Управление поворотом grid через HTTP или Serial транспорт.

## Ключевое поведение угла

`GridDevice` хранит `current_angle` внутри экземпляра:
- по умолчанию `0.0`,
- после успешного `rotate(...)` значение обновляется,
- пока объект жив, все вычисления делаются относительно этого значения.

Это убирает необходимость передавать внешний `current_angle` при каждом вызове.

## Класс `GridDevice`

Импорт: `from thzdaqapi.Arduino.grid import GridDevice`

### Инициализация

```python
__init__(
    self,
    host: str = "169.254.0.52",
    adapter: str = HTTP,
    current_angle: float = 0.0,
    *args: object,
    **kwargs: object,
) -> None
```

Параметры:
- `host`: IP/hostname контроллера grid.
- `adapter`: `HTTP` или `SERIAL`.
- `current_angle`: стартовый угол для in-memory расчётов.

### Основные методы

```python
rotate(self, angle: float = 90, finish: bool = False, relative: bool = False) -> float | None
rotate_relative(self, delta_angle: float) -> float | None
test(self) -> bool
scan_ports() -> None
```

### Логика `rotate`

- `relative=False` (по умолчанию): `angle` считается абсолютным целевым углом.
- `relative=True`: `angle` считается приращением от `current_angle`.
- Внутри драйвер вычисляет `angle_to_rotate = target_angle - current_angle`.
- После успешной команды `self.current_angle` обновляется до `target_angle`.

## Примеры

### Абсолютное позиционирование

```python
from thzdaqapi.Arduino.grid import GridDevice
from thzdaqapi.settings import HTTP

grid = GridDevice(host="169.254.0.52", adapter=HTTP)  # current_angle = 0
grid.rotate(30)    # target=30, current_angle=30
grid.rotate(10)    # target=10, current_angle=10
print(grid.current_angle)  # 10.0
```

### Относительное перемещение

```python
from thzdaqapi.Arduino.grid import GridDevice

grid = GridDevice(current_angle=5.0)
grid.rotate_relative(15.0)  # target=20
grid.rotate(angle=-5.0, relative=True)  # target=15
print(grid.current_angle)  # 15.0
```

### Синхронизация при внешнем ручном сдвиге

Если механизм сдвинули вручную, обновите `grid.current_angle` перед следующей командой:

```python
grid.current_angle = 0.0
grid.rotate(45)
```

## Рекомендации

- Держите один экземпляр `GridDevice` на один физический привод.
- Не создавайте новый экземпляр на каждый шаг, иначе потеряется `current_angle`.
- При ошибке сети/контроллера перепроверьте фактический угол перед продолжением.
