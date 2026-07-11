# Milestone M3 — Integrated & Access-Controlled (graded checklist)

**Due:** before Week 17 class. **Builds on:** M2 (your agent pipeline in CI).
**The acceptance criterion, in one sentence:** *the two-analyst test passes in YOUR
build — same question, two scoped identities, correctly-filtered different answers,
with matching audit rows.*

Everything in the floor runs **offline with stdlib Python** — extend
`lab/mcp_demo.py` in your capstone repo. No cloud account, key, or IdP is required to
pass. (Mock-mode evidence is worth exactly as much as live evidence at the floor, same
rule as M2.)

---

## Floor — Operator tier (all required)

- [ ] **The governed door exists.** One MCP-shaped server module; your M2 agent reaches
  *every* backend through it. Grader check: no direct backend import/call anywhere in
  your agent code — only the server's typed tools.
- [ ] **Four typed tools** — `lookup_dispute`, `fetch_transactions`, `create_ticket`,
  `search_policy` — each returning typed results and **structured errors**
  (`{"error": "not_found", …}`, `{"error": "rate_limited", "retry_after": …}`); never a
  raw exception or a 500 to the caller.
- [ ] **Idempotent writes.** `create_ticket` accepts an idempotency key; the same key
  twice returns the original ticket marked as a replay. Evidence: both responses pasted,
  same `ticket_id`.
- [ ] **Retry with backoff** against the provided flaky backend; evidence: the retry log
  lines (attempt → backoff → success).
- [ ] **Scope enforced in the deterministic layer.** An `_authorize`-shaped gate that
  (1) writes the audit row for allow AND deny, (2) raises on deny. Prompt-level
  instructions may exist but the grader will test by calling the tool directly —
  the gate must hold with no model in the loop.
- [ ] **The two-analyst test passes.** Runnable one-liner in your repo (e.g.
  `python -m yourpkg.two_analyst_test`) producing: both answers (one allowed, one
  `403 DENIED — … may not access …`) + both audit JSON rows + a final
  `PASS — scope holds` line, exiting 0/1.
- [ ] **Audit log is append-only and complete**: `{acting_identity, scope, action,
  resource, decision}` on every tool call, denials included, `search_policy` audited
  even though unscoped.
- [ ] **README section "M3"**: a 10-line explanation of *where* scope is enforced and
  *why not in the prompt* — in your own words.

## Builder tier (floor + any 2)

- [ ] **Live-platform bridge:** the same four tools backed by the deployed Meridian
  `/api/v1` (your issued `mrdn_…` key) instead of the in-memory dicts — and the
  two-analyst proof shown against production (200 vs `forbidden_scope` 403) with the
  audit visible via `/api/v1/audit`.
- [ ] **Jailbreak demonstration:** a scripted "model" that requests out-of-scope data;
  show the gate refusing + the deny row (notebook §6 shape) in your README.
- [ ] **Deny-by-default:** invert the gate — nothing is allowed unless a grant exists;
  show the grants table and one test proving an ungranted scope is refused.
- [ ] **A real external integration through the door (Slack).** Wire `notify_slack`
  as a scoped, audited MCP tool that pings on-call when the agent escalates, with
  **≥2 failure modes handled** (from: backoff on 429, fallback on expired webhook,
  circuit breaker on timeout, idempotent de-dupe, defensive parse). Evidence: the
  `PROBLEM: … → HANDLED: …` run summary, or a screenshot of the escalation card in
  your own free Slack workspace. Extend `lab/slack_integration_demo.py`.
- [ ] **Webhook or third backend** integrated through the same door, same contract.

## Architect tier (Builder + any 1)

- [ ] **AgentCore Gateway plan:** a written config mapping your OpenAPI/tool surface to
  Gateway (target spec, auth mode, which tools remain hand-built and why) — the
  "managed door" decision defended in ≤1 page.
- [ ] **OBO with a real IdP:** actual OAuth2 token exchange against any OIDC provider
  (IAM Identity Center / Entra / Okta / Keycloak), the exchanged token's scope driving
  `_authorize`.
- [ ] **Injection containment test:** feed the W15 poisoned chunk (121) through your
  retrieval into a scripted agent and show the layered outcome — quarantined at input,
  AND out-of-scope fetch refused at the gate if the quarantine is bypassed.

---

## What the grader runs (no judgment calls)

```bash
pytest -q                       # your suite stays green
python -m yourpkg.two_analyst_test ; echo $?   # 0, with PASS line + audit rows
grep -rn "import .*backend" agent/            # no direct backend access from agent code
```

**Common failure modes (from past cohorts of similar material):** scope checked in the
prompt only (automatic fail — the CISO clip explains why); audit written only on allow;
idempotency implemented as "ignore duplicates silently" (the replay must RETURN the
original); structured errors that are just strings (must be machine-parseable dicts).
