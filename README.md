# ЛР1 — Туристическая фирма

Тема: **14. Туристическая фирма**. Язык: **Python 3**.

* [ER-модель](docs/er_model.md)
* [Диаграмма классов](docs/class_diagram.md)

## Сущность `Client`

| Поле | Тип |
|---|---|
| `client_id` | int |
| `last_name` | str |
| `first_name` | str |
| `patronymic` | str \| None |
| `phone` | str |
| `address` | str |

## Файлы

* `client_short.py` — класс `ClientShort`
* `client.py` — класс `Client`
* `main.py` — запуск
