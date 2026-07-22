# The Meridian Engagement — learner repo

You are the forward-deployed engineering team of **Forgepoint AI**, deployed
into **Meridian Bank**: a mid-size US regional bank drowning in payment
disputes — 12.8% of them breaching the Regulation E clock. Over five weeks you
scope it, sell it, build it, integrate it, and prove it. This repo is the
BUILD: every demo you watched in class, runnable and deployable by you.

**The live platform** (the "client's" system of record):
https://ik-fde-casestudy-bank.vercel.app — Ops Console + REST API (`/api/v1`).
Login for the console is issued with your credentials; the API key comes from
the instructor (one per learner, scoped like a real analyst's).

## Rules of the road

1. **Everything runs offline first.** Every demo and lab has a `--mock` mode:
   zero network, zero keys, $0. Mock output is worth exactly as much as live
   output at the milestone floor. Start there, always.
2. **Deploy it yourself.** Nothing here needs the class account. Any AWS
   account with Bedrock model access (Claude Haiku 4.5 is enough) runs the
   live path; `week-15/DEPLOY_IT_YOURSELF.md` walks the Lambda deploy
   end-to-end, and `week-15/demo/deploy/agentcore/` is the same agent on
   Amazon Bedrock AgentCore Runtime.
3. **Never commit a key.** Copy `.env.example`, fill your own values, keep
   `.env` out of git (already ignored).

## Quickstart (10 minutes, no cloud)

```bash
gh repo fork InfinitelyAsymptotic/ik-fde-meridian-engagement --clone
cd ik-fde-meridian-engagement
pip install -r requirements.txt && pip install -e agent/
make verify                      # toolchain + data + platform reachability
cd week-15/demo && python3 demo2_pipeline.py --mock   # the whole game, offline
```

(No `gh` yet? Plain `git clone` works — but the fork-and-PR loop below is the
graded workflow, and the GitHub CLI is how the industry drives it:
https://cli.github.com)

## How work lands: the PR loop

Every milestone is one branch and one pull request on YOUR fork — the same
loop you'd run on any production team:

```bash
git checkout -b m2-build           # one branch per milestone (m0-charter … m4-prove)
# … build, with your AI pair — see AGENTS.md …
make verify                        # green before you push, always
git add -A && git commit -m "M2: triage→evidence→policy pipeline + guardrails"
git push -u origin m2-build
gh pr create --title "M2: agent pipeline" --body "evidence in capstone/M2-build/"
```

This repo ships a **live CI gate** (`.github/workflows/eval-gate.yml`): every
PR runs the smoke eval on the mock brain ($0, deterministic) plus the unit
tests, and a red gate blocks the merge. Merge when green; the merged-PR trail
is your delivery history — interviewers read it.

## Week map

| Week | Theme | Start here | Your milestone |
|---|---|---|---|
| 13 | Discovery & scoping | `week-13/` (case packet) | M0 Engagement Charter |
| 14 | SoW, pricing, architecture | `week-14/` (templates + calculator) | M1 SoW + Architecture |
| 15 | Building production agents | `week-15/demo/` then `lab/` | M2 Agent in CI |
| 16 | Integration, MCP, RBAC | `week-16/lab/mcp_demo.py` | M3 Integrated + RBAC |
| 17 | Evals, observability, handover | `week-17/lab/` (golden gate) | M4 Capstone complete |

The **capstone** lives in `capstone/` — one evolving repo, M0→M4, graded
against each milestone's checklist. `agent/` is the reference pipeline your
build is measured against (and the engine of the 150-case golden suite:
`make golden`).

## Deploy-it-yourself paths

- **AWS Lambda** (visible, minimal): `week-15/DEPLOY_IT_YOURSELF.md` — IAM
  role → function → invoke → teardown, with the 8 real deployment issues we
  hit and how to read them.
- **Amazon Bedrock AgentCore Runtime** (managed): `week-15/demo/deploy/agentcore/`
  — the same pipeline, 3-line wrapper, `agentcore configure && agentcore deploy`.
- **Cost discipline:** tear down after every session (`teardown.sh`,
  `agentcore destroy`). Nothing in this course needs an idle deployment, and
  idle deployments are silent burn.

## Work with an AI pair

Use Claude Code / Codex / Cursor throughout — for scaffolding, debugging, and
explaining unfamiliar code. That is how FDEs actually work. **`AGENTS.md` is
the contract**: it gives your assistant the repo map, the hard invariants
(mock floor, no keys in git, judgment stays human), and the commands to verify
with — point your tool at it first. Two habits: make the AI cite the file it
changed (review every diff), and keep your DECISIONS.md in `capstone/` — the
judgment stays yours.

## Repo hygiene

`agent/` and the demos are reference implementations — read them, run them,
then build YOUR versions in `capstone/`. Copy-pasting the reference into the
capstone defeats the point and the graders check for it.

