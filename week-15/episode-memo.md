---
title: "Meridian Engagement — Build Authorization"
subtitle: "Episode 3 of 7 · Pre-read for Week 15 · Send 48h before class"
client: "Meridian Bank"
vendor: "Forgepoint AI"
classification: "Internal — Forgepoint FDE team only"
---

# MERIDIAN ENGAGEMENT — BUILD AUTHORIZATION

**FROM:** Sarah Chen, Engagement Lead, Forgepoint AI
**TO:** Forward-Deployed Engineering team (that's you)
**RE:** SoW (statement of work) signed. You may now build — under the constraint. Read the two attachments twice.
**DATE:** Monday of Week 15

---

Team,

First, for anyone who joined this engagement this week — the whole problem, in plain words, because I need every engineer able to say it cold:

> Meridian is a mid-size US bank. When a customer disputes a card charge — "I didn't buy this" — US consumer law (Regulation E, "Reg E") starts a clock: the bank has 10 business days to investigate and, for most fraud-type disputes, put the money back provisionally while it digs. Meridian is failing that clock on 12.8% of disputes. Every miss is a regulatory fine waiting to happen and a customer left without their money. The facts an analyst needs are scattered across five systems, so each dispute is an hour of copy-paste detective work. We are the vendor's forward-deployed engineers: we build an AI agent that does the detective work — reads the dispute, gathers evidence, applies the law's rules with citations, and writes its recommendation back into the bank's own dispute screen — with a human approving anything that moves money.

Now the news. Procurement signed Friday at 4:55pm. Fixed-price floor, outcome bonus on disputes resolved inside the Reg E clock — the structure you defended in the interrogation. Congratulations, briefly. The paper you wrote last week — the SoW, the statement of work — is now the build plan you are graded against: the acceptance criteria in that contract are no longer prose, they are the eval thresholds your agent has to clear. You wrote your own exam. This week you sit it.

Two messages came in over the weekend that define your week. I'm pasting the operative lines.

## Attachment 1 — from the CISO (security)

> "Controls review is underway; do not ask me to expedite it. Until it passes, Forgepoint builds and demonstrates against **synthetic data only** — the seeded sandbox environment, not masked production, not 'just one real ticket.' Your agents may exercise the same APIs, the same identity model, and the same audit path they will use in production. What they may not touch is a real customer record. If your architecture cannot make progress under this constraint, we agreed in Week 14 that it is the wrong architecture."

This is not the setback it sounds like. You designed for it — the whole point of the reference architecture you defended is that the build starts on synthetic data without a single line changing when production access lands. The seeded Meridian sandbox has 3,000 disputes, the same schema, the same API, the same Reg E clocks. Build there.

## Attachment 2 — from the CIO (your sponsor)

> "Board meets in three weeks. I have told them we are past slideware. What I need from Forgepoint's next session: something real, running, **in our console** — not a notebook on your laptop, not a video. If a dispute recommendation shows up in my ops team's own queue, produced by your system, end to end, I can defend this program. If what I see is another demo environment, I cannot."

Read that again, because it is the week's actual assignment. The CIO is not asking whether the model is smart. She is asking whether the loop closes: **problem seen in her product → solution lands in her product.** A recommendation appearing as a ticket in the Meridian Ops Console — scoped key, audit-logged, safe to retry — is worth more to this engagement than ten points of benchmark accuracy, because it is the first thing she can show a board member and say *"this is running in our estate."*

## What "build" means this week (and what it does not)

1. **The pipeline, on durable primitives.** Triage → Evidence → Policy, as agents with explicit handoffs, on the Agents SDK. The model layer runs on the bank's cloud (Bedrock — Claude Haiku for volume, Sonnet for the money step). The reasons are in your own W14 stack matrix.
2. **The two controls you promised.** In the interrogation you told the CISO's team that poisoned documents get quarantined before context, and that no money-moving claim ships without a citation. This week those stop being answers and become code that visibly fires.
3. **The write-back.** The agent's recommendation lands in the Ops Console as a ticket, under a scoped API key, safe to retry (an idempotency key means the same request twice creates ONE ticket, not two), leaving an audit row. The complete circle. This is the CIO's board artifact.
4. **The gate.** A 20-case smoke eval wired into CI — the automated checks that run on every code change. Merge blocked below 0.90. "It works" is a green gate, not a feeling.

What it does not mean: shipping to the pilot user's live queue and auto-resolving disputes. The Head of Ops's condition from Week 13 stands — *the boring 80% automated, the hard 20% in front of a human with the evidence already gathered.* Every human-handoff your agent makes this week is you keeping that promise.

## One more thing

The Head of Ops has assigned his senior analyst — the one whose spreadsheet you discovered in Week 13 — as the **pilot user**. He'll be watching what your agent puts in his queue. He is the most important audience you have; more important, this month, than the board. The CIO renews on the board's enthusiasm. The Head of Ops renews on the pilot user's verdict.

You have the sandbox, the SoW, and a signed reason to build. Go make the console show something.

— Sarah

---

*Forgepoint AI · Engagement: MERIDIAN-2026 · Milestone due before Week 16: **M2 — Working agent in CI.** The demo environment is the seeded platform at `ik-fde-casestudy-bank.vercel.app`; your build runs against `/api/v1` with the credentials issued to you.*
