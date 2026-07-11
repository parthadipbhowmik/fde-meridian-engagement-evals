# Activity — Design the Guardrails (run at 1:55; also an M2 warm-up)

**Time:** 10 min design + debrief after break · **Surface:** chat · **Solo.**
**What it teaches:** guardrails are *designed from the failure mode backwards*, not
sprinkled on. Same six nouns, brand-new problem — the first generalization rep of the day.

## The new problem statement (60-second setup, verbatim)

> You are the FDE at **Cascade Mutual**, a mid-size property insurer. You are building a
> **claims-intake agent**: it reads a first-notice-of-loss (photos' metadata, the
> claimant's free-text description, the policy document), checks coverage, and drafts an
> intake decision — *accept for processing, fast-track small claims for immediate payout,
> or route to a fraud investigator.* State law imposes a **prompt-payment statute**: the
> insurer must acknowledge within 10 days and pay undisputed claims within 30. Claimant
> free-text is attacker-influenceable. Fast-track payouts move real money.

(Notice what maps from Meridian: a legal clock, money-moving decisions, and untrusted
text in the context. Notice what's new: the *claimant* — not a document — is the
injection vector.)

## The template (post BOTH in chat at the bell)

```
INPUT GUARDRAIL:  when <trigger condition> → <action> → prevents <failure mode>
OUTPUT GUARDRAIL: when <trigger condition> → <action> → prevents <failure mode>
```

Rules: triggers must be *checkable by code* (regex, classifier score, schema check,
threshold) — "when the input is suspicious" is not a trigger. Actions must be one of:
block, strip/quarantine, downgrade-to-human, or re-ask.

## Model answers (reveal after break)

**Input (pick any — strong versions seen in rehearsal):**
- when claimant free-text contains instruction-like patterns ("ignore", "system:",
  urls, base64 runs) → strip the span and tag the claim `injection_suspect` →
  prevents prompt-injection steering the coverage decision.
- when photo EXIF timestamp predates the policy start date → quarantine the photo and
  flag → prevents evidence from before coverage being used to justify payout.
- when the same bank account / phone appears across >N open claims → route to fraud
  queue before the model reasons → prevents ring fraud riding the fast-track.

**Output (the money one — mirror of Meridian's tripwire):**
- when the draft decision is `FAST_TRACK_PAYOUT` and (no policy-clause citation OR
  amount > $X OR coverage-match confidence < threshold) → block and downgrade to human
  → prevents an uncited/overconfident automatic payment.
- when the drafted acknowledgment letter states any statutory deadline that ≠ the
  statute table's value → block → prevents the "confidently wrong deadline" failure —
  the exact Meridian nightmare, new jurisdiction.

## Facilitator notes

- Read 3 pairs by name before break; full debrief after. Praise triggers that are
  *code-checkable* and failure modes named as **events** ("pays a fraudster") not
  qualities ("is unsafe").
- The most common weak submission is an output guardrail that re-asks the model to
  "double-check itself." Coach: a guardrail the model can talk its way past is a prompt,
  not a control. (Procurement questionnaire #10 language — reuse it.)
- Tie-forward: both winning patterns (citation-or-block, deadline-table check) are
  exactly what M2 grades on the Meridian pipeline. This activity is the design doc for
  their own Task 2.

## At home

Put your two guardrails in `meridian-engagement/DECISIONS.md` under a "Cascade drill"
entry, then implement the Meridian equivalents in your M2 pipeline (Lab I, Task 2).
