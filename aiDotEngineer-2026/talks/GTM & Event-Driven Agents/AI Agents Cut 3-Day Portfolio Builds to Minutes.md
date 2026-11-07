---
title: "AI Agents Cut 3-Day Portfolio Builds to Minutes"
speaker: [Jack McDonald, Michael Manapat]
company: Apollo (Redding Ridge Capital) & Rowspace
date: 2026-10-16
url: https://www.youtube.com/watch?v=BOWYujhIQuo
batch: "GTM & Event-Driven Agents"
format: fireside conversation (~19 min)
tags: [finance, clos, data-engineering-agents, golden-source, reconciliation, forward-deployed, trust, private-credit]
transcript: youtube-transcript-api (timestamped)
---
Up: [[GTM & Event-Driven Agents]]

# AI Agents Cut 3-Day Portfolio Builds to Minutes — Jack McDonald (Apollo) & Michael Manapat (Rowspace)

Coverage (audit 2026-11-07): all 515 caption segments, 0:01–18:53, read end to end from the saved JSON.

## TL;DR
- Rowspace (heard variously as "Roam Space", "Row Space", "Rose base") uses agents "to do the work of data engineering": extracting and reconciling fragmented data so portfolio managers and traders decide faster and more accurately.
- Redding Ridge (Apollo's structured credit and CLO manager, about 50 billion in assets) deals with thousands of daily data points. Private-credit data is scattered across indentures and legal documents.
- **CLO portfolio construction:** mock portfolios of 200–400 names used to take a PM two to three days in Excel. Now they take minutes, to 80–90% completion, and the PM refines the last 10%.
- **Warehouse trade recaps:** a manual weekly reconciliation across bank statements that took many hours of two to three people is now automated in "the span of a minute"; the team QAs it daily.
- Trust comes from a **golden source of truth**. Rowspace staff sit with the teams daily to learn which of "20 different sources" is right. General chatbots lack the firm's own data.

## The problem
Data is "very uh fragmented in various documents" and not public like equities ([3:11](https://youtu.be/BOWYujhIQuo?t=191)). Decisions are trades and portfolio choices, so the accuracy bar is high: "for one piece of data that might come from 20 different sources and there's only one that's actually right" ([7:46](https://youtu.be/BOWYujhIQuo?t=466)).

## Solution architecture (as described, high level)
```mermaid
flowchart LR
  S1[Indentures & legal docs] --> R
  S2[Trade order mgmt / compliance] --> R
  S3[Performance system] --> R
  S4[Bloomberg / pricing indices] --> R
  S5[Bank statements] --> R
  R[Rowspace agents: extract + reconcile<br/>golden-source rules learned with the team] --> P[Real-time portfolio construction<br/>80-90% draft]
  R --> T[Automated trade/warehouse recap]
  P --> PM[PM judgment: last 10%]
  T --> QA[Daily team QA]
```
- Embedded delivery: the Rowspace team works with PMs and finance to "understand the calculations, understand what data is actually correct, and override other sources" ([8:18](https://youtu.be/BOWYujhIQuo?t=498)).

## Additional source detail (audit)
- **Format**: a fireside chat, with Michael Manapat (Rowspace co-founder) asking the questions and Jack McDonald (Apollo principal and COO of Redding Ridge, at Apollo since 2020) answering. There is no audience Q&A.
- **Why CLOs are hard** ([4:07](https://youtu.be/BOWYujhIQuo?t=247)–[4:30](https://youtu.be/BOWYujhIQuo?t=270)): CLOs are "very rules based", with a specific waterfall for how money flows, defined deep inside indentures and legal agreements. Portfolio building draws on doc libraries, trade and compliance systems, and real-time pricing.
- **Apollo's stance** ([9:30](https://youtu.be/BOWYujhIQuo?t=570)–[11:05](https://youtu.be/BOWYujhIQuo?t=665)): Manapat says Apollo was among the most "AI pilled" firms even before Claude Code, wanting to rebuild the firm "in an AI native way" with "a platform not point solutions". McDonald credits a flat, open, innovation-first culture.
- **Commodity or advantage?** ([13:13](https://youtu.be/BOWYujhIQuo?t=793)–[15:00](https://youtu.be/BOWYujhIQuo?t=900)): asked whether AI ends up like Excel, which everyone uses so it gives nobody an edge, McDonald says it gives a durable edge "if it's adapted and utilized properly". In active markets the edge is process plus trusted information, and in private markets that is still evolving. He expects "less junior support over time" for research and aggregation functions.
- **What he hopes for next** ([15:00](https://youtu.be/BOWYujhIQuo?t=900)–[16:50](https://youtu.be/BOWYujhIQuo?t=1010)): full confidence in what goes out to investors, without hours of manual checking, and a workforce for whom questioning and redesigning processes is the primary task, not an afterthought.
- **Result and close** ([18:17](https://youtu.be/BOWYujhIQuo?t=1097)–[18:45](https://youtu.be/BOWYujhIQuo?t=1125)): he says the Rowspace product is "ahead of our road map and expectations" because the team sits with them "pretty much every single day". Both firms say they are hiring.

## Numbers (speaker claims)
| Claim | Value | Source |
|---|---|---|
| Assets under management (Redding Ridge) | "about 50 billion" | [1:04](https://youtu.be/BOWYujhIQuo?t=64) |
| Mock portfolio size | "200 to 400 single credit names" | [4:07](https://youtu.be/BOWYujhIQuo?t=247) |
| Before / after portfolio build | "two to three days" → "the matter of minutes" | [4:37](https://youtu.be/BOWYujhIQuo?t=277) |
| AI draft completeness | "80 90% completion", PM does "that last 10%" | [4:37](https://youtu.be/BOWYujhIQuo?t=277) |
| Trade recap | many hours a week for "two to three individuals" → "the span of a minute" | [6:11](https://youtu.be/BOWYujhIQuo?t=371) |
| Investor base | "over 400 global investors" | [16:02](https://youtu.be/BOWYujhIQuo?t=962) |
| Loan pools | "probably, you know, thousand name loan pools" | [2:05](https://youtu.be/BOWYujhIQuo?t=125) |

## What failed / tried first
Manual Excel models and email recaps. General LLM chatbots, which are good for research but work on "general information" with "none of your own actual data" ([7:15](https://youtu.be/BOWYujhIQuo?t=435)).

## Lessons
- Own your data and put a validated platform on top of it.
- Domain processes that look "strange and out of place" are "probably actually there for a reason"; put "boots on the ground" ([17:36](https://youtu.be/BOWYujhIQuo?t=1056)).
- AI drafts most of the way; the expert finishes and owns it.
- Finance is "very early" (his words: "I still think it's very early") outside middle and back-office routine work.
- AI is a durable advantage only "if it's adapted and utilized properly": process plus trusted information.

## Quotes
- "We essentially use agents to do the work of data engineering" ([0:01](https://youtu.be/BOWYujhIQuo?t=1))
- "the last thing we want to do is, you know, do something or make a decision that was misinformed" ([14:29](https://youtu.be/BOWYujhIQuo?t=869))
- "spending the time and really putting boots on the ground to sit with whatever team or front office professional that you're working to build a tool for or enhance is time well spent" ([17:36](https://youtu.be/BOWYujhIQuo?t=1056))

## Tools and companies
Rowspace, Apollo, Redding Ridge Capital (captions: Reddington / Reading Ridge), Bloomberg, Excel, Claude, ChatGPT, Claude Code, Cursor, CLOs, the broadly syndicated loan market.

## Q&A
The talk is itself an interview; there's no audience Q&A.

## Our analysis: layered context for Mahdi
- **Reliable AI:** the "golden source" reconciliation (pick the one right source out of many and encode that rule) is the real reliability work; the agent is secondary.
- **Software factory:** forward-deployed engineering with daily contact is how domain rules get captured. See [[Forward Deployed Engineering]].
- **Personal brand:** 80–90% draft, expert owns the last 10% is a credible, non-hype framing.
- **Founder:** health data has the same fragmentation (labs, wearables, notes), so build a golden-source layer before any agent advice.

## Key concepts
[[Golden source of truth]] · [[Data reconciliation agents]] · [[80-90 draft pattern]] · [[Forward deployed engineering]] · [[Private-markets data]]

## Open questions
- How are reconciliation errors measured? (not stated)
- What's the agent architecture inside Rowspace? (not described)

## References
- Talk: https://www.youtube.com/watch?v=BOWYujhIQuo
