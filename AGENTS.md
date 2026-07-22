# AGENTS.md — agent context for the Meridian Engagement repo

Canonical context for AI coding assistants (Claude Code, Codex, Copilot,
Cursor) working in this repo — and the fastest map for humans. If an
instruction here conflicts with something an assistant infers, this file wins.

## What this repo is

The build side of a five-week forward-deployed-engineering engagement:
**Forgepoint AI** (you) deployed into **Meridian Bank** to fix a payment-dispute
backlog breaching the Regulation E clock. Class demos live here runnable; the
learner's own deliverable grows in `capstone/` and is graded milestone by
milestone (M0–M4) via pull requests.

## Hard invariants — never break these

1. **The mock floor is sacred.** Every demo, lab, and eval keeps a `--mock`
   path: zero network, zero keys, $0. `make verify` must stay green after any
   change. A milestone can never require a paid key to pass.
2. **Never commit a credential.** `.env` is gitignored; only `.env.example`
   placeholders ship. Meridian keys look like `mrdn_…`; anything out of an AWS
   credentials CSV (access-key id, secret) is radioactive — if one appears in
   a diff, stop and strip it.
3. **Judgment artifacts are human-authored.** `capstone/DECISIONS.md`, the M0
   charter, the SoW, RCAs, and runbook decisions must be written by the
   learner. Assistants scaffold code and explain; they do not author judgment.
4. **Never copy `agent/` into `capstone/src/`.** It is the reference
   implementation the learner's build is measured against; graders diff for
   copy-paste.

## Repo map

| Path | What it is |
|---|---|
| `agent/` | Reference pipeline (`meridian_agent`) + 150-case golden suite + tests |
| `capstone/` | The learner's dossier: M0–M4 milestone folders, `src/`, `evals/`, `DECISIONS.md` |
| `week-13/`, `week-14/` | Judgment weeks: case packet, SoW/pricing templates (no code) |
| `week-15/` | Agent build: demos, `DEPLOY_IT_YOURSELF.md`, `demo/deploy/` (Lambda) + `demo/deploy/agentcore/` (AgentCore Runtime) |
| `week-16/` | Integration: `lab/mcp_demo.py` (MCP door, RBAC, audit), Slack door |
| `week-17/` | Proof: golden gate, promptfoo pair, `lab/incident_drill.py` |
| `.github/workflows/eval-gate.yml` | CI gate: smoke eval + tests on every PR |

## Locked stack (do not substitute)

OpenAI **Agents SDK** for orchestration; models on **AWS Bedrock**
(Claude Haiku 4.5 fast / Sonnet 4.5 smart) through the **LiteLLM** bridge
(`bedrock/converse/…` ids, streaming on). Deploy paths: **AWS Lambda**
(`week-15/demo/deploy/`) and **Amazon Bedrock AgentCore Runtime**
(`week-15/demo/deploy/agentcore/`). Platform API: `MERIDIAN_BASE_URL`
(`/api/v1`, Bearer `mrdn_…` key, Idempotency-Key on writes).

## Command reference

```bash
make verify                # $0 smoke: toolchain + 10-case golden + reachability
make test                  # agent unit tests
make golden                # full 150-case golden gate, mock
PYTHONPATH=agent/src python3 -m meridian_agent run --dispute 29 --mock
PYTHONPATH=agent/src python3 -m meridian_agent disputes
PYTHONPATH=agent/src python3 -m meridian_agent eval --suite smoke --disputes 1-20 --min-pass 0.9 --mock
make deploy | invoke | teardown             # Lambda ladder (own AWS creds)
make agentcore-deploy | agentcore-invoke | agentcore-destroy   # AgentCore ladder
```

## Milestones → folder → gate

| Milestone | Week | Folder | Graded checklist | Gate |
|---|---|---|---|---|
| M0 charter | 13 | `capstone/M0-charter/` | `week-13` case packet brief | human review |
| M1 SoW + architecture | 14 | `capstone/M1-sow-arch/` | `week-14` templates | human review |
| M2 agent in CI | 15 | `capstone/M2-build/` | `week-15/lab/milestone-M2-agent.md` | smoke eval ≥0.9, PR gate green |
| M3 integrated + RBAC | 16 | `capstone/M3-integrate/` | `week-16/lab/milestone-M3-integration.md` | two-analyst test PASS |
| M4 prove + handover | 17 | `capstone/M4-prove/` | `week-17/lab/milestone-M4-capstone.md` | golden ≥0.95, zero ADV-* fails |

## How work lands — one PR per milestone

```bash
git checkout -b m2-build            # m0-charter, m1-sow-arch, m2-build, m3-integrate, m4-prove
# build; keep DECISIONS.md honest as you go
make verify                         # green BEFORE pushing, always
git push -u origin m2-build
gh pr create --title "M2: agent pipeline" --body "evidence in capstone/M2-build/"
# the eval-gate workflow runs on the PR; merge only when green
```

## Working with an AI pair — the contract

- Assistants may scaffold, refactor, debug, and explain anything in `src/`,
  `evals/`, and lab extensions. They must respect the invariants above.
- The learner reviews **every** diff; make the assistant cite the file it
  changed. Un-reviewed AI code that breaks the gate is the learner's failure.
- The CI eval gate is the arbiter: no green gate, no merge, no milestone.
- When an assistant is unsure whether something is judgment or plumbing:
  if it ends up in `DECISIONS.md`, a charter, an RCA, or a runbook, it is
  judgment — draft questions for the human, not text for the file.

## Before claiming any task done

Run `make verify` (and `make test` if `agent/` or `capstone/src/` changed).
For milestone work, run that milestone's gate from the table above. Green
output is the claim; paste it.
