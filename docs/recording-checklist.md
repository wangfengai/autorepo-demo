# Recording Checklist

Use this checklist before recording the AutoRepo demo.

## Before Recording

1. Create a GitHub repository named `autorepo-demo-shop`.
2. Push both branches and the `v0.1.0` tag.
3. Install the AutoRepo GitHub App on the repository.
4. Confirm AutoRepo API, worker, database, Redis, and web console are running.
5. Confirm the GitHub App webhook URL points to `/webhooks/github`.
6. Open the AutoRepo web console and refresh repositories.

## Commands

After creating the empty GitHub repository, run:

```bash
cd /root/autorepo-demo-shop
git remote add origin https://github.com/<your-account>/autorepo-demo-shop.git
git push -u origin main
git push -u origin feature/coupon-rules
git push origin v0.1.0
```

## Demo Order

1. Show the GitHub repository and installed GitHub App.
2. Open the AutoRepo web console.
3. Create the issue from `docs/demo-scenarios.md`.
4. Show the issue task and Issue Agent decision in AutoRepo.
5. Open a pull request from `feature/coupon-rules` to `main`.
6. Show the PR review task and PR Review Agent decision.
7. Click repository indexing in AutoRepo and explain repository memory.
8. Create a batch task from the payload in `docs/demo-scenarios.md`.
9. Show shard count, queues, resource labels, and task metrics.
10. Trigger a small push or release to show release assistance.

## Do Not Show

- model API keys
- GitHub App private key
- webhook secret
- `.env` values
