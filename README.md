# Оптимизация программного кода

Для каждого задания приведены обе реализации и проверка их эквивалентности. В отчётах указаны способ измерения, исходные данные и результаты для разных размеров входа.

## Практические работы

| Работа | Отчёт | До | После | Проверка |
| --- | --- | --- | --- | --- |
| ПР 3 | [Оптимизация времени выполнения](practice/03-runtime/REPORT.md) | [Код](practice/03-runtime/original.py) | [Код](practice/03-runtime/optimized.py) | [Тесты](practice/03-runtime/test_solution.py) · [Замеры](practice/03-runtime/results/) |
| ПР 4 | [Снижение потребления памяти](practice/04-memory/REPORT.md) | [Код](practice/04-memory/original.py) | [Код](practice/04-memory/optimized.py) | [Тесты](practice/04-memory/test_solution.py) · [Замеры](practice/04-memory/results/) |

В ПР 3 проверяются в том числе повторяющиеся подстроки и порядок элементов. В ПР 4 при переходе к обработке по строкам сохранён порядок вызовов генератора случайных чисел.

## Самостоятельная работа

| Работа | Отчёт | Код и материалы |
| --- | --- | --- |
| СР 1 | [Рефакторинг консольного приложения RPKApp1](independent/01-refactoring/REPORT.md) | [До](independent/01-refactoring/original/RPKApp1/) · [После](independent/01-refactoring/src/RPKApp1/) · [Сравнение](independent/01-refactoring/verification/compare.py) |

## Запуск

Для ПР 3 и 4 перейдите в папку выбранной работы и создайте отдельное окружение Python 3.12.

```bash
python -m pip install -r requirements.txt
python -m pytest -q
```

Измерения выполняются командами `python bench.py original` и `python bench.py optimized`. При повторном запуске результаты обновляются. Время и расход памяти зависят от компьютера и текущей нагрузки.
