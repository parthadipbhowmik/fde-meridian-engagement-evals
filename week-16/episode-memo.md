---
title: "Meridian Engagement — Production Access Granted (Conditions Attached)"
subtitle: "Episode 4 of 7 · Pre-read for Week 16 · Send 48h before class"
client: "Meridian Bank"
vendor: "Forgepoint AI"
classification: "Internal — Forgepoint FDE team only"
---

# MERIDIAN ENGAGEMENT — PRODUCTION ACCESS GRANTED (CONDITIONS ATTACHED)

**FROM:** Sarah Chen, Engagement Lead, Forgepoint AI
**TO:** Forward-Deployed Engineering team (that's you)
**RE:** The controls review passed. Read the conditions before you celebrate.
**DATE:** Monday of Week 16

---

Team,

For the two of you who rotated onto this engagement over the weekend, the whole problem
in one paragraph — everyone else, it never hurts to reread why we're here. Meridian is a
mid-size US bank. When a customer disputes a card charge — "I didn't buy this" — US
consumer law (Regulation E, "Reg E") starts a clock: the bank has 10 business days to
investigate and, for most fraud-type disputes, put the money back provisionally while it
digs. Meridian is failing that clock on 12.8% of disputes. Every miss is a regulatory
fine waiting to happen and a customer left without their money. The facts an analyst
needs are scattered across five systems, so each dispute is an hour of copy-paste
detective work. We are the vendor's forward-deployed engineers: last week our agent
produced good recommendations but couldn't touch the bank's systems; this week the
bank's security chief lets it in — through ONE guarded doorway, where every request
carries a named person's permissions and every decision is written down.

Two pieces of news from the weekend.

First: the CIO showed the board a ticket. Your ticket — the recommendation your pipeline
wrote into the Ops Console last week. She tells me it did more for the program than the
entire slide deck that preceded it. The board approved continuing.

Second: the **controls review passed on Friday.** The synthetic-data constraint from Week
15 lifts — partially. The CISO has granted **scoped production-API access**, and I am
pasting his conditions verbatim because every one of them is your work plan this week.

## Attachment — from the CISO (conditions of access)

> "Forgepoint's agents may access production dispute, transaction and customer records
> through the bank's API — subject to the following, none of which are negotiable.
>
> **One door.** All agent access flows through a single governed integration layer that
> my team can review as a unit. No agent opens a connection to a system of record. Ever.
>
> **A badge, not a master key.** Every call executes under the identity and scope of a
> specific, named analyst. Your system holds no standing credential of its own. When we
> revoke an analyst, everything acting as that analyst goes dark with them.
>
> **Scope is enforced where I can audit it** — in code and in the database, not in a
> prompt. I have read your industry's literature on prompt injection. A model's good
> intentions are not a control.
>
> **Everything is logged.** Every access — allowed or denied — writes a row my team can
> query: who, what, which record, which decision. Denials especially. I would rather see
> a hundred logged denials than wonder about one silent success.
>
> Before month end, your team will demonstrate to my staff that two analysts with
> different scopes, asking the identical question, receive correctly-filtered different
> answers — with the audit rows to match. Pass that, and we discuss go-live."

(Translation notes for anyone new to his vocabulary: "prompt injection" = a malicious
instruction hidden inside a document the model reads; the scope check "in code and in
the database" = access rules by role — who may see what (RBAC) — enforced in layers no
one can talk their way past.)

That last paragraph has a name inside our team now — **the two-analyst test** — and it is
this week's acceptance criterion (M3). It is a *good* test. It is objective, it is
demonstrable in five minutes, and passing it honestly requires every one of his other
conditions to be true underneath.

## What "integrate" means this week

1. **The one governed door.** An MCP server — MCP is a standard plug shape: build the
   tool once, any agent can use it — exposing typed tools over the bank's three systems
   (core banking, ticketing, policy store). Writes safe to retry (the same request twice
   creates ONE ticket, not two — idempotency), retries with backoff, structured errors.
   The door is boring on purpose.
2. **Identity.** The agent borrows a named analyst's permissions per call and gives them
   back — acting on the analyst's behalf (the OAuth2 "on-behalf-of" pattern). The
   platform's per-analyst API keys simulate the exchange exactly, so you can build and
   prove the logic before any paperwork with the bank's login system (their IdP).
3. **Enforcement in deterministic layers.** The scope check lives in the door's code and
   in the database's row-level security. The prompt may *also* say "only Type-A" — as a
   courtesy, not a control.
4. **The audit trail.** Append-only, acting-identity-stamped, denials included.

One more thing to hold in the back of your mind. The security researcher on the CISO's
staff asked me, almost casually, whether we had considered what happens if one of the
bank's own *policy documents* contained instructions aimed at our model. I said our
retrieval layer quarantines poisoned content and our access layer would stop what got
through. She smiled in a way I did not entirely enjoy. Keep your guardrails on.

You have the access, the conditions, and a test with a name. Build the door.

— Sarah

---

*Forgepoint AI · Engagement: MERIDIAN-2026 · Milestone due before Week 17: **M3 —
Integrated & access-controlled** (the two-analyst test, passing, with audit rows). The
runnable spec is `course/week-16/lab/mcp_demo.py`; the live proof surface is
`ik-fde-casestudy-bank.vercel.app/api/v1`.*
