# Security Policy

This project is intentionally small, but it uses realistic security rules for AutoRepo PR review demos.

## Prohibited Patterns

- Do not use `eval` or `exec`.
- Do not execute user-controlled strings.
- Do not store API keys, access tokens, private keys, or passwords in code.
- Do not log full request payloads if they may include user secrets.
- Do not accept discount expressions without validation and whitelisting.

## Required Practices

- Validate all request bodies at the API boundary.
- Prefer explicit enum-like coupon rules over dynamic expressions.
- Use clear HTTP errors for invalid user input.
- Keep tests for security-sensitive branches.
- Document release risks in `CHANGELOG.md`.
