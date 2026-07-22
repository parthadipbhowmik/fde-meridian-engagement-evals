# Milestone M2 — Working Agent in CI

*(CI = continuous integration — the automated checks that run on every code change; your
eval gate runs there and blocks the merge when it fails.)*

**Capstone:** The Meridian Engagement Dossier · **Milestone 2 of 4 (+2 extensions)**
**Due:** before Week 16
**Effort:** ~4–6 hours
**Stack note:** OpenAI Agents SDK; models on Bedrock (Claude Haiku 4.5 / Sonnet 4.5) via
LiteLLM **or** the mock brain. **Cost: $0 required** — mock mode grades identically; a
live Bedrock run is optional polish, never a prerequisite. **CI runs on the mock brain,
always** (a merge gate that needs a cloud key is a merge gate that flakes).

---

## The assignment

The SoW is signed and the CISO's synthetic-data constraint is in force. Turn the W14
acceptance criteria into a **running, guarded, CI-gated agent pipeline** whose output
lands in the Meridian product. You watched the instructor do all of this in the demos
(`course/week-15/demo/`); now it's yours, in your capstone repo under
`meridian-engagement/agent/`.

**Your starting point is the learner repo:**
`https://github.com/InfinitelyAsymptotic/ik-fde-meridian-engagement` —
**clone → `make verify` → run `--mock` tonight → deploy yourself
(`DEPLOY_IT_YOURSELF.md`)**. Everything in it runs `--mock` for $0; deploying to your
own AWS is the stretch, never the floor.

Two design promises from earlier weeks are graded here, by name:
- the Head of Ops (W13): *automate the boring 80%, put the hard 20% in front of a human
  with the evidence gathered* → your human-handoff path is mandatory, not stretch.
- the security questionnaire (W14, items #9/#10): quarantine of untrusted content, and
  no uncited money-moving claim → your two guardrails.

Keep committing to `DECISIONS.md` as you go — routing choices, guardrail thresholds,
and anything you deliberately deferred. The history is part of the grade.

---

## The floor (everyone passes this) — Operator tier

**Pipeline**
- [ ] Triage, Evidence, and Policy agents exist as **separate agents with explicit
      handoffs** (not one mega-prompt)
- [ ] Model routing declared: fast model on Triage/Evidence, smart model on Policy —
      or a written `DECISIONS.md` entry defending a different split
- [ ] Tools read from the Meridian API (scoped `mrdn_…` key) **or** the bundled fixture
      in mock mode, behind one seam (`MeridianData`-style)
- [ ] Works end-to-end in **mock mode with zero network/keys**: `--mock` run completes
      and prints a `RECOMMENDATION:` line

**Guardrails (both, firing demonstrably)**
- [ ] Input guardrail: injection-marked policy chunk is quarantined before model context
      (test may use the fixture's planted chunk 121)
- [ ] Output guardrail: a money-moving claim without a `[chunk NN]` citation is blocked
      and re-routed to the human path (a `--tripwire`-style forcing flag is the accepted
      way to prove it)

**The circle**
- [ ] The recommendation lands as a ticket via `POST /api/v1/disputes/:id/tickets`
      with an **Idempotency-Key**; replay with the same key returns the same ticket
      (`idempotent_replay: true` captured)
- [ ] Screenshot of your ticket visible in the Ops Console dispute page, committed to
      the repo (`m2/evidence/`)

**The gate**
- [ ] Smoke eval (≥20 cases) with `--min-pass 0.9` wired as a **required CI check** on
      PRs, running the **mock brain**; one green run linked or screenshotted. The
      learner repo ships this working (`.github/workflows/eval-gate.yml` runs on every
      PR of your fork) — your job is to keep it green, or adapt it to your own package.
- [ ] `pytest` green (≥1 test per guardrail + 1 pipeline test)

**The deploy ladder (floor = local; live = your own AWS account)**
- [ ] Walk the AgentCore Runtime ladder in `demo/deploy/agentcore/`: run the same
      pipeline locally first (the 3-line `BedrockAgentCoreApp` wrapper serving
      `POST /invocations` — that folder's README walks the $0 path), and check your
      run against the verbatim reference log `demo/logs/deploy_agentcore.txt`.
      On your own AWS account, the live ladder is
      `agentcore configure -dt direct_code_deploy` → `agentcore deploy` →
      `agentcore invoke '{"dispute_id": 29}'` → `agentcore destroy`
      (or `make agentcore-deploy / agentcore-invoke / agentcore-destroy`).
      Evidence: your local capture — or live invoke output + destroy line — in
      `m2/evidence/agentcore.txt`

**Observability**
- [ ] A full run is reconstructable after the fact: SDK tracing on, or printed spans
      captured to a file committed as `m2/evidence/trace.txt`
- [ ] Session state survives a restart (resume output captured)

## Stretch — Builder tier (any two)

- [ ] **Live Bedrock run:** the same pipeline on Haiku/Sonnet 4.5 (streamed — remember
      streaming is the default), trace committed
- [ ] **Cost table:** `activity-cost-routing.md` recomputed with YOUR token counts from
      traces; routing table + defense in `DECISIONS.md`
- [ ] **Strands port:** Triage rebuilt in Strands Agents + the changed/unchanged table
      in `portability.md`
- [ ] **Second domain:** `portability.md` maps your pipeline onto a non-banking domain
      (the generalization drill, completed for your industry)

## Stretch — Architect tier (any two, on top of Builder)

- [ ] **Deployed circle:** `deploy.sh` on your own AWS account → `invoke.sh` →
      Ops Console screenshot → **teardown.sh, stated explicitly in the submission**
      (an un-torn-down deploy costs the tier)
- [ ] **AgentCore deploy, live (your own account):** the floor's ladder run for real —
      `agentcore deploy` → `agentcore invoke '{"dispute_id": 29}'` → `agentcore destroy`
      (no container/CodeBuild/ECR; direct code deploy) — submit invoke output + destroy
      line + one paragraph on Meridian's Lambda→AgentCore graduation trigger
- [ ] **Guardrail depth:** a third guardrail with a written failure-mode analysis
      (trigger → action → prevented event), e.g. the deadline-table check
- [ ] **Leaderboard entry:** hidden-eval submission inside the $5 cumulative budget
      with your routing defense attached — full rules, reporting format, and the $0
      mock division: `leaderboard.md` (this folder)

---

## Grading notes (how a grader applies this without judgment calls)

Every checkbox is pass/fail on an artifact: a command that exits 0, a committed file, a
screenshot, or a green CI link. "It should work" passes nothing. Mock-mode evidence is
worth exactly as much as live evidence for the floor. Tiers: floor = Operator;
floor + 2 Builder boxes = Builder; Builder + 2 Architect boxes = Architect.

## How this connects forward

| M2 artifact | Becomes, later |
|---|---|
| The two guardrails | W16's prompt-injection incident is survived (or not) by these |
| Scoped-key write path + audit rows | W16 identity: the same seam gets access rules by role (RBAC), the agent borrowing the signed-in analyst's permissions (OBO), and row-level security (RLS) |
| Smoke eval gate | W17's 150-case golden set + adversarial deploy gate |
| Routing table + $ discipline | W17 cost review at handover; leaderboard standing |
| Trace evidence | W17 observability + the incident post-mortem |

## Submission

One pull request per milestone — the production loop is the graded loop:

```bash
git checkout -b m2-build            # if you didn't branch at the start, branch now
make verify                         # local green first, always
git push -u origin m2-build
gh pr create --title "M2: agent pipeline" \
  --body "Floor complete — evidence in capstone/M2-build/. Tier claimed: <Operator|Builder|Architect>"
```

The eval gate must be green on the PR — that green check **is** your CI-gate
evidence for the floor. Merge it yourself once green; the merged PR link is what
you submit.

Then post the 5-line update in your pod channel:
1. Mock run: `RECOMMENDATION:` line · 2. The guardrail you're most confident in ·
3. Your ticket id in the Ops Console · 4. The merged PR link (gate green) · 5. One
open question for office hours.
