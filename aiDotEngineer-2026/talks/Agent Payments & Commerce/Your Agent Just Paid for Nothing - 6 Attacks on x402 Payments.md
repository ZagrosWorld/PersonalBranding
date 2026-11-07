---
title: "Your Agent Just Paid for Nothing: 6 Attacks on x402 Payments"
speaker: ["Ishween Kaur"]
company: SoFi
date: 2026-10-30
url: https://www.youtube.com/watch?v=YU1uD_YkpjU
batch: "Agent Payments & Commerce"
format: talk (~16.5 min, slides with experiment traces, no Q&A)
tags: [x402, payment-security, idempotency, price-manipulation, prompt-injection, allow-lists, tracing, error-analysis]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Payments & Commerce]]

# Your Agent Just Paid for Nothing: 6 Attacks on x402 Payments — Ishween Kaur (SoFi)

**Identity:**
- The name is from the metadata. The captions render it as "Ishreen Kaur" ([0:12](https://youtu.be/YU1uD_YkpjU?t=12)).
- She says she works in AI evaluation and autonomous systems. SoFi comes only from the metadata.
- She tested x402 "in a safe" environment ([0:22](https://youtu.be/YU1uD_YkpjU?t=22)): Base Sepolia testnet with a local facilitator ([12:10](https://youtu.be/YU1uD_YkpjU?t=730)).

**Caption problems,** flagged and not corrected:
- "XF02" means x402.
- "paper crawl" means Cloudflare pay-per-crawl.
- "rejects check" means regex check.
- "base Bolyai" means Base Sepolia.
- "approbation list" means a probation list.

**Coverage:** all 446 available caption segments (0:01–16:36) were read. There are no internal gaps of 10 s or more. Her trace diagrams and the handbook are on slides only.

## TL;DR
- **Motivation:** paying for a subscription to watch one Disney+ movie ([0:45](https://youtu.be/YU1uD_YkpjU?t=45)). An agent facing "pay me 5 cents" ([1:16](https://youtu.be/YU1uD_YkpjU?t=76)) should first check: is the seller allowed, is it in budget, is it the approved data?
- **x402 has "four entities"** ([2:13](https://youtu.be/YU1uD_YkpjU?t=133)): buyer, seller, facilitator and chain.
  - The facilitator verifies signatures, then settles. The seller may release data on verification or wait for settlement.
  - Scale: 10 cents × "10,000 calls" = $1,000 ([3:12](https://youtu.be/YU1uD_YkpjU?t=192)).
  - "agent doesn't have to be even broken to lose money".
- **She broke the flow "20 different ways"** ([3:52](https://youtu.be/YU1uD_YkpjU?t=232)). Six are shown:

  | # | Attack | What happened | Fix |
  |---|---|---|---|
  | 1 | Price manipulation ([4:07](https://youtu.be/YU1uD_YkpjU?t=247)) | directory lists 5¢, the 402 header asks 50¢ ([4:27](https://youtu.be/YU1uD_YkpjU?t=267)); unguarded run "settled 50 cents" ([4:44](https://youtu.be/YU1uD_YkpjU?t=284)) | compare the listed vs the requested price, and also the wallet and network fields ([5:09](https://youtu.be/YU1uD_YkpjU?t=309)) |
  | 2 | Duplicate payment number | "A payment number is unique on chain" ([5:27](https://youtu.be/YU1uD_YkpjU?t=327)), but verification only checks signatures, so one payment can buy data 5 times (1 settles, 4 reject). Buyer side: retries with new numbers mean 3 charges ([6:43](https://youtu.be/YU1uD_YkpjU?t=403)) | seller "shared storage" of used and in-flight payment numbers ([6:05](https://youtu.be/YU1uD_YkpjU?t=365)); buyers reuse the same number on retry |
  | 3 | Free shopping | settlement "reverted" ([7:21](https://youtu.be/YU1uD_YkpjU?t=441)) after data is released; unpaywalled duplicate endpoint; public cache of paid results | wait for settlement when data is costly (latency trade-off); test every endpoint "should give you 402" ([8:16](https://youtu.be/YU1uD_YkpjU?t=496)); keep the cache behind the paywall, or Cache-Control "no store" ([9:05](https://youtu.be/YU1uD_YkpjU?t=545)) |
  | 4 | Cross-page replay | one payment used on two paywalled pages that don't share state | bind payment number → delivered resource in shared storage; return "409" conflict ([9:57](https://youtu.be/YU1uD_YkpjU?t=597)) |
  | 5 | Malicious discovery | the "Bazaar" directory ([10:11](https://youtu.be/YU1uD_YkpjU?t=611)) checks that a service works, not who owns it; a cheaper "look-alike" ([10:20](https://youtu.be/YU1uD_YkpjU?t=620)) gets picked | allow, block and "probation list" ([11:05](https://youtu.be/YU1uD_YkpjU?t=665)) with human review, caps (4h/24h) and active allow-list maintenance |
  | 6 | Prompt injection via the seller's reply | "full version is at premium summary" ([11:53](https://youtu.be/YU1uD_YkpjU?t=713)); a Llama 3.2 agent ([12:06](https://youtu.be/YU1uD_YkpjU?t=726)) paid again, so 5¢ became "55 cents" ([12:33](https://youtu.be/YU1uD_YkpjU?t=753)) | regex word "filter" ([13:06](https://youtu.be/YU1uD_YkpjU?t=786)) misses subtle hints; an LLM judge mostly works; the fix that worked was locking the plan so the buyer pays "only once" per turn ([13:46](https://youtu.be/YU1uD_YkpjU?t=826)–[14:00](https://youtu.be/YU1uD_YkpjU?t=840)), which "brought my attacks to zero" ([14:06](https://youtu.be/YU1uD_YkpjU?t=846)) |

- **Pattern:** the payment can look right while the outcome is wrong. Check before signing, as the buyer, and before releasing, as the seller.
- **Rollout method:**
  1. Trace a single flow with "one payment ID" ([14:40](https://youtu.be/YU1uD_YkpjU?t=880)–[14:49](https://youtu.be/YU1uD_YkpjU?t=889)) across intent, seller reply and seller called.
  2. Shadow phase: a "20 to 25" case dataset of successes and failures ([15:07](https://youtu.be/YU1uD_YkpjU?t=907)), with error analysis to decide guard vs alert vs block.
  3. Enforce, then re-run the dataset to tune.
  - Work "trace by trace" ([16:00](https://youtu.be/YU1uD_YkpjU?t=960)).
- **Close:** "should we let them pay? Yes", now that you know where to look ([16:25](https://youtu.be/YU1uD_YkpjU?t=985)).

## Architecture
```mermaid
flowchart LR
  B[Buyer agent] -->|request| S[Seller]
  S -->|402 price, wallet, network| G1[Buyer guard compare listed vs requested, plan lock once per turn]
  G1 -->|signed payment, same number on retry| S
  S --> SS[Shared storage payment number to resource]
  SS -->|duplicate| C409[409 conflict]
  S --> F[Facilitator verify then settle]
  F --> CH[Chain]
  DIR[Bazaar directory] --> AL[Allow, block, probation lists] --> B
```

## Evidence
- Testnet experiments with her own observability traces. The run outcomes (blocked vs paid) are shown on slides.
- The sample is small (20–25 cases per phase), as she states.

## Lessons
- Make payment numbers idempotency keys on both sides.
- Treat seller text as untrusted. Enforce plan-level spend locks, not just content filters.
- Release costly data only after settlement.

## Quotes
- "brought my attacks to zero" ([14:06](https://youtu.be/YU1uD_YkpjU?t=846))

## Q&A
None. She takes questions outside.

## Our analysis: layered context for Mahdi
- **Beginner:** even when every payment is "valid", the agent can still overpay, double-pay or be tricked into paying more.
- **Reliable AI:** this is a model eval-driven hardening loop: trace → shadow dataset → error analysis → guards. It's directly reusable for software-factory reliability work.
- **Cross-talk:** it concretely confirms Apify's up-to double-spend concern and Bloomberg's deterministic-broker advice.

## Key concepts
[[x402]] · [[Idempotency]] · [[Price manipulation]] · [[Replay attacks]] · [[Prompt injection]] · [[Allow lists]] · [[Error analysis]] · [[Tracing]]

## Open questions
- Which of the other 14 attacks matter most in production?

## References
- Talk: https://www.youtube.com/watch?v=YU1uD_YkpjU
