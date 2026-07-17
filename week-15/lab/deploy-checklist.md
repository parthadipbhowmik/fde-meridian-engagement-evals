# Deploy checklist — W15 (print this, tick as you go)

Full walkthrough: `../DEPLOY_IT_YOURSELF.md`. This is the fast pre-flight /
post-deploy card. Everything runs from `course/week-15/demo/`.

## Pre-flight
- [ ] AWS creds exported (`aws sts get-caller-identity` returns your ARN)
- [ ] `MERIDIAN_API_KEY` set in `demo/.env` (copied from `.env.example`)
- [ ] `--mock` passes: `python3 demo1_primitives.py --mock` ends `final agent: Evidence`
- [ ] full pipeline in mock: `python3 demo2_pipeline.py --mock` prints `THE CIRCLE IS CLOSED`

## Deploy
- [ ] `cd deploy && ./deploy.sh` prints `DEPLOYED.` with a URL + token
- [ ] no `ResourceConflictException` (if seen: wait, re-run — it self-resolves)
- [ ] no lingering `AssumeRole` error (if seen: AWS's permission system (IAM) is still propagating the new role — re-run once)

## Verify (the circle closes from YOUR deployment)
- [ ] `./invoke.sh 29` returns JSON with a real `ticket_id`
- [ ] (if the URL 403s, `invoke.sh` auto-falls back to a signed invoke — same result)
- [ ] open `see_it_live` → log in (`jason.soto@meridianbank.com`) → **Linked tickets**
- [ ] your agent's recommendation is there, on dispute 29

## Clean up (every time — idle = burn)
- [ ] `./teardown.sh` prints `torn down: meridian-w15-agent, meridian-w15-agent-role`
- [ ] `aws lambda get-function --function-name meridian-w15-agent` now errors (gone)

## If anything fails
- [ ] does `--mock` still pass? Yes → the problem is environmental (creds/IAM/region),
      not your code. Walk the "Deployment issues" list in `DEPLOY_IT_YOURSELF.md`.
- [ ] never debug live under time pressure — fall back to `--mock` and move on.

## What the take-home deploy costs (so nobody is surprised)

A full deploy → invoke → teardown run on your own AWS account costs **cents**:
one small Lambda (free tier: 1M requests/month), a handful of Bedrock tokens on
the fast model (~$0.01–0.05 per invoke run), and nothing idle if you tear down
(`./teardown.sh` — always). No paid tier is required. If you skip the cloud
entirely, `--mock` runs the identical pipeline for $0 and counts at the
milestone floor.
