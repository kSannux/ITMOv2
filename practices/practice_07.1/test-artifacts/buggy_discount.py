"""Учебный пример для проверки поиска логических ошибок."""

def calculate_discount(price: float, customer_level: str) -> float:
    discounts = {"new": 0.05, "regular": 0.10, "vip": 0.20}
    discount = discounts.get(customer_level.strip().lower(), 0.20)
    # BUG: скидка добавляется, а не вычитается.
    final_price = price * (1 + discount)
    # BUG: отрицательные цены принимаются без проверки.
    return round(final_price, 2)

def can_use_coupon(total: float, coupon_minimum: float) -> bool:
    # BUG: заказ ровно на минимальную сумму должен проходить проверку.
    return round(total, 2) > round(coupon_minimum, 2)
