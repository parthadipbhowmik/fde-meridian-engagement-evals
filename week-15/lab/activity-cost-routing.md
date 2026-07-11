# Activity — Cost Routing: Who Gets the Smart Model? (run at 2:28; M2 Task 6 at home)

**Time:** 7 min panel (4 named students) + reveal · **Surface:** directed response + chat.
**What it teaches:** model routing as an *economic design decision* an FDE defends line
by line — the hidden deliverable that decides whether the pilot's unit economics survive
the renewal conversation. Also: the leaderboard's $5 budget starts here.

> **Numbers are ILLUSTRATIVE, chosen for round arithmetic — not vendor quotes.** The
> method is the deliverable; re-price with the client's real rate card on the day you
> use this. (Slides never carry real per-token prices for exactly this reason — they
> rot. The *ratio* between tiers is the durable fact: smart ≈ 10× fast.)

## The given (on slide)

Meridian pilot, monthly volumes, two available tiers:

| | **fast** (Haiku-class) | **smart** (Sonnet-class) |
|---|---|---|
| Illustrative price | $1 per 1M input / $5 per 1M output tokens | $10 per 1M in / $50 per 1M out |

| Pipeline step | Cases/mo | Tokens per case (in / out) | Failure cost if the model is wrong |
|---|---|---|---|
| 1. Triage classify | 3,000 | 2K / 0.2K | misroute → caught by evidence step (cheap) |
| 2. Evidence summarize | 3,000 | 6K / 0.5K | weak summary → policy step re-reads (cheap) |
| 3. Policy / Reg E call | 1,200 | 10K / 0.8K | wrong money decision → **provisional-credit loss + regulatory finding** |
| 4. Customer email draft | 1,200 | 1K / 0.4K | bad tone → complaint (cheap); wrong deadline → **regulatory** |

## The panel (4 named students, one step each, one line each)

> "Your step: which tier, and the one-line defense. The defense must name BOTH numbers —
> the token cost AND the failure cost."

## Worked answer (reveal after the four answers)

- **Step 1 → fast.** 3,000 × 2.2K tokens ≈ 6.6M in + 0.6M out ≈ **$9.6/mo** on fast; a
  misroute is caught downstream, so paying 10× (~$90) buys nothing. Routing rule:
  *cheap errors → cheap model.*
- **Step 2 → fast.** ≈ 18M in + 1.5M out ≈ **$25.5/mo**; same logic — the failure mode is
  rework, not loss. This is the volume step: putting smart here is the single most
  expensive wrong answer (~$255/mo, 10× for no risk reduction).
- **Step 3 → smart.** ≈ 12M in + ~1M out ≈ **$168/mo** on smart. The failure cost is a
  wrong provisional-credit call — one bad $500 credit exceeds three months of the
  entire routing budget. Routing rule: *the money step gets the expensive brain,* AND
  the output guardrail (citation-or-block) stays on regardless of tier — routing reduces
  error rate, the guardrail bounds the blast radius. Never trade one for the other.
- **Step 4 → fast + deadline-table guardrail** (or a plain template, no LLM — also full
  credit). The tone risk is cheap; the ONLY expensive failure is a wrong statutory
  deadline, and that is a *lookup*, not a reasoning task — enforce it with the W15
  output-guardrail pattern, not with a 10× model. Routing rule: *don't buy intelligence
  to solve a determinism problem.*

**Total: ≈ $206/mo routed vs ≈ $550/mo all-smart — same guardrails, ~2.7× cheaper
overall, and 10× cheaper on the two volume steps (1+2: $35 vs $345), which is where
the gap scales as Meridian's queue grows.**
Plus the two multipliers mentioned in class: prompt-cache the static policy context
(step 3's 10K input is mostly the same chunks every case) and batch the eval runs.

## Facilitator notes

- The trap answers to coach: "smart everywhere for safety" (→ show the total; safety
  lives in the guardrail, not the tier) and "fast everywhere for cost" (→ step 3's
  failure cost line).
- Poll #4 (the email-draft tier) runs right after the reveal — expect the class to now
  argue (c)/(d) confidently; that's the lesson landing.
- Leaderboard tie-in, verbatim: "Your $5 budget across W15–17 is ~25M fast-tier tokens
  or ~2.5M smart-tier tokens. Spend them like this table, not like hope."

## At home (M2 Task 6)

Recompute the table for YOUR pipeline's actual token counts (print them from your
traces), commit as a routing table + one defending paragraph in `DECISIONS.md`.
Graders check that step 3 (or your equivalent money step) carries both a smart tier
**and** a guardrail — one without the other is the classic miss.
