---
title: "Meridian Engagement — Kickoff Brief"
subtitle: "Episode 1 of 7 · Pre-read for Week 13 · Send 48h before class"
client: "Meridian Bank"
vendor: "Forgepoint AI"
classification: "Internal — Forgepoint FDE team only"
---

# MERIDIAN ENGAGEMENT — KICKOFF BRIEF

**FROM:** Sarah Chen, Engagement Lead, Forgepoint AI
**TO:** Forward-Deployed Engineering team (that's you)
**RE:** Meridian Bank — payment-disputes pilot — kickoff is Monday
**DATE:** Monday of Week 13

---

Team,

We signed Meridian Bank on Friday. You fly in (metaphorically — this is remote) Monday. Read this before the kickoff call so you walk in knowing the room. This is a pilot, which means it is an audition. There is a renewal at the end of it that is worth roughly ten times the pilot, and there are three people who can kill it. Two of them have not decided whether they want us there.

## Who Meridian is

Mid-size US regional bank. ~2,400 employees, ~$40B in assets. Core banking runs on a 1990s mainframe fronted by REST middleware. Documents live in SharePoint. Ops tickets are in a ServiceNow-style system. The data warehouse is on Azure. They are regulated under **GLBA** and **SOC 2**, and — this is the one that matters for us — payment disputes fall under **Reg E**, which puts a hard **10-business-day clock** on every dispute. Miss it and the bank eats the loss and risks a regulator's attention. That clock is not a metaphor. It is the SLA the whole engagement turns on.

## Why they called us

Eighteen months ago Meridian bought a debit-card portfolio from a failing competitor. Dispute volume **doubled** overnight and never came back down. They have **35 ops analysts** triaging disputes by hand. Average handle time is **24 minutes** a dispute. Reg E deadlines are slipping. Provisional-credit decisions — the bank fronting the customer's money while it investigates — are going out wrong, and wrong provisional credit is real money walking out the door.

The CIO saw a competitor demo an agent that triages disputes and bought a pilot from us before anyone downstream of her had agreed it was a good idea. Which brings us to the room.

## The room (read this twice)

**The CIO Whitfield — CIO. Our sponsor. Impatient.**
The CIO bought this. The CIO also has a board meeting in six weeks and wants something on a screen for it. Her actual sentence on the sales call was "I don't need a study, I need a demo." She is the reason we're in, and she is the reason the timeline is aggressive. She measures in business outcomes, not architecture. Do not show the CIO a diagram. Show the CIO a number.

**The Head of Ops — Head of Disputes Ops. Skeptic. Owns the 35 analysts.**
The Head of Ops did not ask for us. The Head of Ops has personally watched **three** automation projects get announced, consume his team's time in "discovery," and ship nothing. He thinks we are the fourth. He is also the single most valuable person in this building, because he is the only one who actually knows how a dispute gets worked — including the parts that aren't in any system. His team runs **shadow spreadsheets** to track things the official tools don't capture. If we don't win the Head of Ops, we will build something articulate and useless. If we do win the Head of Ops, he hands us the real workflow and the engagement is half done. Expect hostility on Monday. It is earned. Do not argue him out of it. Ask him to **show you how he does this today.**

**The CISO Raman — CISO. The gatekeeper. Hasn't spoken yet.**
The CISO controls data access. She is not in Monday's kickoff but she is copied on everything, and nothing real happens until she clears it. Bank her as a future veto, not a present problem. (She becomes our Week 14 problem. For now, just know she exists and that "the data is right there, just grab it" is never true at a bank.)

**The data lead Okafor — Data team lead. Overloaded.** Owns the warehouse. Protective of it. We will need him eventually for integration reality. He is not adversarial, just buried.

## The trap we are walking into

Here is the thing nobody in that room will say out loud: **nobody can define success.** the CIO wants "faster disputes." The Head of Ops wants us gone. The CISO wants nothing to break. If we let the engagement run on "make it faster," we will build something, demo it, and at the end someone will say "that's not what we meant," and they'll be right, because we never pinned down what *it* was. The number-one way this pilot dies is not a technical failure. It is that we never agreed, in writing, what winning looks like — measurably — and we discover that in week five instead of week one.

Our job in Week 13 is not to build anything. It is to leave kickoff with a **charter**: the real workflow extracted from the Head of Ops (shadow spreadsheets and all), a stakeholder map that names every person who can say no, success criteria written as **measurable, eval-anchored** acceptance tests instead of adjectives, an honest inventory of every system we'll have to integrate with, and a `DECISIONS.md` that records why we chose what we chose so that in week five nobody can rewrite history.

## What's expected of you Monday

1. Run the kickoff as a **discovery workshop**, not a sales pitch. You are there to learn the workflow, not to present a solution. The fastest way to lose the Head of Ops is to walk in with answers.
2. Get the Head of Ops to **walk a real dispute ticket** end to end, exactly as an analyst works it. Watch for the steps that aren't in the tool.
3. Map every stakeholder and what they can authorize, block, or veto.
4. Convert the CIO's "make disputes faster" into at least one criterion you could actually measure and test.
5. Start the `DECISIONS.md`. First entry: why this is a discovery week and not a build week.

Do not promise the CIO a demo date on Monday. You don't have the information to make that promise yet, and a wrong number now is a missed deadline later. Buy the time to scope it right. The CFO email demanding cost and timeline is coming Friday regardless — we'll deal with it when it lands.

This is the week that decides whether the other six matter.

See you on the call.

— Sarah

---

*Forgepoint AI · Engagement: MERIDIAN-2026 · Milestone due before Week 14: **M0 — Engagement Charter.***
