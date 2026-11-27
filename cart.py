def cart_total(prices: list[float], discount: float = 0) -> float:
    """
    Обчислює загальну вартість товарів у кошику з урахуванням знижки у відсотках.
    """
    if discount < 0 or discount > 100:
        raise ValueError("Знижка має бути в межах від 0 до 100 відсотків")

    for price in prices:
        if price < 0:
            raise ValueError("Ціна товару не може бути від'ємною")

    subtotal = sum(prices)
    total = subtotal * (1 - discount / 100)
    return round(total, 2)
