# exceptions.py — наші власні помилки.


class InvalidOrderError(Exception):
    """У рядку замовлення є погане значення (порожнє або від'ємне)."""