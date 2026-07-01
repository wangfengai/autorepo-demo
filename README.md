# AutoRepo Demo Shop

AutoRepo Demo Shop is a small FastAPI order service built for recording AutoRepo demos.

This repository intentionally contains a few realistic bugs and review targets so AutoRepo can demonstrate:

- issue triage
- pull request review
- release assistance
- repository context and RAG-style memory
- batch task scheduling

The code is intentionally simple. Some defects are left in place for demo purposes.

## Demo Flow

1. Install the AutoRepo GitHub App on this repository.
2. Create the sample issue from `docs/demo-scenarios.md`.
3. Open a pull request from `feature/coupon-rules` into `main`.
4. Trigger a small push or release event to demonstrate release assistance.
5. Use the AutoRepo console to create a batch task.

## Local Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest
uvicorn app.main:app --reload
```

## API Examples

Create a checkout:

```bash
curl -X POST http://127.0.0.1:8000/checkout \
  -H 'content-type: application/json' \
  -d '{"sku":"keyboard","quantity":2,"unit_price":49.99,"discount_code":"WELCOME10"}'
```

Dynamic coupon rule example:

```bash
curl -X POST http://127.0.0.1:8000/checkout \
  -H 'content-type: application/json' \
  -d '{"sku":"keyboard","quantity":1,"unit_price":100,"coupon_rule":"0.15"}'
```

Check stock:

```bash
curl http://127.0.0.1:8000/inventory/keyboard
```

## Intentional Demo Bugs

- `quantity=0` is accepted by the checkout endpoint.
- inventory operations do not guard all negative-stock cases.
- the feature branch `feature/coupon-rules` adds unsafe dynamic coupon evaluation.

Do not use this repository as production code.
