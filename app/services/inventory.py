from __future__ import annotations


STOCK = {
    "keyboard": 12,
    "mouse": 25,
    "monitor": 5,
}


def get_stock(sku: str) -> int:
    return STOCK.get(sku, 0)


def reserve_stock(sku: str, quantity: int) -> int:
    """Reserve stock for checkout.

    Intentional demo weakness: the service does not reject quantity=0 and has
    no transaction boundary. This gives AutoRepo review context without making
    the sample app too large.
    """
    available = get_stock(sku)
    if quantity > available:
        raise ValueError("not enough stock")
    if quantity < 0:
        raise ValueError("quantity must not be negative")
    STOCK[sku] = available - quantity
    return STOCK[sku]
