---
title: "The Missing Layer in Agentic AI"
speaker: ["Giedrius Šteimantas"]
company: Oxylabs
date: 2026-08-26
url: https://www.youtube.com/watch?v=XsvUhpnHepE
batch: "Agent UX & Missing Layers"
format: talk (~15 min, no Q&A)
tags: [web-access, scraping-infrastructure, shopping-agents, content-validation, token-cost, browser-automation, oxylabs, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent UX & Missing Layers]]

# The Missing Layer in Agentic AI — Giedrius Šteimantas (Oxylabs)

Self-introduced "My name is Giedrius", works for Oxylabs, which over "the past 10 years" helped LLM trainers get data ([2:32](https://youtu.be/XsvUhpnHepE?t=152)–[2:34](https://youtu.be/XsvUhpnHepE?t=154)); surname per metadata. Caption issues: "web coded" ([1:34](https://youtu.be/XsvUhpnHepE?t=94)) = vibe coded; "captured"/"capture" = CAPTCHA; "heat was not able to use energy allocation" ≈ geolocation. Vendor talk: product performance figures (under 2,000 tokens, under 700 ms, success rates) are his claims, unverified. The talk describes anti-bot "stealth" and residential proxies as product features; this note summarizes them as stated and makes no legal or terms-of-service claims. **Coverage:** all 390 available caption segments (0:01–14:44) read; only caption-free stretch ≥10 s is the opening 0:01–0:13; slides not seen.

## TL;DR
- Story: a friend's "personal" shopper agent ([0:45](https://youtu.be/XsvUhpnHepE?t=45)), "web coded" quickly ([1:34](https://youtu.be/XsvUhpnHepE?t=94)), used browser automation for everything — slow, expensive, "unreliable" ([1:52](https://youtu.be/XsvUhpnHepE?t=112)), hitting CAPTCHAs. Missing: an infrastructure layer for the open web.
- Scraping principles — "cost matters" ([3:12](https://youtu.be/XsvUhpnHepE?t=192)): "use a browser when you absolutely have" to ([3:17](https://youtu.be/XsvUhpnHepE?t=197)); validate content — "HTTP response 200 does not mean" success ([3:23](https://youtu.be/XsvUhpnHepE?t=203)); "Lighter content is preferred" ([3:28](https://youtu.be/XsvUhpnHepE?t=208)).
- Agent stages ("four", [4:01](https://youtu.be/XsvUhpnHepE?t=241)): discovery → decision (verify stock, price, description) → user approval → execution.
- Discovery: friend's predefined retailer list + browser lacked "stealth" ([5:32](https://youtu.be/XsvUhpnHepE?t=332)) → CAPTCHAs, retries, unpredictable cost; list "deterministic" ([6:03](https://youtu.be/XsvUhpnHepE?t=363)); no geolocation so stock mismatched. Rebuild: "fast search API" ([7:10](https://youtu.be/XsvUhpnHepE?t=430)) — compact JSON "less than 2,000 tokens" ([7:17](https://youtu.be/XsvUhpnHepE?t=437)), "less than 700" ms ([7:20](https://youtu.be/XsvUhpnHepE?t=440)); agent issues "fan out" queries ([7:50](https://youtu.be/XsvUhpnHepE?t=470)).
- Decision: teams often "fail to detect the failure" ([9:10](https://youtu.be/XsvUhpnHepE?t=550)), passing CAPTCHA pages to the LLM — opening 10 sites with 3 valid wastes "70%" of tokens ([9:44](https://youtu.be/XsvUhpnHepE?t=584)). Initial hunch "compression" ([9:55](https://youtu.be/XsvUhpnHepE?t=595)); real fix is validation first ([10:02](https://youtu.be/XsvUhpnHepE?t=602)). Web scraper API returns only valid content or an "explicit error" ([10:46](https://youtu.be/XsvUhpnHepE?t=646)), supports "markdown" ([11:11](https://youtu.be/XsvUhpnHepE?t=671)), "geolocation" ([11:25](https://youtu.be/XsvUhpnHepE?t=685)), pay-on-success ("no cure, no pay", [11:45](https://youtu.be/XsvUhpnHepE?t=705)) — "it fails loudly" ([11:48](https://youtu.be/XsvUhpnHepE?t=708)).
- Execution: browser genuinely needed; both used "Playwright MCP" ([12:29](https://youtu.be/XsvUhpnHepE?t=749)); swapped in Oxylabs headless browser as a "drop-in replacement" ([13:01](https://youtu.be/XsvUhpnHepE?t=781)) with stealth, "a residential proxy" ([13:14](https://youtu.be/XsvUhpnHepE?t=794)) and "geolocation" ([13:21](https://youtu.be/XsvUhpnHepE?t=801)).
- Lessons: browser only when necessary; validate before LLM; fill the infrastructure layer; "cost matters" ([14:39](https://youtu.be/XsvUhpnHepE?t=879)).

## Architecture
```mermaid
flowchart LR
  U[User style chat] --> D[Discovery via search API fan out]
  D --> V[Decision, scraper API valid markdown only]
  V --> H[Human approves purchase]
  H --> E[Execution, Playwright MCP headless browser]
```

## Evidence
- One anecdotal rebuild; the 70% is arithmetic on an example (3 of 10). No measured comparison shown in captions.

## Lessons
- Validate tool outputs before they reach the model; failures should be loud and cheap.

## Quotes
- "HTTP response 200 does not mean" ([3:23](https://youtu.be/XsvUhpnHepE?t=203))
- "it fails loudly" ([11:48](https://youtu.be/XsvUhpnHepE?t=708))

## Q&A
None.

## Our analysis: layered context for Mahdi
- Reliable AI: the transferable idea is content validation and loud failure, independent of vendor.
- Caution: vendor pitch; web-access ethics and site terms are not discussed in the captions.

## Key concepts
[[Web access for agents]] · [[Content validation]] · [[Token cost]] · [[Browser automation]] · [[Shopping agents]] · [[Fail loudly]] · [[Human approval]]

## Open questions
- How do such agents respect site terms and robots policies? Not addressed.

## References
- Talk: https://www.youtube.com/watch?v=XsvUhpnHepE
