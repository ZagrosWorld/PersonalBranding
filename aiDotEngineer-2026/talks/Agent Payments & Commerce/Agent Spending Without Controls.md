---
title: "Agent Spending Without Controls"
speaker: ["Rodrigo Coelho", "Pranav Maheshwari"]
company: Edge & Node
date: 2026-09-01
url: https://www.youtube.com/watch?v=ZyGMqdIpPoE
batch: "Agent Payments & Commerce"
format: sponsor-style talk plus live terminal demos (~20 min, two speakers, no Q&A)
tags: [agent-payments, x402, paid-mcp, compliance, sanctions-screening, wallets, ampersend, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Payments & Commerce]]

# Agent Spending Without Controls — Rodrigo Coelho & Pranav Maheshwari (Edge & Node)

**Speakers:** the names come from the title metadata.
- The first speaker says "I'm CEO of" Edge and Node ([0:24](https://youtu.be/ZyGMqdIpPoE?t=24)). He is Rodrigo: the demo speaker later says "like Rodrigo says". He hands over to a colleague captioned "Prrenoff" ([7:22](https://youtu.be/ZyGMqdIpPoE?t=442)), i.e. Pranav, who runs the demos. Pranav's role isn't stated.
- The product is **ampersend** ([0:15](https://youtu.be/ZyGMqdIpPoE?t=15)). It is also captioned "Amperson", "Amperent" and "Ampend".

**Caption problems,** flagged and not corrected:
- "X42" means x402.
- cloud code / cloud cowork (as captioned) likely means Claude Code / Claude Cowork.
- "Exop" and "Xi" are unclear, probably Exa.

**Vendor talk:** the product and market claims come from the vendor, and the compliance demo is explicitly a simulation ([17:05](https://youtu.be/ZyGMqdIpPoE?t=1025)).

**Coverage:** all 443 available caption segments (0:01–20:05) were read. There are no gaps inside the captions. The terminal output, the website and the agentic-commerce map slide are on screen only.

## TL;DR
- **Background** (Rodrigo):
  - Edge & Node built The Graph, a blockchain data-indexing protocol, which has served "1.8 trillion" queries ([0:39](https://youtu.be/ZyGMqdIpPoE?t=39)).
  - He dates electronic payments from 1981 ([1:09](https://youtu.be/ZyGMqdIpPoE?t=69)).
  - Edge & Node built a query micropayment system in 2021 and "already referenced the 402" spec then ([2:05](https://youtu.be/ZyGMqdIpPoE?t=125)).
  - After x402 "was released by Coinbase" ([2:30](https://youtu.be/ZyGMqdIpPoE?t=150)), they joined the foundation. They contributed batching ideas to cut gas fees on nano payments ([2:55](https://youtu.be/ZyGMqdIpPoE?t=175)).
- **Problem:**
  - Payment rails and controls were built for humans, but agents transact "at machine speed" around the clock ([3:50](https://youtu.be/ZyGMqdIpPoE?t=230)).
  - Adoption is still experimental, e.g. OpenClaw retail payments ([4:28](https://youtu.be/ZyGMqdIpPoE?t=268)), and not yet enterprise.
  - Enterprises need a compliance layer: sanctions, terrorism and identity checks behind a bare wallet address ([5:29](https://youtu.be/ZyGMqdIpPoE?t=329)).
  - A responsible human ("chief legal officer", [6:19](https://youtu.be/ZyGMqdIpPoE?t=379)) must sign off, and fines can run very large. "governance simply hasn't caught up" ([6:59](https://youtu.be/ZyGMqdIpPoE?t=419)).
  - Pitch: agentic checkouts "with a financial harness" ([7:17](https://youtu.be/ZyGMqdIpPoE?t=437)).
- **Demo 1, paid MCP via a skill file** (Pranav):
  - Most MCP servers are "free of cost" today ([7:54](https://youtu.be/ZyGMqdIpPoE?t=474)). He expects the valuable ones to be paid.
  - Rather than putting a credit card into every site, one ampersend skill file aggregates the paid tools ([8:33](https://youtu.be/ZyGMqdIpPoE?t=513)).
  - Side by side: Claude Cowork without the skill vs a terminal with it. The task: find the email of the "head of crypto and blockchain" at Mastercard ([9:45](https://youtu.be/ZyGMqdIpPoE?t=585)).
    - Without the skill, it only returns the email format ([10:13](https://youtu.be/ZyGMqdIpPoE?t=613)).
    - With it, it returns the email, Twitter and location, paid through "a small transaction" ([11:13](https://youtu.be/ZyGMqdIpPoE?t=673)).
- **Demo 2, Shopify UCP purchase:** "Buy my father a Father's Day gift", under $10 ([11:57](https://youtu.be/ZyGMqdIpPoE?t=717)–[12:00](https://youtu.be/ZyGMqdIpPoE?t=720)).
  - The agent finds shops, uses its memory of preferences, and checks out from the wallet with no name or address re-entry.
  - **Inconsistency to flag:** he says "total $9" ([14:04](https://youtu.be/ZyGMqdIpPoE?t=844)), then "took $11" ([14:11](https://youtu.be/ZyGMqdIpPoE?t=851)), then calls it a $10 gift. Unresolved in the captions.
  - An order-tracking email is shown.
- **Market claim:** Cloudflare is opening x402 payments ([14:44](https://youtu.be/ZyGMqdIpPoE?t=884)), so crawling bots pay microtransactions when ads become irrelevant ([15:03](https://youtu.be/ZyGMqdIpPoE?t=903)).
- **Demo 3, compliance (a simulation):**
  - A "good claw" and a "bad claw" agent; the bad one has a simulated sanctioned wallet ([17:02](https://youtu.be/ZyGMqdIpPoE?t=1022)–[17:13](https://youtu.be/ZyGMqdIpPoE?t=1033)).
  - The seller is a scraping service at "0.1 cent" per call ([17:51](https://youtu.be/ZyGMqdIpPoE?t=1071)).
  - With screening off, both pay. With wallet screening on (built "with TRM", [18:11](https://youtu.be/ZyGMqdIpPoE?t=1091)), the bad claw is rejected for being on "block listed" addresses ([18:45](https://youtu.be/ZyGMqdIpPoE?t=1125)).
- **Close:** "Agents need commerce more" than humans do ([18:51](https://youtu.be/ZyGMqdIpPoE?t=1131)). Paid MCPs plus wallet infrastructure are the future, per the vendor.

## Architecture
```mermaid
flowchart LR
  AG[Agent with ampersend skill file] --> W[Agent wallet]
  AG --> PM[Paid MCP tools and APIs]
  PM -->|x402 style micropayment| W
  W --> CMP[Compliance screening TRM]
  CMP -->|allowed| S[Seller service]
  CMP -->|block listed| X[Rejected]
  AG -->|UCP checkout| SHOP[Shopify merchant]
```

## Evidence
- The demos were live in the terminal. The compliance case is simulated.
- The $9 / $11 / $10 amounts don't reconcile.
- There are no figures on transaction growth beyond a chart they describe.

## Lessons
- Spending controls and counterparty screening need to happen before payment, at the wallet layer.
- Paid-tool aggregation through a skill file is a distribution pattern to watch. It also concentrates the trust risk in one place.

## Quotes
- "governance simply hasn't caught up" ([6:59](https://youtu.be/ZyGMqdIpPoE?t=419))

## Q&A
None. They invite questions outside.

## Our analysis: layered context for Mahdi
- **Beginner:** if AI agents spend money, someone has to check who they pay and how much.
- **Reliable AI:** the unreconciled demo amount is itself a lesson. Agent receipts need verification against the user's limit (here, under $10).
- **Safety caveat:** whether a skill file that holds payment power is safe isn't discussed. Treat that as an open risk; the talk makes no claim either way.

## Key concepts
[[x402]] · [[Paid MCP]] · [[Agent wallets]] · [[Sanctions screening]] · [[UCP]] · [[Agent skills]] · [[Spending controls]]

## Open questions
- What per-agent spending limits does ampersend enforce? The talk doesn't say.
- Was the order $9 or $11?

## References
- Talk: https://www.youtube.com/watch?v=ZyGMqdIpPoE
