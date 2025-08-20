# Auto QA — HW1 (SimpleMath + pytest)

Класс: SimpleMath (square, cube)  
Тесты: pytest (fixture, parametrize, negative cases, markers)

## Запуск
pip install -U pytest
pytest -v

## Выборочные прогоны
pytest -m positive_test -q
pytest -k "square" -q
