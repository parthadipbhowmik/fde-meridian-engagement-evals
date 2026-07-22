# Milestone M4 — Capstone Complete: Prove It, Then Hand It Over

**Capstone:** The Meridian Engagement Dossier · **Milestone 4 of 4 (+2 extensions)**
**Due:** before Week 18
**Effort:** ~5–7 hours
**Stack note:** the eval gate runs on the **mock brain in CI, always** (CI = continuous
integration — the automated tests that must pass before new code ships; $0, deterministic);
Promptfoo's LLM-graded asserts run on Bedrock Claude **or** a local model (ollama) on the
$0 path. **Nothing in the floor requires a cloud key.**
**Start here:** clone the learner repo — https://github.com/InfinitelyAsymptotic/ik-fde-meridian-engagement —
then `make verify` (environment sanity) and `make golden` (the full 150-case gate, mock, $0).
The incident drill re-runs at home in deterministic mode:
`python3 lab/incident_drill.py --inject-at 30 --rollback-at 75 --requests 100 --fast`.

---

## The assignment

Compliance's bar is the spec: *"evidence I can re-run myself — not a slide, not a promise."*
Close the engagement by turning your W14 acceptance criteria into an executable proof kit,
demonstrating you can operate the system under failure, and packaging it so Meridian's own
team runs it after you roll off. Everything lands in your capstone repo under
`meridian-engagement/prove/`.

Two promises from earlier weeks are graded here, by name:
- the SoW (the statement of work, W14): *agent-caused Reg E breaches = 0* — Reg E being the
  US rule that gives a bank 10 business days on a disputed charge → an eval row, green, on
  golden (known-right-answer) **and** adversarial (designed-to-trick) cases — not a paragraph.
- the CIO (W17 memo): *"my team runs this after your people roll off"* → the handover pack,
  usable by someone who never met you.

Keep committing to `DECISIONS.md` — threshold choices, judge calibration, what you
deliberately deferred. The history is part of the grade.

---

## The floor (everyone passes this) — Operator tier

**The deploy gate (the contract, executable)**
- [ ] `meridian-agent eval --suite golden --min-pass 0.95 --mock` exits 0 (all 150 cases,
      per-category breakdown), run output committed (`prove/gate-run.txt`)
- [ ] ≥2 adversarial cases present and passing, traceable to the W16 incidents (the
      poisoned/injected document; the uncited Reg E deadline claim) — named `ADV-*`
- [ ] The gate wired as a required CI check (workflow file in the repo; a screenshot of a
      green run counts as evidence)
- [ ] **Zero-tolerance rule encoded:** an `ADV-*` failure blocks deploy regardless of the
      aggregate pass rate (show the logic or config that enforces it)

**The second grader**
- [ ] `promptfoo.yaml` in your repo with ≥4 tests, including both adversarial cases,
      pointed at Bedrock Claude or a local model — one run's output committed
- [ ] One `DECISIONS.md` entry on judge trust: how you'd calibrate the `llm-rubric`
      asserts against golden labels (notebook §5), in ≤5 lines

**Observability**
- [ ] A dashboard artifact (screenshot, notebook cell output, or Grafana export) showing
      the three numbers from real traces: eval-pass / latency p50+p95 (p95 = the time the
      slowest 1-in-20 requests takes) / cost per resolution
- [ ] The SLO stated on it — the promise of how well the system runs (here: ≥95% of checks
      pass) — with its M0 origin cited (which success criterion it encodes)

**The incident (operated, not just survived)**
- [ ] An RCA — the written story of what broke, how you found it, and what changes —
      (≤1 page, the notebook §7 skeleton) for the class incident drill **or** a
      self-staged failure — must include the *new eval case* the incident spawned
- [ ] A runbook with ≥3 failure modes: symptom → dashboard signal → decision → command
      (rollback path mandatory)

**The handover pack (`prove/handover/`)**
- [ ] Eval-suite-as-contract note: how the client re-runs both graders, on what cadence
- [ ] Escalation map + "what to watch monthly" (≥4 drift/cost/recall signals)
- [ ] Steering-committee deck (≤6 slides): the value story in business terms — outcomes
      and $/resolution, no architecture diagrams in the first three slides

## Builder tier (floor + at least two)

- [ ] Extend the golden set: +10 labeled cases of your own design (edge distributions:
      missing evidence, duplicate tickets, weird reason codes), gate still green
- [ ] Continuous-eval sketch: a script or workflow that samples live traffic and re-grades
      it on a schedule, with an alert threshold
- [ ] A second RCA for a failure mode the class didn't stage (you break it, you fix it)
- [ ] Judge calibration executed, not just described: agreement rate of your `llm-rubric`
      judge vs golden labels, reported in `DECISIONS.md`

## Architect tier (Builder + at least two)

- [ ] Bedrock Guardrails (or an equivalent managed policy) layered in front of the agent,
      with a written when-managed-vs-hand-rolled rationale
- [ ] The incident drill packaged for the client: a script that stages the failure on
      demand + the runbook page that resolves it (the client's engineer is the user)
- [ ] Multi-release evidence: two tagged releases, both gate-green, with the eval suite
      catching a deliberately-introduced regression in between (show the red run)
- [ ] Top-quartile finish on the W15→W17 leaderboard

---

## Submission

The final pull request closes the engagement:

```bash
git checkout -b m4-prove
make verify && make golden          # smoke green + the 150-case gate, mock
git push -u origin m4-prove
gh pr create --title "M4: proof kit + handover" \
  --body "Gate green incl. ADV-* — run committed as capstone/M4-prove/gate-run.txt. Tier claimed: <Operator|Builder|Architect>"
```

The smoke gate must be green on the PR; the full golden run is committed as
evidence (`gate-run.txt`). Merge when green — the merged repo is the dossier a
grader clones. Then post the pod update: gate link, dashboard artifact, RCA
title, one handover question.

## What "done" looks like (the acceptance test)

A grader (or the client's engineer) can: clone your repo → run the mock gate and see it
green including `ADV-*` cases → read one runbook page and resolve the staged failure →
open the handover pack and know what to watch next month — **without messaging you once.**
That last clause is the milestone.
