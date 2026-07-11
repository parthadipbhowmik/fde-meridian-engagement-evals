# Activity — "Set the Gate" (~8 min, whole class, chat-based)

**Slot:** 0:40–0:48, immediately after Poll #2 (the 96%-but-one-adversarial-failure poll).
**Format:** watch + decide — nobody codes. Three client scenarios; for each, learners decide
in chat what the release gate should be. Then the instructor reveals the model answers.
**Why it exists:** the deploy gate — the automated test that must pass before new code ships —
is a *judgment call dressed as a config value*. The bar you set for a bank is wrong for a
helpdesk and absurd for a marketing tool. This activity makes learners set the bar themselves,
three times, before the instructor shows them the reasoning.

---

## Instructor script (verbatim)

> "You just voted on whether 96% ships. Now you set the bar yourselves — three times, for
> three very different clients. For each client, decide three things:
> **(1) the pass bar** — what percentage of the fixed exam (the golden set: cases with known
> right answers) must pass before a release ships;
> **(2) zero tolerance** — which single failure, if any, blocks the release no matter how good
> the average is;
> **(3) on failure** — what actually happens when the gate goes red.
>
> Answer in chat, one line per client, in this exact format:
>
> `A: <bar>% | zero-tol: <what, or none> | on-fail: <what happens>`
>
> You have 90 seconds per client. Go with your gut — we'll argue afterwards."

Post the format line in chat before scenario A so learners can copy it.

## The three scenarios (read each aloud, ~20s, then 90s of chat)

**A. Meridian — a bank moving money (this engagement).**
The agent recommends putting customer money back (provisional credit) under a legal clock
(Reg E, 10 business days). A wrong recommendation is a regulator conversation; a tricked
agent (a malicious instruction hidden inside a document it reads) is a headline.

**B. An internal IT-helpdesk bot.**
Answers employees' "how do I reset my VPN?" questions and files tickets. A wrong answer
wastes twenty minutes and gets corrected by the next human in the loop. No money, no
regulator, no customers.

**C. A marketing-copy assistant.**
Drafts campaign copy. A human editor reads and rewrites *every* output before anything is
published. The tool is a first-draft machine.

## Model answers (reveal after all three, ~2.5 min of debrief)

| Client | Pass bar | Zero tolerance | On failure |
|---|---|---|---|
| **A. The bank** | **≥95%** on the golden set | **Yes — the trick cases** (adversarial cases: any hidden-instruction / wrong-deadline / data-leak case failing blocks the release, even at 99% overall) | **Release blocked + affected recommendations routed to the human queue.** No override short of a new green run. |
| **B. IT helpdesk** | **~85–90%** | **None** — no single wrong answer is catastrophic; a bad ticket gets reassigned | **Ship with a warning + track the failing category**; fix in the next sprint. Blocking the whole release over a VPN answer costs more than it saves. |
| **C. Marketing copy** | **No automated gate at all** | n/a | **Human review IS the gate** — every output is already read by an editor before it matters. An eval suite here measures draft quality for tuning, it doesn't gate releases. |

**The reasoning to say out loud:**
- The bar isn't a quality score — it's a *consequence* score. You set it by asking "what does
  one failure cost, and who absorbs it?" — regulator (A) vs. colleague (B) vs. editor (C).
- Zero tolerance exists only where a single failure is qualitatively different from the
  average — at the bank, one trick-case failure is a live injection hole, and the average is
  irrelevant. That's exactly the clause Poll #2 argued and the gate encodes:
  `pass = (rate ≥ 95%) AND (zero adversarial failures)`.
- "On failure" is the part clients forget to specify. A gate with no failure path is a
  dashboard, not a gate. The bank's failure path (block + human queue) is the same
  fail-closed pattern the citation tripwire uses at runtime.
- Scenario C is the trap: the mature answer is that **not every system deserves a deploy
  gate**. FDE judgment includes knowing when the human loop already is the control.

## Grading the chat (live, light-touch)

- Read 3–4 answers per scenario by name (rotation list). Praise *reasoning*, not matching
  the model numbers — "90% for the bank" with a zero-tolerance clause beats "99%" without one.
- Red-flag pattern to call out kindly: a high bar with **no** zero-tolerance clause on A
  (averages hide the case that matters), or **any** gate on C (gold-plating).
- If chat converges too fast on A, push: "Why not 100%? What does demanding 100% do to your
  release cadence and to the honesty of your test set?" (Answer: it incentivizes deleting
  hard cases — a 100% bar is how golden sets rot.)

## Timing

| min | beat |
|---|---|
| 0:00 | frame + post the chat format |
| 0:30 | scenario A read + 90s chat |
| 2:20 | scenario B read + 90s chat |
| 4:10 | scenario C read + 90s chat |
| 6:00 | reveal model answers, debrief the three-way contrast |
| 8:00 | land: "the gate you saw at Poll #2 is answer A, encoded" → transition into Lab I |
