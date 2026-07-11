---
title: "Forgepoint at Meridian Bank: What Does Winning Look Like?"
series: "The Meridian Engagement — Case A (Week 13)"
discipline: "Forward-Deployed Engineering — Stage 1: Understand & Frame the Problem"
protagonist: "The Forgepoint forward-deployed engineering team"
setting: "Meridian Bank, payment-disputes pilot · Monday, Week 1 of the engagement (June 2026)"
classification: "For classroom discussion only. Meridian Bank and Forgepoint AI are fictional; the engineering decisions are not."
---

# Forgepoint at Meridian Bank: What Does Winning Look Like?

## A demo in four weeks

At 8:58 on Monday morning, two minutes before the kickoff call, the Forgepoint forward-deployed engineering team had a signed pilot, a sponsor who wanted a demo in four weeks, an operations head who did not want them in the building, and no definition of the word that the entire engagement would be graded on: *success*.

The contract said "payment-disputes automation pilot, Meridian Bank." It did not say what the pilot had to *do* to earn the renewal that sat behind it — a renewal worth roughly ten times the pilot. Elena Duarte, the Forgepoint engagement lead, had been blunt in her brief on Friday: three people inside Meridian could kill this, and two of them had not yet decided whether they wanted Forgepoint there at all. The job this week, she had written, was not to build anything. It was to walk out of kickoff with a charter — a document that said, in writing and in numbers, what the team was being paid to accomplish. "This is the week," she wrote, "that decides whether the other six matter."

What made that hard was not the technology. It was that the three people who would judge the pilot wanted three different, partially incompatible things, and only one of them would say so out loud.

## The bank, and the spike

Meridian Bank is a mid-size US regional, about 2,400 employees and $40 billion in assets. Its core banking platform is a 1990s mainframe with a REST middleware layer bolted across the front. Documents live in SharePoint. Operations tickets run through a ServiceNow-style system. The analytics warehouse sits on Azure. The bank is regulated under GLBA and SOC 2, and — the constraint that governs everything in disputes — its payment disputes fall under **Regulation E**, which imposes a hard ten-business-day clock on every case. Miss the clock and the bank eats the loss and invites a regulator's attention. The clock is not a metaphor. It is the service-level agreement the whole engagement turns on.

Eighteen months earlier, Meridian had bought a debit-card portfolio from a failing competitor. Dispute volume doubled overnight and never came back down. Thirty-five operations analysts now triage disputes by hand at an average handle time of twenty-four minutes a case. On a normal day the queue holds around six hundred open disputes, each on its own ten-day timer. Reg E deadlines are slipping — by one internal estimate, about one dispute in eight breaches the clock. And provisional-credit decisions, where the bank fronts a customer's money while it investigates, are sometimes going out wrong. Wrong provisional credit is not a metric on a slide. It is real money walking out the door.

The CIO had watched a competitor demo an agent that triaged disputes, and bought a pilot from Forgepoint before anyone downstream of her had agreed it was a good idea. That sequence — purchase first, agreement later — is how the team came to be on a call with a room that was not all on its side.

It is worth being precise about what "disputes" means here, because the word hides the difficulty. When a customer says a charge is wrong, the bank's first and most consequential decision is *what kind* of wrong. A **Type-A** dispute is fraud or an unauthorized transaction — someone used the card who should not have. A **Type-B** dispute is a merchant or quality problem — a subscription the customer forgot to cancel, a duplicate charge, goods not as described. The two types carry different evidence requirements, different regulatory timers, and, at a bank, different access rules about who may even open the record. Misclassify a Type-B as a Type-A and you can issue provisional credit to someone who simply forgot they bought something; misclassify a Type-A as a Type-B and you can leave a fraud victim hanging past the Reg E clock. The third vendor's tool, the Head of Ops would later say, could not reliably tell the two apart. That is not a rounding error. It is the whole job, gotten wrong.

## The room

**The CIO Whitfield, CIO,** is the sponsor. She bought this, and she is impatient. She has a board meeting in six weeks and wants something on a screen for it; her exact words on the sales call were, "I don't need a study, I need a demo." She measures in business outcomes, not architecture. She is the reason Forgepoint is in the door and the reason the timeline is aggressive.

**The Head of Ops, Head of Disputes Operations,** owns the thirty-five analysts. The Head of Ops did not ask for Forgepoint. He has personally watched three automation projects get announced, consume his team's time in "discovery," and ship nothing useful: the first built a dashboard no one requested; the second vanished after six weeks of meetings; the third shipped something that could not reliably tell a Type-A dispute (card fraud or unauthorized use) from a Type-B (a merchant or quality complaint) — which meant it was confidently wrong, and his analysts had to clean up after it. He assumes Forgepoint is the fourth. He is also the single most valuable person in the building, because he is the only one who knows how a dispute actually gets worked — including the parts that live in no system.

**The CISO Raman, CISO,** controls data access. She was not on Monday's call, but she is copied on everything, and nothing touches real customer data until her controls review passes. At a bank, "the data is right there, just grab it" is never true.

**The data lead Okafor, Data team lead,** owns the warehouse. He is not adversarial, just buried, and protective of the one system everyone wants something from.

And offstage, a **CFO** whose board presentation is the reason the timeline exists at all.

## "Show me how you do this today"

The team made one decision before the call: they would run kickoff as a discovery workshop, not a sales pitch. They would not present a solution. They would ask the Head of Ops to walk a real dispute, start to finish, exactly as an analyst works it.

The Head of Ops opened cold. He told them about the three teams before them. He told them he would not fight them — the CIO wanted this, and the CIO was the boss — but he would not hand over his team's time on faith either. Then he offered them one ticket, the way his analyst the senior analyst works it at eight in the morning. "But you have to ask me the right questions," he said. "Because half of what we do isn't in any system you're going to be given access to."

The ticket was **dispute 4417**: a customer reporting a $312 charge to a merchant called "NORTHGATE DIGITAL" she did not recognize, type unknown at intake (**Exhibit 2**). As the team asked, the real workflow came out in pieces.

The senior analyst's first job, the Head of Ops explained, was to decide Type-A versus Type-B — fraud or merchant complaint — because that one choice changes the deadline, the evidence required, and who is even allowed to look at the case. Then she pulls the transaction from the core banking system. Then she pulls the customer's last ninety days of activity, because three prior charges to the same merchant usually means a forgotten subscription, not fraud. Then she checks the ticketing system for an existing case, because roughly half the time there is already one open and she is about to create a duplicate.

And then, the Head of Ops said, she checks her own spreadsheet.

The team asked about the spreadsheet. That was the question that thawed him.

The spreadsheet, the Head of Ops explained, tracks **merchant patterns** — when a single merchant starts drawing many disputes in the same week, an early signal that something has gone bad, which changes how every case against that merchant should be handled. The core system shows one dispute at a time. It cannot show "eleven people disputed NORTHGATE this week." So the senior analyst keeps a spreadsheet. So do four or five other senior analysts. They do not match one another. When the senior analyst is out sick, that knowledge is simply gone for the day. The Head of Ops had asked for it to become a real feature for three years. It had never been the priority. (A reconstruction of one analyst's sheet is **Exhibit 5**.)

When the team asked where the twenty-four minutes actually go, the Head of Ops pushed back on the premise. The clear cases take four minutes. The average is dragged up by the messy middle — cases where evidence is scattered and the analyst is tabbing between four systems, copy-pasting a transaction ID into the ticketing tool, then into a policy document to check what Reg E says about a specific reason code, then back. And the worst time-sink, he said, is not the work at all. It is the interruptions: a senior analyst pulled off her own queue eight times a day to answer a junior's question about provisional credit. "Nobody measures that," he said, "so nobody believes me."

Then the team asked the question the Head of Ops said no one before them had asked: what does a good outcome look like for *you*, personally?

"For me? I stop missing Reg E deadlines. That's the whole job." If the tool made his analysts five percent faster but he was still breaching the clock, he said, it had helped no one. If it never breached again, he would write the renewal himself. But he wanted one thing understood: he did not want a black box that auto-resolves disputes. "The day it provisional-credits a fraudster by mistake, it's my name on the loss report. I want it to do the boring 80% and put the hard 20% in front of a human — with the evidence already gathered."

It was the clearest statement of success anyone at Meridian had given. It had come from the person who, on paper, least wanted the project to exist. And it did not match what the CIO had asked for.

There was one more thing the Head of Ops said, almost in passing, that the team would turn over for the rest of the week. They had asked what changed for his team in a year if the pilot worked. He did not talk about throughput or cost per dispute. He talked about his senior people. Right now, he said, the analysts who actually know how to work a hard case spend their days being a help desk for the junior ones — pulled off their own queues to answer the same questions about provisional credit, over and over. If the boring triage just *happened*, with the evidence already pulled, the senior analyst could spend her day on the cases that genuinely need a human brain. "And maybe," he said, "I stop telling the next vendor about the three teams that came before you, because you'll be the one that didn't." It was the first warm thing he had said. The team noted that the trust was real, and that it was conditional, and that they had not yet done anything to earn it except ask the right questions.

## Three definitions of "better"

By the end of the call the team could see the shape of the problem, and it was not the shape on the contract.

The CIO wanted "faster disputes" and a demo for the board. The Head of Ops wanted **zero Reg E breaches** and a human kept firmly in the loop on the hard cases — and was actively hostile to the kind of full automation that would demo best. The CISO, not yet in the conversation, wanted nothing to break and no production data to move until her review cleared. The data lead wanted to be left alone. Each of them held something the pilot needed, and each could withhold it.

The Head of Ops had been explicit about who could stop it. On paper it was the CIO's call. In reality, he said, the CISO could stop it dead the moment the team asked for production data — and that controls review is not fast. The data lead owned the warehouse and was drowning, so anything that needed him would wait. And the analysts themselves held a quieter veto: if the senior analyst and her people decided the tool made their day worse, they would route around it and it would die no matter what the CIO had signed. "I've seen that kill more tools than security ever did."

The team also now knew where the last three projects had died, because the Head of Ops told them, plainly. Same mistake, three times: they designed for the demo, not the desk. They built something that shone on the clean, obvious disputes — the ones that were never the problem — and fell apart on the real queue, which is "all edge cases and missing evidence and customers who describe the same charge three different ways." They optimized the part that already worked. No one had sat with the senior analyst for a day.

The systems told the same story in data. The team pulled a week of the live queue from the Ops Console (**Exhibit 3**). The clean path the Head of Ops described — classify, pull the transaction, resolve — covered most of the rows. But a hard tail of cases carried breached Reg E clocks, provisional credits already issued against still-open investigations, reason codes that pointed back to the same handful of merchants, and ticket threads that looked suspiciously like duplicates of one another (**Exhibit 5**, ticket cluster). One detail stopped them. The platform stored a `risk_status` on every merchant — `good`, `watch`, or `bad` — and a small fraction of merchants were already flagged `watch` or `bad`. The signal the senior analyst rebuilt by hand every morning, the merchant-going-bad early warning, *was already in the data.* The bank had the truth and did not put it in front of the analyst at the moment of decision. The shadow spreadsheet was not filling a gap in what the bank knew; it was filling a gap in what the bank *surfaced*. That distinction would matter enormously to anything the team built.

On the system inventory, the same lesson inverted the team's intuitions: the policy documents, technically trivial to read, would be available within a week, while the core banking system — a simple REST interface — would take a month to reach, because it was the crown jewels and the CISO guarded it (**Exhibit 4**). The hardest system to reach was the hardest *politically*, not technically. The mainframe everyone feared as "the hard integration" was, as a piece of software, the easiest call in the inventory. The thing standing in front of it was a person and a controls review, not a protocol.

## The number, by Friday

The team had not promised the CIO a demo date. Elena's brief had been firm on that: a wrong number on Monday is a missed deadline in week five. But buying time was not the same as being given it.

On Thursday the message they had been warned about arrived. It did not come from the CIO, or the Head of Ops, or the CISO. It came from the office of the **CFO** (**Exhibit 6**):

> *"The board meets in six weeks. Before then I need three things from this pilot: what it will cost, when it will deliver, and what, precisely, we are buying. Not a study. A number, and a date. End of day Friday."*

So the team has a workshop's worth of truth and forty-eight hours. They have the Head of Ops's words, the analysts' shadow spreadsheets, a week of the real queue, and an inventory of systems they cannot yet touch. They do not have a definition of success that all three veto-holders would sign — and the one definition they trust most, the Head of Ops's, is the one least likely to produce the demo the CIO wants to show her board.

The contract said "make disputes faster." The Head of Ops said that sentence means nothing on the floor. The CIO will be in the room when the criteria are read back, and so, eventually, will the CISO. What the team writes into the charter this week becomes the acceptance criteria in next week's statement of work, and the test suite the pilot is graded against at the end.

The blank charter is open on the screen. The first line is the problem statement, and it cannot say "disputes are slow." What goes in it — what *success* is declared to be, measurably, and how the team handles the gap between the demo the CIO wants and the messy queue the Head of Ops lives in — is the decision in front of them. By Friday.
