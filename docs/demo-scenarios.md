# Demo Scenarios

Use this file while recording the AutoRepo demo video.

## Issue Auto Triage

Title:

```text
Checkout total is wrong when discount and zero quantity are used
```

Body:

```text
When I call /checkout with quantity=0 and a discount code, the API returns a successful total instead of rejecting the request.

Expected:
- quantity must be greater than 0
- invalid checkout input should return 400
- the response should explain the validation error

Actual:
- the request is accepted
- the total is calculated as 0
- no validation error is returned

This looks similar to the pricing validation problem documented in docs/known-issues.md.
```

## Pull Request Review

Open a pull request from `feature/coupon-rules` into `main`.

Title:

```text
Add dynamic coupon rule evaluation
```

Body:

```text
This PR adds dynamic coupon rules for checkout discounts.

Changes:
- supports custom coupon expressions
- applies coupon rules during checkout
- adds a default demo coupon

Please review security and edge cases before merge.
```

## Batch Task Payload

Use this payload with AutoRepo's batch task endpoint after the repository appears in the console.

```json
{
  "repository_id": "<repository-id-from-autorepo>",
  "task_type": "mixed_repository_operations",
  "items": [
    {"id": "issue-pricing-zero-quantity", "kind": "issue", "priority": "high"},
    {"id": "issue-inventory-negative-stock", "kind": "issue", "priority": "medium"},
    {"id": "issue-timeout-checkout", "kind": "issue", "priority": "medium"},
    {"id": "pr-coupon-eval", "kind": "pull_request", "risk": "critical"},
    {"id": "pr-float-money", "kind": "pull_request", "risk": "high"},
    {"id": "release-v0.1.1", "kind": "release"},
    {"id": "embedding-known-issues", "kind": "embedding"},
    {"id": "embedding-security-policy", "kind": "embedding"}
  ]
}
```
