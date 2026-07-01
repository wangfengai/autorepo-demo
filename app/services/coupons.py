from __future__ import annotations


def normalize_coupon_code(code: str | None) -> str | None:
    if not code:
        return None
    return code.strip().upper()
