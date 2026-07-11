# Activity — The Generalization Drill: Port the Pipeline (run at 3:34)

**Time:** 7 min directed + 3 min reveal · **Surface:** 4 named students + chat gap-fill.
**What it teaches:** the week's closing thesis — *the harness is the reusable asset.*
Portability of solutions across problem statements is what makes an FDE's second
engagement take half as long as the first, and it's a standard interview question
("your solution is very Meridian-specific, isn't it?" — this table is the rebuttal).

## Setup

Slide shows the Meridian pipeline (left column filled), right column blank:
**Cascade Mutual claims intake** (the same insurer from the guardrail activity — the
class already owns the domain, so the drill measures *transfer*, not comprehension).

Each of the 4 named students (assigned at the break) ports ONE stage in one line:
**what stays / what changes.** Everyone else fills gaps in chat.

## The model answer (reveal at 3:40)

| Stage | STAYS (the harness) | CHANGES (the domain nouns) |
|---|---|---|
| **Triage** | an agent classifies the case type + urgency from a legal clock; cheap model; explicit handoff out | dispute→claim · Type A/B→auto/property/fast-track · Reg E 10-day→prompt-payment 10/30-day statute |
| **Evidence** | an agent fans out over source systems via tools; "≥N systems touched" check; cheap model | core_banking/servicenow/sharepoint (the trio demo 2 prints) → policy admin system, photo store (EXIF), claims history, police-report API |
| **Policy** | policy search (RAG — retrieve, then answer from what was retrieved) over a governed knowledge base (KB); **citation-or-block output guardrail**; smart model on the money step; human-handoff on low confidence | Reg E KB→coverage clauses + state statute table · provisional credit→fast-track payout |
| **Input guardrail** | quarantine attacker-influenceable text before context | poisoned policy chunk→claimant free-text + doctored photo metadata |
| **Write-back** | idempotent (safe-to-retry: the same request twice creates ONE record, not two) write into the client's system of record, scoped key, audit row — **the complete circle** | Meridian ticket→claims-platform intake note |
| **Eval gate** | golden set + threshold as a merge gate in CI (the automated checks on every code change); mock brain in CI | 20 seeded disputes→20 seeded claims (incl. adversarial free-text cases) |
| **Cost routing** | fast model on volume, smart model where money moves; $-per-case budget | same table, new volumes — recompute, don't reuse the numbers |

**The sentence to land (say it, then put it on the slide):**
> "Swap the nouns, keep the architecture. The model was never the moat; the harness —
> guardrails, gate, circle — is what you carry to the next client."

## Facilitator notes

- Grade the directed responses on separating **mechanism** (stays) from **binding**
  (changes). A student who says "the guardrail stays" gets a follow-up: *which half —
  the trigger or the mechanism?* (Mechanism stays: block-on-uncited-money. Trigger
  rebinds: what counts as money, which KB counts as citable.)
- Watch for the over-claim: "everything transfers." Push back with the Evidence row —
  tool *inventory* is 100% client-specific; that's precisely the W16 integration work.
  Generalization has a boundary, and the boundary is the client's systems.
- If ahead of schedule, third domain speed-round in chat (60s): hospital
  prior-authorization. (Clock: the payer's contractual response deadline (SLA); money: approved procedure; injection vector:
  faxed clinical notes, OCR'd.)

## At home (feeds the M2 stretch)

Complete the table for a domain from YOUR industry and commit it as
`meridian-engagement/portability.md`. Strands stretch: your changed/unchanged table from
demo 3 goes in the same file — two axes of portability (across domains, across
harnesses) in one document. Graders read this file first; it's the fastest signal that
the week landed.
