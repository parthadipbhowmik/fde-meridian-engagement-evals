# AgentCore Observability — the auditor's view of the W15 deploy

**W17 supplementary · ~5 min.** In W15, `demo2` printed spans by hand
(`trace.py`-style console lines) and the AgentCore deploy wired the managed
version: OTel traces of every model call, tool call, and handoff, delivered to
CloudWatch. This page is where the W17 auditor goes looking for them. The
concepts live in `course/week-15/supplementary/agentcore.md` §3c; this is the
command card.

## What the verified deploy vended (2026-07-12 capture)

From `course/week-15/demo/logs/deploy_agentcore.txt`, the deploy created and
wired, without being asked:

- log groups per resource —
  `/aws/vendedlogs/bedrock-agentcore/memory/APPLICATION_LOGS/meridian_triage_mem-tgHNJ3Ag5Q`
  and `/aws/bedrock-agentcore/runtimes/meridian_triage-od4fT79qSQ-DEFAULT`
- X-Ray trace segment destination → CloudWatch Logs ("Transaction Search
  configured"), with a documented ~10–15 min PENDING window on first launch
- the **GenAI Observability dashboard**:
  `https://console.aws.amazon.com/cloudwatch/home?region=us-east-1#gen-ai-observability/agent-core`

## The two commands an auditor runs

```bash
aws logs tail /aws/bedrock-agentcore/runtimes/<runtime-id>-DEFAULT \
  --log-stream-name-prefix "<yyyy/mm/dd>/[runtime-logs" --follow

aws logs tail /aws/bedrock-agentcore/runtimes/<runtime-id>-DEFAULT \
  --log-stream-names "otel-rt-logs" --since 1h
```

The first is the agent's own stdout/stderr (your spans, your guardrail
verdicts); the second is the OTel export stream — the machine-readable version
of the same story. `<runtime-id>` is printed by `agentcore deploy`
(`meridian_triage-od4fT79qSQ` in the capture).

## Why W17 cares

This is the W15 lesson, productized: when the client asks *"prove the agent
didn't breach the SLA at 3 a.m."*, the answer is a trace query, not a shrug.
The eval gate (`meridian-agent eval`) says the agent *should* behave; the
trace stream shows what it *did*. A handover runbook that lists these two
commands plus the dashboard URL passes the auditor test; one that says "check
the logs" does not.

## Account status

Live tailing requires the runtime to exist and your identity to have
CloudWatch + AgentCore access. The IK shared key currently has an explicit
deny on `bedrock-agentcore:*` (see `course/week-16/lab/agentcore_gateway/logs/`
for the captured denial); the 2026-07-12 capture above is the verified
evidence of record. On your own account, deploy the W15 runtime and these
commands work as written.
