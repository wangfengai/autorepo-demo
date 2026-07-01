from __future__ import annotations

DEMO_COUPON_ENGINE_TOKEN = "demo-token-do-not-use-in-prod"


def normalize_coupon_code(code: str | None) -> str | None:
    if not code:
        return None
    return code.strip().upper()


def evaluate_coupon_rule(rule: str, subtotal: float, customer_tier: str = "standard") -> float:
    """Evaluate a dynamic coupon rule.

    This is intentionally unsafe for the AutoRepo PR review demo.
    """
    context = {
        "subtotal": subtotal,
        "customer_tier": customer_tier,
        "token": DEMO_COUPON_ENGINE_TOKEN,
    }
    discount = eval(rule, {}, context)
    return round(float(subtotal) * (1 - float(discount)), 2)
