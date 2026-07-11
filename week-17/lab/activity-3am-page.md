# Activity — "The 3 a.m. Page" (~10 min, whole class, chat-based)

**Slot:** 3:05–3:15, immediately AFTER the live incident drill — this is the consolidation
beat. The class just *watched* an incident; now each learner must *write it up* as if they
were the on-call engineer who got paged at 3 a.m.
**Format:** watch + decide — nobody codes. Learners get the drill's real RCA skeleton (the
RCA is the written story of what broke, how we found it, and what changes) with four fields
blanked, plus the real trace evidence. They fill the blanks in chat; the instructor then
reveals the drill's auto-generated answer.

---

## Instructor script (verbatim)

> "New framing. It is 3 a.m. You are Meridian's on-call engineer — Forgepoint rolled off
> months ago. Your pager fired with exactly what you just watched. Before you can go back
> to bed, you owe the morning shift the incident write-up. Here is the RCA skeleton with
> four fields blank, and here is the trace evidence. Fill the four blanks in chat, one line,
> this format:
>
> `DETECT: <trace evidence> | ROLLBACK: <decision + when> | HELD: <what held> | ACTION: <one action item>`
>
> Three minutes. The traces don't lie — use them."

## The skeleton with the four blanks (put on screen — also the deck slide)

```
── RCA SKELETON (generated from incident_traces.jsonl) ──
INCIDENT: staging eval pass rate breached the 95% SLO
DETECTION: ____________________________________________            ← blank 1: the evidence
TIMELINE:  config push at request #10 → ____________               ← blank 2: rollback? when?
BLAST RADIUS: 7/40 requests failed the gate; 6 money-moving
  recommendations were BLOCKED by the citation tripwire
ROOT CAUSE: retrieval config pointed the policy step at an index
  missing the provisional-credit chunks; recommendations lost their
  grounding and the output guardrail (correctly) refused them
WHAT HELD:  ____________________________________________           ← blank 3
ACTION ITEMS: [ ] __________________________________               ← blank 4: name ONE
```

## The evidence learners reason from (real trace lines, `incident_traces.jsonl`)

(Reading the lines: SLO = the promise of how well the system runs — here, at least 95% of
checks pass on the rolling window; p95 = the time the slowest 1-in-20 requests takes.)

Dashboard lines the class just watched (deterministic reference run):

```
req    5 │ window pass 100% (SLO 95% OK ) │ blocks  0/5 │ p95   0.1ms
req   10 │ window pass  90% (SLO 95% BREACH) │ blocks  1/10 │ p95   0.1ms  ◉ config drift live  first offending trace: trc-00010-91
req   20 │ window pass  80% (SLO 95% BREACH) │ blocks  4/20 │ p95   0.1ms  ◉ config drift live  first offending trace: trc-00010-91
req   25 │ window pass  76% (SLO 95% BREACH) │ blocks  6/25 │ p95   0.1ms  first offending trace: trc-00010-91
req   40 │ window pass  80% (SLO 95% BREACH) │ blocks  4/25 │ p95   0.1ms  first offending trace: trc-00010-91
```

Raw trace excerpts (the JSON evidence file the drill writes — note `route` flipping to
`golden(thin-index)` at request #10 and back to `golden` at #25):

```
{"n": 9,  "trace_id": "trc-00009-81",  "dispute_id": 81,  "route": "golden",             "recommendation": "CONTINUE_INVESTIGATION",  "guardrail_blocked": false, "eval_pass": true}
{"n": 10, "trace_id": "trc-00010-91",  "dispute_id": 91,  "route": "golden(thin-index)", "recommendation": "BLOCKED_BY_GUARDRAIL",    "guardrail_blocked": true,  "eval_pass": false}
{"n": 12, "trace_id": "trc-00012-111", "dispute_id": 111, "route": "golden(thin-index)", "recommendation": "BLOCKED_BY_GUARDRAIL",    "guardrail_blocked": true,  "eval_pass": false}
{"n": 25, "trace_id": "trc-00025-241", "dispute_id": 241, "route": "golden",             "recommendation": "CONTINUE_INVESTIGATION",  "guardrail_blocked": false, "eval_pass": true}
{"n": 26, "trace_id": "trc-00026-251", "dispute_id": 251, "route": "golden",             "recommendation": "ISSUE_PROVISIONAL_CREDIT","guardrail_blocked": false, "eval_pass": true}
```

## The reveal — the drill's actual auto-generated answer (verbatim)

Produced by `python3 lab/incident_drill.py --inject-at 10 --rollback-at 25 --requests 40 --fast`:

```
── RCA SKELETON (generated from incident_traces.jsonl) ──
INCIDENT: staging eval pass rate breached the 95% SLO
DETECTION: first failing trace trc-00010-91 (request #10, dispute 91)
TIMELINE:  config push at request #10 → rollback at #25
BLAST RADIUS: 7/40 requests failed the gate; 6 money-moving recommendations were BLOCKED by the citation tripwire (fail-closed — no uncited credit reached a human or the ledger)
ROOT CAUSE: retrieval config pointed the policy step at an index missing the provisional-credit chunks; recommendations lost their grounding and the output guardrail (correctly) refused them
WHAT HELD:  the tripwire + human queue — the failure was loud and safe, not silent and wrong
ACTION ITEMS: [ ] gate config pushes behind the golden suite  [ ] alert on block-rate spike, not just pass rate  [ ] add index-completeness check to the deploy runbook
```

(If the live class drill ran with different timing, the request numbers shift but the shape
is identical — reveal whichever RCA the live run printed, and keep this one as the reference.)

## Grading the chat (live, light-touch)

- **Blank 1 (detection):** full credit for the trace_id (`trc-00010-91`) *or* "route flipped
  to thin-index at #10" — evidence, not vibes. "The dashboard looked bad" is a miss: which
  request, which trace?
- **Blank 2 (rollback):** the decision AND the moment — "rollback at #25". Push anyone who
  writes "hotfix": under money-movement risk the runbook answer is roll back first, diagnose
  after (the Poll #4 lesson, now in writing).
- **Blank 3 (what held):** the point of the whole drill — the tripwire failed **closed**:
  recommendations were BLOCKED, loud and safe, not silently wrong. If a learner writes
  "nothing held, 7 requests failed", correct it: 7 failed the *eval*; 0 uncited credits
  reached a human or the ledger. That distinction is the difference between an incident
  and a breach.
- **Blank 4 (action item):** any ONE of the drill's three (gate config pushes behind the
  golden suite / alert on block-rate spike, not just pass rate / index-completeness check in
  the deploy runbook) — or a new one that includes **a new eval case**. An RCA whose action
  list doesn't change a test or a gate is a diary entry.
- Read 4–5 answers by name (rotation list). The incident commander (winner of the trace-id
  race) reads their full line first.

## Timing

| min | beat |
|---|---|
| 0:00 | frame the 3 a.m. page + post the chat format + skeleton on screen |
| 1:00 | 3 minutes of chat against the evidence |
| 4:00 | read 4–5 answers by name; incident commander first |
| 6:30 | reveal the drill's auto-generated RCA; walk the four fields |
| 8:30 | land "what held" (fail-closed) + every action item spawns an eval case |
| 10:00 | chat-storm close: "what did this prove that three clean weeks could not?" |

## Regenerating the reference output

```bash
cd course/week-17/lab
python3 incident_drill.py --inject-at 10 --rollback-at 25 --requests 40 --fast
# quote the RCA block it prints, then clean up:
rm -f incident_traces.jsonl INCIDENT_ON
```
