---
title: "Pre-Class Assignment — Forgepoint at Meridian Bank"
series: "The Meridian Engagement — Case A (Week 13)"
distribute: "48 hours before class"
effort: "~2 hours reading + analysis; ~30 min on the live platform"
---

# Pre-Class Assignment

Read the case (`case.md`) and exhibits (`exhibits.md`) before class. This is an **engineering case**: you are expected to arrive having *reasoned over data*, not just read a story. Bring written answers to the five questions below — you will be cold-called on them.

> The frame for the week: an FDE engagement has two stages before anyone writes agent code. This case is **Stage 1 — Understand & Frame the Problem.** Your job is not to design the agent. It is to figure out, precisely and defensibly, *what problem you have been hired to solve and how you will know if you solved it.*

---

## Part A — Engineering pre-work (do this first, on the live platform)

The Meridian Ops Console is live. Log in and work it like an analyst before you answer anything.

1. **Log in** to the Meridian Ops Console at **https://ik-fde-casestudy-bank.vercel.app (or your local run)** with your assigned analyst credentials (`learner-0XX`). You are seeing the *real* systems-of-record for the engagement, not a mockup.
2. **Open dispute 4417** (Exhibit 2). Read the customer statement. Note what you would need to know to decide Type-A vs Type-B — and where in the console that information does or does not live.
3. **Work the queue.** Sort by Reg E deadline. Find the breached cases. Find at least one dispute with a provisional-credit error. Notice which cases cluster on the same merchant.
4. **Reconstruct the workflow from the data.** Without reading the Head of Ops's interview answers as a checklist, write down the *steps you think an analyst takes* to resolve 4417, and mark each step with the system it touches. Come ready to compare your reconstruction against what the Head of Ops actually does — the gap is the point.

> You will not be able to reach the core banking system or the warehouse directly. That is not a bug. Note what you *can* and *cannot* see, and who you would have to ask for the rest.

---

## Part B — Analysis questions (bring written answers)

**Q1 — Accountability and veto (use Exhibit 1).**
Exactly one person should be **Accountable** for the statement "the pilot succeeds." Who is it, and why exactly one? Separately: who holds the **most dangerous veto** over the pilot, and why? Defend both answers with evidence from the case and the power map. (Hint: the answer to the second question is contested on purpose. Pick a position and argue it.)

**Q2 — Turn the adjective into a test (use Exhibit 7).**
The CIO's ask is "make disputes faster." Rewrite it as **one** measurable success criterion in the form `[metric] [threshold] [on what population]`. Then write a second criterion that captures something the CIO did *not* say but the Head of Ops did. For each, state in one line *how you would test it on day one.*

**Q3 — Hardest to access ≠ hardest to build (use Exhibit 4).**
Rank the five systems by how hard they will be to actually *get access to*, and separately by how hard they are *technically*. Where do the two rankings disagree, and why? Which single system would you fight for first, and what does that choice cost you?

**Q4 — The shadow process (use Exhibit 5).**
The platform already stores merchant risk (`merchants.risk_status`), yet the senior analyst keeps a spreadsheet anyway. Why does the spreadsheet exist if the data exists? What would break in a pilot that scoped only the "official" workflow and never discovered the spreadsheet? Tie your answer to a specific failure you can imagine in production.

**Q5 — The number, by Friday (use Exhibit 6).**
The CFO wants cost, a date, and "what we are buying," by Friday. You have a charter's worth of discovery and no signed definition of success. Do you quote a number now, or buy time — and *what specifically* do you commit to on Friday regardless of which you choose? One paragraph.

---

## Part C — Required readings

- **The case + all eight exhibits.** (Re-read Exhibit 3 as data, not prose.)
- **The kickoff brief** (`../episode-memo.md`) — the situation as Forgepoint's engagement lead framed it.
- **On why enterprise AI pilots fail:** MIT's NANDA initiative reported that the large majority of organizations see no measurable return from generative-AI pilots, and that the bottleneck is deployment and integration, not model quality. *Verify the exact figure and framing in the current NANDA write-up before class; come ready to argue what it implies for an FDE.*
- **On data access as politics:** Nabeel Qureshi, *"Reflections on Palantir"* (nabeelqu.co) — the argument that the binding constraint in enterprise deployments is the human/organizational work of getting to the data, not the modeling. *Read for the thesis; we will apply it to Exhibit 4.*

---

## What you are building toward

Everything you decide this week becomes the foundation milestone, **M0 — the Engagement Charter** (`../lab/milestone-M0-charter.md`), due before Week 14. The five artifacts of M0 map one-to-one onto these five questions:

| This question | Becomes this M0 artifact |
|---|---|
| Q2 | Eval-anchored success criteria |
| Q1 | Stakeholder / RACI map |
| Q3 | Integration inventory |
| Q4 | Problem statement (the *real* problem) |
| Q5 + every choice you make | `DECISIONS.md` |

Write your answers as if they will be graded against the pilot in week seventeen — because the criteria you write here become the W14 statement-of-work acceptance criteria and the W17 eval suite. Nothing here is throwaway.
