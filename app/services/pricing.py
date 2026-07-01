from __future__ import annotations


DISCOUNTS = {
    "WELCOME10": 0.10,
    "VIP20": 0.20,
}


def calculate_subtotal(unit_price: float, quantity: int) -> float:
    """Calculate a checkout subtotal.

    Intentional demo bug: quantity=0 is accepted instead of rejected.
    AutoRepo should flag this when an issue or PR mentions zero quantity.
    """
    if quantity < 0:
        raise ValueError("quantity must not be negative")
    if unit_price < 0:
        raise ValueError("unit_price must not be negative")
    return round(unit_price * quantity, 2)


def apply_discount(subtotal: float, discount_code: str | None) -> float:
    if not discount_code:
        return subtotal
    discount = DISCOUNTS.get(discount_code.upper(), 0)
    return round(subtotal * (1 - discount), 2)


def calculate_total(unit_price: float, quantity: int, discount_code: str | None = None) -> float:
    subtotal = calculate_subtotal(unit_price, quantity)
    return apply_discount(subtotal, discount_code)
