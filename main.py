# main.py — точка входу. Запуск: python main.py
# main.py лише з'єднує частини: дані -> розрахунки -> звіт.

from app.calculator import most_popular_item, quantity_by_item, total_revenue
from app.config import ORDERS_FILE
from app.data_loader import load_orders
from app.report import make_report


def main():
    # 1. Читаємо дані. Якщо файлу немає — пояснюємо людською мовою.
    try:
        orders = load_orders(ORDERS_FILE)
    except FileNotFoundError:
        print("Не знайдено файл data/orders.csv. Перевірте, що він на місці.")
        return

    # 2. Якщо жодного нормального рядка не лишилося — рахувати нічого.
    if not orders:
        print("У файлі немає жодного коректного замовлення.")
        return

    # 3. Рахуємо
    revenue = total_revenue(orders)
    quantities = quantity_by_item(orders)
    popular = most_popular_item(orders)

    # 4. Друкуємо звіт
    print()
    print(make_report(len(orders), revenue, quantities, popular))


# Цей рядок запускає main(), лише коли ми запускаємо саме цей файл
if __name__ == "__main__":
    main()