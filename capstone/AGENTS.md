# AGENTS.md — capstone dossier context (for AI pair tools)

This folder is the learner's own deliverable: the Meridian Engagement Dossier,
one evolving repo, one milestone per week (M0–M4, extensions E1/E2). By W17 it
is the learner's FDE interview portfolio. The learner-repo root `AGENTS.md`
holds the full repo map and invariants; this file adds the capstone-specific
rules.

## Rules for assistants working here

1. **Human-authored, always:** `DECISIONS.md`, the M0 charter, the SoW, risk
   register, RCAs, and runbook decisions. Scaffold `src/` and `evals/`
   plumbing; draft questions for the human, not text for judgment files.
2. **Never copy the reference agent** (`../agent` in the learner repo) into
   `src/` — graders diff for it. Read it, learn from it, rebuild it.
3. **Mock floor:** no milestone may require a paid key or live cloud to pass.
   Every eval and demo keeps a `--mock`/offline path.

## How milestones land — one PR each

Branch → build → gate green → `gh pr create` → merge on green. The merged-PR
trail is the delivery history.

| Milestone | Branch | PR title |
|---|---|---|
| M0 charter | `m0-charter` | `M0: engagement charter` |
| M1 SoW + architecture | `m1-sow-arch` | `M1: SoW + architecture pack` |
| M2 agent in CI | `m2-build` | `M2: agent pipeline` |
| M3 integrated + RBAC | `m3-integrate` | `M3: governed door` |
| M4 prove + handover | `m4-prove` | `M4: proof kit + handover` |

The CI eval gate (`.github/workflows/eval-gate.yml` at the repo root) runs on
every PR and is the arbiter: no green gate, no merge, no milestone.
