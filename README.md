Практическое задание: три задачи по тестированию на Python + unittest.

## Структура

- `calculator.py` — модуль с тремя функциями (задачи 1–3).
- `test_calculator.py` — тесты (unittest), 7 тест-методов.

## Функции

| Функция | Назначение |
|---|---|
| `calculator(a, b, operation)` | Базовые операции: `'add'`, `'subtract'`, `'multiply'`, `'divide'` |
| `is_even(num)` | `True`, если число чётное; иначе `False` |
| `safe_divide(a, b)` | Деление `a` на `b`; при `b == 0` бросает `ZeroDivisionError` |

## Запуск тестов

```bash
python -m unittest test_calculator -v