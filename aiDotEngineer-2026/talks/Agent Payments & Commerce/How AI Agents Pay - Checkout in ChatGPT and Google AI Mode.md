---
title: "How AI Agents Pay: Checkout in ChatGPT and Google AI Mode"
speaker: ["Sam Parsons"]
company: PayPal
date: 2026-10-06
url: https://www.youtube.com/watch?v=c5U-XbbEN-g
batch: "Agent Payments & Commerce"
format: talk with recorded demo videos (~15 min, no Q&A)
tags: [agentic-commerce, acp, ucp, mcp-apps, tokenization, instant-checkout, google-ai-mode, paypal-enterprise-payments, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Payments & Commerce]]

# How AI Agents Pay: Checkout in ChatGPT and Google AI Mode — Sam Parsons (PayPal)

**Identity:** self-stated as "Sam Parsons, senior staff engineer" in PayPal's agentic commerce area ([0:34](https://youtu.be/c5U-XbbEN-g?t=34)).

**Caption problems,** flagged and not corrected:
- "Brainree" means Braintree ([0:39](https://youtu.be/c5U-XbbEN-g?t=39)), now called PayPal Enterprise Payments.
- "a gentic commerce protocol" means the Agentic Commerce Protocol (ACP).
- Jat GPT / chat GBT (as captioned) means ChatGPT.
- "cloud" means Claude.

**Vendor talk.**

**Coverage:** all 374 available caption segments (0:01–14:50) were read. There are no internal gaps of 10 s or more. The code samples, QR codes and demo videos are on screen only; he narrates them.

## TL;DR
- **Positioning:** PayPal Enterprise Payments "building the bridges" so merchants can accept agent payments through three paths. ACP (OpenAI) and UCP (Google) are "almost identical" in their specs ([1:48](https://youtu.be/c5U-XbbEN-g?t=108)).
- **Path 1: ChatGPT Instant Checkout with ACP and an MCP app.**
  - An MCP app is an MCP server that can "embed UI" (HTML and JS, [2:30](https://youtu.be/c5U-XbbEN-g?t=150)). It renders in ChatGPT (apps), Claude (connectors) and others like "Goose" ([2:51](https://youtu.be/c5U-XbbEN-g?t=171)).
  - The merchant controls discovery, the "look, the feel" ([3:35](https://youtu.be/c5U-XbbEN-g?t=215)).
  - Checkout is ChatGPT's Instant Checkout UI. The card is "tokenized" against PayPal ([4:02](https://youtu.be/c5U-XbbEN-g?t=242)), and the merchant charges the token like any other.
  - Settlement, refunds, "chargebacks" and compliance are unchanged ([4:42](https://youtu.be/c5U-XbbEN-g?t=282)).
  - Demo: a travel or hotel app ([5:00](https://youtu.be/c5U-XbbEN-g?t=300)). The results UI "is not a chat GPT UI" ([5:09](https://youtu.be/c5U-XbbEN-g?t=309)); it's the merchant's. Then Instant Checkout with a test card, and the booking is confirmed back in the app.
  - Tokenization swaps a transactable credential for a token, so passing it around doesn't widen "PCI scope" ([6:16](https://youtu.be/c5U-XbbEN-g?t=376)).
  - **Integration points:** a JS trigger in the MCP app widget, and a complete-checkout tool on the merchant's MCP server that receives the token.
  - **Token constraints:**
    - bound to one merchant
    - a "max amount" ([8:06](https://youtu.be/c5U-XbbEN-g?t=486))
    - a currency
    - an "expiration" ([8:11](https://youtu.be/c5U-XbbEN-g?t=491))
    - transactions "attributed" to their source, e.g. ChatGPT ([8:18](https://youtu.be/c5U-XbbEN-g?t=498))
- **Path 2: Google AI Mode with UCP.**
  - Example: running shoes ([8:47](https://youtu.be/c5U-XbbEN-g?t=527)). The agent creates a UCP checkout session at the merchant.
  - Google Pay tokenizes with PayPal ([9:12](https://youtu.be/c5U-XbbEN-g?t=552)). Then the complete call and the charge.
  - The merchant "doesn't create" an MCP app or UI ([9:57](https://youtu.be/c5U-XbbEN-g?t=597)). It stands up endpoints, plus a UCP "well-known" JSON ([10:28](https://youtu.be/c5U-XbbEN-g?t=628)) declaring Braintree/PayPal as processor, the merchant ID and a public "client key" ([10:43](https://youtu.be/c5U-XbbEN-g?t=643)).
- **Path 3: MCP app with external checkout,** for any MCP-app-capable agent, e.g. Claude.
  - A product card with a checkout button hands off to an "external page" ([11:53](https://youtu.be/c5U-XbbEN-g?t=713)), tied together by a session. The MCP app updates automatically on completion.
  - Trade-off: full merchant control and any payment method, but more "friction" ([12:03](https://youtu.be/c5U-XbbEN-g?t=723)).
  - A coming MCP apps feature, "elicitation" ([13:24](https://youtu.be/c5U-XbbEN-g?t=804)), could make this smoother; it isn't yet supported by the major hosts.
- **Close:** he sums up the trade-offs ([13:48](https://youtu.be/c5U-XbbEN-g?t=828)) between reach (ChatGPT, Google) and control (your own MCP app).

## Architecture
```mermaid
flowchart LR
  U[User in ChatGPT, Google AI Mode or Claude] --> H[Agent host]
  H -->|MCP app UI| M[Merchant MCP server]
  H -->|ACP Instant Checkout or UCP session| TOK[Tokenization via PayPal Enterprise Payments]
  TOK -->|constrained token merchant, max, currency, expiry| M
  M -->|charge token| PEP[PayPal Enterprise Payments]
  M -->|alt path| EXT[External checkout page] --> M
```

## Evidence
- The demos were pre-recorded videos with test cards.
- No adoption or performance numbers are given.

## Lessons
- Constrain tokens by merchant, amount, currency and expiry. That is the deterministic safety boundary.
- Choose between reach and control. Embedded checkout means less friction and less control.

## Quotes
- "almost identical" ([1:48](https://youtu.be/c5U-XbbEN-g?t=108)), on the ACP and UCP specs

## Q&A
None. He invites people to the booth.

## Our analysis: layered context for Mahdi
- **Beginner:** stores can sell inside ChatGPT or Google without ever seeing your card number.
- **Cross-talk:** this matches Stripe's shared payment token and Best Buy's ACP/UCP comparison in this batch, which shows convergence on scoped tokens.

## Key concepts
[[ACP]] · [[UCP]] · [[MCP apps]] · [[Payment tokenization]] · [[Instant checkout]] · [[Elicitation]]

## Open questions
- How do refunds and chargebacks attribute fault when an agent picked the wrong item?

## References
- Talk: https://www.youtube.com/watch?v=c5U-XbbEN-g
