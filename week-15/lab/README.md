# Week 15 Lab — Build the Production Agent + the CI Eval Gate (take-home → M2)

*(CI = continuous integration — the automated checks that run on every code change. "Agent in CI" means: your agent's eval suite runs automatically and blocks a merge when it fails.)*

**Milestone produced:** **M2 — Working agent in CI** (graded against `milestone-M2-agent.md`).
**Format note (this changed):** in class you *watched* the demos — nobody coded along. This
lab is where you build it yourself, at home, with the same fallbacks the instructor used.
**Start by cloning the learner repo:**
`https://github.com/InfinitelyAsymptotic/ik-fde-meridian-engagement` — clone →
`make verify` → run everything `--mock` tonight for $0 → deploy yourself when ready
(`DEPLOY_IT_YOURSELF.md`, on your own AWS).
**You build on:** the demo reference in `../demo/` (in the learner repo: `week-15/demo/`;
runs everywhere with `--mock`), the reference agent at `platform/agent`
(`meridian_agent` — `agent/` in the learner repo), and the live seeded platform at
`https://ik-fde-casestudy-bank.vercel.app` (`/api/v1`, your issued `mrdn_…` key).

> Story: the SoW is signed; the CISO's constraint stands — *synthetic data only until the
> controls review passes.* You build against the seeded sandbox. The CIO's bar also stands:
> the result must land **in the product**, not in a notebook.

---

## 0. Setup (10 min)

```bash
cd course/week-15/demo
cp .env.example .env            # paste your issued MERIDIAN_API_KEY
python3 demo2_pipeline.py --mock          # must run clean before anything else
```

Then, if you have AWS credentials (optional — everything grades in mock too):

```bash
export AWS_ACCESS_KEY_ID=... AWS_SECRET_ACCESS_KEY=... AWS_DEFAULT_REGION=us-east-1
python3 demo1_primitives.py               # live Bedrock smoke test
```

**Two facts about restrictive Bedrock environments** (they will bite you if you skip this):
1. **Streaming only.** Enterprise IAM policies often allow `InvokeModelWithResponseStream`, not plain
   `InvokeModel`. Always use `Runner.run_streamed(...)` (Agents SDK) / `streaming=True`
   (Strands) / `converse_stream` (boto3). A non-streamed call = AccessDenied.
2. **`litellm.modify_params = True`** before any Agents SDK run. Bedrock rejects requests
   whose history contains tool calls unless a `tools` param is present; LiteLLM patches
   this only when you opt in. (This is the cross-provider "last 5%" from class.)

Models: `MODEL_FAST` = Claude Haiku 4.5 (default everywhere), `MODEL_SMART` = Claude
Sonnet 4.5 (the money step only). A newer/smarter model is a one-line `.env` swap
(`MODEL_SMART`), never a code change — that's the routing seam working.

**$0 path:** every task below has a `--mock` route; the mock brain **stays your CI brain**
even if you also wire Bedrock. CI must never depend on a cloud key.

---

## Lab I — the pipeline (est. 2–3 h)

### Task 1 — run the reference, then read it
```bash
python3 demo2_pipeline.py --mock
python3 demo2_pipeline.py --mock --tripwire
```
Read `demo2_pipeline.py` top to bottom (it's ~250 lines). Map every piece to a harness
noun: agent, tool, handoff, guardrail, session, trace.
- ✅ **Checkpoint 1:** paste the input-guardrail line (`QUARANTINED poisoned chunk [121]`).

### Task 2 — build YOUR pipeline (the graded artifact)
In **your capstone repo** (`meridian-engagement/agent/`), implement Triage → Evidence →
Policy with the OpenAI Agents SDK:
- Triage + Evidence on `MODEL_FAST`; Policy on `MODEL_SMART` (routing is graded).
- Tools call the Meridian API (`/disputes/:id`, `/disputes/:id/evidence`,
  `/policies?query=…`) with your scoped key — or the bundled fixture in mock mode.
  Steal the seam from `demo/common.py` (`MeridianData`); attribute it in a comment.
- **Input guardrail:** quarantine injection-marked policy chunks before context.
- **Output guardrail:** money-moving claim without a `[chunk NN]` citation → block →
  human-handoff ticket instead.
- ✅ **Checkpoint 2:** paste your agent's final `RECOMMENDATION:` line from a mock run.

### Task 3 — close the circle
Your pipeline's recommendation must land as a ticket on the dispute via
`POST /api/v1/disputes/:id/tickets` with an **Idempotency-Key** header (idempotent = safe
to retry: the same request twice creates ONE ticket, not two). Verify the replay
property: run twice with the same key → same `ticket_id`, `idempotent_replay: true`.
- ✅ **Checkpoint 3:** paste the ticket JSON **and** the replay response.
- Then open `https://ik-fde-casestudy-bank.vercel.app/disputes/<id>` and look at it.
  That screenshot goes in your M2 submission. The circle is the deliverable.

### Task 4 — sessions & traces
Persist state across a restart (`SQLiteSession` or equivalent) and keep every step
observable (the SDK's tracing, or spans you print — what matters is that a reviewer can
reconstruct the run).
- ✅ **Checkpoint 4:** paste a session-resume output or a full-run trace.

---

## Lab II — platform engineering (est. 1–2 h)

### Task 5 — the CI eval gate (the merge button is a test)
Wire the smoke eval as a required check — reference workflow in `eval-gate.yml` (this
folder). Mock brain, 20 cases, threshold 0.90, non-zero exit blocks the merge:
```bash
PYTHONPATH=src python3 -m meridian_agent eval --suite smoke --disputes 1-20 --min-pass 0.9 --mock
echo "exit code: $?"     # 0 = gate passed
```
Adapt the same pattern to run YOUR pipeline if you've diverged from the reference.
- ✅ **Checkpoint 5:** paste the `GATE PASSED` line + a link/screenshot of the green CI run.

### Task 6 — cost engineering (paper, 30 min)
Complete `activity-cost-routing.md` (the class version has the worked answer). Commit
your routing table + one paragraph defending it to `DECISIONS.md`. The leaderboard
starts scoring this week — **full rules in [`leaderboard.md`](leaderboard.md)** (hidden
30-case eval per milestone, $5 cumulative budget W15→W17 self-reported from trace usage,
$0 mock division, lower spend breaks ties) — routing *is* your budget.

---

## Stretch (Builder / Architect tiers)

- **Strands port:** rebuild Triage in Strands Agents (start from `demo3_strands.py`);
  include your changed/unchanged table from `activity-generalization-drill.md`.
- **Deploy it:** run `../demo/deploy/deploy.sh` on your own AWS account, `invoke.sh`,
  screenshot the ticket, then **`teardown.sh` and say so** — an un-torn-down deploy is
  an automatic note from the grader (idle burn is a W14 lesson).
- **AgentCore deploy (run it):** run the **verified §4b path** from `../demo/README.md`
  on your own AWS account — `../demo/deploy/agentcore/` has the ready `app.py` +
  `requirements.txt`; the sequence is `agentcore configure -dt direct_code_deploy` →
  `agentcore deploy` → `agentcore invoke '{"dispute_id": 29}'` → `agentcore destroy`
  (**no container, no CodeBuild/ECR** — this exact agent deployed live; dated
  verbatim proof log: `../demo/logs/deploy_agentcore.txt`). Submit the invoke output +
  the destroy line, and one paragraph on when Meridian graduates from Lambda.

## Definition of done (M2 floor)

- [ ] Triage + Evidence + Policy agents, explicit handoffs, model routing fast/smart
- [ ] Both guardrails fire in a demonstrable test (`--tripwire`-style forcing is fine)
- [ ] Human-handoff path produces a ticket; write is idempotent (replay verified)
- [ ] Smoke eval ≥0.90 wired as a CI merge gate — green, on the **mock** brain
- [ ] A run is reconstructable from traces; session survives a restart
- [ ] Ops Console screenshot of your agent's ticket in the dispute

Full graded rubric + tiers: `milestone-M2-agent.md`. In-class activity docs (used at
home too): `activity-predict-the-pipeline.md`, `activity-guardrail-design.md`,
`activity-generalization-drill.md`, `activity-cost-routing.md`, and the two production
drills — `activity-read-the-deploy-log.md` (diagnose three real deploy failures from
their verbatim log lines) and `activity-rollback-call.md` (the 4:55pm Friday decision:
tear down / disable writes / page a human). Both are worth a re-read before you run
`DEPLOY_IT_YOURSELF.md` on your own account.
