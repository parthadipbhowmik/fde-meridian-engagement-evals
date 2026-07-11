# Leaderboard — W15 → W17 (the $5 constraint IS the curriculum)

**Launched in the W15 class (2:40). Runs through W17. Ties into the Architect tier.**
The rule, one line: **highest hidden-eval pass rate — within a $5 cumulative token
budget, W15→W17.** Accuracy is easy with unlimited spend; you never have unlimited
spend. Routing is your first lever.

## The mechanics

1. **The hidden eval.** A **held-out 30-case variant of the W17 golden suite** that the
   instructor runs against each submitted milestone repo. You never see these cases —
   that's the point: you can't overfit to the exam, you can only build the harness well
   (guardrails, routing, grounding). Your published smoke suite (20 cases, the gate in CI — the automated checks on every code change)
   is your proxy signal.
2. **The budget: $5 cumulative token spend, W15 → W17.** Every live-model token you burn
   across the three milestone weeks counts against the same $5. Spend is
   **self-reported from your traces' usage totals** (the SDK reports per-response input/
   output token counts — `notebook.ipynb` §4 shows exactly how to extract usage and
   compute dollars) — **and spot-checked**: the instructor may ask for the trace files
   behind your number. A self-report that doesn't survive a spot-check costs your
   standing; an honest overrun just costs rank.
3. **Standings.** Posted **in the cohort channel after each milestone deadline**
   (M2 → W16, M3 → W17, final ceremony in W17).
4. **Tie-break: lower spend wins.** Same pass rate, cheaper harness, higher rank —
   because that is also how clients score you.
5. **The $0 division.** **Mock-mode submissions rank in a separate $0 division** so
   nobody is priced out. Mock-mode evidence grades identically for the milestone floor
   (see `milestone-M2-agent.md`); the $0 division has its own standings and its own
   winner. Going live is a choice, never a requirement.

## How to report

With each milestone submission, add one line to your pod-channel update:

```
leaderboard: division=live|mock  spend_to_date=$X.XX  (from traces: <path or link>)
```

Your spend number comes from summing `usage` (input/output/cache tokens) across your
traced runs and pricing them — the worked computation is in `notebook.ipynb` §4, and
your routing table (`activity-cost-routing.md` → `DECISIONS.md`) is where you defend
the shape of the spend.

## Why it's built this way

- Hidden eval → you optimize the *system*, not the test set (the W17 lesson, early).
- Cumulative budget → routing, caching, and turn caps become real decisions, not slides.
- Self-report + spot-check → cost observability is part of the harness; if you can't
  produce the number from your traces, that's the finding.
- $0 division → the leaderboard motivates; it must never gate. Equity is a design
  constraint, same as in the milestones.
