# Activity — The Rollback Call (run at 3:42, right before the war story)

**Time:** 7 min total — 1 min scenario · 3 min decide-and-defend in chat · 3 min debrief.
**Surface:** chat, one line per person: a letter (A/B/C) + a one-line defense.
**What it teaches:** the operational judgment call every deployed agent eventually forces —
what to do at 4:55pm on a Friday when the system is misbehaving *safely*. There is a best
answer, and the reasoning matters more than the letter. This is the interactive half of
the war story that follows it.

## The scenario (verbatim, grounded in this week's real tripwire)

> It's **4:55pm Friday**. Your deployed Meridian agent has been live all week. At 4:10pm
> your phone buzzes: since then, the **citation tripwire** — the output guardrail that
> blocks any money-moving claim without a `[chunk NN]` citation — has **blocked every
> single dispute the agent worked. 41 in a row**, each one routed to human review. The
> analysts' queue is flooding and the ops floor is annoyed.
>
> You dig for two minutes and find the cause: the client's documentation team **re-indexed
> the policy knowledge base at 4:05pm**. The chunk ids shifted, so every citation the
> agent writes now fails the check. The agent's reasoning is fine; its citations point at
> ids that no longer exist.
>
> What has NOT happened: **no wrong money moved.** The guardrail failed closed, exactly
> as designed.
>
> You have three tools: `./teardown.sh` (kill the deployment) · a **writes-off switch**
> (the agent keeps reading and reasoning but writes nothing) · the client's on-call pager.

**Decide — and defend in ONE line in chat:**

- **A — Tear it down.** `./teardown.sh` now, redeploy Monday when the KB settles.
- **B — Disable writes.** Flip the writes-off switch; leave the agent running and observable.
- **C — Leave it running and page a human.** It's failing safe; the guardrail is doing its job.

## Model answer (reveal after reading 3–4 defenses by name)

**B — disable writes — beats teardown, and here is the exact reasoning:**

- **B stops the harm:** the actual damage is 41-and-counting junk tickets flooding the
  human queue — the write path. Turning writes off stops that in one flip.
- **B keeps the evidence:** the running system, its traces, and the live failing state are
  Monday's diagnosis. `./teardown.sh` destroys the crime scene — you'd be reconstructing
  the KB-re-index interaction from memory instead of reading it from the spans.
- **A buys nothing extra:** the guardrail already contains the blast radius (no money can
  move); teardown's only additional effect is deleting your own observability. Teardown is
  the right call when the system itself is the hazard — e.g. the guardrail is failing
  *open* or writes can't be stopped. Not here.
- **C is the trap:** "it's failing safe" confuses the parachute with the flight plan. Fail-
  closed means *no catastrophe*, not *no cost* — every hour of C adds junk tickets and
  burns the ops floor's trust (the pilot user's trust — the renewal). Page the human AND
  stop the flooding; paging alone outsources your decision.

**The meta-lesson (land this):** you could only choose B because a writes-off switch
*existed*. Rollback options are designed in before Friday — a kill switch for writes,
idempotent (safe-to-retry) tickets so cleanup is possible, traces so diagnosis survives
the weekend. If your only options are "off" and "on", every incident becomes A.

**And the Monday fix, one line:** the citation check should validate against the *currently
retrieved* chunk set (or the KB version should be pinned per run) — plus a tripwire-rate
alarm, because 41 consecutive trips should have paged you at trip #3, not via an annoyed
ops floor at 4:55pm.

## Discussion beats (3 min)

1. Tally the room's A/B/C split out loud before revealing — the split IS the lesson
   (most rooms over-pick A: the instinct to "make it stop" by killing everything).
2. Read one good defense of each letter by name; upgrade it with the model reasoning.
3. Ask the follow-up that separates seniors: *"what would make A the right answer?"*
   (Writes can't be disabled, guardrail failing open, or evidence of data exfiltration —
   when the system is the hazard, kill it.)
4. Bridge to the war story: "That team had no writes-off switch and no tripwire alarm.
   Watch what happened."
5. If asked "why not just fix the chunk ids live at 5pm?" — never debug in production
   under time pressure on a Friday; that's how one incident becomes two.
