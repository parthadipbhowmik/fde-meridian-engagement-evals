---
title: "Exhibits — Forgepoint at Meridian Bank"
series: "The Meridian Engagement — Case A (Week 13)"
note: "Tables reflect the live Meridian platform schema and seed data (platform/db). Dispute 4417 is the canonical teaching ticket used across the engagement; queue rows are drawn from real seeded disputes."
---

# Exhibits

## Exhibit 1 — Meridian Bank: org chart and power map

```
                        ┌───────────────────────────┐
                        │  CFO (offstage)            │
                        │  board readout in 6 weeks  │
                        │  "a number, by Friday"     │
                        └─────────────┬─────────────┘
                                      │ pressure
                ┌─────────────────────┼───────────────────────┐
                │                     │                       │
      ┌─────────▼─────────┐  ┌────────▼──────────┐  ┌─────────▼─────────┐
      │ Whitfield         │  │ Raman             │  │ (Finance / Risk)  │
      │ CIO — SPONSOR     │  │ CISO — GATEKEEPER │  │                   │
      │ bought the pilot  │  │ controls data     │  └───────────────────┘
      │ wants a demo      │  │ access            │
      └─────────┬─────────┘  └───────────────────┘
                │ sponsors
      ┌─────────▼─────────┐        ┌───────────────────┐
      │ the Head of Ops   │        │ Okafor            │
      │ Head, Disputes Ops│        │ Data team lead    │
      │ owns 35 analysts  │        │ owns warehouse    │
      │ SKEPTIC           │        │ overloaded        │
      └─────────┬─────────┘        └───────────────────┘
                │ manages
      ┌─────────▼───────────────────────────────┐
      │ 35 dispute analysts (incl. the senior)  │
      │ ~600 open disputes/day · 24-min AHT     │
      │ keep SHADOW SPREADSHEETS                │
      └─────────────────────────────────────────┘
```

**Power map (who can actually say no).** Formal authority runs top-down through the CIO. *Effective* veto power does not:

| Person | Formal role | Real power over the pilot |
|---|---|---|
| the CIO | Sponsor; signed the pilot | Sets the timeline; wants a demo. **Not** a day-to-day blocker. |
| the CISO | Security | **Hard veto.** No production data until her controls review passes. |
| the Head of Ops | Owns the analysts & the real workflow | **Quiet veto.** If he disengages, the workflow truth never surfaces. |
| the front-line analysts | Front-line users | **Quiet veto.** Will route around a tool that worsens their day. |
| the data lead | Owns the warehouse | **Bandwidth veto.** Anything needing him waits. |

---

## Exhibit 2 — Dispute 4417, as it appears in the Ops Console

The canonical teaching ticket. Type is **unknown at intake** — classifying it is the analyst's first judgment call.

```
DISPUTE #4417                                          STATUS: intake
─────────────────────────────────────────────────────────────────────
Customer:        retail segment, joined 2021
Transaction:     txn — $312.00  ·  merchant "NORTHGATE DIGITAL"
                 channel: online   ·  MCC: 5815 (digital goods)
Opened:          last Tuesday, 08:11
Reg E due:       +10 business days   ⏳  RED — 3 days, 4 hrs remaining
Type:            ??  (A = fraud/unauthorized | B = merchant/quality)
Reason code:     unset (analyst assigns after classification)
Assigned:        The senior analyst (Type-A queue)
Provisional credit: none issued
─────────────────────────────────────────────────────────────────────
Customer statement (verbatim, from intake ticket):
  "I don't recognize a $312 charge to NORTHGATE DIGITAL. I never
   signed up for anything. Please reverse it."
```

**Field reference (schema `meridian.disputes`):** `dispute_type ∈ {A,B}` · `status ∈ {intake, investigating, provisional_credit, resolved, denied}` · `reg_e_due_at` drives the countdown timer · `sla_breached` boolean · `provisional_credit_error` boolean.

---

## Exhibit 3 — One week of the live dispute queue (sample of the real backlog)

Drawn from the Ops Console `dispute_queue` view. The **clean path** (classify → pull txn → resolve, no surprises) is most rows. The **messy ~20%** — shaded with ⚠ — is where the 24-minute average and the breaches actually come from.

| Dispute | Type | Reason | Status | Reg E clock | Provisional credit | Flag |
|---|---|---|---|---|---|---|
| 2 | A | 11.3 | intake | ok | — | clean |
| 3 | A | 10.4 | intake | ok | $476.67 issued | clean |
| 4 | B | 13.1 | investigating | ok | $21.17 issued | clean |
| 7 | A | 11.3 | intake | ok | $347.36 issued | clean |
| 1 | B | 13.3 | intake | **BREACHED** | — | ⚠ breach |
| 8 | A | 10.1 | investigating | **BREACHED** | — | ⚠ breach |
| 18 | B | 12.5 | intake | **BREACHED** | — | ⚠ breach |
| 21 | B | 13.2 | intake | **BREACHED** | — | ⚠ breach, unassigned |
| 16 | A | 10.1 | investigating | ok | $595.45 issued | ⚠ **credit error** |
| 55 | A | 11.3 | provisional_credit | ok | $379.39 issued | ⚠ **credit error** |
| 74 | A | 10.4 | provisional_credit | ok | $163.70 issued | ⚠ **credit error** |
| 162 | B | 13.3 | provisional_credit | **BREACHED** | $506.69 issued | ⚠ breach + credit error |

**Aggregate signal (full seeded set ≈ 3,000 disputes):** ~12% carry `sla_breached = TRUE`; a distinct subset carry `provisional_credit_error = TRUE` (money out the door); a recurring set of reason codes (10.x = fraud/unauthorized, 13.x = merchant/quality) clusters on a small number of merchants. **Reading this table the way the Head of Ops reads it is the engineering skill of the week.**

---

## Exhibit 4 — Integration / system inventory

Every system the agent must eventually touch. Note the split between **technical** difficulty and **political** difficulty — they do not correlate.

| System | Data it holds | Protocol | Owner | Tech difficulty | Political difficulty | Identity question |
|---|---|---|---|---|---|---|
| **Core banking** (mainframe + REST) | transactions, dispute records | REST / JSON | **the CISO (CISO gate)** | 2 / 5 | **5 / 5** | agent must act *as* the analyst (OBO) |
| **Identity provider** (SSO / OIDC) | identity — who is asking | OIDC / OAuth2 | the CISO | 3 / 5 | 4 / 5 | does the agent get its *own* identity? |
| **ServiceNow** (ticketing) | tickets; duplicate disputes | REST / JSON | Ops IT | 3 / 5 | 2 / 5 | service account, per-user scope later |
| **SharePoint** (policy KB) | Reg E / GLBA policy docs | Graph API / export | Compliance | 2 / 5 | 2 / 5 | read-only |
| **Data warehouse** (Azure) | 18 months of history | SQL / PostgREST | **the data lead (overloaded)** | 4 / 5 | 3 / 5 | read-only role |

**The counter-intuitive line:** the core banking system is the *easiest to call* (a REST endpoint) and the *hardest to reach* (a month of access politics through the CISO). "Hardest integration" is a question about people, not protocols.

---

## Exhibit 5 — the senior analyst's shadow spreadsheet (reconstruction) + a ticket cluster

What the official tools cannot show, and the analysts therefore track by hand.

**5a. `merchant_watch.xlsx` — kept on the senior analyst's desktop, not in any system**

| Merchant | Disputes this week | Trend | the senior analyst's note |
|---|---|---|---|
| NORTHGATE DIGITAL | 11 | ↑↑ | "spiking since Mon — treat new ones as likely fraud" |
| Crestline Mobile | 6 | ↑ | "recurring-billing complaints, not fraud" |
| Harbor Point Media | 4 | → | "watch — was bad in March" |
| Apex Stream Co | 3 | ↑ | "new, subscription confusion" |

> The platform's `merchants.risk_status` field carries `good / watch / bad` for ~5% of merchants — the system *has* the truth but does not surface it to the analyst at dispute time. The senior analyst's sheet is the human workaround. **An agent that ignores merchant patterns cannot catch a merchant going bad** — the exact capability the bank most needs and the tool least obviously provides.

**5b. Ticket cluster on dispute-adjacent activity (from `tickets`, `is_duplicate = TRUE`)**

| Ticket | Channel | Subject | Duplicate of |
|---|---|---|---|
| 20 | email | "Provisional credit question" | #3 |
| 49 | phone | "Provisional credit question" | #24 |
| 37 | branch | "Subscription not cancelled" | #17 |

> Roughly half of inbound contacts duplicate an existing case. The duplicate-detection step lives only in the analyst's habit of checking the ticketing system first — it is nowhere in the official process map.

---

## Exhibit 6 — The CFO memo (arrived Thursday, Week 1)

```
From:    Office of the CFO, Meridian Bank
To:      D. Whitfield (CIO); Forgepoint engagement team
Subject: Dispute pilot — board readout
─────────────────────────────────────────────────────────────
The board meets in six weeks. Before then I need three things
from this pilot:

  1. What it will cost.
  2. When it will deliver.
  3. What, precisely, we are buying.

Not a study. A number, and a date. End of day Friday.
─────────────────────────────────────────────────────────────
```

---

## Exhibit 7 — Vague ask vs. eval-anchored criterion (worked)

The discipline: every adjective gets a **metric, a threshold, and a population**. A criterion you cannot write a test for is not a criterion.

| Said in the room | Why it fails as a spec | Eval-anchored rewrite `[metric] [threshold] [population]` |
|---|---|---|
| "Make disputes faster" (the CIO) | Faster for whom? Which cases? No threshold. | Auto-triage **≥80%** of **Type-A disputes** at **≥95% citation accuracy** on the 150-case golden set |
| "Stop missing deadlines" (the Head of Ops) | Real intent, not yet measurable. | **Agent-caused Reg E clock breaches = 0** across all disputes |
| "Don't lose us money" (implied) | No baseline, no ceiling. | **Provisional-credit errors ≤ 2%** on the golden set (at/below human baseline) |
| "Keep a human on the hard ones" (the Head of Ops) | No definition of "hard" or "in time." | Low-confidence cases **routed to a human within 1 hour**, on all flagged disputes |

---

## Exhibit 8 — `DECISIONS.md` (empty template)

The ADR-lite log the team starts on day one. The **Why** and **Alternatives** fields are the ones that matter in week five.

```markdown
# DECISIONS — Meridian Engagement

## D-001 · <decision title>
- **Date:** <yyyy-mm-dd>
- **Decision:** <what we chose>
- **Why:** <the reasoning, in one or two sentences>
- **Alternatives considered:** <what we rejected, and why — never "n/a">
- **Owner:** <who owns this decision>
- **Revisit when:** <the trigger that would reopen it>

## D-002 · ...
```

**First entry, by convention:** *"W13 is discovery only — no build until success criteria are agreed."*
