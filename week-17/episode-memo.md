---
title: "Meridian Engagement — Prove It, Then Hand It Over"
subtitle: "Episode 5 of 7 · Pre-read for Week 17 · Send 48h before class"
client: "Meridian Bank"
vendor: "Forgepoint AI"
classification: "Internal — Forgepoint FDE team only"
---

# MERIDIAN ENGAGEMENT — PROVE IT, THEN HAND IT OVER

**FROM:** Sarah Chen, Engagement Lead, Forgepoint AI
**TO:** Forward-Deployed Engineering team (that's you)
**RE:** Two incidents during UAT. The go-live decision now runs through compliance. Read both attachments, then read them again.
**DATE:** Monday of Week 17

---

Team,

The integrated pilot has been in UAT for a week. Two things happened. Neither is fatal. Both are exactly why this week exists.

## Attachment 1 — from compliance (the incident memo)

> "During user-acceptance testing, a crafted document in the policy corpus caused a test agent to attempt an out-of-scope customer lookup, and in a separate case the assistant asserted an **incorrect Regulation E deadline** — confidently, without citation. Both were caught by controls. That is not the point. The point is the question my regulator will ask me: *how do you know it cannot happen again?* Until Forgepoint can answer that with evidence I can re-run myself — not a slide, not a promise — there is no go-live."

Read the last sentence again. **Evidence I can re-run myself.** That is a technical specification, and it is the most reasonable thing a bank's compliance officer has ever asked a vendor for. This week you build it: the eval suite where both UAT incidents live forever as adversarial test cases, wired as a deploy gate the bank's own team can press.

## Attachment 2 — from the CIO (your sponsor)

> "The board approved contingent renewal. Two conditions from me before I sign. One: I want the value story in my numbers — disputes resolved, breaches avoided, cost per case — not your architecture. Two: my team runs this after your people roll off. If Meridian cannot operate it without Forgepoint on speed-dial, I have not bought a capability, I have rented a dependency."

## What "prove and hand over" means this week

1. **The eval suite as the contract.** The acceptance criteria you wrote into the SoW in Week 14 — *agent-caused Reg E breaches = 0* above all — become an executable gate: golden cases plus the two UAT incidents as permanent adversarial cases. Two graders (the execution-graded golden gate and Promptfoo), both green, or nothing ships.
2. **Dashboards the client reads.** Quality, latency, cost-per-resolution — with the SLO lines you committed in M0 drawn on them. The Head of Ops's analysts should see the agent the way they see any other system they trust: on a screen, with numbers.
3. **The incident drill.** Mid-class, something will break on staging. You will detect it on the dashboard, find the offending trace, decide rollback-or-hotfix, and write the RCA. The client's team watches — because next quarter, this drill is theirs to run.
4. **The handover pack.** Runbook, RCA archive, escalation map, the eval gate in the client's CI, the steering-committee deck. The test of done: Meridian's engineer resolves a staged incident with the runbook alone, and the gate stays green on a release you never saw.

## One more thing

The Head of Ops is presenting your dashboards to the steering committee himself — his choice, and the best signal we have received in this engagement. Do not make him regret it. He measures in analyst-hours and breach counts. Give him numbers that survive his own skepticism; he was, you may remember, the hardest room in Week 13.

Prove it. Hand it over. Then we talk about the renewal — and about what we harvest from this engagement for the next twenty banks.

— Sarah

---

*Forgepoint AI · Engagement: MERIDIAN-2026 · Milestone due before Week 18: **M4 — Capstone complete** (eval gate green incl. adversarial · dashboards live · RCA + runbook · handover pack · steering-committee readout). The sandbox remains `ik-fde-casestudy-bank.vercel.app`; your suite runs against `/api/v1` with your issued credentials, and offline in mock mode.*
