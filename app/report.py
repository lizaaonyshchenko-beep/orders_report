# report.py — як результат побачить людина: збираємо текст звіту.


def make_report(orders_count, revenue, quantities, popular):
    """Повертає готовий текст звіту."""
    lines = []
    lines.append("ЗАМОВЛЕННЯ")
    lines.append("-" * 40)
    lines.append(f"Прийнято замовлень:    {orders_count}")
    lines.append(f"Загальна виручка:      {revenue} грн")
    lines.append(f"Найпопулярніший товар: {popular}")
    lines.append("")
    lines.append("Продано за товарами:")
    for item, quantity in quantities.items():
        lines.append(f"  {item} — {quantity} шт.")
    return "\n".join(lines)