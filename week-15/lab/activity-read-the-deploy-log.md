# Activity — Read the Real Deploy Log (run at 3:18, right after the deployment-issues slide)

**Time:** 8 min total — 1 min setup · 4 min silent diagnose-and-post · 3 min debrief.
**Surface:** chat · **Solo, no discussion during the 4 minutes.**
**What it teaches:** the single most-used production skill an FDE has — reading a raw
failure log, *naming* the failure mode, and choosing a first command that discriminates
between hypotheses instead of flailing. Every excerpt below is a real line from building
**this week's actual deployment** (the same scripts in `demo/deploy/`); nothing is
invented. The full PROBLEM → WHY → FIX writeups live in `../DEPLOY_IT_YOURSELF.md`
("Deployment issues you'll hit").

## Instructor script (60 seconds, near-verbatim)

> "You just saw the issues table. Now prove you can use it. On screen: three verbatim
> excerpts from the real logs of building this exact deployment. For each one, post TWO
> lines in chat: **(1) the failure mode's name — 'it's broken' scores zero — and (2) the
> FIRST command you would run.** Not the fix — the first command. You have four minutes,
> solo, no talking. Go."

## The three excerpts (verbatim on the slide)

```
── EXCERPT 1 · first curl to the fresh Function URL ─────────────
$ curl -s "$FUNC_URL" -H "X-Demo-Token: $TOKEN" -d '{"dispute_id": 29}'
{"Message":"Forbidden"}

── EXCERPT 2 · deploy.sh re-run, straight after a code update ───
An error occurred (ResourceConflictException) when calling the
UpdateFunctionConfiguration operation: The operation cannot be
performed at this time. An update is in progress for resource:
...function:meridian-w15-agent

── EXCERPT 3 · deploy.sh, first run on a fresh laptop ───────────
./deploy.sh: line 12: MERIDIAN_API_KEY: unbound variable
```

## Model answers

| # | Failure mode (the name) | First command | Why that command first |
|---|---|---|---|
| 1 | A company-wide AWS rule (a Service Control Policy, SCP) is denying public Lambda Function URLs — the deploy is fine, the org's guardrail is doing its job. | `aws lambda invoke --function-name meridian-w15-agent ...` (the signed, IAM-authenticated path — what `invoke.sh` auto-falls back to) | It discriminates: if the signed invoke works, the function is healthy and the block is org policy — you route around it, you don't redeploy. |
| 2 | Lambda updates are asynchronous — a second update landed while the first was still settling. Nothing is broken; you raced yourself. | `aws lambda wait function-updated --function-name meridian-w15-agent` | Waiting IS the fix; re-running immediately just re-collides. Any automation must wait between code and config updates. |
| 3 | `set -u` (fail on unset variable) caught a half-filled `.env` — the script's safety feature working, not a bug in the script. | `cat .env` (then fill in `MERIDIAN_API_KEY`) | The error names the missing variable; look at the config, don't touch the code. Fail-loud-and-early beat fail-weird-and-late. |

**Bonus (if someone finishes early, drop in chat):** the very first deploy of this stack
failed with an *AssumeRole* error that was gone on a retry ~8 seconds later. Name it.
(IAM — AWS's permission system — is eventually consistent; a fresh role takes seconds to
propagate. First command: just re-run `./deploy.sh`; the script now sleeps for propagation.)

## Grading criteria (say these in the debrief)

- **Named failure mode (1 pt each):** a mechanism you could put in an incident report —
  "org SCP blocks public URLs", "async update collision", "unset env var under `set -u`".
  "Permissions issue" / "AWS being weird" = 0.
- **Discriminating first command (1 pt each):** a command whose *output changes what you
  do next*. Redeploying for excerpt 1, editing the script for excerpt 3 = 0 — they act
  before diagnosing.
- **The reflex to reward out loud:** anyone who says "first I'd re-run `--mock`" — the
  isolate-logic-from-environment instinct from `DEPLOY_IT_YOURSELF.md` — gets named credit
  even though these three are all environmental.

## Debrief beats (3 min)

1. Read 3–4 answers by name; score against the table.
2. Land the pattern: **every one of these fixes was one line — once the failure had a
   name.** The hour is never in the fix; it's in the diagnosis. That's why the issues
   table exists and why you keep it.
3. Two of the three (1 and 3) are *guardrails working* — the org's rule and the script's
   `set -u`. Production failure ≠ something is broken; often it's something protecting you.
4. Point at the take-home: they will likely hit at least one of these for real in
   `DEPLOY_IT_YOURSELF.md` this week — now they've already rehearsed it.
