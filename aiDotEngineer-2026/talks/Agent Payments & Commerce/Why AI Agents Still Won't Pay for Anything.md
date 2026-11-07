---
title: "Why AI Agents Still Won't Pay for Anything"
speaker: ["Jan Curn"]
company: Apify
date: 2026-10-18
url: https://www.youtube.com/watch?v=-AOxpwVeIWw
batch: "Agent Payments & Commerce"
format: talk (~20.5 min, slides, no demo, no Q&A)
tags: [agent-payments, x402, mpp, adoption-funnel, trust, pay-per-use, batch-settlement, marketplaces]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Payments & Commerce]]

# Why AI Agents Still Won't Pay for Anything — Jan Curn (Apify)

**Identity:** the name is from the metadata; he doesn't say it in the captions. He speaks for Apify, captioned "API" ([0:34](https://youtu.be/-AOxpwVeIWw?t=34)) and "aify". His role isn't stated.

**Caption problems,** flagged and not corrected:
- X42, export to (as captioned) means x402.
- "L42" means L402 ([3:16](https://youtu.be/-AOxpwVeIWw?t=196)).
- MPPP, MPP by Stripe and Temple (as captioned) is likely Stripe and Tempo.
- "Alipe" means Alipay.
- "Farcru" is likely Firecrawl ([8:16](https://youtu.be/-AOxpwVeIWw?t=496)).
- cloth, entropic (as captioned) means Claude / Anthropic.
- "guard predicts" is likely Gartner; the figure is captioned "$15 trillion" and the source isn't verified.
- base setments, bet settlement (as captioned) means batch settlement.

**Coverage:** all 540 available caption segments (0:01–20:29) were read. There are no internal gaps of 10 s or more. The slide charts (scan sites, payment directories) are on screen only.

## TL;DR
- **Apify:** a marketplace of "80,000" tools called Actors ([0:41](https://youtu.be/-AOxpwVeIWw?t=41)). It paid creators "almost $2 million" last month ([1:07](https://youtu.be/-AOxpwVeIWw?t=67)).
  - He says that a year earlier he was "the only one" talking about agent payments at the AI Engineer World's Fair ([1:53](https://youtu.be/-AOxpwVeIWw?t=113)). This year there's a "dedicated" track ([2:14](https://youtu.be/-AOxpwVeIWw?t=134)).
  - He cites a forecast of $15 trillion and "80% of B2B" being agent-run by 2028 ([2:50](https://youtu.be/-AOxpwVeIWw?t=170)), adding "might be a little too much".
- **Protocol explosion** (dates as he gives them):
  - L402 by Lightning Labs ([3:16](https://youtu.be/-AOxpwVeIWw?t=196))
  - Mastercard Agent Pay ([3:24](https://youtu.be/-AOxpwVeIWw?t=204))
  - x402 in May 2025
  - KYA Pay (Skyfire, Visa) ([3:34](https://youtu.be/-AOxpwVeIWw?t=214))
  - AP2 (Google)
  - ACP (OpenAI and Stripe)
  - Visa's "trusted agents protocol" ([3:50](https://youtu.be/-AOxpwVeIWw?t=230))
  - UCP (Google and Shopify)
  - ACTP (Alipay) ([4:03](https://youtu.be/-AOxpwVeIWw?t=243))
  - MPP (Stripe and Tempo)
  - an Alipay mobile protocol
  - APOP (UnionPay) ([4:23](https://youtu.be/-AOxpwVeIWw?t=263))
  - OKX's protocol
  - Mastercard Agent Pay "for machines" ([4:52](https://youtu.be/-AOxpwVeIWw?t=292))

  He calls it a "heated battleground".
- **Why crypto fits** (he says he isn't a crypto holder): no single owner, cheap, and no "chargebacks" ([6:16](https://youtu.be/-AOxpwVeIWw?t=376)–[6:41](https://youtu.be/-AOxpwVeIWw?t=401)). Infinite agents would abuse chargebacks.
- **Adoption is tiny:** in the last 30 days, x402 saw only "$1 million" ([7:33](https://youtu.be/-AOxpwVeIWw?t=453)) and MPP "$1.5,000" (sic, [7:37](https://youtu.be/-AOxpwVeIWw?t=457)), from the scan sites. "basically nothing".
- **Supply isn't the problem:** Apify, Exa, Perplexity and Firecrawl are all in payment directories, and together they earn far more than $1M/month from agents, but through API keys.
- **A demand funnel:** need → setup → discover → buy ([8:49](https://youtu.be/-AOxpwVeIWw?t=529)–[9:18](https://youtu.be/-AOxpwVeIWw?t=558)). There's friction at each step.
  1. **Need.** Agentic payments compete "with API keys", not Visa ([10:09](https://youtu.be/-AOxpwVeIWw?t=609)). The unlocks:
     - Better models earn trust with money. Losing $50 is sad but not a disaster ([11:10](https://youtu.be/-AOxpwVeIWw?t=670)), unlike leaking email.
     - Personal "always on" agents ([11:27](https://youtu.be/-AOxpwVeIWw?t=687)) will be given budgets.
     - The end of "token sub subsidies" ([11:48](https://youtu.be/-AOxpwVeIWw?t=708)): $100/month on Claude buys about "$14,000" of tokens maxed ([11:52](https://youtu.be/-AOxpwVeIWw?t=712)), so agents build rather than buy. He expects this to end, perhaps around IPOs.
  2. **Setup.** Crypto is "fairly opaque" ([12:30](https://youtu.be/-AOxpwVeIWw?t=750)). The big unlock would be Claude or ChatGPT letting users say "you can use $50" of credits on services ([13:22](https://youtu.be/-AOxpwVeIWw?t=802)).
  3. **Discover and trust.** Humans built trust through networks (the "barber" recommendation, [14:21](https://youtu.be/-AOxpwVeIWw?t=861)) and trusted middlemen (markets, reviews). Agents need the same: trusted directories, e.g. Claude's "directory of" connectors ([15:38](https://youtu.be/-AOxpwVeIWw?t=938)), and marketplaces like Apify.
  4. **Buy.** "fixed price per API call" ([16:30](https://youtu.be/-AOxpwVeIWw?t=990)) isn't enough; real jobs need pay-per-use. x402 added "batch settlement" ([16:58](https://youtu.be/-AOxpwVeIWw?t=1018)), and MPP added "sessions" ([17:01](https://youtu.be/-AOxpwVeIWw?t=1021)).
- **x402 pay-per-use in practice:**
  - The 402 → sign → facilitator verify → settle flow means a seller who works before settlement can "lose money" ([18:08](https://youtu.be/-AOxpwVeIWw?t=1088)).
  - The "exact payment scheme" ([18:34](https://youtu.be/-AOxpwVeIWw?t=1114)) covers fixed prices only. The later "up to" scheme let buyers "spend those money twice" ([19:03](https://youtu.be/-AOxpwVeIWw?t=1143)) before on-chain settlement.
  - Apify's workaround was "exact and refund" ([19:17](https://youtu.be/-AOxpwVeIWw?t=1157)): charge "$10 up front" ([19:21](https://youtu.be/-AOxpwVeIWw?t=1161)), refund the unused part. That needs buyer trust and two on-chain transactions.
  - Batch settlement (escrow, then micro-charges) fixed it. Apify added it "last week" ([19:47](https://youtu.be/-AOxpwVeIWw?t=1187)).
- **Close:** sellers should implement now or "miss the train" ([20:25](https://youtu.be/-AOxpwVeIWw?t=1225)).

## Architecture
```mermaid
flowchart LR
  N[Need, competes with API keys] --> S[Setup, wallet or platform credits]
  S --> D[Discover and trust via directories and marketplaces]
  D --> B[Buy]
  B --> EX[x402 exact, fixed price]
  B --> UP[up to, double spend risk]
  B --> BS[batch settlement escrow, pay per use]
```

## Evidence
- The volume figures come from the x402 and MPP scan sites, as cited.
- The forecasts are attributed loosely ("guard", likely Gartner).
- Apify's own revenue numbers are self-reported.

## Lessons
- The barrier is demand-side convenience and trust, not protocols.
- Variable-cost services need escrowed or batched settlement to protect both sides.

## Quotes
- "basically nothing" ([7:37](https://youtu.be/-AOxpwVeIWw?t=457))
- "miss the train" ([20:25](https://youtu.be/-AOxpwVeIWw?t=1225))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Beginner:** lots of ways for AI to pay exist, but almost nobody uses them yet, because API keys are easier.
- **Cross-talk:** this sobering view balances the vendor optimism in the Circle ($24M/30 days, over x402) and AWS talks. The scan numbers differ by date and source, so don't merge them.
- **Reliable AI:** the "up to" double-spend flaw is a concrete protocol-level failure mode worth noting.

## Key concepts
[[x402]] · [[MPP]] · [[Batch settlement]] · [[Agent payment funnel]] · [[Trusted directories]] · [[Pay-per-use pricing]] · [[Token subsidies]]

## Open questions
- Why do Circle's ~$24M figure and Apify's ~$1M figure for x402 diverge? It could be different windows, metrics or sources.

## References
- Talk: https://www.youtube.com/watch?v=-AOxpwVeIWw
