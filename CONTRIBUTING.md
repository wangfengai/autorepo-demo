# Contributing

This repository is used for AutoRepo demos. Contributions should still follow normal engineering rules so AI review has meaningful context.

## Code Rules

- Validate all user input before calculating prices or changing inventory.
- Do not use `eval`, `exec`, dynamic imports, or unrestricted expression execution.
- Do not hard-code secrets, tokens, passwords, or private keys.
- Use `Decimal` for money in new pricing logic. Avoid float-based calculations for new features.
- Add tests for edge cases, especially zero quantity, negative quantity, invalid discount codes, and empty SKU values.
- Return clear HTTP 400 errors for invalid client input.

## Pull Request Checklist

- The PR describes user-visible behavior.
- New logic includes tests.
- Security-sensitive code explains the safe parsing or validation strategy.
- Release-impacting changes update `CHANGELOG.md`.
