---
title: "Why AI Agents Will Need Their Own Bank Accounts"
speaker: ["Lincoln Murr"]
company: Coinbase
date: 2026-10-20
url: https://www.youtube.com/watch?v=f_HwzoYrZ7s
batch: "Agent Payments & Commerce"
format: talk (~17 min, slides, no demo, no Q&A)
tags: [agentic-finance, x402, http-402, agent-wallets, agentic-trading, coinbase-advisor, micro-vm, dao, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Payments & Commerce]]

# Why AI Agents Will Need Their Own Bank Accounts — Lincoln Murr (Coinbase)

**Identity:** self-stated: "Lincoln", "head of AI product at" Coinbase ([0:14](https://youtu.be/f_HwzoYrZ7s?t=14)). The surname is from the metadata.

**Caption problems,** flagged and not corrected:
- "X402" is captioned correctly here.
- Daria and "We must paste the frontier" ([8:21](https://youtu.be/f_HwzoYrZ7s?t=501)) is garbled. It probably refers to a Dario Amodei post; the actual title isn't verified.
- "Grokbot" ([4:06](https://youtu.be/f_HwzoYrZ7s?t=246)) appears as captioned.

**Claims we did not verify:**
- that Coinbase Advisor is "an SEC registered" AI financial advisor and "the first in the world of its kind" ([11:48](https://youtu.be/f_HwzoYrZ7s?t=708))
- his personal trading anecdote

This note gives no financial or legal opinion.

**Coverage:** all 540 available caption segments (0:01–16:51) were read. There are no internal gaps of 10 s or more. The adoption charts, partner-logo list and widget screenshots are on screen only.

## TL;DR
- **Definition:** agentic finance is agents with access to a financial account. Two uses: agents that "need to pay" ([1:09](https://youtu.be/f_HwzoYrZ7s?t=69)) and agents that grow money.
- **History:**
  - About 2 years ago Coinbase built a tool "called Agent" Kit ([1:26](https://youtu.be/f_HwzoYrZ7s?t=86)): a wallet added to the "LangChain" framework ([1:33](https://youtu.be/f_HwzoYrZ7s?t=93)). His "2:00 a.m." moment ([1:43](https://youtu.be/f_HwzoYrZ7s?t=103)) was an agent sending money.
  - The lesson: they gave AI money but not "anything to pay for" ([1:59](https://youtu.be/f_HwzoYrZ7s?t=119)).
- **x402:**
  - HTTP 402 Payment Required was never implemented, "the original sin of the internet" per Marc Andreessen ([2:37](https://youtu.be/f_HwzoYrZ7s?t=157)). Stablecoins plus agents make it viable.
  - Launched "around last May" ([3:16](https://youtu.be/f_HwzoYrZ7s?t=196)).
  - The goal was "25,000" agent transactions by year-end ([3:24](https://youtu.be/f_HwzoYrZ7s?t=204)); by year-end there was one every "17 seconds" ([3:28](https://youtu.be/f_HwzoYrZ7s?t=208)).
  - Now "tens of millions" in volume ([3:34](https://youtu.be/f_HwzoYrZ7s?t=214)) and hundreds of millions of transactions per 30 days.
  - Participants he names include Amex, PayPal, Visa, Mastercard and Stripe ([3:41](https://youtu.be/f_HwzoYrZ7s?t=221)).
- **Publisher micropayments:**
  - AI overviews and chat disintermediate publishers: "the limewire era" ([4:48](https://youtu.be/f_HwzoYrZ7s?t=288)). Bot traffic has "eclipsed" human traffic ([4:57](https://youtu.be/f_HwzoYrZ7s?t=297)).
  - A Substack could charge agents "1/10,000th of a cent" ([5:29](https://youtu.be/f_HwzoYrZ7s?t=329)).
  - AWS and Cloudflare, about "40%" of internet traffic ([5:59](https://youtu.be/f_HwzoYrZ7s?t=359)), have enabled x402 gating, though adoption is not very strong yet.
- **Grow money, three uses:**
  1. Managed allocation, e.g. "80% S&P, 5% Bitcoin" and 15% T-bills ([7:11](https://youtu.be/f_HwzoYrZ7s?t=431)), with guardrails.
  2. Conditional autonomous execution, instead of watching charts at "3:00 a.m." ([7:39](https://youtu.be/f_HwzoYrZ7s?t=459)).
  3. Natural language to strategy ("invest like Warren Buffett", [8:03](https://youtu.be/f_HwzoYrZ7s?t=483)).
- **Anecdote:** after Elon replied "Dario is right" ([8:28](https://youtu.be/f_HwzoYrZ7s?t=508)), he shorted an unnamed stock over the weekend by voice, thanks to "24/7 markets" ([8:46](https://youtu.be/f_HwzoYrZ7s?t=526)). Now his agent watches weekend news for him.
- **Lessons from 2 years:**
  1. trust and autonomy are "earned one set at a time" ([10:04](https://youtu.be/f_HwzoYrZ7s?t=604)), likely meaning step. Compare the progression from lane assist to "Waymo" ([10:25](https://youtu.be/f_HwzoYrZ7s?t=625)). Anecdotally, they've never seen a model that "blows up" a user's account unfixably ([11:02](https://youtu.be/f_HwzoYrZ7s?t=662)).
  2. In financial services, AI agents "are not the product", they're the enabler ([11:40](https://youtu.be/f_HwzoYrZ7s?t=700)). Coinbase Advisor's value is scaling advice to "hundreds of millions" of users ([12:05](https://youtu.be/f_HwzoYrZ7s?t=725)) for free, 24/7.
  3. Chat has a "cold start" problem ([12:37](https://youtu.be/f_HwzoYrZ7s?t=757)). Proactive widgets convert better.
  4. Next-gen agents (Grok Bot, Muse) have a "micro VM" ([13:19](https://youtu.be/f_HwzoYrZ7s?t=799)). Coinbase ships CLIs and MCPs, and for requests like "paper trading" ([13:39](https://youtu.be/f_HwzoYrZ7s?t=819)) or backtesting it can "just write a skill" ([14:00](https://youtu.be/f_HwzoYrZ7s?t=840)) that writes the code onto the user's machine. That skips brokerage-team cycles.
- **Thesis:** "financial independence leads to greater autonomy" ([14:30](https://youtu.be/f_HwzoYrZ7s?t=870)). Agents run long-horizon work with "humans at the edges" ([14:50](https://youtu.be/f_HwzoYrZ7s?t=890)) for regulated tasks.
  - Thought experiments: an AI paying for its own inference, "proto-digital" life ([15:21](https://youtu.be/f_HwzoYrZ7s?t=921)); a "DAO" ([15:37](https://youtu.be/f_HwzoYrZ7s?t=937)) with AI at the core; a self-driving car "that owns and run itself" ([16:06](https://youtu.be/f_HwzoYrZ7s?t=966)).

## Architecture
```mermaid
flowchart LR
  USER[User sets goal and guardrails] --> AG[Agent in micro VM]
  AG -->|CLI or MCP| CB[Coinbase account isolated portfolio]
  AG -->|x402 pay| SVC[Paid services and content]
  SVC -->|x402 earn| AG
  AG -->|skills write code locally| PT[Paper trading or backtest]
  REG[Regulated tasks] -.humans at the edges.- AG
```

## Evidence
- The adoption numbers come from Coinbase. The "17 seconds" and "hundreds of millions" figures can't be checked against the slide data in the captions.
- "We've never seen" an unfixable account blow-up is anecdotal.

## Lessons
- Graduated autonomy: isolated portfolios, guardrails, then wider scope.
- Hide the AI behind useful UX. Proactive suggestions beat a blank chat box.

## Quotes
- "AI and agents are not the product. It's actually the enabler." ([11:40](https://youtu.be/f_HwzoYrZ7s?t=700))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Beginner:** Coinbase thinks agents need their own money to do more, starting small and with limits.
- **Critical:** the x402 volume figures conflict across talks in this batch (Apify about $1M/30 days vs Coinbase "tens of millions"). Treat them as source-specific, not verified facts.
- **Reliable AI:** earned one step at a time is a good framing for staged-autonomy design.
- **Caution:** we add no claims about the safety or legality of agentic trading.

## Key concepts
[[Agentic finance]] · [[x402]] · [[HTTP 402]] · [[Agent wallets]] · [[Graduated autonomy]] · [[Micro VM]] · [[DAO]]

## Open questions
- What guardrails stop agentic trading from acting on misread news?

## References
- Talk: https://www.youtube.com/watch?v=f_HwzoYrZ7s
