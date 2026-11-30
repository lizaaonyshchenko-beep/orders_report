# calculator.py — усі розрахунки.
# Тут немає print і input: функції лише рахують і повертають результат.


def order_total(order):
    """Сума одного замовлення: кількість × ціна."""
    return order["quantity"] * order["price"]


def total_revenue(orders):
    """Загальна виручка за всі замовлення."""
    total = 0
    for order in orders:
        total += order_total(order)
    return total


def quantity_by_item(orders):
    """Скільки штук кожного товару замовили. Наприклад: {"піца": 3, "кава": 5}."""
    result = {}
    for order in orders:
        item = order["item"]
        result[item] = result.get(item, 0) + order["quantity"]
    return result


def most_popular_item(orders):
    """Назва товару, якого замовили найбільше штук. Якщо замовлень немає, повертає None."""
    quantities = quantity_by_item(orders)
    if not quantities:
        return None
    return max(quantities, key=quantities.get)