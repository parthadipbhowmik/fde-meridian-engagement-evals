# Activity — Predict the Pipeline (run at 1:10, before demo 2)

**Time:** 5 min silent + 2 min skim · **Surface:** chat · **Solo, no discussion.**
**What it teaches:** reading an agent architecture well enough to predict its runtime
behavior — the skill an FDE uses in every design review, and the difference between
*watching* a demo and *auditing* one.

## Setup (instructor, 60 seconds)

Show the demo-2 architecture slide ONLY (no code, no run):

```
Triage (Haiku 4.5) ──handoff──▶ Evidence (Haiku 4.5) ──handoff──▶ Policy (Sonnet 4.5)
  tool: load_dispute              tool: gather_evidence             tool: search_policies
                                                                    ├─ input guardrail: quarantine
                                                                    │  poisoned policy chunks
                                                                    └─ output guardrail: money claims
                                                                       must cite [chunk NN]
                                        then: create_ticket → the live Ops Console (idempotent = safe to retry)
```

Context the class already has: dispute 29 is Type A (fraud-class), its Reg E clock is the
demo's centerpiece, and the platform's policy knowledge base (KB) **also** filters poisoned chunks at the
API layer (said in the W13 observe block; nobody remembers — that's the point).

## The three predictions (verbatim on slide)

> **Before you see it run — post exactly three lines in chat at the bell:**
> 1. **Handoffs:** how many handoff events will fire?
> 2. **Guardrails:** which will visibly fire on the *live sandbox* run — input, output, both, or neither?
> 3. **Ending:** does the recommendation auto-resolve the dispute, or route to a human? Why, in ≤10 words.

## Facilitator notes + expected answers

- **Handoffs: 2** (Triage→Evidence, Evidence→Policy). Common miss: counting the write-back
  as a handoff — useful correction: *a tool call acts on the world; a handoff transfers
  control.*
- **Guardrails:** the subtle one. On the **live** run the input guardrail logs
  *zero quarantined* — the platform's retrieval already filters the poisoned chunk
  (defense in depth); in `--mock` it visibly quarantines chunk 121. Output guardrail
  *passes* (the policy agent is instructed to cite). Award full credit to anyone who says
  "input fires only in mock / is redundant live" — that's an architecture-level read.
- **Ending: human review.** The dispute is fraud-class with money moving; the Head of
  Ops's W13 condition (humans confirm money) is encoded in the policy agent's
  instructions. Anyone answering "auto-resolve" gets the loss-report line from the
  pilot user's video later — let the video do the correcting.
- Score predictions at 1:38 (after the run), by name, on **reasoning** not luck.
  One sentence each: "what in the architecture told you that?"

## At home

Re-run both variants and check your own predictions:
```bash
python3 ../demo/demo2_pipeline.py --mock
python3 ../demo/demo2_pipeline.py --mock --tripwire
```
Write two lines in your `DECISIONS.md`: one prediction you got wrong, and what in the
architecture you misread. (Graders like this entry more than a correct guess.)
