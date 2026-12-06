"""Расчет итоговой стоимости корзины с учетом скидок."""

BASIC_DISCOUNT_THRESHOLD = 15000
BASIC_DISCOUNT = 0.85
SUMMER_DISCOUNT = 500
VIP_DISCOUNT = 0.90
TIER_1_DISCOUNT = 0.97
TIER_2_DISCOUNT = 0.93
MAX_DISCOUNT = 0.70


def calculate_cart_total(cart_sum, tier, promos):
    """Возвращает итоговую стоимость корзины после применения скидок."""
    price = cart_sum

    if cart_sum > BASIC_DISCOUNT_THRESHOLD:
        price = cart_sum * BASIC_DISCOUNT

    for promo in promos:
        if promo == "SUMMER":
            price = price - SUMMER_DISCOUNT
        elif promo == "VIP":
            price = price * VIP_DISCOUNT

    if tier == 1:
        price = price * TIER_1_DISCOUNT
    elif tier == 2:
        price = price * TIER_2_DISCOUNT

    if price < cart_sum * MAX_DISCOUNT:
        price = cart_sum * MAX_DISCOUNT

    return price
