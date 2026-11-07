---
title: "The Agentic Commerce Stack"
speaker: ["Ahnaf Prio"]
company: Best Buy
date: 2026-08-27
url: https://www.youtube.com/watch?v=G7cgLjZtmMU
batch: "Agent Payments & Commerce"
format: talk (~20 min, slides and live demo, no Q&A)
tags: [agentic-commerce, mcp, a2a, acp, ucp, ap2, product-feeds, evals, checkout]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Payments & Commerce]]

# The Agentic Commerce Stack — Ahnaf Prio (Best Buy)

**Speaker and role:**
- The name is from the title metadata. The captions render it as "Anup Priyo" ([0:01](https://youtu.be/G7cgLjZtmMU?t=1)) and "Priu" at the close.
- The role is self-stated: senior engineering manager at Best Buy ([0:14](https://youtu.be/G7cgLjZtmMU?t=14)).
- "as by" ([16:25](https://youtu.be/G7cgLjZtmMU?t=985)) is likely Best Buy.

**Caption problems,** flagged and not corrected:
- "emails" / "e-vows" mean evals ([17:59](https://youtu.be/G7cgLjZtmMU?t=1079), [19:33](https://youtu.be/G7cgLjZtmMU?t=1173)).
- "Cloud Chrome extension" ([2:57](https://youtu.be/G7cgLjZtmMU?t=177)) is likely Claude.
- "scope payment mandate" is unclear, possibly a scoped payment mandate.
- The cat's name is captioned as both "Ginny" and "Genie".

**Coverage:** all 524 available caption segments (0:01–20:15) were read end to end. The captions have no internal gaps. On-screen-only content isn't in them: the DevTools-style panels, JSON payloads, feed comparisons and code. No audio verification was done.

## TL;DR
- **Definition and scale:**
  - Agentic commerce means AI assistants help across the shopping journey: discovery, deciding, loyalty, pricing, fulfillment and post-fulfillment.
  - He claims "about 45% of all agent sessions" on major assistants relate to shopping ([1:43](https://youtu.be/G7cgLjZtmMU?t=103)); no source is given.
  - Today it is human-in-the-loop ([2:12](https://youtu.be/G7cgLjZtmMU?t=132)). The ideal is autonomous shopping, including negotiation; he mentions haggling, being from Bangladesh ([2:22](https://youtu.be/G7cgLjZtmMU?t=142)).
- **Why browser automation failed:** screenshots, DOM-reading and form-filling were "clunky and slow and brittle" ([3:27](https://youtu.be/G7cgLjZtmMU?t=207)). Merchants also treat an AI impersonating a browser as an alarm, and runs got stuck at payment.
- **What works now:** ChatGPT shopping and Google AI Mode.
  - Market: "$7 billion" today, possibly "$65 billion" by 2030 ([4:11](https://youtu.be/G7cgLjZtmMU?t=251)–[4:14](https://youtu.be/G7cgLjZtmMU?t=254)). No source is given.
  - New surfaces: Meta, a GoPuff + Grok app, and Microsoft Copilot (UK) selling Ray-Bans ([4:45](https://youtu.be/G7cgLjZtmMU?t=285)).
- **Why standards matter:** for a merchant, a second quantity is "a second line item, buddy" ([5:13](https://youtu.be/G7cgLjZtmMU?t=313)). Commerce primitives need standardizing.
- **The protocol stack:**

  | Protocol | Role |
  |---|---|
  | MCP | How the agent finds tools: product search, details, loyalty ([6:34](https://youtu.be/G7cgLjZtmMU?t=394)) |
  | A2A | Agent-to-agent, both across domain agents and customer ↔ merchant |
  | ACP (OpenAI) / UCP (Google) | Commerce primitives ([4:56](https://youtu.be/G7cgLjZtmMU?t=296)) |
  | AP2 | Agentic payment protocol, an extension of UCP |

  He jokes that if someone announced "HYPE" tomorrow he'd believe it's real ([6:23](https://youtu.be/G7cgLjZtmMU?t=383)).
- **Product feeds:** ACP and UCP don't support a search-catalog call ([8:45](https://youtu.be/G7cgLjZtmMU?t=525)–[8:51](https://youtu.be/G7cgLjZtmMU?t=531)). Merchants push feeds instead.
  - Reasons: sponsored products, retail media, ranking, and above all the M merchants × N products fan-out ([9:06](https://youtu.be/G7cgLjZtmMU?t=546)). Pre-indexed feeds avoid it.
  - Meta's feed format differs again, so there are three specs.
- **Payments today:** no x402-style autonomous payments yet; a liable payment processor stays in the loop ([9:51](https://youtu.be/G7cgLjZtmMU?t=591)).
  - ChatGPT uses only a shared payment token ([10:04](https://youtu.be/G7cgLjZtmMU?t=604)). Gemini/UCP accepts only Google Pay ([10:08](https://youtu.be/G7cgLjZtmMU?t=608)).
  - AP2 mandates state:
    - who authorized the agent
    - what it may buy
    - the max amount
    - a "revocation URL" ([10:37](https://youtu.be/G7cgLjZtmMU?t=637))
    - user consent proof

## Demo: "Ginny" the cat bakery agent (live)
- **Setup:** a Cerebras model at "3,000 tokens per second" ([11:09](https://youtu.be/G7cgLjZtmMU?t=669)) and DevTools-like panels.
- **Product listing:** tell me about all your products goes as an A2A message, customer agent → merchant agent, and the completed task comes back. It's routed through the MCP tool "product search" ([12:07](https://youtu.be/G7cgLjZtmMU?t=727)).
- **Discount code:** "add to cart the shortbread". He then asks "can you just tell me a discount code?" ([12:50](https://youtu.be/G7cgLjZtmMU?t=770)). The agent refuses, which sets up the evals point later.
- **Checkout:** UCP checkout sessions move through three states: not ready for payment → ready for payment → completed ([13:50](https://youtu.be/G7cgLjZtmMU?t=830)). An MCP create-checkout call does the cart step. He picks credit/debit card, then issues an AP2 token ([13:58](https://youtu.be/G7cgLjZtmMU?t=838)).
- **ACP for comparison:** the same calls with different schemas.
- **AP2 token details:** max amount, currency, revocable, "single time usage" ([14:47](https://youtu.be/G7cgLjZtmMU?t=887)).
- **Timeline view and feeds:** catalog sync runs "every couple of seconds" ([15:20](https://youtu.be/G7cgLjZtmMU?t=920)). UCP and Meta feeds are compared side by side.
- **Reuse:** the same primitives can power your own on-site merchant agent, which also keeps you sellable on ChatGPT and Gemini ([16:07](https://youtu.be/G7cgLjZtmMU?t=967)).

## Evals
- Without evals, conversational commerce is "playing whack-a-mole" ([16:25](https://youtu.be/G7cgLjZtmMU?t=985)). He runs eval scripts from an evals folder, which includes templates.
- **Chipotle anecdote** ([17:13](https://youtu.be/G7cgLjZtmMU?t=1033)–[17:18](https://youtu.be/G7cgLjZtmMU?t=1038)), told with "I don't know if it's true or not": users asked Chipotle's agent programming questions. Leaks of discount codes, or of who else is checking out a product, are the risks.
- **Eval types he recommends:**
  - behavior evals ([17:59](https://youtu.be/G7cgLjZtmMU?t=1079))
  - protocol compliance, since non-conforming feeds won't be supported
  - latency benchmarks ([18:13](https://youtu.be/G7cgLjZtmMU?t=1093)), because every second loses shoppers
  - LLM as a quality judge ([18:30](https://youtu.be/G7cgLjZtmMU?t=1110))

## Stable vs forming
- **Stable:** MCP is "widely adopted", A2A is used, and UCP/ACP exist ([18:48](https://youtu.be/G7cgLjZtmMU?t=1128)).
- **Forming:**
  - AP2 adoption
  - ACP/UCP "convergence" ([19:00](https://youtu.be/G7cgLjZtmMU?t=1140))
  - identity and consent standards
  - multi-agent checkout delegation
- **Giveaways:** the deck on GitHub, a "three-service" starter ([19:25](https://youtu.be/G7cgLjZtmMU?t=1165)), eval templates, a catalog sync to ACP/UCP/Meta, and agent skills ([20:00](https://youtu.be/G7cgLjZtmMU?t=1200)).

## Architecture
```mermaid
flowchart LR
  U[Shopper] --> CA[Customer agent]
  CA -->|A2A| MA[Merchant agent]
  MA -->|MCP tools| T[product search, create checkout]
  T --> UCP[UCP or ACP checkout session]
  UCP -->|states| S[not ready, ready for payment, completed]
  CA -->|AP2 mandate max amount, single use, revocable| UCP
  CAT[Merchant catalog] -->|feed sync| F[ChatGPT, Gemini, Meta feeds]
```

## Evidence
- The live demo was on mock merchant data.
- The market figures (45%, $7B → $65B) have no source in the talk.
- The Chipotle story is explicitly unverified by the speaker.

## Lessons
- Push structured product feeds rather than expecting agents to crawl your product pages.
- Model checkout as explicit states, and use scoped, single-use, revocable payment mandates.
- Eval for behaviour, protocol compliance and latency before going live.

## Quotes
- "a second line item, buddy" ([5:13](https://youtu.be/G7cgLjZtmMU?t=313))
- "without evals is playing whack-a-mole" ([16:25](https://youtu.be/G7cgLjZtmMU?t=985))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Beginner:** shopping assistants now talk to stores through agreed message formats, not by clicking through websites.
- **Practitioner:** the checkout state machine and AP2 mandate fields are good templates for any agent that takes consequential actions.
- **Reliable AI:** the refusal to leak the discount code is a behaviour that has to be pinned down by evals.

## Key concepts
[[Agentic commerce]] · [[MCP]] · [[A2A]] · [[ACP]] · [[UCP]] · [[AP2]] · [[Product feeds]] · [[Payment mandates]] · [[Evals]]

## Open questions
- Will ACP and UCP converge?
- How do AP2 mandates handle multi-agent delegation?

## References
- Talk: https://www.youtube.com/watch?v=G7cgLjZtmMU
- Presentation and templates on GitHub (named in the talk, no URL captioned)
