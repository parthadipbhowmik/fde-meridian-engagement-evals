# Activity #1 — Design the Scope Matrix (~8 min, all-cohort, chat-based)

**When:** Block 3, right after the where-should-the-filter-live poll (see `../run-of-show.md`).
**Format:** learners *decide*, they do not code. Everyone answers in chat with the compact
notation below; the instructor reveals the model answer on the next slide and names the
two traps.
**Deck slides:** the ACTIVITY interstitial (the brief) + the model-answer grid slide.

---

## The brief (instructor reads, ~60 seconds)

> You've just rotated off Meridian onto an **insurance client**. Same playbook, new
> building: before anyone writes a line of integration code, the client's security chief
> wants the **scope matrix** — access rules by role: *who may see what* (the industry
> term is RBAC, role-based access control). You are designing the rules the governed
> door will enforce.
>
> **Five roles:** claims intake · claims adjuster · fraud investigator ·
> customer-service rep · auditor.
> **Six resources:** claims · payments · customer PII (names, addresses, SSNs) ·
> fraud flags · policy docs · audit log.
>
> For each role, decide per resource: **R** (read), **W** (write, implies read for this
> exercise), or **–** (no access). Least privilege: grant the minimum the job needs.

## The compact chat notation (put on screen / pin in chat)

One line per role, resources in this fixed order —
`claims, payments, PII, fraud-flags, policy-docs, audit-log`:

```
intake:       W, -, R, -, R, -
adjuster:     ...
fraud:        ...
service:      ...
auditor:      ...
```

Learners paste all five lines (or just the two rows they feel strongest about if time is
short). ~4 minutes of chat answers. While answers scroll, read a few aloud —
especially any row that grants `service` access to fraud flags or `auditor` any W.

## Model answer (reveal on the grid slide)

| Role ↓ / Resource → | claims | payments | customer PII | fraud flags | policy docs | audit log |
|---|---|---|---|---|---|---|
| **Claims intake** | **W** (opens them) | – | **R** (identify the caller) | – | R | – |
| **Claims adjuster** | **W** (works them) | **W** (approves payout) | R | – | R | – |
| **Fraud investigator** | R | R | R | **W** (owns them) | R | – |
| **Customer-service rep** | R (status only) | R (status only) | R | **–** ← trap 1 | R | – |
| **Auditor** | R | R | R | R | R | **R — read-ONLY** ← trap 2 |

Defensible variations exist (intake with payments R, fraud with audit R) — grade the
*reasoning*, not the exact grid. Two cells are not negotiable:

### Trap 1 — the customer-service rep must NOT read fraud flags
The rep is on the phone **with the customer under investigation**. Give the rep the
flag and one sympathetic sentence — "I see there's a note on your account…" — tips off
the fraudster mid-investigation. Access rules aren't only about data *theft*; they're
about **who can leak what to whom in the normal course of their job**. (Same reason
Meridian's Type-B analysts can't read Type-A fraud disputes.)

### Trap 2 — the auditor gets READ-ONLY everywhere, especially the audit log
The instinct is "the auditor is the most trusted person — give them everything."
Backwards. The auditor's power is that their record is **incorruptible**: an auditor
with WRITE on the audit log can rewrite history, which makes the entire trail worthless
in a dispute. The audit log is append-only and written **by the system only** — no human
role writes it, ever. (This is exactly why Meridian's `AuditLog` has one method: `write`,
called only by `_authorize` — and why `GET /audit` on the platform is read-only.)

## Grading / debrief (chat, ~3 min)

- **Full credit:** least-privilege grids with both trap cells correct (`service/fraud-flags = –`,
  `auditor` all-R with no W anywhere).
- **The teachable miss:** any W in the auditor row, or `service: fraud-flags R`. Call these
  out kindly and by count, not by name ("six of you gave the rep the fraud flag — here's
  the phone call that goes wrong…").
- One-line close, verbatim: **"The matrix is the easy part. This afternoon you watched
  the hard part — a deterministic layer that actually enforces it, and an audit trail
  that proves it did."**

## Timing

| Minute | Beat |
|---|---|
| 0:00–1:00 | brief + notation on screen |
| 1:00–5:00 | chat answers (read strong/wrong rows aloud) |
| 5:00–7:00 | model-answer slide + the two traps |
| 7:00–8:00 | grading debrief + close line |

**If running long:** collect only the `service` and `auditor` rows — the traps live there.
