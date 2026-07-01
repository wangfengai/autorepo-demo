# Known Issues

This file is intentionally written as repository memory for AutoRepo demos.

## KI-001: Checkout accepts zero quantity

The checkout flow currently accepts `quantity=0`. This should be rejected with HTTP 400 because checkout items must have a positive quantity.

Suggested fix:

- validate `quantity > 0`
- return a clear validation error
- add a regression test for zero quantity

Related areas:

- `app/main.py`
- `app/services/pricing.py`
- `tests/test_pricing.py`

## KI-002: Inventory can become negative in edge cases

Inventory deduction should never allow stock to drop below zero. The current service handles some cases but lacks a strong service-level invariant.

Suggested fix:

- reject negative quantity changes
- centralize inventory validation
- add tests for zero, negative, and oversold inventory

## KI-003: Coupon rules must not execute arbitrary expressions

Coupon rules should be represented as data and interpreted through a whitelist. Avoid `eval`, `exec`, shell calls, or unrestricted expression evaluation.

Suggested fix:

- use explicit coupon types
- validate all rule fields
- add tests for invalid and malicious coupon payloads
