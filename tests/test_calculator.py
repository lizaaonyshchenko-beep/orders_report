# test_calculator.py — перевіряємо розрахунки.
# Запуск з папки проєкту: python -m pytest -v

from app.calculator import most_popular_item, quantity_by_item, total_revenue

ORDERS = [
    {"id": 1, "item": "піца", "quantity": 2, "price": 250},
    {"id": 2, "item": "кава", "quantity": 3, "price": 80},
    {"id": 3, "item": "кава", "quantity": 1, "price": 80},
]


def test_total_revenue():
    # 2*250 + 3*80 + 1*80 = 500 + 240 + 80 = 820
    assert total_revenue(ORDERS) == 820


def test_quantity_by_item_adds_same_items():
    assert quantity_by_item(ORDERS) == {"піца": 2, "кава": 4}


def test_most_popular_item():
    assert most_popular_item(ORDERS) == "кава"


def test_no_orders():
    assert total_revenue([]) == 0
    assert most_popular_item([]) is None