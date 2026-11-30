# config.py — налаштування: де лежить файл з даними.

from pathlib import Path

# config.py лежить у папці app, тому корінь проєкту — на одну папку вище.
# Так програма знайде файли, звідки б її не запустили.
BASE_DIR = Path(__file__).resolve().parent.parent

ORDERS_FILE = BASE_DIR / "data" / "orders.csv"