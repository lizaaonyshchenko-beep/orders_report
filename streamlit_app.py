# streamlit_app.py — сторінка в браузері.
# Запуск: streamlit run streamlit_app.py

import pandas as pd
import streamlit as st

from app.calculator import order_total, quantity_by_item, total_revenue
from app.config import ORDERS_FILE
from app.data_loader import load_orders

st.set_page_config(page_title="Швидка система замовлень", layout="wide")
st.title("Швидка система замовлень")
st.caption(
    "Оберіть товари й мінімальну кількість у бічній панелі: "
    "показники, таблиця й графік оновляться."
)

# 1. Читаємо дані. Помилки показуємо на сторінці, а не traceback.
skipped = []
try:
    orders = load_orders(ORDERS_FILE, skipped)
except FileNotFoundError:
    st.error("Не знайдено файл data/orders.csv. Перевірте, що він на місці.")
    st.stop()

if skipped:
    st.warning("Пропущено рядки з помилками:\n\n" + "\n".join(f"- {m}" for m in skipped))

if not orders:
    st.error("У файлі немає жодного коректного замовлення.")
    st.stop()

# 2. Фільтри в бічній панелі
items = sorted({o["item"] for o in orders})
chosen = st.sidebar.multiselect("Товари", items, default=items)
max_quantity = max(max(o["quantity"] for o in orders), 1)
min_quantity = st.sidebar.slider("Мінімальна кількість у замовленні", 0, max_quantity, 0)

filtered = [o for o in orders if o["item"] in chosen and o["quantity"] >= min_quantity]
if not filtered:
    st.warning("За цими фільтрами замовлень немає. Змініть фільтри.")
    st.stop()

# 3. Показники
col1, col2 = st.columns(2)
col1.metric("Замовлень", len(filtered))
col2.metric("Виручка, грн", total_revenue(filtered))

# 4. Таблиця
table = pd.DataFrame(
    [
        {
            "№": o["id"],
            "Товар": o["item"],
            "Кількість": o["quantity"],
            "Ціна, грн": o["price"],
            "Сума, грн": order_total(o),
        }
        for o in filtered
    ]
)
st.dataframe(table, hide_index=True)

# 5. Графік: скільки штук кожного товару
quantities = quantity_by_item(filtered)
chart = pd.DataFrame({"Товар": list(quantities), "Штук": list(quantities.values())})
st.bar_chart(chart, x="Товар", y="Штук")