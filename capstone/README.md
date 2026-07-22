# The Meridian Engagement Dossier — your capstone repo

This is your single evolving repo for the whole engagement. Each week lands a milestone
on the system you already own. By W17 this repo **is** your FDE interview portfolio.

## Structure

```
M0-charter/        W13 — engagement charter (problem, eval-anchored criteria, RACI, integration inventory)
M1-sow-arch/       W14 — 2-page SoW, architecture pack, pricing model, risk register
M2-build/          W15 — triage→evidence→policy agent pipeline, CI smoke-eval gate
M3-integrate/      W16 — MCP server (≥2 systems), OAuth2 OBO, per-user RBAC, audit log
M4-prove/          W17 — eval deploy gate, dashboards, RCA, runbook, steering-committee deck
E1-risk-scout/     W18 — research agent (extension)
E2-analyst/        W19 — text-to-SQL agent (extension)
DECISIONS.md       running architecture/scoping decision log — start it in W13, never stop
src/               your agent code (grows W15→W19)
evals/             your golden sets + eval suite (scoped at discovery, built by W17)
```

## Tiers (self-select your depth)

| Tier | Bar |
|---|---|
| **Operator** | All milestone floors green; dossier complete. "I can run the FDE playbook." |
| **Builder** | + leaderboard participation, ≥1 stretch goal/week, one extension. Strong mid-level FDE. |
| **Architect** | + multi-tenant variant, authored adversarial evals, both extensions, top-quartile leaderboard. |

## The platform you build against

Your agent integrates against the live **Meridian Bank** platform (credentials issued
separately). Set `MERIDIAN_BASE_URL` to the hosted API, or run the local fallback
(`platform/db` Docker) for the $0/offline path. Same contract either way.

## How milestones land — one PR each

Every milestone is one branch and one pull request on your fork, merged only when
the CI eval gate is green — the same loop production teams run:

```bash
git checkout -b m2-build                 # m0-charter, m1-sow-arch, m2-build, m3-integrate, m4-prove
make verify                              # green before you push, always
git push -u origin m2-build
gh pr create --title "M2: agent pipeline" --body "evidence in capstone/M2-build/"
```

The merged-PR trail is your delivery history — graders and interviewers read it.

## Working with an AI pair

You are encouraged to use **Claude Code** or **Codex** for ideation, scaffolding, and
debugging throughout. The skill being graded is FDE judgment (scope, evals, trust
boundaries), not typing speed. Use the tools the way a real FDE does, and keep your
DECISIONS.md honest about what you chose and why. `AGENTS.md` (here and at the repo
root) is the contract your assistant should load first: what it may scaffold, what
stays human-authored, and the gates that arbitrate. The CI eval gate decides merges —
an assistant that can't keep it green isn't helping.
