# Client Memo — Meridian Bank / Forgepoint AI Engagement

**To:** Forgepoint AI forward-deployed engineering team
**From:** the CIO Whitfield, CIO, Meridian Bank (cc: Procurement, the CISO Raman / CISO)
**Date:** Week 14, Monday (sent 48h before the working session)
**Re:** Discovery landed. Now we need paper. SoW, pricing, security, architecture — by end of week.
**Pre-read attachments:** (1) Forgepoint draft SoW template, (2) Meridian Vendor Security Questionnaire (15 items), (3) this memo.

---

## Where we are

The discovery brief you ran last week was the first time in three attempts that a vendor walked our dispute-ops floor and described our actual workflow back to us instead of selling us a demo. The Head of Ops, who has watched two automation projects die, told me on Friday: "These people listened." That bought you the room. It did not buy you the contract.

I now have to take this to the board in six weeks with a number, a timeline, and a one-line answer to "what exactly are we buying." That means we move from conversation to **paper before product**. Nothing gets built until the paper is signed, and the paper does not get signed until two people in this building are satisfied: our procurement lead, and the CISO.

## What changed since Friday

Two stakeholders are now in the room who were not in discovery:

1. **Procurement.** They own the commercial terms. They will not accept "trust us, it'll be about eight weeks." They want milestones, acceptance criteria they can hold you to, a pricing model with a defined ceiling, and a clear answer on who owns the intellectual property when this is over. They have seen vendors bill time-and-materials into oblivion and they have seen fixed-price deals collapse into change-order fights. Pick a model and defend it.

2. **the CISO Raman, our CISO.** Meridian is a GLBA- and SOC 2-regulated institution. The CISO is not hostile — she is the reason we still have a banking license. She will not let your agents touch a single row of production customer data until a controls review passes. Her vendor-security questionnaire is attached. Fifteen questions. We send the same fifteen to every vendor; your answers go into the file that the board's risk committee reads.

## What we need from this week's session

A **Statement of Work** we can sign. Specifically:

- **Estimation we can defend to a board.** Milestones, sizing, and an honest risk buffer. I have been burned by vendors who quoted the happy path. If getting your agents access to our systems is going to take six weeks of politics before you demo one week of value, I would rather you tell me that now and price it than discover it in month two. (You will recognize that this is exactly the political-access reality you flagged in discovery.)
- **A pricing model with a rationale.** Time-and-materials with a cap, fixed-price, or outcome-based. I have read about vendors pricing on resolved tickets instead of hours. Tell me which one you are proposing for *this* pilot and why, and what it means for our risk and yours.
- **A reference architecture I can put in front of the CISO.** Box by box. What runs where, what data crosses which boundary, what identity each component acts under. "An AI system" is not an answer she will accept.
- **An integration plan.** You told us our data lives in four places that do not talk to each other. How are you going to bridge them, and why that way and not another.

## The questionnaire (read this before you walk in)

The attached 15-question vendor-security questionnaire is the gate. The CISO's team will not ask all fifteen live — they will pick six and press on your answers until they find the soft spot. Treat every question as if a regulator will read your answer, because eventually one might. "We'll figure that out during the build" is a failing answer. If the honest answer is "we don't do that yet," say so and tell us what you do instead.

A note you will appreciate: we are not trying to fail you. A vendor who answers the security questionnaire crisply and tells us where the real risks are is a vendor we trust with the build. A vendor who hand-waves is a vendor we have already decided to replace.

## The decision on the table at the end of the week

Two things will land by Friday:

1. Whether procurement and the CISO will let this proceed to signature.
2. The terms under which you may begin building. I will tell you now what I strongly suspect the CISO's answer will be, so it is not a surprise: **synthetic data only until the controls review passes.** Plan your build for that constraint. If your architecture cannot start against synthetic data, your architecture is wrong for a regulated client.

Bring the paper. We will pressure-test it together.

— the CIO

---

*Attachment 2 (Vendor Security Questionnaire, 15 items) and the draft SoW template are distributed with this memo. The procurement and CISO to-camera briefings play at the top of the working session.*
