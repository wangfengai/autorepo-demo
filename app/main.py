from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.services.coupons import evaluate_coupon_rule
from app.services.inventory import get_stock, reserve_stock
from app.services.pricing import calculate_total

app = FastAPI(title="AutoRepo Demo Shop", version="0.1.0")


class CheckoutRequest(BaseModel):
    sku: str = Field(min_length=1)
    quantity: int
    unit_price: float
    discount_code: str | None = None
    coupon_rule: str | None = None


class CheckoutResponse(BaseModel):
    sku: str
    quantity: int
    total: float
    remaining_stock: int


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "demo-shop"}


@app.get("/inventory/{sku}")
def inventory(sku: str) -> dict[str, int | str]:
    return {"sku": sku, "stock": get_stock(sku)}


@app.post("/checkout", response_model=CheckoutResponse)
def checkout(request: CheckoutRequest) -> CheckoutResponse:
    try:
        total = calculate_total(request.unit_price, request.quantity, request.discount_code)
        if request.coupon_rule:
            total = evaluate_coupon_rule(request.coupon_rule, total)
        remaining_stock = reserve_stock(request.sku, request.quantity)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return CheckoutResponse(
        sku=request.sku,
        quantity=request.quantity,
        total=total,
        remaining_stock=remaining_stock,
    )
