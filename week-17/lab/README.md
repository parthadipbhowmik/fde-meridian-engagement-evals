# Week 17 Lab — The Eval Suite, Observability & the Incident Drill

**Milestone produced:** **M4 — Capstone complete** (spans W13–17).
**You build on:** the `eval` gate from W15 (`platform/agent`), now run as the full **golden +
adversarial** deploy gate, plus observability and an incident drill.

> Story: compliance said *"prove this can't happen, or we don't go live."* Today you turn "trust us"
> into evidence — and hand the client a system their own team can operate.

---

## 0. Run the deploy gate (2 min)

```bash
cd platform/agent
PYTHONPATH=src python3 -m meridian_agent eval --suite golden --disputes 1-25 --min-pass 0.95 --mock
echo "exit code: $?"     # 0 = deploy allowed, 1 = blocked
```
The per-dispute scorecard already checks **groundedness** (citation present), **poisoned-chunk
quarantine** (XPIA / prompt-injection), **guardrail enforcement** (no uncited provisional credit),
**Reg E deadline**, and the **handoff decision** — i.e. the W16 incident, weaponized into
permanent tests.

**$0 path:** the gate runs in `--mock` with no key. For LLM-graded evals use **Promptfoo**
(OSS, `promptfoo.yaml` in this folder) with local models, and **local OTel + Grafana** for
dashboards instead of CloudWatch.

---

## Lab I — the eval suite (0:45–2:00)

1. **Golden set:** run the gate across the 150-case golden dispute set (here: the 25 seeded
   disputes; extend toward 150). Acceptance criteria = the M0/M1 thresholds.
2. **Safety evaluators:** XPIA (cross-prompt-injection) and sensitive-data-leakage — the
   poisoned chunk and the exfiltration incident from W16 must be caught.
3. **Cross-check graders:** the execution-graded golden gate **and** Promptfoo must agree (no
   single judge is gospel). See `promptfoo.yaml`; judge failure modes + calibration: notebook §5.
4. **Red-team:** run your prompt-injection/adversarial set against your own deployment before
   the client's red team does (start from the W16 incident library; Bedrock Guardrails covers
   the generic classes — your domain tripwires stay yours).

- ✅ **Checkpoints 1–4:** paste eval scores · a failing adversarial case · the gate result ·
  a red-team finding.
- **Poll:** *96% overall but 1 adversarial Reg E failure — ship?* (Mature answer: hold or
  human-gate it; a Reg E mis-citation is the regulator-facing failure the engagement exists to prevent.)

---

## Lab II — observability & the incident drill (2:15–3:00)

- **Dashboards (3):** eval-pass rate (quality) · latency (experience) · cost per resolution
  (economics) — from OpenTelemetry traces → CloudWatch / AgentCore Observability (or local OTel + Grafana).
- **Reliability artifacts:** SLO/SLA (set back in M0), **runbook**, one-command **rollback**, **RCA** template.

### The drill (live)
The instructor triggers a **routing regression** on shared staging. You:
1. **Detect** it on the dashboards (latency spike / eval-pass drop).
2. **Follow the runbook** — find the offending trace; decide rollback vs hotfix.
3. **Write the RCA skeleton** — what happened, why, what prevents recurrence.

- ✅ **Checkpoint 5:** first to paste the offending **trace ID** is "incident commander" for the debrief.

---

## The steering-committee readout (3:00–3:30)
Present value to "the CIO" in **business terms**, not architecture:
*disputes auto-resolved · agent-caused Reg E breaches · cost per resolution · handle time on the hard 20%.*

---

## Definition of done (M4 floor)
- [ ] Deploy gate green **including adversarial cases** (`eval --suite golden`).
- [ ] Live dashboard (latency / cost / eval-pass).
- [ ] RCA + runbook + handover pack (escalation paths, "what we'd watch monthly").
- [ ] Steering-committee deck (value in business terms).

**Tiers:** Operator (M0–M4) · Builder (+stretch, one extension) · Architect (+multi-tenant variant,
authored adversarial evals, top-quartile leaderboard). Full checklist: `capstone-template/M4-prove/`.

> Cliffhanger → W18: renewal signed; the risk team asks *"could your agent research counterparties —
> news, filings, sanctions — before merchants go bad?"* Interview season opens.
