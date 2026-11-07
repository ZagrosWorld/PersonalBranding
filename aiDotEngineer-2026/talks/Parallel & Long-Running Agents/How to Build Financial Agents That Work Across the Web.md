---
title: "How to Build Financial Agents That Work Across the Web"
speaker: [Jay Sahnan, Arik Bird]
company: Browserbase
date: 2026-10-25
url: https://www.youtube.com/watch?v=DZ24Xbm9Joc
batch: "Parallel & Long-Running Agents"
format: talk + live demos (~20 min)
tags: [browser-agents, browserbase, stagehand, chromium-fork, anti-bot, accessibility-tree, kyc, finance-ops, ramp, bill, stripe]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Parallel & Long-Running Agents]]

# How to Build Financial Agents That Work Across the Web — Jay Sahnan & Arik Bird (Browserbase)

Coverage (audit 2026-11-07): all 542 caption segments, 0:01–19:31, read end to end from the saved JSON.

## TL;DR
- Finance data lives on the "hardest to reach" web: login portals, anti-bot sites, no API or MCP. Agents need a browser.
- Three case studies, three needs: **Ramp = scale + access** (receipt fetching), **Bill = adaptive control** (one agent, thousands of portals), **Stripe = KYC** (Secretary of State portals).
- **Access:** data-center Chromium looks like a bot (new fingerprint, fresh cookies, data-center IP). Browserbase forked Chromium into a "verified browser": automation flag off, identity "Chrome" not "headless Chrome", process kept alive.
- **Control:** Stagehand (open source, on top of Playwright) mixes deterministic calls with natural-language `act` / `observe` / `extract` (to a Zod schema). It shrinks DOM to an accessibility tree (about 122k → 4,000 tokens in their example) and runs as a Chrome extension next to the browser to cut round trips.

## The problem
- Human teams log into portals to fetch receipts, pay vendors or verify businesses; "You can't continue to hire humans" at scale ([2:38](https://youtu.be/DZ24Xbm9Joc?t=158)).
- Headless Chromium in EC2: "Every single time we launch it, it's going to have a different fingerprint. It's going to have fresh cookies" and a data-center IP ([5:13](https://youtu.be/DZ24Xbm9Joc?t=313)). Proxies help with CAPTCHAs but don't fix Chromium itself.
- Playwright scripts break when the UI changes: "the button moves, the text box changes" ([11:25](https://youtu.be/DZ24Xbm9Joc?t=685)). Every portal's checkout differs.

## Solution architecture
```mermaid
flowchart LR
  A[Finance agent] --> SH[Stagehand<br/>page.click / act / observe / extract]
  SH -->|accessibility tree, not raw HTML| LLM[LLM picks selector]
  SH --- VB
  subgraph BB[Browserbase cloud]
    VB[Verified browser<br/>forked Chromium<br/>webdriver=false, identity=Chrome,<br/>process kept alive]
    EXT[Stagehand as Chrome extension<br/>next to browser: no round trips]
  end
  VB --> P1[Airline portal: receipt -> match transaction<br/>Ramp]
  VB --> P2[Vendor portals: payments<br/>Bill]
  VB --> P3[Secretary of State: KYC<br/>Stripe]
  SH -->|extract to Zod schema| D[Structured data]
```
- Chromium "can make a change every 2 weeks, which makes it terrible for us as a company trying to automate the web. So we forked it" ([6:14](https://youtu.be/DZ24Xbm9Joc?t=374)).
- Keep-alive: "we leave chromium running and close the windows out" rather than killing it after each task ([7:17](https://youtu.be/DZ24Xbm9Joc?t=437)).
- Demos: 1 browser, then 100 concurrent browsers the audience could open via QR; Chipotle extraction from website, investor page, SEC filing and NYSE listing; then 20 companies × the same sources with the same code ([17:34](https://youtu.be/DZ24Xbm9Joc?t=1054)). CAPTCHAs: fewer with the verified browser, "and if you do, we solve them".

## Additional source detail (audit)
- **Ramp flow, concretely** ([3:05](https://youtu.be/DZ24Xbm9Joc?t=185)–[3:25](https://youtu.be/DZ24Xbm9Joc?t=205)): the speaker booked his conference flight on a Ramp card. Ramp then spun up a browser agent that logged into Delta, captured the receipt and matched it to the transaction.
- **What a laptop browser reveals** ([4:08](https://youtu.be/DZ24Xbm9Joc?t=248)–[5:00](https://youtu.be/DZ24Xbm9Joc?t=300)): browser version, OS, fonts, screen size and time zone, plus cookies, login history and network reputation. A data center has to replicate all of that.
- **Live demo details** ([7:20](https://youtu.be/DZ24Xbm9Joc?t=440)–[9:20](https://youtu.be/DZ24Xbm9Joc?t=560)): the live view is an iframe of a hosted browser (captioned "BrowserStack", but the product is Browserbase), served through an ngrok tunnel on his laptop. Audience members who scanned the QR code got one of the 100 browsers and could click and type in it. Live view is "more for development"; at scale nobody watches it ([17:34](https://youtu.be/DZ24Xbm9Joc?t=1054)).
- **Source count**: the Chipotle demo used four sources (website, investor page, SEC filing, NYSE listing), but the 20-company run is described as "the same three sources", as captioned ([17:52](https://youtu.be/DZ24Xbm9Joc?t=1072)). Companies included JP Morgan and Goldman Sachs. The same code ran on every site.
- **Getting started** ([18:57](https://youtu.be/DZ24Xbm9Joc?t=1137)–[19:25](https://youtu.be/DZ24Xbm9Joc?t=1165)): the SEC extraction template is available on request, and the website has a "copy prompt" to hand to your agent.

## Numbers
| Claim | Value | Source |
|---|---|---|
| Ramp manual hours saved | "north of 30,000 manual hours" | [9:22](https://youtu.be/DZ24Xbm9Joc?t=562) |
| Ramp scale increase | "their scale has gone up 5x" | [9:53](https://youtu.be/DZ24Xbm9Joc?t=593) |
| Tokens: raw HTML vs Stagehand tree | "122k tokens" vs "like 4,000 tokens" (same page) | [13:27](https://youtu.be/DZ24Xbm9Joc?t=807) |
| Chromium release cadence | "every 2 weeks" | [6:14](https://youtu.be/DZ24Xbm9Joc?t=374) |
| Concurrent demo | 100 browsers; 20 companies × 3 sources | [8:20](https://youtu.be/DZ24Xbm9Joc?t=500) |
Ramp figures are vendor-reported; no independent source.

## What failed / tried first
- Human teams at Ramp, Bill and Stripe (fine for "a series A, series B company").
- Plain headless Chromium + proxies in the data center.
- Hand-written Playwright/Selenium scripts with XPath selectors.

## Lessons
- Separate **access** (identity, fingerprint, sessions) from **control** (how the agent acts).
- Send the LLM a compact accessibility tree with direct selectors, not raw HTML: cheaper, smaller context, faster.
- Co-locate the controller with the browser to remove network round trips.
- Use deterministic calls where the page is stable and natural language where it isn't.
- Return structured data (Zod schema) so downstream agents get clean inputs.

## Quotes
- "anything that you need to do on the web, your agent should have the tool called the browser" ([1:04](https://youtu.be/DZ24Xbm9Joc?t=64))
- "One agent, thousands of different portals." ([10:55](https://youtu.be/DZ24Xbm9Joc?t=655))
- "you can extract anything into a Zod schema" ([16:02](https://youtu.be/DZ24Xbm9Joc?t=962))

## Tools and companies
Browserbase, Stagehand, Playwright, Selenium, Beautiful Soup, Chromium, Safari, EC2, ngrok, Zod; Ramp, Bill, Stripe, Delta, Chipotle, JP Morgan, Goldman Sachs; SEC and NYSE listings. The transcript once says "BrowserStack" for the live view; context suggests Browserbase.

## Q&A
Questions were collected via QR code; none are in the recording.

## Layered context for Mahdi
- **Reliable AI:** the self-healing selector pattern (natural language fallback over a deterministic call) is a general reliability tactic for brittle interfaces.
- **Software factory:** token shrinking (122k → 4,000) is a concrete example of context engineering at the tool layer; compare [[Browser Agents & Agent-Ready Web]].
- **Personal brand:** access vs. control is a clean two-axis framing for browser agents.
- **Founder:** for the survival or health app, browser agents can pull data from portals without APIs (pharmacy, lab results), but logins and terms-of-service compliance must be designed in.
- **Caution:** fingerprint and anti-bot evasion has legal and ToS implications; the talk doesn't cover them.

## Key concepts
[[Browser agents]] · [[Verified browser]] · [[Browser fingerprinting]] · [[Stagehand act observe extract]] · [[Accessibility tree]] · [[KYC automation]]

## Open questions
- Success and error rates across thousands of portals? (not stated)
- How are credentials for customer portals stored and scoped? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=DZ24Xbm9Joc
