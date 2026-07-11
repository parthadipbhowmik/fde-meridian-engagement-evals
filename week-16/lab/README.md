# Week 16 Lab — The Meridian MCP Server + RBAC + the Two-Analyst Test

**Milestone produced:** **M3 — Integrated & access-controlled.**
**Marquee demo:** `mcp_demo.py` (in this folder) — a self-contained, runnable MCP server with
per-user scope enforcement and an append-only audit log, proven by the two-analyst test.

> Story: last week's pilot user said *"articulate and useless — it can't see our systems or
> who's asking."* Today you give the agent senses (the MCP door) and a badge (identity + RBAC).

---

## 0. See the demo first (2 min)

```bash
cd course/week-16/lab
python3 mcp_demo.py            # the two-analyst test, end to end
echo "exit code: $?"           # 0 = scope holds
```
Same question (`lookup_dispute(4417)`), two identities → **Analyst A (type_a) is allowed,
Analyst B (type_b) is denied**, and both calls land in the audit log. That is the M3
acceptance criterion in miniature. Read `mcp_demo.py` — it is ~120 lines and is the spec
you will re-implement against the live platform.

**$0 path:** the whole week runs locally — the MCP server + mock backends need no cloud.
Real-IdP OBO wiring (against your own OIDC provider) is stretch, not floor; the Meridian
platform's scoped per-analyst API keys simulate OBO, and the demo above proves the *logic*
with zero setup. The managed path (AgentCore Gateway/Identity) is described in
`../week-15/supplementary/agentcore.md`.

---

## Lab I — the MCP server (0:45–2:00)

Build **one** MCP server exposing four typed tools over three backends
(core-banking REST, ServiceNow-style tickets, policy doc store):

| Tool | Notes |
|---|---|
| `lookup_dispute(id)` | scope-checked; structured `not_found` error |
| `fetch_transactions(id)` | scope-checked |
| `create_ticket(...)` | **idempotency key** — must not double-post on retry |
| `search_policy(q)` | read-only, unscoped, still audited |

Requirements: typed args, **retry/backoff** on the flaky legacy backend, and **structured
errors the agent can reason about** (`{"error":"rate_limited","retry_after":2}`), never a raw 500.
- ✅ **Checkpoints 1–4:** paste each tool returning a typed result + its audit line.

Wire the real backends by swapping the in-memory dicts in `mcp_demo.py` for calls to the live
platform (`platform/agent/db.py` / the `/api/v1` REST API).

**Principle (W14 made real):** the agent calls only this one governed door. RBAC is enforced
in the **deterministic** MCP layer (and DB row-level security) — *never* in the LLM/prompt.

---

## Lab II — identity & RBAC (2:15–3:15)

1. **OAuth2 on-behalf-of (OBO):** the analyst signs in (any OIDC IdP — IAM Identity Center,
   Entra, Okta); the agent exchanges that token for one scoped to *that* analyst — no
   standing admin access (RFC 8693 token exchange).
2. **Agent identity:** "who is the agent acting as?" — managed form: AgentCore Identity
   (OAuth token vault); Meridian simulates it with scoped per-analyst API keys.
3. **Scope enforcement in the MCP layer:** `type_a` → only Type-A records (see `_authorize`).
4. **Audit:** every call writes `{acting_identity, scope, action, resource, decision}`.

### The two-analyst test (cold-called live)
Run the identical question under two differently-scoped accounts; verify different,
correctly-filtered answers **and** matching audit entries:
```bash
python3 mcp_demo.py 4417     # Type-A dispute: A allowed, B denied
```
- ✅ **Checkpoint 5:** paste both responses + both audit entries.
- **Poll:** *Where should the filter live — agent, MCP, or system of record?* (Answer: all
  three; defense in depth. The prompt is advisory, the MCP scope check and DB RLS are enforced.)

---

## Lab III — a real integration through the door: Slack (3:00–3:15)

The pilot user wanted the agent to *do* something when it escalates, not just
write a row. So wire ONE high-impact, free integration: when the agent hands a
hard dispute to a human, it **pings the on-call analyst in Slack** — through the
same governed MCP door, scope-checked and audited like every other tool.

```bash
python3 slack_integration_demo.py            # mock: RBAC + all 5 failure simulations
python3 slack_integration_demo.py --simulate rate_limit
```

The whole point is the second lesson: **real integrations fail, and you design
for that.** The demo injects the failures you actually hit in production and
shows the handling pattern for each:

| Problem (injected) | What you'd see in prod | How the door handles it |
|---|---|---|
| `rate_limit` | Slack returns HTTP 429 | exponential **backoff + retry** |
| `expired_webhook` | 404 invalid_token (rotated cred) | **graceful fallback** → Ops Console ticket (escalation never lost) |
| `timeout` | the request hangs | per-call timeout → **circuit breaker** opens → short-circuit to fallback |
| `duplicate` | the agent retries the whole step | **idempotency key** → on-call paged once, not twice |
| `schema_drift` | Slack changes a response field | **defensive parse** → flag, don't crash |

Plus RBAC: a `type_b` analyst trying to escalate a Type-A dispute is **denied at
the door** with an audit row — Slack is never even called. All of this hardening
lives in the **deterministic integration layer**, never in the model.

**Run it for real (free, ~2 min):** create a free Slack workspace, add the
*Incoming Webhooks* app, copy the URL (see
[api.slack.com/messaging/webhooks](https://api.slack.com/messaging/webhooks)):
```bash
export SLACK_WEBHOOK_URL="https://hooks.slack.com/services/…"
python3 slack_integration_demo.py --real     # a real escalation card lands in your channel
```

- ✅ **Checkpoint 6 (stretch):** paste the `PROBLEM: … → HANDLED: …` summary, or a
  screenshot of the escalation card in your own Slack.

---

## Definition of done (M3 floor)
- [ ] Agent answers dispute queries **through the MCP server** bridging ≥2 systems.
- [ ] Per-user RBAC enforced + audit logging.
- [ ] **The two-analyst test passes in your own deployment** (different answers + matching audit).

**Stretch:** a third backend; webhook-driven ticket updates; deny-by-default with explicit grants.
Full graded checklist: `milestone-M3-integration.md` (this folder).

> Cliffhanger → W17: overnight, a prompt-injection in a policy doc exfiltrates data and the agent
> mis-cites a Reg E deadline. Priya: *"Prove this can't happen, or we don't go live."*
