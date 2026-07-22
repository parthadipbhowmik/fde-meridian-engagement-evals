# Milestone M3 — Integrated & Access-Controlled (graded checklist)

*(Plain-words key for every term used below: see the top of `README.md` in this folder —
idempotent = safe to retry; RBAC = access rules by role; OBO = the agent borrows the
signed-in analyst's permissions; IdP = the company's login system; webhook = the other
system calls you; enumeration = probing ids to learn which exist.)*

**Due:** before Week 17 class. **Builds on:** M2 (your agent pipeline in CI).
**The acceptance criterion, in one sentence:** *the two-analyst test passes in YOUR
build — same question, two scoped identities, correctly-filtered different answers,
with matching audit rows.*

Everything in the floor runs **offline with stdlib Python** — extend
`lab/mcp_demo.py` in your capstone repo, which lives in the learner repo
(https://github.com/InfinitelyAsymptotic/ik-fde-meridian-engagement — clone,
`make verify`, run `week-16/lab/mcp_demo.py`, build M3 there). No cloud account, key, or
IdP is required to pass. (Mock-mode evidence is worth exactly as much as live evidence at
the floor, same rule as M2.)

**Leaderboard (W15→W17, $5 total budget, hidden eval):** still running — mid-standings
were shown in class; integration week is where budgets die (a retry storm without
idempotency double-spends). Full rules: `../../week-15/lab/leaderboard.md`.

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
- [ ] **Retry with backoff** against the provided flaky backend (`FlakyLegacyCore` in
  `lab/mcp_demo.py` — 503 on the first call, healthy after); evidence: the retry log
  lines (attempt → backoff → success), e.g.
  `attempt 1: 503 legacy core unavailable → backoff 0.05s, retrying`.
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
  audit visible via `/api/v1/audit`. The provided reference is `lab/mcp_demo.py --live`
  (note the live seed's ids differ from the lab narrative: 29 is the seeded Type-A
  dispute from W15; 4417 lives in the offline mock).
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
- [ ] **OBO with a real IdP:** the real borrow — an actual OAuth2 token exchange against
  any OIDC login system (IAM Identity Center / Okta / Keycloak), the exchanged token's
  scope driving `_authorize`.
- [ ] **Injection containment test:** feed the W15 poisoned chunk (121) through your
  retrieval into a scripted agent and show the layered outcome — quarantined at input,
  AND out-of-scope fetch refused at the gate if the quarantine is bypassed.

---

## Submission

One pull request per milestone:

```bash
git checkout -b m3-integrate
make verify && python -m yourpkg.two_analyst_test   # both green locally first
git push -u origin m3-integrate
gh pr create --title "M3: governed door" \
  --body "Two-analyst PASS — evidence in capstone/M3-integrate/. Tier claimed: <Operator|Builder|Architect>"
```

The eval gate must stay green on the PR — your M2 pipeline keeps passing while
the door goes in; that is the point of the gate. Merge when green, then post the
pod-channel update: the `PASS — scope holds` line + your most interesting deny row.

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
