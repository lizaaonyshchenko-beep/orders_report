# data_loader.py — читаємо замовлення з CSV.
# Тільки цей файл знає, що дані лежать саме в CSV.

import csv

from app.exceptions import InvalidOrderError


def parse_number(raw, field_name, line_number):
    """Перетворює текст на ціле число. Якщо значення погане, піднімає наш виняток."""
    if raw is None or raw.strip() == "":
        raise InvalidOrderError(f"рядок {line_number}: поле «{field_name}» порожнє")
    number = int(raw)  # на тексті на кшталт "abc" тут буде ValueError
    if number < 0:
        raise InvalidOrderError(f"рядок {line_number}: поле «{field_name}» від'ємне")
    return number


def load_orders(path, skipped=None):
    """Читає CSV зі стовпцями «замовлення, товар, кількість, ціна_грн».

    Погані рядки пропускає з попередженням. Якщо передати список skipped,
    у нього додаються тексти попереджень (для показу на сторінці).
    Повертає список словників, наприклад:
    [{"id": 1, "item": "піца", "quantity": 2, "price": 250}, ...]
    """
    orders = []

    def skip(message):
        print(f"Попередження: {message}, пропускаю")
        if skipped is not None:
            skipped.append(message)

    # newline="" радить документація модуля csv
    with open(path, encoding="utf-8", newline="") as file:
        # перший рядок файлу — заголовок, тому дані починаються з рядка 2
        for line_number, row in enumerate(csv.DictReader(file), start=2):
            try:
                item = (row["товар"] or "").strip()
                if item == "":
                    raise InvalidOrderError(f"рядок {line_number}: назва товару порожня")
                order = {
                    "id": parse_number(row["замовлення"], "замовлення", line_number),
                    "item": item,
                    "quantity": parse_number(row["кількість"], "кількість", line_number),
                    "price": parse_number(row["ціна_грн"], "ціна_грн", line_number),
                }
            except ValueError:
                skip(f"рядок {line_number}: значення не число")
            except InvalidOrderError as error:
                skip(str(error))
            else:
                orders.append(order)
    return orders