# Pull Request Description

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

Expected AutoRepo review topics:

- dynamic expression execution
- hard-coded demo token
- float-based money calculations
- missing tests for invalid coupon rules
- missing whitelist parser
