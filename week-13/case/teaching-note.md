---
title: "Teaching Note — Forgepoint at Meridian Bank: What Does Winning Look Like?"
series: "The Meridian Engagement — Case A (Week 13)"
audience: "Instructor only"
class_length: "4 hours, live, cameras-off, single instructor, 50–60 students"
companions: "run-of-show.md (beat-by-beat timing), persona-ops-head-script.md (sim answers), lab/discovery-workshop.md (sim mechanics), lab/milestone-M0-charter.md (the graded milestone)"
---

# Teaching Note

## 1. Case synopsis

A forward-deployed engineering team (Forgepoint AI) opens a payment-disputes automation pilot at Meridian Bank, a mid-size regional bank under Reg E's hard ten-business-day clock. The sponsor (CIO the CIO) wants a board demo in four weeks; the operations head (the Head of Ops) has watched three prior automation projects fail and is hostile; the CISO (the CISO) will block production data until a slow controls review passes; front-line analysts quietly keep the real workflow — including a merchant-pattern *shadow spreadsheet* — outside every official system. No one has defined "success." The case ends at the decision point: with a CFO demanding cost, date, and scope by Friday, the team must commit to a definition of success and a stance on the gap between the demo the CIO wants and the messy queue the Head of Ops lives in. The case teaches the fundamental FDE skills of Stage 1 — discovery, stakeholder/RACI mapping, eval-anchored framing, integration discovery, and decision discipline — and grounds every one of them in live platform data.

## 2. Learning objectives

**Engineering objectives (the hands-on, data skills):**
- **Reconstruct a real workflow from system data and a user interview** — not from the manual. Read the live dispute queue (Exhibit 3) and infer the multi-system evidence-gathering path an analyst actually follows.
- **Inventory integrations on two independent axes** — technical difficulty *and* political/access difficulty — and recognize that they do not correlate (Exhibit 4; core banking is technically trivial, politically hardest).
- **Write testable evaluation criteria** in `[metric] [threshold] [population]` form that could be run as a test on day one (Exhibit 7). Distinguish a measurable criterion from an adjective.
- **Detect a shadow process from a data smell** — the `merchants.risk_status` field exists but is not surfaced at dispute time, which is *why* the spreadsheet exists (Exhibit 5).

**Judgment objectives (the FDE craft):**
- Run discovery as "show me how you do this today," not a pitch; earn workflow truth from a hostile stakeholder.
- Build a stakeholder/RACI map where **Accountable is exactly one person**, and locate the vetoes that are *not* on the org chart.
- Practice decision discipline (`DECISIONS.md`): record Why and Alternatives so scope cannot be silently rewritten later.
- Hold the line between buying time and looking decisive under executive pressure.

## 3. Position in the course

This is **Case A**, the opening of the seven-week Meridian Engagement, and **Stage 1 of the FDE arc: Understand & Frame the Problem.** (Stage 2, Week 14, is Negotiate & Design — SoW, pricing, architecture.) The through-line of the entire course runs through this class:

> **M0 success criteria → M1 (W14) SoW acceptance criteria → W17 eval suite.**

What students write into the charter this week is graded against the pilot at the end. Say this out loud in class; it converts the case from an exercise into a commitment. The case is consequence-free *in the story* (no build yet) precisely so students can practice the framing skills without the pressure of code — but the artifacts are real and carry forward.

## 4. Board plan

Run four boards (shared docs / screen regions). Build them *live* from discussion; do not pre-fill.

- **Board 1 — Process map (how dispute 4417 *actually* gets worked).** Eight steps, each tagged `system` or `shadow`. The win condition is that the board contains the **shadow spreadsheet step** and the **duplicate-ticket check** — the two steps not in any tool. Reserve a line for "where the 24 minutes go" (answer: the messy 20% + interruptions, not thinking time).
- **Board 2 — Stakeholder / RACI + veto map.** One row per stakeholder; columns R/A/C/I, veto type (hard / quiet / bandwidth / none), what they want, how we lose them. The board must end with **exactly one Accountable** and at least one veto-holder **off the org chart** (the analysts).
- **Board 3 — Vague → eval-anchored.** Two columns. Left: things said in the room ("faster," "stop missing deadlines"). Right: the rewritten `[metric][threshold][population]` criterion. Fill from student rewrites; adopt the strongest as the cohort's working anchor.
- **Board 4 — Integration inventory.** Five systems × {data, protocol, owner, tech difficulty, political difficulty, identity}. The teaching moment is the row where tech and political difficulty disagree (core banking 2/5 tech, 5/5 political).

These four boards *are* the first four artifacts of Milestone M0. Students should leave able to photograph the boards and have 80% of their charter.

## 5. Discussion flow (4 hours)

This maps onto the existing beat-by-beat `run-of-show.md`; here it is elevated to case-discussion choreography. Times are `h:mm` from start. Cold-call names below are placeholders — use the directed-response rotation roster so every student is on deck at least once across W13–W14.

### Opening (0:00–0:15) — the cold call that frames the week
Open *in the room*, no syllabus recap: "It's Monday. The CIO wants a demo, the Head of Ops doesn't want you there, and nobody can tell you what success means."
- **Opening cold-call (to a named student):** *"You're Forgepoint. The contract says 'make disputes faster.' Is that a specification you can build against? Defend your answer."*
- Steer: most will say no. Push the student who says yes — "faster for whom, on which cases, by how much?" Land the week's thesis: **the number-one way this pilot dies is that no one agreed, measurably, what winning looks like — and they find out in week five.**
- **Poll #1** (why pilots fail) → argue the minority. Whoever picked "the models aren't good enough" is the teaching moment: the NANDA data says model quality is the *least*-supported cause; failure is downstream of the model, in deployment and framing.

### Whole-game demo (0:15–0:35) — the gap that motivates everything
Run the finished agent end-to-end on dispute 4417 against the live platform. Narrate the five stages (triage → evidence → policy check → human handoff → eval dashboard) but **do not explain how it's built.** Then:
- **Chat-storm #1:** "What's the riskiest part of what you just saw?" Read 3–4 by name; seed toward "trusting the auto-classification," "the handoff threshold," "where the evidence comes from." Flag any "the policy citation could be wrong" answer as the W16/W17 incident foreshadowed.

### Discovery, RACI (0:35–1:10) — concept, anchored to the case
- "Show me how you do this today" is the FDE's most important sentence. Define **shadow process**. Walk RACI: **Accountable is exactly one person**; the org chart is not the power map.
- **Poll #2 + directed responses (name 3–4):** "Who holds the most dangerous veto?" The intended contested answer: The CISO holds the *hard* veto (data), but the analysts hold a *quiet* veto that kills more tools. Argue whichever minority the poll surfaces.

### THE SIMULATION / ENGINEERING STUDIO (1:10–2:00) — see §7
The discovery workshop. The heart of the class. Students interview the Head of Ops (instructor in persona) and build Boards 1 and 2 live. Lab checkpoint at 1:50.

### Break (2:00–2:15) — Q&A window 1.

### Eval-anchored framing (2:15–2:50) — Board 3
- "Make disputes faster" is not buildable or testable. Eval-anchored = success as a measurable criterion you could test on day one. The discipline: **write the criteria now, with the client in the room** — the Head of Ops already handed you the anchors in the sim.
- **Chat-storm #2:** "Rewrite the CIO's ask as ONE measurable criterion: `[metric] [threshold] [population]`." Critique 4–5 by name. Good: "≥80% of Type-A auto-triaged at ≥95% citation accuracy." Weak: "improve speed a lot." For each weak one, ask the question that sharpens it; adopt the strongest as the cohort anchor.

### Integration discovery + decision discipline (2:50–3:15) — Board 4
- Inventory each system on technical *and* political difficulty. Punchline: the hardest system to reach is the most politically guarded, not the most complex.
- `DECISIONS.md`: Decision / Why / Alternatives / Owner / Revisit. The Why and Alternatives are the gold — political armor in week five.
- **Poll #3:** "Which Meridian system is hardest to access, and why?" Intended answer (a) core banking, for the *political* reason; (d) warehouse defensible for the *bandwidth* reason. Argue the minority.

### Interview corner — decomposition round (3:15–3:35)
The discovery workshop *is* this interview skill in a different room. Move: **Clarify → Decompose → Scope.** Run the live 911-response-time drill (non-Meridian, so it generalizes). **Catch the trap:** if a named student says "add more ambulances," flag the solve-before-diagnose.

### War story (3:35–3:50)
The demo-vs-desk failure: a team scoped the happy path the client demoed, not the messy queue the analysts worked. It demoed beautifully, broke in production, lost the renewal. "Sit with the messy 20%, not the demo-friendly 80%." (This is the Head of Ops's own warning in the case — connect them.)

### Milestone + cliffhanger (3:50–4:00)
Brief M0 (see §8). Read the CFO memo (Exhibit 6) aloud in the CFO's voice. Close: "You have a charter. You do not have a price. Next week: quote a number or buy time — which, and why?" Exit poll (5 questions).

## 6. The analysis the instructor holds (answer key)

What a sharp class converges on:

- **Accountable = the CIO, and exactly one.** She owns "the pilot succeeds" because she sponsored it and faces the board. R/C roles spread to the Head of Ops and the team; only one name goes in A. A class that puts two names in A has missed the point of RACI.
- **The most dangerous veto is contested, and that's the lesson.** the CISO is the *hard, formal* veto (no production data, slow review). The analysts are the *quiet, informal* veto that has historically killed more tools — they route around bad software. The strongest answer names both and distinguishes *kind* of veto. "the CIO" is wrong (she's the sponsor, not a blocker).
- **Success belongs to the Head of Ops's words, not the CIO's.** "Zero Reg E breaches; do the boring 80%; human on the hard 20%; never auto-credit a fraudster." These are the eval anchors. The tension worth surfacing: The Head of Ops's "keep a human in the loop" is partly *opposed* to the CIO's "impressive autonomous demo." A mature charter serves the Head of Ops's definition and gives the CIO a demo of the *assisted* workflow — it does not pretend the conflict away.
- **The shadow spreadsheet is load-bearing.** `merchants.risk_status` exists in the data but is not surfaced at dispute time, so analysts rebuild it by hand. An agent blind to merchant patterns cannot catch a merchant going bad — the single highest-value capability, and invisible unless you ask "what's not in the tool?" (Foreshadows the W18 counterparty hook.)
- **Hardest access is political.** Core banking: 2/5 technical, 5/5 political. Policy docs arrive in a week; core access takes a month. The intuition that "the old mainframe is the hard integration" is exactly backwards on the axis that matters.
- **On Friday: buy time on the *number*, commit to a *date and milestones* now.** Looking decisive is a real constraint for a board-facing CFO. You do not quote a price you can't defend, but you do not go silent either. (This is the live cliffhanger into W14.)

## 7. The Engineering Studio (the hands-on block, 1:10–2:00)

This is where the case becomes engineering, not discussion. Mechanics live in `lab/discovery-workshop.md`; the pedagogical intent:

- **Setup:** Ops Console open to dispute 4417; the two empty artifact templates (process map + RACI grid) shared and student-editable; instructor holds the the Head of Ops persona script and a private tally of the 8 steps / 4 vetoes.
- **Run:** Play the 75-second the Head of Ops persona video to set the skepticism. Then students interview the Head of Ops *in chat* while simultaneously **working the live platform** — sorting the queue by deadline, opening breached cases, spotting the provisional-credit errors and merchant clusters. The interview and the data cross-check each other: The Head of Ops *says* analysts check a merchant spreadsheet; the students *find* `risk_status` in the data and realize the system has the signal but hides it.
- **Hold the line (in character):** open hostile; thaw only for good discovery questions; **never volunteer** the spreadsheet, the analyst veto, or the success definition — the cohort must ask. Punish solution-jumps ("we'll build you a fully automated resolver") with the cold scripted answers, by name. The gap between what they extract and what's there *is* the lesson.
- **Lab checkpoint (1:50):** "Paste your top 3 discovered workflow steps." Name 2–3 teams who found the shadow step or the duplicate check (real discovery) and 2–3 who pasted only the clean demo path. **Debug one live:** take a demo-path team and walk them back — "the Head of Ops told you half the work isn't in any system. Where is it?" Pull the spreadsheet out of them in front of the room.
- **Self-check floor (runnable):** a process map passes if it has ≥1 shadow step, ≥3 distinct source systems, and a success criterion phrased as a measurable target (`score_process_map()` in the notebook).
- **Debrief (1:55):** land three points — (1) the shadow spreadsheet would have broken the build; (2) success came from the client, not from us; (3) the vetoes aren't on the org chart.

The artifacts produced here are not exercises. They are drafts of M0.

## 8. Connection to Milestone M0 — the Engagement Charter

The studio and the four boards map one-to-one onto the five graded M0 artifacts (`lab/milestone-M0-charter.md`):

| In class today | M0 artifact | The bar |
|---|---|---|
| Board 1 (process map) | **Problem statement** | names the *real* problem + the Reg E constraint; no solution language |
| Board 3 (vague→anchored) | **Eval-anchored success criteria** | ≥4 criteria in `[metric][threshold][population]`; ≥1 from the Head of Ops's words; ≥1 guardrail (agent-caused breaches = 0) |
| Board 2 (RACI + veto) | **Stakeholder / RACI map** | exactly one Accountable; ≥1 veto-holder off the org chart |
| Board 4 (inventory) | **Integration inventory** | tech vs political difficulty separated; core banking flagged politically-hardest; identity (OBO) addressed |
| Every choice made today | **`DECISIONS.md`** | opening "discovery-only" entry; Why + Alternatives populated |

Remind students: these criteria become the W14 SoW acceptance criteria and the W17 eval suite. Write them to be graded against.

## 9. Key takeaways + handoff to Week 14

**Takeaways to land before they log off:**
1. The binding constraint on an AI pilot is rarely the model. It is an undefined problem, an unmapped power structure, and ungoverned access. (NANDA + Palantir, lived through Meridian.)
2. Workflow truth is *interviewed and observed out of* the people who hold it — especially the parts in no system. "Show me how you do this today."
3. A success criterion you cannot test on day one is an adjective, not a spec.
4. The hardest integration is a question about people, not protocols.
5. Write down *why* you decided, while you still remember — `DECISIONS.md` is week-five armor.

**The cliffhanger (read Exhibit 6 in character):** the CFO wants cost, date, and scope by Friday. The team has a charter and no price. That is exactly the problem **Week 14 — Stage 2: Negotiate & Design** opens on: quote a number or buy time, and turn M0's success criteria into a statement of work the bank will sign. End the class on the open question, not its answer.
